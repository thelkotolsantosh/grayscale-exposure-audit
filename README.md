# Grayscale Exposure Audit

Inspect a grayscale image before using it in a vision dataset. The command counts pixels at pure black and white, reports the observed intensity range, and shows how many distinct levels the image uses.

## Quick start

Download the repository and run from its root with Python 3.9 or newer. All dependencies ship with Python.

```sh
python exposure.py examples/ramp.pgm
python -m unittest discover -s tests -v
```

The eight-pixel fixture has two black pixels and one white pixel. Three of eight pixels are at an endpoint, so the report gives 37.5% clipping. Endpoint values can be intentional in graphics or masks. Inspect the scene before drawing exposure conclusions.

## Input and output

Use one plain ASCII PGM (P2) image per file. Supply width, height and a maximum from 1 through 65535, followed by exactly width times height samples. Whitespace separates samples and a hash starts a comment through the end of its line. For camera images, export a grayscale P2 copy while preserving the intended intensity scale.

exposure.py reads samples by line into a histogram sized to the declared maximum. The JSON report uses original intensity units. Redirect stdout to save results. Invalid headers, counts or samples produce exit code 2. examples holds the calibration patch and tests contains scoring and validation checks. See faq.md for interpretation and CONTRIBUTING.md for development. MIT license.
