"""Prepare verified release files locally, or publish them on an explicit tag push."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile


REPO = "xsoftlab2025/cabbagevpn-releases"
VERSION = r"[0-9]+\.[0-9]+\.[0-9]+"


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def installers(config):
    android = config["android"]
    code = config["versionCode"]
    source = config["desktopSource"]
    match = re.fullmatch(rf"v{VERSION}-desktop-({VERSION})", source)
    if not match or not re.fullmatch(VERSION, android) or not isinstance(code, int) or code <= 0:
        raise ValueError("Invalid release version or build number")
    desktop = match[1]
    tag = f"v{android}-desktop-{desktop}"
    expected = {
        f"CabbageVPN-{desktop}.dmg",
        f"CabbageVPN_{desktop}.0-x64.msix",
        f"CabbageVPN_{desktop}.0-arm64.msix",
    }
    if source == tag or set(config["desktopSha256"]) != expected:
        raise ValueError("Expected three desktop installers from an earlier release")

    digest = config["apkSha256"]
    apk = f"ifapp-{android}-{code}-release-{digest[:12]}.apk"
    hashes = {apk: digest, **config["desktopSha256"]}
    if not all(re.fullmatch(r"[0-9a-f]{64}", value) for value in hashes.values()):
        raise ValueError("Expected full SHA-256 digests")
    sources = {apk: f"https://dl2.xsoftlab2025.com/android/cabbagevpn-{android}.apk"}
    for name in sorted(expected):
        sources[name] = f"https://github.com/{REPO}/releases/download/{source}/{name}"
    return tag, sources, hashes


def prepare(folder, sources, hashes):
    for name, url in sources.items():
        path = folder / name
        subprocess.run([
            "curl", "--fail", "--silent", "--show-error", "--location", "--proto", "=https",
            "--retry", "3", "--connect-timeout", "20", "--max-time", "180", "-o", str(path), url,
        ], check=True)
        if sha256(path) != hashes[name]:
            raise ValueError(f"SHA-256 mismatch for {name}")
        print(f"Verified {name}", flush=True)

    sums = folder / "SHA256SUMS.txt"
    sums.write_text("".join(f"{hashes[name]}  {name}\n" for name in sources), encoding="utf-8")
    return {**hashes, sums.name: sha256(sums)}


def api(path, method="GET", data=None):
    command = ["gh", "api", f"repos/{REPO}/{path}", "--method", method]
    if data is not None:
        command.extend(["--input", "-"])
    result = subprocess.run(command, input=json.dumps(data) if data else None,
                            text=True, stdout=subprocess.PIPE, check=True)
    return json.loads(result.stdout) if result.stdout else None


def find_release(tag):
    # The tag endpoint can omit drafts. Listing with write access includes them.
    page = 1
    while True:
        batch = api(f"releases?per_page=100&page={page}")
        for release in batch:
            if release["tag_name"] == tag:
                return release
        if len(batch) < 100:
            return None
        page += 1


def verify_assets(release, hashes):
    present = set()
    for asset in release["assets"]:
        name = asset["name"]
        if name not in hashes or name in present or asset["state"] != "uploaded":
            raise ValueError(f"Unexpected or incomplete asset: {name}")
        if asset.get("digest") != f"sha256:{hashes[name]}":
            raise ValueError(f"GitHub digest mismatch for {name}")
        present.add(name)
    return hashes.keys() - present


def publish(tag, config, folder, hashes):
    if api(f"commits/{tag}")["sha"] != os.environ["GITHUB_SHA"]:
        raise ValueError("Remote tag changed since this run started")
    release = find_release(tag)
    if release is None:
        notes = "\n".join(f"- {note}" for note in config["notes"])
        release = api("releases", "POST", {
            "tag_name": tag,
            "draft": True,
            "name": f"白菜 VPN · {tag}",
            "body": f"### Android {config['android']} ({config['versionCode']})\n\n{notes}\n\n"
                    "macOS 请下载通用 DMG，Windows 请按架构选择 x64 或 ARM64 版 MSIX。\n\n"
                    "请使用附件 SHA256SUMS.txt 核对安装包。\n\n[官方网站](https://xsoftlab2025.com/)",
        })
    endpoint = f"releases/{release['id']}"
    if release["draft"]:
        if release["author"]["login"] != "github-actions[bot]":
            raise ValueError("A manual draft already exists for this tag")
        # GitHub may leave a zero-byte starter after an interrupted upload.
        for asset in release["assets"]:
            if asset["name"] in hashes and asset["state"] == "starter" and asset["size"] == 0:
                api(f"releases/assets/{asset['id']}", "DELETE")
        missing = verify_assets(api(endpoint), hashes)
        for name in sorted(missing):
            subprocess.run(["gh", "release", "upload", tag, str(folder / name), "--repo", REPO],
                           check=True)

    release = api(endpoint)
    if release["tag_name"] != tag or verify_assets(release, hashes):
        raise ValueError("Release must have exactly five verified assets")
    if release["draft"]:
        release = api(endpoint, "PATCH", {"draft": False})
    if release["draft"] or release["prerelease"] or verify_assets(release, hashes):
        raise ValueError("Public release verification failed")
    print(release["html_url"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", action="store_true", help="GitHub Actions tag runs only")
    args = parser.parse_args()
    config = json.loads(Path(__file__).with_name("release.json").read_text(encoding="utf-8"))
    tag, sources, hashes = installers(config)
    if args.publish and (
        os.getenv("GITHUB_EVENT_NAME") != "push"
        or os.getenv("GITHUB_REF") != f"refs/tags/{tag}"
        or os.getenv("GITHUB_REPOSITORY") != REPO
    ):
        raise ValueError(f"Expected a push of {tag} in {REPO}")
    with tempfile.TemporaryDirectory() as temporary:
        folder = Path(temporary)
        verified = prepare(folder, sources, hashes)
        print(f"Prepared {tag} with {len(verified)} files")
        if args.publish:
            publish(tag, config, folder, verified)


if __name__ == "__main__":
    main()
