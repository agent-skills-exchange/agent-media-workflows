"""Optional preinstalled-Pillow synthetic pixel tests, not portrait approval."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

import PIL
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location('contact_sheet', ROOT/'skills/team-bio-portraits/scripts/contact_sheet.py')
SHEET = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SHEET)


@unittest.skipUnless(PIL.__version__ == '12.1.1', 'Requires declared separately provisioned Pillow12.1.1')
class ContactSheetTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.input = self.root/'synthetic.jpg'
        self.output = self.root/'review.jpg'
        image = Image.new('RGB', (40, 40), 'red')
        for x in range(20):
            for y in range(20):
                image.putpixel((x, y), (0, 0, 255))
        exif = Image.Exif()
        exif[274] = 3  # orientation180; blue upper-left should become lower-right
        exif[315] = 'Synthetic private tag'
        image.save(self.input, exif=exif)

    def test_orientation_and_metadata(self):
        before = self.input.read_bytes()
        size = SHEET.build([('Example', self.input)], self.output, tile=80)
        with Image.open(self.output) as image:
            self.assertEqual(image.size, size)
            self.assertEqual(dict(image.getexif()), {})
            self.assertNotIn('icc_profile', image.info)
            self.assertGreater(image.getpixel((85, 85))[2], image.getpixel((85, 85))[0])
        self.assertEqual(self.input.read_bytes(), before)

    def test_output_collision(self):
        self.output.write_bytes(b'preserve')
        with self.assertRaises(FileExistsError):
            SHEET.build([('Example', self.input)], self.output)
        self.assertEqual(self.output.read_bytes(), b'preserve')

    def test_input_collision(self):
        before = self.input.read_bytes()
        with self.assertRaises(FileExistsError):
            SHEET.build([('Example', self.input)], self.input)
        self.assertEqual(self.input.read_bytes(), before)

    def test_non_square_no_output(self):
        Image.new('RGB', (80, 40)).save(self.input)
        with self.assertRaises(ValueError):
            SHEET.build([('Example', self.input)], self.output)
        self.assertFalse(self.output.exists())

    def test_invalid_tile_or_label(self):
        for tile in (0, -1, True):
            with self.assertRaises(ValueError):
                SHEET.build([('Example', self.input)], self.output, tile)
        with self.assertRaises(ValueError):
            SHEET.build([('bad\nlabel', self.input)], self.output)
        self.assertFalse(self.output.exists())

    def test_long_label_expands_height(self):
        short = SHEET.build([('Short', self.input)], self.output, 80)
        other = self.root/'long.jpg'
        long = SHEET.build([('A much longer synthetic label that wraps', self.input)], other, 80)
        self.assertGreater(long[1], short[1])

    def test_malformed_input_no_output(self):
        self.input.write_bytes(b'not an image')
        with self.assertRaises(OSError):
            SHEET.build([('Example', self.input)], self.output)
        self.assertFalse(self.output.exists())

    def test_symlink_output_not_overwritten(self):
        before = self.input.read_bytes()
        self.output.symlink_to(self.input)
        with self.assertRaises(FileExistsError):
            SHEET.build([('Example', self.input)], self.output)
        self.assertEqual(self.input.read_bytes(), before)

    def test_wrong_output_suffix_no_output(self):
        other = self.root/'mislabelled.png'
        with self.assertRaises(ValueError):
            SHEET.build([('Example', self.input)], other)
        self.assertFalse(other.exists())
