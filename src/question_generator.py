"""
AI-powered question generation module.
Uses Anthropic's Claude to generate questions from text content.
"""

from typing import List, Dict
import json
from anthropic import Anthropic
from .config import settings
from .models import Question


class QuestionGenerator:
    """
    Generates questions from text using Claude AI.

    This class handles communication with Anthropic's API
    to generate educational questions from PDF content.
    """

    def __init__(self):
        """Initialize the question generator with Anthropic API client."""
        self.client = Anthropic(api_key=settings.anthropic_api_key)

    def generate_questions(
        self,
        text: str,
        num_questions: int = 5,
        difficulty: str = "medium",
        question_types: List[str] = None,
        include_answers: bool = True,
        language: str = "en",
    ) -> List[Question]:
        """
        Generate questions from text content.

        Args:
            text: The text content to generate questions from
            num_questions: Number of questions to generate
            difficulty: Difficulty level (easy, medium, hard)
            question_types: Types of questions to generate
            include_answers: Whether to include answers and explanations
            language: Language for questions (ar=Arabic, en=English)

        Returns:
            List of Question objects

        Raises:
            Exception: If API call fails or response is invalid
        """
        if question_types is None:
            question_types = ["multiple_choice", "short_answer"]

        # Build the prompt for Claude
        prompt = self._build_prompt(
            text, num_questions, difficulty, question_types, include_answers, language
        )

        try:
            # Call Claude API
            message = self.client.messages.create(
                model="claude-sonnet-4-20250514",  # Claude 3 Sonnet
                max_tokens=4096,
                temperature=0.7,
                messages=[{"role": "user", "content": prompt}],
            )

            # Parse the response
            response_text = message.content[0].text
            questions_data = self._parse_response(response_text)

            # Convert to Question objects
            questions = [Question(**q) for q in questions_data]

            return questions

        except Exception as e:
            raise Exception(f"Failed to generate questions: {str(e)}")

    def _build_prompt(
        self,
        text: str,
        num_questions: int,
        difficulty: str,
        question_types: List[str],
        include_answers: bool,
        language: str = "en",
    ) -> str:
        """
        Build the prompt for Claude to generate questions.

        This creates a detailed prompt that instructs Claude on what
        kind of questions to generate.
        """
        answer_instruction = (
            "Include the correct answer and a brief explanation."
            if include_answers
            else "Do not include answers."
        )

        language_instruction = (
            "IMPORTANT: Generate ALL questions, options, answers, and explanations in ARABIC language."
            if language == "ar"
            else "Generate questions in English."
        )

        prompt = f"""You are an expert educational content creator specializing in academic textbooks, especially health and medical topics.

Your task is to generate {num_questions} high-quality educational questions based on the following text content.

Requirements:
- {language_instruction}
- Difficulty level: {difficulty}
- Question types to use: {', '.join(question_types)}
- {answer_instruction}
- Questions should test understanding, not just memorization
- For multiple choice, provide 4 options (A, B, C, D)
- Make questions clear and unambiguous
- Focus on key concepts and important information

Text Content:
{text[:10000]}

Please generate exactly {num_questions} questions in the following JSON format:

[
  {{
    "question": "What is the primary function of...",
    "type": "multiple_choice",
    "options": ["A) Option 1", "B) Option 2", "C) Option 3", "D) Option 4"],
    "correct_answer": "B) Option 2",
    "explanation": "Brief explanation of why this is correct"
  }},
  {{
    "question": "Explain the process of...",
    "type": "short_answer",
    "options": null,
    "correct_answer": "Expected answer here",
    "explanation": "Explanation of key points to include"
  }}
]

Return ONLY the JSON array, no additional text."""

        return prompt

    def _parse_response(self, response_text: str) -> List[Dict]:
        """
        Parse Claude's response into structured question data.

        Args:
            response_text: Raw text response from Claude

        Returns:
            List of question dictionaries

        Raises:
            ValueError: If response cannot be parsed as JSON
        """
        try:
            # Try to find JSON in the response
            # Sometimes Claude adds extra text, so we extract the JSON part
            start_idx = response_text.find("[")
            end_idx = response_text.rfind("]") + 1

            if start_idx == -1 or end_idx == 0:
                raise ValueError("No JSON array found in response")

            json_str = response_text[start_idx:end_idx]
            questions_data = json.loads(json_str)

            return questions_data

        except json.JSONDecodeError as e:
            raise ValueError(f"Failed to parse JSON response: {str(e)}")
