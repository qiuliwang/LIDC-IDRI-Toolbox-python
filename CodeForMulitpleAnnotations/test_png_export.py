import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

from png_export import save_hu_preview, save_mask


class TestPngExport(unittest.TestCase):
    def round_trip(self, save, array):
        with tempfile.TemporaryDirectory() as folder:
            path = str(Path(folder) / "preview.png")
            save(path, array)
            with Image.open(path) as image:
                self.assertEqual(image.mode, "L")
                return np.array(image)

    def test_scale_preview_without_changing_hu(self):
        hu = np.array([[-1000, -400, 200, 800]], dtype=np.float32)
        original = hu.copy()
        preview = self.round_trip(save_hu_preview, hu)
        np.testing.assert_array_equal(preview, [[0, 85, 170, 255]])
        np.testing.assert_array_equal(hu, original)

    def test_binary_and_count_masks(self):
        for row, expected in [([0, 1], [0, 255]), ([0, 3], [0, 255]),
                              ([0, 0], [0, 0]), ([2, 2], [255, 255])]:
            mask = self.round_trip(save_mask, np.array([row], dtype=float))
            np.testing.assert_array_equal(mask, [expected])


if __name__ == "__main__":
    unittest.main()
