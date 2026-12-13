# 白菜VPN (CabbageVPN) — 官方客户端发布页 / Official Releases

[![Website](https://img.shields.io/badge/Website-xsoftlab2025.com-10b981?style=flat-square)](https://xsoftlab2025.com/)
[![Telegram](https://img.shields.io/badge/Telegram-%40cabbagechat-26A5E4?style=flat-square)](https://t.me/cabbagechat)
[![Google Play](https://img.shields.io/badge/Google%20Play-CabbageVPN-414141?style=flat-square)](https://play.google.com/store/apps/details?id=com.anonymous.ifapp)

本仓库仅用于发布 **白菜VPN (CabbageVPN)** 经官方数字签名（Android Release 签名、macOS Developer ID 公证、Windows MSIX 签名）的各平台正式安装包及 SHA-256 校验文件，方便网络受限地区用户分流下载与核验文件完整性。

This repository hosts official signed release binaries and SHA-256 checksums for **CabbageVPN** across Android, macOS, and Windows.

---

## 快速下载 / Downloads

> **最新版本 / Latest Release**: Android `v2.2.50` · macOS `v2.2.106` (Universal) · Windows `v2.2.106` (x64 & ARM64)  
> 全部安装包均支持 **HTTP Range 断点续传**，下载中断可直接继续。

| 平台 / Platform | 版本 / Version | GitHub Releases 分流 | 官方直连（支持断点续传） |
| :--- | :--- | :--- | :--- |
| **Android (APK)** | `2.2.50 (2250)` | [前往 Releases 下载](https://github.com/xsoftlab2025/cabbagevpn-releases/releases/latest) | [官方直下 APK](https://download.xsoftlab2025.com?type=apk&utm_source=github) · [Google Play](https://play.google.com/store/apps/details?id=com.anonymous.ifapp) |
| **macOS (Apple Silicon + Intel)** | `2.2.106` | [前往 Releases 下载](https://github.com/xsoftlab2025/cabbagevpn-releases/releases/latest) | [官方直下 DMG](https://download.xsoftlab2025.com?type=dmg&utm_source=github) |
| **Windows (x64 / 64位)** | `2.2.106` | [前往 Releases 下载](https://github.com/xsoftlab2025/cabbagevpn-releases/releases/latest) | [官方直下 x64 MSIX](https://download.xsoftlab2025.com?type=msix&arch=x64&utm_source=github) |
| **Windows (ARM64)** | `2.2.106` | [前往 Releases 下载](https://github.com/xsoftlab2025/cabbagevpn-releases/releases/latest) | [官方直下 ARM64 MSIX](https://download.xsoftlab2025.com?type=msix&arch=arm64&utm_source=github) |

---

## 核心特性 / Highlights

- **多平台支持 / Multi-platform support**：一个账号最多绑定 **5 台设备**，支持 Android、Windows 和 macOS。
  Link up to **5 devices** per account across Android, Windows, and macOS.
- **高速稳定线路**：覆盖美国、日本、新加坡等多地区高速节点，支持智能分流与自动择优连接。
- **灵活套餐与新客礼遇**：
  - 官网与客户端内置新用户免费体验；
  - 好友填写邀请码或通过邀请链接注册，新用户立即升级为 **2 小时全速体验**；
  - 好友首次开通会员，邀请人立得 **月卡 +7 天 / 季卡 +15 天 / 半年卡 +20 天 / 年卡 +30 天** VIP 奖励（上不封顶）。

---

## 安装与校验说明 / Installation & Verification

### 1. 核验文件 SHA-256（推荐）
每个 Release 均附带 `SHA256SUMS.txt`，下载后可在本地校验：

```bash
# macOS / Linux
shasum -a 256 -c SHA256SUMS.txt

# Windows PowerShell
Get-FileHash .\CabbageVPN_2.2.106.0-x64.msix -Algorithm SHA256
```

### 2. 各平台安装提示
- **Android APK**：下载后直接点击安装；如国产手机系统提示“允许安装未知来源应用”，按提示放行即可（APK 与 Google Play 商店包采用同一正式签名密钥）。
- **macOS DMG**：Universal 通用包（同时原生支持 M 系列芯片与 Intel 芯片），已通过 Apple Developer ID 签名与 Apple 官方公证（Notarized）。双击打开将 `CabbageVPN.app` 拖入「应用程序」文件夹，首次连接时在「系统设置 → 隐私与安全性」允许系统网络扩展即可。
- **Windows MSIX**：大多数现代 PC 选择 `x64`，高通 Snapdragon 等 ARM 设备选择 `arm64`。

---

## 官方渠道 / Official Links

- **官方网站 / Website**：[https://xsoftlab2025.com](https://xsoftlab2025.com/)
- **Telegram 官方交流群 / Community**：[https://t.me/cabbagechat](https://t.me/cabbagechat) (`@cabbagechat`)
- **反馈与支持 / Support**：请优先加入 Telegram 交流群反馈，或在官网查看最新客户端下载地址。
