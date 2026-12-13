import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from checker import check_module
F = Path(__file__).resolve().parents[1] / "fixtures"

class T(unittest.TestCase):
    def test_valid(self):
        r = check_module(F / "valid")
        self.assertEqual(r["issues"], [])
        self.assertEqual(r["reachableEndings"], ["ending-bad", "ending-good"])
    def test_missing_target(self):
        r = check_module(F / "invalid_missing_target")
        self.assertTrue(any(i["errorType"] == "reference" and i["entityId"] == "left-room" for i in r["issues"]))
        self.assertTrue(any(i["errorType"] == "reachability" and i["entityId"] == "ending-good" for i in r["issues"]))
    def test_unreachable(self):
        r = check_module(F / "invalid_unreachable")
        self.assertEqual([i["entityId"] for i in r["issues"]], ["orphan"])
    def test_duplicate(self):
        r = check_module(F / "invalid_dup_id")
        self.assertTrue(any("Duplikalt" in i["message"] for i in r["issues"]))
    def test_bad_path(self):
        r = check_module(F / "nincs-ilyen")
        self.assertEqual(r["issues"][0]["errorType"], "path")

if __name__ == "__main__":
    unittest.main()
