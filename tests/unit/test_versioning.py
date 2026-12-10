"""SemVer validation and manuscript separation invariants."""
import unittest
from scripts.check_version import SEMVER, bump, check, parse_version

class VersioningTests(unittest.TestCase):
    def test_real_repo_consistency(self):
        self.assertEqual(check(), [])

    def test_semver_strict_validation(self):
        for v in ('1.0.0', '1.0.10', '2.4.12345', '1.2.3-rc.1', '1.0.0+sha.ab12'):
            self.assertIsNotNone(SEMVER.fullmatch(v))
        for v in ('v1.0.0', '01.2.3', '1.02.3', '1.2.03', '1.2', '1.2.3-', '1.2.3-rc.01'):
            with self.subTest(v=v):
                self.assertIsNone(SEMVER.fullmatch(v))

    def test_increment_rules_and_large_patches(self):
        self.assertEqual(parse_version('1.0.999'), (1, 0, 999))
        self.assertEqual(bump('1.0.999','patch'), '1.0.1000')
        self.assertEqual(bump('1.0.999','minor'), '1.1.0')
        self.assertEqual(bump('1.0.999','major'), '2.0.0')
        with self.assertRaises(ValueError):
            bump('1.2.3', 'nonsense')
        with self.assertRaises(ValueError):
            bump('1.2.3-rc.1', 'patch')

if __name__ == '__main__':
    unittest.main()
