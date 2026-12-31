"""Unit tests for the DevSecOps demo service."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "app"))

from main import build_health_payload


class TestMain(unittest.TestCase):
    def test_health_payload_structure(self) -> None:
        payload = build_health_payload()
        self.assertEqual(payload["status"], "ok")
        self.assertIn("service", payload)
        self.assertIn("version", payload)


if __name__ == "__main__":
    unittest.main()
