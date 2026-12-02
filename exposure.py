"""Measure grayscale clipping and occupied intensity range in a plain PGM."""
import argparse
import json
from pathlib import Path


def unsigned(token):
    if token is None or not token.isascii() or not token.isdecimal():
        raise ValueError("expected an unsigned decimal integer")
    return int(token)


def analyze(lines):
    tokens = (word for line in lines for word in line.partition("#")[0].split())
    if next(tokens, None) != "P2":
        raise ValueError("expected a plain PGM with P2 magic")
    width, height, maximum = (unsigned(next(tokens, None)) for _ in range(3))
    if min(width, height) < 1 or not 1 <= maximum <= 65535:
        raise ValueError("invalid dimensions or maximum")
    histogram = [0] * (maximum + 1)
    count = width * height
    for _ in range(count):
        value = unsigned(next(tokens, None))
        if value > maximum:
            raise ValueError("pixel exceeds declared maximum")
        histogram[value] += 1
    if next(tokens, None) is not None:
        raise ValueError("unexpected data after image")
    occupied = [i for i, frequency in enumerate(histogram) if frequency]
    return dict(width=width, height=height, pixels=count, max_value=maximum,
                minimum_observed=occupied[0], maximum_observed=occupied[-1],
                distinct_levels=len(occupied), black_pixels=histogram[0],
                white_pixels=histogram[-1],
                clipped_percent=round(100 * (histogram[0] + histogram[-1]) / count, 4))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    args = parser.parse_args()
    try:
        with args.image.open(encoding="ascii") as stream:
            print(json.dumps(analyze(stream), indent=2))
    except (ValueError, OSError) as exc:
        parser.exit(2, f"{exc}\n")
