from EmotionDetection.emotion_detection import emotion_detector
import unittest

class tester_emotion_detector(unittest.TestCase):

    def testing(self):
        
        result, _ = emotion_detector('I am glad this happened')
        result = self.assertEqual(result["dominant_emotion"],'joy')
        
        result, _ = emotion_detector('I am really mad about this')
        result = self.assertEqual(result["dominant_emotion"],'anger')

        result, _ = emotion_detector('I feel disgusted just hearing about this')
        result = self.assertEqual(result["dominant_emotion"],'disgust')

        result, _ = emotion_detector('I am so sad about this')
        result = self.assertEqual(result["dominant_emotion"],'sadness')

        result, _ = emotion_detector('I am really afraid that this will happen')
        result = self.assertEqual(result["dominant_emotion"],'fear')

unittest.main()
