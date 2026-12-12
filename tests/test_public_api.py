import unittest

import coco_image_formats
from coco_image_formats.hr_format import convert_hr_to_ppm
from coco_image_formats.img_format import convert_img_to_ppm


class PublicConverterTests(unittest.TestCase):
    def test_img_and_hr_converters_are_exported(self):
        for name, converter in (
            ("convert_img_to_ppm", convert_img_to_ppm),
            ("convert_hr_to_ppm", convert_hr_to_ppm),
        ):
            with self.subTest(name=name):
                self.assertIs(getattr(coco_image_formats, name), converter)
                self.assertIn(name, coco_image_formats.__all__)


if __name__ == "__main__":
    unittest.main()
