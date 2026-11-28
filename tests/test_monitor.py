import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), "src"))
from monitor import MonitorWorker


class SameExecutableTests(unittest.TestCase):
    def test_matches_same_executable_name_in_different_user_paths(self):
        with tempfile.TemporaryDirectory() as root:
            first = os.path.join(root, "user1", "App", "target.exe")
            second = os.path.join(root, "user2", "App", "target.exe")
            os.makedirs(os.path.dirname(first))
            os.makedirs(os.path.dirname(second))
            open(first, "w").close()
            open(second, "w").close()

            self.assertTrue(MonitorWorker._same_exe(first, second))

    def test_does_not_match_different_executable_names(self):
        self.assertFalse(
            MonitorWorker._same_exe(r"C:\User1\App\target.exe", r"C:\User2\App\other.exe")
        )


if __name__ == "__main__":
    unittest.main()
