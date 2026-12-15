#!/usr/bin/env python3
"""Unit tests for the Official Google Pixel Android 17 -> Infinix Note 30 (X6833B) port pipeline."""

import sys
import tempfile
import unittest
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_DIR / "scripts"))

import port_pixel17 as pp


class TestPixel17Port(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.work = Path(self.tmp.name)
        (self.work / "system" / "system" / "bin").mkdir(parents=True)
        (self.work / "system" / "system" / "etc" / "init" / "hw").mkdir(parents=True)
        (self.work / "system" / "system" / "etc" / "selinux" / "mapping").mkdir(parents=True)
        (self.work / "product" / "etc" / "selinux").mkdir(parents=True)
        (self.work / "product" / "overlay").mkdir(parents=True)
        (self.work / "product" / "priv-app" / "ShannonIms").mkdir(parents=True)
        (self.work / "system_ext" / "etc" / "vintf").mkdir(parents=True)
        (self.work / "system_ext" / "etc" / "selinux").mkdir(parents=True)
        (self.work / "system_ext" / "etc" / "init").mkdir(parents=True)
        (self.work / "config").mkdir(parents=True)

        (self.work / "system" / "system" / "build.prop").write_text(
            "ro.product.system.device=tokay\nro.vendor.radio.5g=1\n", encoding="utf-8"
        )
        (self.work / "product" / "etc" / "build.prop").write_text(
            "ro.product.product.device=tokay\n", encoding="utf-8"
        )
        (self.work / "system_ext" / "etc" / "build.prop").write_text(
            "ro.product.system_ext.device=tokay\n", encoding="utf-8"
        )
        (self.work / "system" / "system" / "etc" / "init" / "hw" / "init.zygote64.rc").write_text(
            "service zygote /system/bin/app_process64\n", encoding="utf-8"
        )
        (self.work / "system" / "system" / "etc" / "init" / "bpfloader.rc").write_text(
            "service bpfloader /system/bin/bpfloader\n    critical\n    reboot_on_failure reboot,bpf\n    wait_for_prop bpf.progs_loaded 1\n",
            encoding="utf-8",
        )
        (self.work / "system_ext" / "etc" / "vintf" / "manifest.xml").write_text(
            "<manifest version=\"1.0\" type=\"framework\">\n</manifest>\n", encoding="utf-8"
        )
        (self.work / "system" / "system" / "etc" / "selinux" / "plat_sepolicy.cil").write_text(
            "(type system_file)\n(type exported_default_prop)\n(type untrusted_app)\n(type app_data_file)\n",
            encoding="utf-8",
        )
        (self.work / "system_ext" / "etc" / "selinux" / "system_ext_sepolicy.cil").write_text(
            "(genfscon proc \"/sys/vm/swappiness\" (u object_r proc_vm (s0)))\n",
            encoding="utf-8",
        )
        (self.work / "product" / "etc" / "selinux" / "product_property_contexts").write_text(
            "ro.vendor.pixel.foo u:object_r:vendor_pixel_unknown_prop:s0\n",
            encoding="utf-8",
        )
        (self.work / "product" / "priv-app" / "ShannonIms" / "ShannonIms.apk").write_bytes(b"PK")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_detect_64bit_only_and_props(self) -> None:
        self.assertTrue(pp.detect_64bit_only(self.work))
        stats: dict = {}
        pp.patch_props(self.work, stats, is_64bit_only=True, performance_build=True)
        sys_txt = (self.work / "system" / "system" / "build.prop").read_text(encoding="utf-8")
        self.assertIn("ro.product.cpu.abilist=arm64-v8a", sys_txt)
        self.assertIn("ro.zygote=zygote64", sys_txt)
        self.assertIn("ro.nfc.get_caps_supported=false", sys_txt)
        self.assertIn("persist.radio.multisim.config=dsds", sys_txt)
        self.assertIn("# [X6833B-port] ro.vendor.radio.5g=1", sys_txt)

    def test_debloat_removes_shannon(self) -> None:
        stats: dict = {}
        pp.apply_debloat(self.work, REPO_DIR / "config" / "debloat.txt", stats)
        self.assertFalse((self.work / "product" / "priv-app" / "ShannonIms").exists())
        self.assertGreaterEqual(stats["debloat_removed"], 1)

    def test_init_shims_and_zygote_mirror(self) -> None:
        stats: dict = {}
        pp.patch_kernel510_init_shims(self.work, REPO_DIR, stats, is_64bit_only=True)
        self.assertTrue((self.work / "system" / "system" / "etc" / "init" / "init.x6833b_pixel17.rc").exists())
        self.assertTrue((self.work / "system" / "system" / "etc" / "init" / "hw" / "init.zygote64_32.rc").exists())
        bpf_txt = (self.work / "system" / "system" / "etc" / "init" / "bpfloader.rc").read_text(encoding="utf-8")
        self.assertIn("setprop bpf.progs_loaded 1", bpf_txt)
        self.assertNotIn("\n    reboot_on_failure", bpf_txt)

    def test_selinux_mapping_and_sanitization(self) -> None:
        stats: dict = {}
        pp.patch_selinux_mapping_31(self.work, REPO_DIR, stats)
        self.assertTrue((self.work / "system" / "system" / "etc" / "selinux" / "mapping" / "31.0.cil").exists())
        self.assertTrue((self.work / "system_ext" / "etc" / "selinux" / "mapping" / "31.0.cil").exists())
        pp.patch_selinux_genfscon_conflicts(self.work, REPO_DIR, stats)
        defined = pp.sanitize_selinux_contexts_and_rc(self.work, REPO_DIR, stats)
        self.assertIn("system_file", defined)
        pc_txt = (self.work / "product" / "etc" / "selinux" / "product_property_contexts").read_text(encoding="utf-8")
        self.assertIn("u:object_r:exported_default_prop:s0", pc_txt)


if __name__ == "__main__":
    unittest.main()
