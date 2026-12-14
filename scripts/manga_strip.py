# /// script
# requires-python = ">=3.11"
# dependencies = ["Pillow==13.0.0"]
# ///
"""Plan a monochrome manga strip. Compose existing art only with explicit --out."""
import argparse
from dataclasses import dataclass
from io import BytesIO
from pathlib import Path
from types import MappingProxyType

WIDTH, HEIGHT = 1920, 960
MARGIN, GAP, INSET, INK = 28, 12, 30, 3
SCALE = 2  # Smooth diagonal ink edges by downsampling once.
LAYOUTS = MappingProxyType({
    'TRIPTYCH': ((730, 590), (1430, 1270)),
    'REVEAL': ((620, 480), (1310, 1420)),
    'PAIR': ((621, 526),),
    'REACTION': ((510, 650), (1430, 1310)),
})


@dataclass(frozen=True)
class Panel:
    """Edges are top/bottom x pairs. Rectangles use exclusive right/bottom."""
    left: tuple[int, int]
    right: tuple[int, int]

    @property
    def bounds(self):
        return min(self.left), 0, max(self.right), HEIGHT

    @property
    def safe(self):
        return max(self.left) + INSET, INSET, min(self.right) - INSET, HEIGHT - INSET

    def polygon(self):
        x = self.bounds[0]
        bottom = HEIGHT * SCALE - 1
        lt, lb = ((n - x) * SCALE for n in self.left)
        rt, rb = ((n - x) * SCALE - 1 for n in self.right)
        return ((lt, 0), (rt, 0), (rb, bottom), (lb, bottom))


def layout(name):
    cuts = LAYOUTS[name]
    left = ((MARGIN, MARGIN),) + tuple((t + GAP // 2, b + GAP // 2) for t, b in cuts)
    right = tuple((t - GAP // 2, b - GAP // 2) for t, b in cuts) + ((WIDTH - MARGIN,) * 2,)
    return tuple(Panel(a, b) for a, b in zip(left, right))


def source_box(source, target):
    """Maximum centered crop in source pixels, preserving the target ratio."""
    w, h = source
    scale = min(w / target[0], h / target[1])
    dx, dy = max(0, (w - target[0] * scale) / 2), max(0, (h - target[1] * scale) / 2)
    return dx, dy, w - dx, h - dy


def validate(count, paths, out):
    if (out or paths) and len(paths) != count:
        raise ValueError(f'Expected {count} panels in left-to-right order')
    for path in paths:
        if path.suffix.lower() not in ('.png', '.jpg', '.jpeg') or not path.is_file():
            raise ValueError(f'Expected an existing PNG or JPEG file: {path}')
    if out and out.suffix.lower() != '.png':
        raise ValueError('Output must have the .png extension')
    if out and (out.exists() or out.is_symlink()):
        raise FileExistsError(f'Output already exists: {out}')


def load_panel(path, size, image):
    with image.open(path, formats=('PNG', 'JPEG')) as frame:
        if frame.size[0] * frame.size[1] > 40_000_000:
            raise ValueError(f'Panel exceeds 40 megapixels: {path}')
        if getattr(frame, 'n_frames', 1) != 1:
            raise ValueError(f'Cannot use animated artwork: {path}')
        if frame.getexif().get(274, 1) != 1:
            raise ValueError(f'Normalize EXIF orientation before using {path}')
        crop = source_box(frame.size, size)
        print(f'{path}  source={frame.size}  crop={tuple(round(n, 2) for n in crop)}')
        art = frame.convert('RGBA').resize(size, image.Resampling.LANCZOS, box=crop)
        paper = image.new('RGBA', size, 'white')
        return image.alpha_composite(paper, art).convert('L')


def compose(panels, paths, out):
    requirement = 'Use Pillow 13 or newer for --out. Try uv run --script scripts/manga_strip.py'
    try:
        from PIL import Image, ImageDraw, __version__ as version
    except ImportError as exc:
        raise RuntimeError(requirement) from exc
    if int(version.partition('.')[0]) < 13:
        raise RuntimeError(requirement)

    canvas = Image.new('L', (WIDTH * SCALE, HEIGHT * SCALE), 'white')
    for panel, path in zip(panels, paths):
        x0, _, x1, _ = panel.bounds
        size = (SCALE * (x1 - x0), SCALE * HEIGHT)
        try:
            tile = load_panel(path, size, Image)
        except Image.DecompressionBombError as exc:
            raise ValueError(f'Unsafe panel size: {path}') from exc
        mask = Image.new('L', size, 0)
        ImageDraw.Draw(mask).polygon(panel.polygon(), fill=255)
        ImageDraw.Draw(tile).polygon(panel.polygon(), outline=0, width=INK * SCALE)
        canvas.paste(tile, (x0 * SCALE, 0), mask)

    data = BytesIO()
    canvas.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS).save(data, format='PNG')
    with out.open('xb') as dest:
        dest.write(data.getvalue())
    print(f'Saved {out}')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('layout', choices=tuple(LAYOUTS))
    parser.add_argument('panels', nargs='*', type=Path, help='PNG/JPEG panels, left to right')
    parser.add_argument('--out', type=Path, help='New PNG path. Omit for geometry only.')
    args = parser.parse_args(argv)
    panels = layout(args.layout)
    try:
        validate(len(panels), args.panels, args.out)
        print(f'{args.layout} {WIDTH}x{HEIGHT}  rect=(left,top,right,bottom) px')
        for i, p in enumerate(panels, 1):
            print(f'P{i}: bounds={p.bounds} safe={p.safe} left={p.left} right={p.right}')
        if args.out:
            compose(panels, args.panels, args.out)
    except (OSError, ValueError, RuntimeError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
