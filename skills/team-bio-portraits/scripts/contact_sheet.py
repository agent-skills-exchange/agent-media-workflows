"""Build a labelled review sheet from explicit square inputs and a new output."""
import argparse
import io
from pathlib import Path
import sys
import warnings

import PIL
from PIL import Image, ImageDraw, ImageFont, ImageOps


def label_lines(label, tile, font):
    if not isinstance(label, str) or not label.strip() or any(ord(c) < 32 for c in label):
        raise ValueError('Labels must be nonempty single-line text')
    lines, line = [], ''
    for character in label:
        candidate = line + character
        if font.getlength(candidate) > tile:
            if not line:
                raise ValueError('Tile too narrow for label font')
            lines.append(line)
            line = character
            if font.getlength(line) > tile:
                raise ValueError('Tile too narrow for label font')
        else:
            line = candidate
    lines.append(line)
    return lines


def build(labels, output, tile=400):
    if PIL.__version__ != '12.1.1':
        raise ValueError('The declared Pillow version is required')
    if type(tile) is not int or tile <= 0 or not labels:
        raise ValueError('Positive tile size and labelled inputs required')
    if Path(output).suffix.lower() not in {'.jpg', '.jpeg'}:
        raise ValueError('Output must have a JPEG filename')
    font = ImageFont.load_default(size=18)
    gap, line_height = 20, 24
    lines = [label_lines(label, tile, font) for label, _path in labels]
    tiles = []
    for _label, path in labels:
        with warnings.catch_warnings():
            warnings.simplefilter('error', Image.DecompressionBombWarning)
            with Image.open(path) as source:
                oriented = ImageOps.exif_transpose(source)
                if oriented.width != oriented.height:
                    raise ValueError('Input must be an explicitly cropped square')
                tiles.append(oriented.convert('RGB').resize((tile, tile), Image.Resampling.LANCZOS))
    label_height = max(map(len, lines)) * line_height
    sheet = Image.new('RGB', (gap + len(tiles)*(tile+gap), 3*gap+tile+label_height), (245, 245, 245))
    draw = ImageDraw.Draw(sheet)
    for index, (image, text) in enumerate(zip(tiles, lines)):
        x = gap + index*(tile+gap)
        sheet.paste(image, (x, gap))
        for row, line in enumerate(text):
            draw.text((x, 2*gap+tile+row*line_height), line, fill=(20, 20, 20), font=font)
    # Encode completely before opening the explicitly selected new destination.
    encoded = io.BytesIO()
    sheet.save(encoded, 'JPEG', quality=90, optimize=True)
    with Path(output).open('xb') as stream:
        stream.write(encoded.getvalue())
    return sheet.size


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--label', nargs=2, action='append', required=True, metavar=('LABEL', 'PATH'))
    parser.add_argument('-o', '--output', type=Path, required=True)
    parser.add_argument('--tile', type=int, default=400)
    args = parser.parse_args(argv)
    try:
        build(args.label, args.output, args.tile)
    except (OSError, ValueError, Image.DecompressionBombError, Image.DecompressionBombWarning):
        print('Contact sheet failed; inputs/existing files were not overwritten. Check for an incomplete new output.', file=sys.stderr)
        return 1
    print(args.output)
    return 0


if __name__ == '__main__':
    sys.exit(main())
