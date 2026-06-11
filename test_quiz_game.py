import unittest
import os
import json
from quiz_game import load_questions, get_feedback_message, DEFAULT_QUESTIONS, WHITE_OR_YELLOW

class TestQuizGame(unittest.TestCase):
    def setUp(self):
        self.temp_filename = "temp_test_questions.json"
        
    def tearDown(self):
        if os.path.exists(self.temp_filename):
            os.remove(self.temp_filename)

    def test_load_questions_file_not_found(self):
        # When file does not exist, should return default questions
        questions = load_questions("non_existent_file.json")
        self.assertEqual(questions, DEFAULT_QUESTIONS)

    def test_load_questions_valid_file(self):
        # Create a valid temporary JSON file
        test_data = [
            {
                "id": 1,
                "question": "What is 2 + 2?",
                "options": ["A. 3", "B. 4", "C. 5", "D. 6"],
                "answer": "B"
            }
        ]
        with open(self.temp_filename, "w", encoding="utf-8") as file:
            json.dump(test_data, file)
            
        questions = load_questions(self.temp_filename)
        self.assertEqual(len(questions), 1)
        self.assertEqual(questions[0]["question"], "What is 2 + 2?")
        self.assertEqual(questions[0]["answer"], "B")

    def test_load_questions_invalid_json(self):
        # Create a temporary file with corrupted JSON data
        with open(self.temp_filename, "w", encoding="utf-8") as file:
            file.write("{invalid_json: true")
            
        questions = load_questions(self.temp_filename)
        # Should fallback to DEFAULT_QUESTIONS
        self.assertEqual(questions, DEFAULT_QUESTIONS)

    def test_load_questions_invalid_schema(self):
        # Create a temporary file with missing required keys
        test_data = [
            {
                "id": 1,
                "question": "What is 2 + 2?"
                # Missing 'options' and 'answer'
            }
        ]
        with open(self.temp_filename, "w", encoding="utf-8") as file:
            json.dump(test_data, file)
            
        questions = load_questions(self.temp_filename)
        # Should fallback to DEFAULT_QUESTIONS
        self.assertEqual(questions, DEFAULT_QUESTIONS)

    def test_get_feedback_message_boundaries(self):
        # 100% score
        self.assertIn("Perfect Score", get_feedback_message(100))
        # >= 80% score
        self.assertIn("Excellent job", get_feedback_message(85))
        self.assertIn("Excellent job", get_feedback_message(80))
        # >= 50% score
        self.assertIn("Good effort", get_feedback_message(75))
        self.assertIn("Good effort", get_feedback_message(50))
        # < 50% score
        self.assertIn("Keep practicing", get_feedback_message(45))
        self.assertIn("Keep practicing", get_feedback_message(0))

    def test_white_or_yellow_formatting(self):
        formatted = WHITE_OR_YELLOW(1)
        self.assertIn("\033[93m", formatted)
        self.assertIn("1", formatted)
        self.assertIn("\033[0m", formatted)

if __name__ == "__main__":
    unittest.main()
