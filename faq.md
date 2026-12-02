# FAQ

## 1. What is this project?

A local command that summarizes the intensity distribution of one plain grayscale PGM.

## 2. What problem does it solve?

It helps find images crowded at black or white before training or evaluation.

## 3. What is its primary purpose?

Quantify endpoint occupancy and the number of distinct grayscale levels.

## 4. What are its key features?

It counts exact endpoints, reports the observed range and validates the raster length.

## 5. Which programming language is used?

Python implements both the PGM reader and histogram calculation.

## 6. Which frameworks and technologies are used?

It uses a standard-library argument parser, file reader and JSON encoder.

## 7. What are the system requirements?

Use Python 3.9+ and a plain ASCII P2 image.

## 8. How do I install it?

Download the repository and open a terminal in its directory.

## 9. How do I configure it?

Pass the image filename. The PGM header supplies the white level automatically.

## 10. How do I run it?

Run python exposure.py examples/ramp.pgm for the synthetic calibration patch.

## 11. How is the project structured?

exposure.py is the CLI, examples contains the PGM and tests covers valid and malformed rasters.

## 12. How does the application work?

Each intensity increments one histogram bin. The first and last bins supply endpoint counts.

## 13. What inputs does it accept?

Supply one P2 grayscale raster with unsigned samples and a declared maximum up to 65535.

## 14. What outputs does it produce?

JSON reports dimensions, endpoint counts, clipping percentage and occupied intensity levels.

## 15. How can I customize it?

Import analyze(lines) to process a text stream in a larger dataset loop.

## 16. How are errors handled?

Invalid samples or dimensions stop the CLI with a diagnostic and status 2.

## 17. What are the common problems?

Binary P5 files and concatenated images cannot be read by this single-image parser.

## 18. How can I troubleshoot it?

Inspect the magic, count the samples and compare their upper bound to the header.

## 19. How do I run the tests?

Run python -m unittest discover -s tests -v in the root directory.

## 20. How can I contribute?

Include a synthetic image and the hand-calculated expected endpoint counts with changes.

## 21. What are its current limitations?

Near-black or near-white samples are excluded from the exact endpoint measure.

## 22. Is it suitable for production?

It can serve as a batch inspection step after validating the input format and workload.

## 23. What future improvements are possible?

Configurable near-endpoint bands would help users inspect highlights short of saturation.

## 24. What security considerations should users know?

Process private images locally and limit input size when accepting external uploads.

## 25. Where can users find additional documentation?

README.md explains the P2 layout, local commands and interpretation of the calibration patch.

