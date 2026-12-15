# Official Google Pixel Android 17 Port — Infinix Note 30 (`X6833B`)

[![Download Latest Release](https://img.shields.io/github/v/release/Rimsovannara/pixel17_port_infinix_X6833B?label=Download%20Pixel%2017&style=for-the-badge&color=4285F4)](https://github.com/Rimsovannara/pixel17_port_infinix_X6833B/releases/latest)
[![Build Status](https://img.shields.io/github/actions/workflow/status/Rimsovannara/pixel17_port_infinix_X6833B/Build%20Pixel%2017%20Port.yml?style=for-the-badge&label=CI%20Build)](https://github.com/Rimsovannara/pixel17_port_infinix_X6833B/actions)

100% clean **Official Google Pixel 6a (`bluejay`, ARMv8.2-A Cortex-A76/A55) Android 17 (`CP4A.261205.008.B2`)** port for **Infinix Note 30 (`X6833B` / Helio G99 `MT6789`)**, built directly from Google's signed OTA on `dl.google.com` with zero third-party repacks.

---

## ROM Details

| Item | Value |
| :--- | :--- |
| **Target** | Infinix Note 30 (`X6833B`, `MT6789`) |
| **Donor** | Official Google Pixel 6a (`bluejay`, ARMv8.2-A, `dl.google.com`) |
| **Android** | Android 17.0 (`CP4A.261205.008.B2`, Dec 2026) |
| **Base Vendor** | Stock XOS 14 (`VNDK 31`, Linux `5.10.209`) |
| **Partitions** | `system`, `product`, `system_ext` (EROFS `lz4hc,9`) |
| **GApps** | Full Official Pixel GMS + Play Store included |

---

## Quick Flash Guide

1. Download the latest ZIP from [**Releases**](https://github.com/Rimsovannara/pixel17_port_infinix_X6833B/releases/latest).
2. Boot **OrangeFox / PBRP / SHRP / TWRP**.
3. Flash the ZIP (updates `system`, `product`, `system_ext` on the active slot only — stock `vendor` and `boot` are untouched).
4. First install: **Wipe → Format Data → `yes`**.
5. Tap **Reboot → System**.

---

<details>
<summary><b>Technical Adaptations for X6833B (MT6789 / Linux 5.10)</b></summary>

- **Official OEM Source:** Downloads `tokay-ota-cp4a.261205.008.b2-d98f3e0d.zip` directly from `dl.google.com` and extracts `system`, `product`, `system_ext` via `payload-dumper-go`.
- **64-bit-Only Adaptation:** Auto-detects `tokay`'s 64-bit-only ABI (`arm64-v8a` / `zygote64`) and mirrors `init.zygote64.rc` to `init.zygote64_32.rc` for `X6833B`'s stock vendor.
- **Linux `5.10.209` Compatibility:** Patches `libutils.so` (`epoll_pwait2` → `epoll_pwait`), patches `libsurfaceflinger.so` (HWC 2.3), injects official `com.android.vndk.v31.apex`, and adds non-blocking BPF/apexd shims.
- **SELinux Reconciliation:** Ensures Android 12 (`31.0.cil`) SELinux mappings, strips `vendor_sepolicy.cil` `genfscon` collisions, and remaps Pixel-vendor-only SELinux contexts.
- **X6833B Hardware Tuning:** Signed `X6833BFrameworkResOverlay.apk` (12-bit IPS LCD backlight curve, AOD off), `460 DPI`, true 120 Hz SurfaceFlinger pacing, Mali-G57 Skia Vulkan HWUI, NXP HIDL 1.2 NFC fix, and MediaTek Dual-SIM RIL defaults.
- **Clean Pruning:** Removes only Pixel Tensor / Samsung Shannon modem / UDFPS / UWB hardware conflicts while keeping Pixel Launcher, Material 3 Expressive, Now Playing, Pixel Weather, Recorder, and full GMS.

</details>
