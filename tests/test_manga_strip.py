"""Manga strip geometry and dry runs. Export calls are mocked to avoid rendering."""
import io
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import MagicMock, patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts/manga_strip.py'


class StripTests(unittest.TestCase):
    def tool(self):
        self.assertTrue(SCRIPT.is_file(), 'Missing manga strip CLI')
        from scripts import manga_strip
        return manga_strip

    def test_print_layout_without_pillow_or_source_files(self):
        self.assertTrue(SCRIPT.is_file())
        result = subprocess.run([sys.executable, '-I', '-S', str(SCRIPT), 'PAIR'],
                                capture_output=True, text=True, check=True)
        self.assertIn('1920x960', result.stdout)
        self.assertEqual(result.stdout.count('safe='), 2)

    def test_full_height_and_clear_gutters(self):
        tool = self.tool()
        for name in ('TRIPTYCH', 'REVEAL', 'PAIR', 'REACTION'):
            with self.subTest(name=name):
                panels = tool.layout(name)
                self.assertEqual(len(panels), 2 if name == 'PAIR' else 3)
                self.assertEqual(panels[0].bounds[0], 28)
                self.assertEqual(panels[-1].bounds[2], 1920 - 28)
                for p in panels:
                    self.assertEqual((p.bounds[1], p.bounds[3]), (0, 960))
                    x0, y0, x1, y1 = p.safe
                    self.assertTrue(max(p.left) < x0 < x1 < min(p.right))
                    self.assertTrue(0 < y0 < y1 < 960)
                for first, second in zip(panels, panels[1:]):
                    for i in (0, 1):
                        self.assertGreater(second.left[i], first.right[i])
                    self.assertNotEqual(first.right[0], first.right[1])

    def test_characteristic_directions(self):
        tool = self.tool()
        self.assertEqual(tool.LAYOUTS['PAIR'], ((621, 526),))
        for name, slopes in (('TRIPTYCH', (-1, -1)), ('REVEAL', (-1, 1)),
                             ('REACTION', (1, -1))):
            for panel, direction in zip(tool.layout(name), slopes):
                self.assertGreater(direction * (panel.right[1] - panel.right[0]), 0)

    def test_centered_source_box_keeps_proportions(self):
        crop = self.tool().source_box
        self.assertEqual(crop((1000, 1000), (500, 1000)), (250, 0, 750, 1000))
        self.assertEqual(crop((1000, 2000), (1000, 500)), (0, 750, 1000, 1250))
        self.assertEqual(crop((400, 800), (480, 960)), (0, 0, 400, 800))

    def test_validate_before_importing_pillow(self):
        tool = self.tool()
        dest = Path('strip.png')
        with patch.object(Path, 'is_file', return_value=True):
            with self.assertRaises(ValueError):
                tool.validate(2, [Path('a.png')], dest)
            with self.assertRaises(ValueError):
                tool.validate(2, [Path('x.bmp'), Path('a.jpg')], dest)
            with self.assertRaises(ValueError):
                tool.validate(2, [Path('x.png'), Path('a.jpg')], Path('strip.gif'))
            with patch.object(Path, 'exists', return_value=True), self.assertRaises(FileExistsError):
                tool.validate(2, [Path('a.png'), Path('b.jpg')], dest)
        with self.assertRaises(ValueError):
            tool.validate(2, [], dest)
        with self.assertRaises(ValueError):
            tool.validate(2, [Path('missing.png'), Path('missing.jpg')], None)

    def test_export_uses_exclusive_output_only_on_request(self):
        tool = self.tool()
        mock_pil = MagicMock()
        mock_pil.__version__ = '13.0.0'
        frame = mock_pil.Image.open.return_value.__enter__.return_value
        frame.size, frame.format = (800, 1200), 'JPEG'
        del frame.n_frames  # Single-frame JPEG plugins may omit this attribute.
        frame.getexif.return_value = {}
        mock_pil.Image.DecompressionBombError = RuntimeError
        mock_pil.Image.new.return_value.size = (1920, 960)
        with (patch.dict(sys.modules, {'PIL': mock_pil}), patch.object(Path, 'open') as writer,
              patch.object(Path, 'is_file', return_value=True),
              patch.object(Path, 'exists', return_value=False), redirect_stdout(io.StringIO())):
            args = ['PAIR', 'a.png', 'b.jpg']
            tool.main(args)
            writer.assert_not_called()
            mock_pil.Image.open.assert_not_called()
            tool.main([*args, '--out', 'strip.png'])
            writer.assert_called_once_with('xb')
            self.assertEqual(mock_pil.Image.open.call_count, 2)
            self.assertEqual(mock_pil.Image.new.return_value.paste.call_count, 2)
            frame.getexif.return_value = {274: 6}
            with self.assertRaisesRegex(ValueError, 'orientation'):
                tool.load_panel(Path('a.jpg'), (400, 960), mock_pil.Image)
            frame.getexif.return_value = {}
            frame.size = (10_000, 10_000)
            frame.getexif.reset_mock()
            with self.assertRaisesRegex(ValueError, 'megapixels'):
                tool.load_panel(Path('a.jpg'), (400, 960), mock_pil.Image)
            frame.getexif.assert_not_called()
            frame.size = (800, 1200)
            with self.assertRaisesRegex(ValueError, 'animated'):
                frame.n_frames = 2
                tool.load_panel(Path('a.png'), (400, 960), mock_pil.Image)

    def test_export_refuses_older_pillow_before_decoding(self):
        mock_pil = MagicMock()
        mock_pil.__version__ = '12.3.0'
        tool = self.tool()
        with (patch.dict(sys.modules, {'PIL': mock_pil}), patch.object(Path, 'open') as writer,
              self.assertRaisesRegex(RuntimeError, 'Pillow 13')):
            tool.compose((), (), Path('strip.png'))
        writer.assert_not_called()
        mock_pil.Image.new.assert_not_called()
