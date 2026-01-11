"""
Pydantic models for request and response validation.
These define the structure of data coming in and going out of the API.
"""

from typing import List, Optional
from pydantic import BaseModel, Field


class Question(BaseModel):
    """
    A single generated question.

    Attributes:
        question: The question text
        type: Type of question (multiple_choice, true_false, short_answer, etc.)
        options: For multiple choice questions, the available options
        correct_answer: The correct answer (optional, for answer key)
        explanation: Explanation of the answer (optional)
    """

    question: str = Field(..., description="The question text")
    type: str = Field(..., description="Type of question")
    options: Optional[List[str]] = Field(
        None, description="Options for multiple choice questions"
    )
    correct_answer: Optional[str] = Field(None, description="The correct answer")
    explanation: Optional[str] = Field(
        None, description="Explanation of why this is the correct answer"
    )


class QuestionGenerationRequest(BaseModel):
    """
    Request model for question generation.

    Attributes:
        num_questions: Number of questions to generate
        difficulty: Difficulty level (easy, medium, hard)
        question_types: Types of questions to generate
        include_answers: Whether to include answer key
    """

    num_questions: int = Field(
        default=5, ge=1, le=20, description="Number of questions to generate"
    )
    difficulty: str = Field(
        default="medium",
        description="Difficulty level",
        pattern="^(easy|medium|hard)$",
    )
    question_types: List[str] = Field(
        default=["multiple_choice", "short_answer"],
        description="Types of questions to generate",
    )
    include_answers: bool = Field(
        default=True, description="Include answer key and explanations"
    )


class QuestionGenerationResponse(BaseModel):
    """
    Response model containing generated questions.

    Attributes:
        questions: List of generated questions
        pdf_title: Extracted title from PDF (if available)
        num_pages: Number of pages in the PDF
        total_questions: Total number of questions generated
    """

    questions: List[Question] = Field(..., description="Generated questions")
    pdf_title: Optional[str] = Field(None, description="Title from PDF metadata")
    num_pages: int = Field(..., description="Number of pages in PDF")
    total_questions: int = Field(..., description="Total questions generated")


class HealthCheckResponse(BaseModel):
    """
    Response for health check endpoint.

    Attributes:
        status: Health status
        app_name: Application name
        version: Application version
    """

    status: str = Field(default="healthy")
    app_name: str
    version: str
