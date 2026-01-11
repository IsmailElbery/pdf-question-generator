"""
Example: How to use the PDF Question Service programmatically

This script shows how to call your API from Python code.
Useful for integrating the service into other projects.
"""

import requests
import json


def generate_questions_from_pdf(
    pdf_path: str,
    num_questions: int = 5,
    difficulty: str = "medium",
    include_answers: bool = True,
):
    """
    Call the question generation API with a PDF file.

    Args:
        pdf_path: Path to your PDF file
        num_questions: How many questions to generate
        difficulty: "easy", "medium", or "hard"
        include_answers: Include answer key?

    Returns:
        Dictionary with questions and metadata
    """
    # API endpoint
    url = "http://localhost:8000/generate-questions"

    # Open the PDF file
    with open(pdf_path, "rb") as pdf_file:
        # Prepare the request
        files = {"file": pdf_file}
        data = {
            "num_questions": num_questions,
            "difficulty": difficulty,
            "question_types": '["multiple_choice", "short_answer"]',
            "include_answers": include_answers,
        }

        # Make the request
        response = requests.post(url, files=files, data=data)

    # Check if successful
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code}")
        print(response.text)
        return None


def print_questions(result):
    """
    Pretty print the generated questions.

    Args:
        result: The API response dictionary
    """
    if not result:
        print("No results to display")
        return

    print("\n" + "=" * 80)
    print(f"PDF: {result.get('pdf_title', 'Unknown Title')}")
    print(f"Pages: {result.get('num_pages', 0)}")
    print(f"Questions Generated: {result.get('total_questions', 0)}")
    print("=" * 80 + "\n")

    for i, question in enumerate(result.get("questions", []), 1):
        print(f"\nQuestion {i}:")
        print(f"Type: {question['type']}")
        print(f"Q: {question['question']}\n")

        # Print options if multiple choice
        if question.get("options"):
            for option in question["options"]:
                print(f"   {option}")

        # Print answer if included
        if question.get("correct_answer"):
            print(f"\nAnswer: {question['correct_answer']}")

        # Print explanation if included
        if question.get("explanation"):
            print(f"Explanation: {question['explanation']}")

        print("-" * 80)


# Example usage
if __name__ == "__main__":
    # IMPORTANT: Make sure your server is running first!
    # Run: python -m src.main

    print("PDF Question Generator - Example Usage")
    print("=" * 80)
    print("\nNote: Make sure the server is running first!")
    print("Run in another terminal: python -m src.main")
    print("=" * 80)

    # Example: Replace with your actual PDF path
    pdf_path = "example.pdf"

    # Check if server is running
    try:
        response = requests.get("http://localhost:8000/health")
        if response.status_code == 200:
            print("\n✓ Server is running!")
        else:
            print("\n✗ Server returned error. Is it running?")
            exit(1)
    except requests.ConnectionError:
        print("\n✗ Cannot connect to server. Please start it first:")
        print("   python -m src.main")
        exit(1)

    # Uncomment below to test with your PDF
    # result = generate_questions_from_pdf(
    #     pdf_path=pdf_path,
    #     num_questions=5,
    #     difficulty="medium",
    #     include_answers=True
    # )
    # print_questions(result)

    print("\nTo use this script:")
    print("1. Make sure server is running: python -m src.main")
    print("2. Uncomment the code above (lines 98-104)")
    print("3. Replace 'example.pdf' with your PDF path")
    print("4. Run: python example_usage.py")
