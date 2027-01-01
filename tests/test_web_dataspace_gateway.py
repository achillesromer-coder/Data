"""Public DataSpace gateway contract guardrails.

No browser/runtime access, network request, or private CGX source is needed.
"""
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = ROOT / "web" / "dataspace"


class PublicDataSpaceGatewayTests(unittest.TestCase):
    def setUp(self):
        self.catalogue = json.loads((BASE / "catalogue.json").read_text(encoding="utf-8"))
        self.html = (BASE / "index.html").read_text(encoding="utf-8")

    def test_exact_original_workspace_coverage(self):
        records = self.catalogue["workspaces"]
        self.assertEqual([w["id"] for w in records], [f"W{i}" for i in range(1, 7)])
        self.assertEqual(
            [w["source_path"] for w in records],
            ["W1; IDA", "W2; GOS", "W3; RMS", "W4; SCS", "W5; MOP", "W6; PAL"],
        )
        for w in records:
            self.assertEqual(len(w["blob_sha"]), 40)
            self.assertTrue(w["slug"].startswith("/"))

    def test_public_reference_not_runtime(self):
        self.assertEqual(self.catalogue["evidence"], "REFERENCE_ONLY")
        self.assertEqual(self.catalogue["gates"]["public_writes"], "DISABLED")
        self.assertEqual(self.catalogue["gates"]["remote_runtime"], "NOT VERIFIED")
        self.assertIn("LOCAL_DRAFT_NOT_SENT", self.html)
        self.assertIn("fetch('./catalogue.json'", self.html)

    def test_no_secret_or_private_local_leak(self):
        text = (BASE / "catalogue.json").read_text(encoding="utf-8") + self.html
        for disallowed in ("127.0.0.1:8765", "localhost:8765", "D:\\\\LightSpeed", "C:\\\\CGX", "OPENAI_API_KEY", "PRIVATE KEY"):
            self.assertNotIn(disallowed, text)


if __name__ == "__main__":
    unittest.main()
