# p-Hash for finding similar images

from pathlib import Path

from PIL import Image
import numpy as np
from scipy.fftpack import dct


def phash(image, hash_size=8, highfreq_factor=4):
    img_size = hash_size * highfreq_factor          # 32x32
    img = image.convert("L").resize((img_size, img_size), Image.LANCZOS)
    px = np.asarray(img, dtype=np.float64)

    # 2D DCT: transform along rows, then along columns
    d = dct(dct(px, axis=0, norm="ortho"), axis=1, norm="ortho")

    # keep the top-left 8x8 low-frequency block
    low = d[:hash_size, :hash_size]

    # median of the block, excluding the very first (DC) term
    med = np.median(low.flatten()[1:])

    # 1 if above median, else 0
    return (low > med).flatten()


def to_hex(bits):
    val = 0
    for b in bits:
        val = (val << 1) | int(b)
    return format(val, "016x")


def hamming_distance(bits_a, bits_b):
    return int(np.count_nonzero(np.asarray(bits_a) != np.asarray(bits_b)))


def evaluate_phash_directory(image_dir, filenames=None, threshold=10):
    """Compare a set of images in a directory using pHash.

    Parameters
    ----------
    image_dir : str or Path
        Directory containing the images.
    filenames : list[str] | None
        File names to compare. If omitted, all JPEG files in the directory are used.
    threshold : int
        Maximum Hamming distance considered a duplicate.
    """
    image_dir = Path(image_dir)

    if filenames is None:
        filenames = sorted(path.name for path in image_dir.glob("*.jpg") if path.is_file())
    else:
        filenames = list(filenames)

    hashes = []
    for filename in filenames:
        path = image_dir / filename
        if not path.exists():
            raise FileNotFoundError(f"Image not found: {path}")

        with Image.open(path) as img:
            hashes.append((filename, phash(img)))

    pairs = []
    for index, (name_a, hash_a) in enumerate(hashes):
        for name_b, hash_b in hashes[index + 1 :]:
            distance = hamming_distance(hash_a, hash_b)
            pairs.append(
                {
                    "image_a": name_a,
                    "image_b": name_b,
                    "distance": distance,
                    "label": "duplicate" if distance <= threshold else "distinct",
                }
            )

    summary = {
        "total_pairs": len(pairs),
        "duplicates": sum(1 for pair in pairs if pair["label"] == "duplicate"),
        "distinct": sum(1 for pair in pairs if pair["label"] == "distinct"),
        "threshold": threshold,
    }

    return {"pairs": pairs, "summary": summary}


if __name__ == "__main__":
    sample_images = ["frame_0506.jpg", "frame_0554.jpg", "frame_0755.jpg", "frame_1097.jpg", "frame_1466.jpg"]
    result = evaluate_phash_directory("test-images", sample_images)
    print(result["summary"])
    for pair in result["pairs"]:
        print(pair)
