#!/usr/bin/env python3
"""
Quiz Game - Test Your Knowledge
An interactive command-line quiz application with score tracking,
input validation, and dynamic question loading from JSON.
"""

import json
import os
import random
import sys

# Enable ANSI escape sequences on Windows if possible
if sys.platform == "win32":
    os.system("")

# ANSI styling helper constants
RESET = "\033[0m"
BOLD = "\033[1m"
UNDERLINE = "\033[4m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"

# Default fallback questions if the file is missing or corrupted
DEFAULT_QUESTIONS = [
    {
        "id": 1,
        "question": "What is the correct syntax to output 'Hello World' in Python?",
        "options": [
            "A. print('Hello World')",
            "B. echo('Hello World')",
            "C. p('Hello World')",
            "D. console.log('Hello World')"
        ],
        "answer": "A"
    },
    {
        "id": 2,
        "question": "Which data structure is typically defined using curly braces {} in Python?",
        "options": [
            "A. List",
            "B. Tuple",
            "C. Dictionary",
            "D. Set"
        ],
        "answer": "C"
    },
    {
        "id": 3,
        "question": "How do you start a single-line comment in Python?",
        "options": [
            "A. // this is a comment",
            "B. # this is a comment",
            "C. /* this is a comment */",
            "D. <!-- this is a comment -->"
        ],
        "answer": "B"
    }
]

def load_questions(filepath="questions.json"):
    """
    Load questions from a JSON file.
    If the file is not found or is invalid, falls back to DEFAULT_QUESTIONS.
    """
    if not os.path.exists(filepath):
        print(f"{YELLOW}Warning: '{filepath}' not found. Loading default questions.{RESET}")
        return DEFAULT_QUESTIONS
    
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            questions = json.load(file)
            if not isinstance(questions, list) or len(questions) == 0:
                raise ValueError("JSON must contain a non-empty list of questions.")
            
            # Simple validation of keys
            for idx, q in enumerate(questions):
                required_keys = {"question", "options", "answer"}
                if not required_keys.issubset(q.keys()):
                    raise KeyError(f"Question at index {idx} is missing required fields.")
                if not isinstance(q["options"], list) or len(q["options"]) < 2:
                    raise ValueError(f"Question at index {idx} must have at least 2 options.")
            
            return questions
    except (json.JSONDecodeError, ValueError, KeyError) as e:
        print(f"{RED}Error loading '{filepath}': {e}. Using default questions instead.{RESET}")
        return DEFAULT_QUESTIONS

def print_header(title):
    """Prints a styled header for the game."""
    terminal_width = 60
    print(f"\n{BLUE}{'=' * terminal_width}{RESET}")
    print(f"{BOLD}{MAGENTA}{title.center(terminal_width)}{RESET}")
    print(f"{BLUE}{'=' * terminal_width}{RESET}\n")

def get_user_choice():
    """Prompts user for input and ensures they select a valid choice (A, B, C, D)."""
    valid_choices = {"A", "B", "C", "D"}
    while True:
        try:
            choice = input(f"{BOLD}{CYAN}Your answer (A/B/C/D): {RESET}").strip().upper()
            if choice in valid_choices:
                return choice
            print(f"{RED}Invalid input. Please enter A, B, C, or D.{RESET}")
        except KeyboardInterrupt:
            print(f"\n\n{YELLOW}Quiz aborted by user. Exiting...{RESET}")
            sys.exit(0)

def display_question(index, question_data):
    """Formats and displays a single question and its options."""
    print(f"{BOLD}{WHITE_OR_YELLOW(index)}. {question_data['question']}{RESET}\n")
    for option in question_data["options"]:
        print(f"   {option}")
    print()

def WHITE_OR_YELLOW(val):
    return f"{YELLOW}{val}{RESET}"

def get_feedback_message(percentage):
    """Returns a tailored encouraging message based on the percentage score."""
    if percentage == 100:
        return f"{GREEN}Perfect Score! You are a master! [100%]{RESET}"
    elif percentage >= 80:
        return f"{GREEN}Excellent job! You have a great understanding! [A-Tier]{RESET}"
    elif percentage >= 50:
        return f"{YELLOW}Good effort! Keep studying and you'll get a perfect score! [Passing]{RESET}"
    else:
        return f"{RED}Keep practicing! Failure is just an opportunity to learn. [Needs Work]{RESET}"

def run_quiz(questions):
    """Runs the quiz game loop and returns the score."""
    # Create a copy and shuffle to make the game dynamic
    quiz_questions = list(questions)
    random.shuffle(quiz_questions)
    
    score = 0
    total = len(quiz_questions)
    
    for i, q in enumerate(quiz_questions, 1):
        print_header(f"Question {i} of {total}")
        display_question(i, q)
        
        # Get and check answer
        user_answer = get_user_choice()
        correct_answer = q["answer"].strip().upper()
        
        if user_answer == correct_answer:
            print(f"\n{GREEN}[CORRECT] Well done!{RESET}\n")
            score += 1
        else:
            # Find the full text of the correct option for better feedback
            correct_text = ""
            for opt in q["options"]:
                if opt.strip().upper().startswith(correct_answer):
                    correct_text = opt
                    break
            if not correct_text:
                correct_text = f"Option {correct_answer}"
                
            print(f"\n{RED}[INCORRECT]{RESET}")
            print(f"The correct answer was: {BOLD}{GREEN}{correct_text}{RESET}\n")
            
        input(f"{BLUE}Press Enter to continue...{RESET}")
    
    return score, total

def show_results(score, total):
    """Displays the final performance report."""
    percentage = (score / total) * 100 if total > 0 else 0
    print_header("Quiz Results")
    print(f"Final Score: {BOLD}{score}/{total}{RESET}")
    print(f"Percentage:  {BOLD}{percentage:.1f}%{RESET}")
    print(f"Feedback:    {get_feedback_message(percentage)}")
    print(f"{BLUE}{'=' * 60}{RESET}\n")

def display_instructions():
    """Prints game instructions."""
    print_header("How to Play")
    print("1. The quiz contains multiple-choice questions.")
    print("2. For each question, type the letter corresponding to your choice (A, B, C, or D) and press Enter.")
    print("3. Answers are case-insensitive ('a' or 'A' are both accepted).")
    print("4. You will get immediate feedback for each question.")
    print("5. Your final score and percentage will be calculated at the end.")
    print("6. Have fun and test your knowledge!")
    print(f"\n{BLUE}{'=' * 60}{RESET}")
    input(f"{BLUE}Press Enter to go back to the Main Menu...{RESET}")

def main():
    """Main application loop."""
    while True:
        print_header("Welcome to the Quiz Game!")
        print(f" {BOLD}1.{RESET} Start Quiz")
        print(f" {BOLD}2.{RESET} Instructions")
        print(f" {BOLD}3.{RESET} Exit")
        print()
        
        try:
            choice = input(f"{BOLD}{CYAN}Select an option (1-3): {RESET}").strip()
            if choice == "1":
                questions = load_questions("questions.json")
                score, total = run_quiz(questions)
                show_results(score, total)
                
                # Play again prompt
                while True:
                    again = input(f"{BOLD}{CYAN}Would you like to play again? (Y/N): {RESET}").strip().upper()
                    if again in ("Y", "YES"):
                        break
                    elif again in ("N", "NO"):
                        print(f"\n{MAGENTA}Thank you for playing! Goodbye.{RESET}\n")
                        return
                    else:
                        print(f"{RED}Invalid input. Please enter Y or N.{RESET}")
            elif choice == "2":
                display_instructions()
            elif choice == "3":
                print(f"\n{MAGENTA}Thank you for playing! Goodbye.{RESET}\n")
                break
            else:
                print(f"{RED}Invalid choice. Please select 1, 2, or 3.{RESET}")
        except KeyboardInterrupt:
            print(f"\n\n{YELLOW}Exiting game. Goodbye!{RESET}\n")
            break

if __name__ == "__main__":
    main()
