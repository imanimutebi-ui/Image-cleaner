import unittest
from io import BytesIO
from unittest.mock import patch

from PIL import Image

from image_processor import clean_image, image_to_jpeg


class ImageProcessorTests(unittest.TestCase):
    @patch("image_processor.remove")
    def test_clean_image_centers_subject_on_white_canvas(self, remove):
        source = Image.new("RGB", (80, 120), "navy")
        cutout = Image.new("RGBA", (80, 120), (0, 0, 0, 0))
        for x in range(25, 55):
            for y in range(20, 100):
                cutout.putpixel((x, y), (180, 40, 30, 255))
        remove.return_value = cutout

        result = clean_image(source, preset="Square · 1:1", subject_scale=0.8)

        self.assertEqual(result.size, (1200, 1200))
        self.assertEqual(result.getpixel((0, 0)), (255, 255, 255))
        self.assertNotEqual(result.getpixel((600, 600)), (255, 255, 255))

    @patch("image_processor.remove")
    def test_clean_image_rejects_unknown_canvas(self, remove):
        with self.assertRaises(ValueError):
            clean_image(Image.new("RGB", (10, 10)), preset="unknown")
        remove.assert_not_called()

    def test_image_to_jpeg_encodes_rgb_jpeg(self):
        encoded = image_to_jpeg(Image.new("RGBA", (4, 3), (30, 90, 120, 100)))
        with Image.open(BytesIO(encoded)) as decoded:
            self.assertEqual(decoded.format, "JPEG")
            self.assertEqual(decoded.mode, "RGB")
            self.assertEqual(decoded.size, (4, 3))


if __name__ == "__main__":
    unittest.main()
