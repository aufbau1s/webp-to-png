import tempfile
import unittest
from pathlib import Path

from PIL import Image

from convert_to_png import convert, output_path_for


class ConverterTests(unittest.TestCase):
    def test_converts_webp_and_preserves_transparency(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "sample.webp"
            Image.new("RGBA", (4, 3), (10, 20, 30, 0)).save(source, "WEBP", lossless=True)

            result = convert(source)

            self.assertEqual(result.name, "sample.png")
            with Image.open(result) as image:
                self.assertEqual(image.format, "PNG")
                self.assertEqual(image.size, (4, 3))
                self.assertEqual(image.mode, "RGBA")

    def test_never_overwrites_an_existing_png(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "sample.jpg"
            Image.new("RGB", (1, 1)).save(source)
            (Path(directory) / "sample.png").touch()
            (Path(directory) / "sample_converted.png").touch()

            result = output_path_for(source)

            self.assertEqual(result.name, "sample_converted_2.png")


if __name__ == "__main__":
    unittest.main()
