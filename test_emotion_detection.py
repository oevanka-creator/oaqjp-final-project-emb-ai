import unittest
from EmotionDetection.emotion_detection import emotion_detector

class TestEmotionDetection(unittest.TestCase):
    def test_emotion_detector(self):
        #Test 1
        res1 = emotion_detector("I am glad this happened")['dominant_emotion']
        self.assertEqual(res1, "joy")

        #Test 2
        res2 = emotion_detector("I am really mad about this")['dominant_emotion']
        self.assertEqual(res2, "anger")

        #Test 3
        res3 = emotion_detector("I feel disgusted just hearing about this")['dominant_emotion']
        self.assertEqual(res3, "disgust")

        #Test 1
        res4 = emotion_detector("I am so sad about this")['dominant_emotion']
        self.assertEqual(res4, "sadness")

        #Test 1
        res5 = emotion_detector("I am really afraid that this will happen")['dominant_emotion']
        self.assertEqual(res5, "fear")

unittest.main()

        