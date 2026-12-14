"""Smoke tests with dummy data only. No customer/supplier/payment data."""
import compileall
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class TestRepoHygiene(unittest.TestCase):
    def test_readme_exists(self):
        self.assertTrue((ROOT / "README.md").is_file())

    def test_no_env_file_committed(self):
        self.assertFalse((ROOT / ".env").exists())

    def test_python_files_compile(self):
        self.assertTrue(compileall.compile_dir(ROOT, quiet=1))

    def test_dummy_price_math(self):
        # Dummy example only: 3 items at 10.0 with 10% discount = 27.0
        total = round(3 * 10.0 * 0.9, 2)
        self.assertEqual(total, 27.0)


if __name__ == "__main__":
    unittest.main()
