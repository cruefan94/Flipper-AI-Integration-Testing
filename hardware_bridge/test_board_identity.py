"""Static regression gate for the exact Waveshare P4-NANO-WIFI6-DB.

Does not interact with pins, flash firmware, query the web, or claim hardware
was identified on the owner's workbench.
"""
from pathlib import Path
import unittest

DOC = (Path(__file__).resolve().parents[1] / "docs" / "HARDWARE_BRIDGE_V1.md").read_text(encoding="utf-8")


class BoardIdentityTests(unittest.TestCase):
    def test_target_is_correct_c5_board(self):
        self.assertIn("ESP32-P4-NANO-WIFI6-DB", DOC)
        self.assertIn("35554", DOC)
        self.assertIn("ESP32-C5-MINI-1U", DOC)
        self.assertIn("**not ESP32-C6**", DOC)
        self.assertNotIn("[ESP32-P4 + C6]", DOC)
        self.assertNotIn("C6 provides Wi-Fi/BLE", DOC)
        self.assertNotIn("P4/C6 ESP-Hosted", DOC)

    def test_reserved_wireless_pins_and_bsp_not_overlooked(self):
        for note in ("GPIO18", "GPIO19", "GPIO14", "GPIO17", "GPIO54", "ESP-IDF **5.5 or newer**"):
            with self.subTest(note=note):
                self.assertIn(note, DOC)

    def test_no_false_physical_deployment_claim(self):
        self.assertIn("physical receipt not verified", DOC)
        self.assertIn("no automatic merges", DOC)
        self.assertIn("not deployed or physically validated", DOC)
        self.assertIn("https://docs.waveshare.com/ESP32-P4-NANO-WIFI6-DB", DOC)


if __name__ == "__main__":
    unittest.main()
