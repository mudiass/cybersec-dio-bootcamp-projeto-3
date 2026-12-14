import importlib.util
import gc
import tempfile
import unittest
from pathlib import Path


APP_PATH = Path(__file__).parents[1] / "examples" / "sql-injection" / "app.py"
SPEC = importlib.util.spec_from_file_location("sql_injection_app", APP_PATH)
app = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(app)


class SqlInjectionLabTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database = Path(self.temp_dir.name) / "lab.sqlite"
        app.init_db(self.database)

    def tearDown(self):
        gc.collect()
        self.temp_dir.cleanup()

    def test_normal_lookup_works_in_both_modes(self):
        expected = [("alice", "analista")]
        self.assertEqual(app.vulnerable_login("alice", self.database), expected)
        self.assertEqual(app.secure_login("alice", self.database), expected)

    def test_secure_lookup_treats_payload_as_data(self):
        payload = "' OR 1=1 --"
        self.assertEqual(app.secure_login(payload, self.database), [])

    def test_vulnerable_lookup_demonstrates_payload(self):
        payload = "' OR 1=1 --"
        results = app.vulnerable_login(payload, self.database)
        self.assertGreater(len(results), 1)


if __name__ == "__main__":
    unittest.main()
