import unittest

from sort_packages import sort


class SortPackagesTestCase(unittest.TestCase):
    def test_standard(self) -> None:
        self.assertEqual(sort(10, 10, 10, 5), "STANDARD")

    def test_special_bulky_volume_boundary(self) -> None:
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")

    def test_special_bulky_dimension_boundary(self) -> None:
        self.assertEqual(sort(150, 10, 10, 5), "SPECIAL")

    def test_special_heavy_only(self) -> None:
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")

    def test_rejected_bulky_and_heavy(self) -> None:
        self.assertEqual(sort(200, 200, 200, 25), "REJECTED")


if __name__ == "__main__":
    unittest.main()
