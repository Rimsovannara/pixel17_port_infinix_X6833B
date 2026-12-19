# Official Google Pixel Android 17 Port — Infinix Note 30 (`X6833B`)

[![Download Latest Release](https://img.shields.io/github/v/release/Rimsovannara/pixel17_port_infinix_X6833B?label=Download%20Pixel%2017&style=for-the-badge&color=4285F4)](https://github.com/Rimsovannara/pixel17_port_infinix_X6833B/releases/latest)
[![Build Status](https://img.shields.io/github/actions/workflow/status/Rimsovannara/pixel17_port_infinix_X6833B/Build%20Pixel%2017%20Port.yml?style=for-the-badge&label=CI%20Build)](https://github.com/Rimsovannara/pixel17_port_infinix_X6833B/actions)

100% clean **Official Google Pixel 6a (`bluejay`, ARMv8.2-A Cortex-A76/A55) Android 17 QPR0 (`CP2A.260705.006`, SDK `37.0`)** port for **Infinix Note 30 (`X6833B` / Helio G99 `MT6789`)**, built directly from Google's signed OTA on `dl.google.com` with zero third-party repacks.

---

## ROM Details

| Item | Value |
| :--- | :--- |
| **Target** | Infinix Note 30 (`X6833B`, `MT6789`) |
| **Donor** | Official Google Pixel 6a (`bluejay`, ARMv8.2-A, `dl.google.com`) |
| **Android** | Android 17.0 QPR0 (`CP2A.260705.006`, SDK `37.0`, Jul 2026) |
| **Base Vendor** | Stock XOS 14 (`VNDK 31`, Linux `5.10.209`) |
| **Partitions** | `system`, `product`, `system_ext` (EROFS `lz4hc,9`) |
| **GApps** | Full Official Pixel GMS + Play Store included |
| **Status** | Live-verified on `X6833B` (`sys.boot_completed=1`, SELinux Enforcing, 120 Hz, 0–4095 backlight, Power sleep/wake, Wi-Fi `wlan0`, BT, Dual Camera, Audio, Pixel Setup Wizard & Launcher, 0 crashes) |

---

## Quick Flash Guide

1. Download all split `.zip.000` / `.zip.001` parts from [**Releases**](https://github.com/Rimsovannara/pixel17_port_infinix_X6833B/releases/latest) and join them (`cat *.zip.* > Pixel17-X6833B.zip` or 7-Zip).
2. Boot **OrangeFox / PBRP / SHRP / TWRP**.
3. Flash the ZIP (updates `system`, `product`, `system_ext` on the active slot only — stock `vendor` and `boot` are untouched).
4. First install: **Wipe → Format Data → `yes`**.
5. Tap **Reboot → System**.

---

<details>
<summary><b>Technical Adaptations for X6833B (MT6789 / Linux 5.10)</b></summary>

- **Official OEM Source:** Downloads `bluejay-ota-cp2a.260705.006-4d72e3fe.zip` directly from `dl.google.com` and extracts `system`, `product`, `system_ext` via `payload-dumper-go`.
- **Native ARMv8.2-A + Linux 5.10 eBPF Match:** Uses Pixel 6a (`bluejay`, Cortex-A76/A55) on Android 17 QPR0 (`26Q2` / `CP2A`, SDK `37.0`) which natively supports `X6833B`'s ARMv8.2-A CPU and Linux `5.10.209` `netbpfload` (avoiding `26Q3+` kernel `5.15` hard gates and ARMv9 `SIGILL`).
- **Linux `5.10.209` Compatibility:** Patches `libutils.so` (`epoll_pwait2` → `epoll_pwait`), patches `libsurfaceflinger.so` (HWC 2.3), injects official `com.android.vndk.v31.apex`, and sets clean `31.0.cil` + `genfscon` SELinux reconciliation.
- **X6833B Hardware Tuning:** Signed `X6833BFrameworkResOverlay.apk` (12-bit IPS LCD backlight curve `16..4095`, AOD off), `460 DPI`, true 120 Hz SurfaceFlinger pacing, Mali-G57 Skia Vulkan HWUI, NXP HIDL 1.2 NFC fix, and MediaTek Dual-SIM RIL defaults.
- **Clean Pruning:** Removes only Pixel Tensor / Samsung Shannon modem / UDFPS / UWB hardware conflicts while keeping Pixel Launcher, Pixel Setup Wizard, Material 3 Expressive, Now Playing, Pixel Weather, Recorder, and full GMS.

</details>

---

*Ported, maintained, and live-verified on real `X6833B` hardware by **RimSovannra**.*
