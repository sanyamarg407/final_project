import unittest

from EmotionDetection import emotion_detector

class TestEmotionDetection(unittest.TestCase):
    def assertDominant(self, text, expected):
        result = emotion_detector(text)
        self.assertIsInstance(result, dict, f"Expected dict, got {type(result)} for input {text!r}")
        self.assertIn("dominant_emotion", result, f"Missing 'dominant_emotion' key in {result}")
        self.assertEqual(
            str(result["dominant_emotion"]).lower(),
            expected.lower(),
            msg=f"For input {text!r}, expected {expected!r} but got {result!r}"
        )

    def test_joy(self):
        self.assertDominant("I am glad this happened", "joy")
    def test_anger(self):
        self.assertDominant("I am really mad about this", "anger")
    def test_disgust(self):
        self.assertDominant("I feel disgusted just hearing about it", "disgust")
    def test_sadness(self):
        self.assertDominant("I am so sad about this", "sadness")
    def test_fear(self):
        self.assertDominant("I am really afraid that this will happen", "fear")


if __name__ == "__main__":
    unittest.main(verbosity=2)
