import unittest
from pathlib import Path

from similarity import evaluate_phash_directory


class EvaluatePhashDirectoryTests(unittest.TestCase):
    def test_returns_pairwise_summary_for_selected_images(self):
        image_dir = Path(__file__).parent / "test-images"
        result = evaluate_phash_directory(
            image_dir,
            ["frame_0506.jpg", "frame_0554.jpg", "frame_0755.jpg"],
            threshold=10,
        )

        self.assertEqual(result["summary"]["total_pairs"], 3)
        self.assertTrue(all("distance" in pair for pair in result["pairs"]))
        self.assertTrue(all("label" in pair for pair in result["pairs"]))


if __name__ == "__main__":
    unittest.main()
