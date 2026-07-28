# perceptual-hashing

A small Python project for finding visually similar images with perceptual hashing (pHash).

## What this project does

This repository uses a perceptual hash approach to compare images by converting them to grayscale, applying a discrete cosine transform (DCT), and then measuring the Hamming distance between their binary hash representations. The result is a lightweight way to group near-duplicate images without relying on exact pixel matching.

## Features

- Compare a set of images in a directory
- Compute pairwise similarity scores using pHash
- Label image pairs as duplicate or distinct based on a configurable threshold
- Includes a simple test suite for the core behavior

## Requirements

Install the dependencies with:

```bash
pip install -r requirements.txt
```

## Usage

Run the sample script:

```bash
python similarity.py
```

This will evaluate a small set of sample images from the local test-images folder and print the resulting pair comparisons.

You can also use the helper function directly in Python:

```python
from similarity import evaluate_phash_directory

result = evaluate_phash_directory("path/to/images", ["img1.jpg", "img2.jpg"], threshold=10)
print(result["summary"])
```

## Testing

Run the tests with:

```bash
pytest -q
```

## Notes

- This repository intentionally avoids committing image or video assets.
- If you want to test with your own media, place files in a local folder and point the script at that directory.
- I can refine this README further once you share the draft of your blog post.
