"""
Main FastAPI application.
This is the entry point for the PDF Question Generation Service.
"""

from fastapi import FastAPI, File, UploadFile, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import json

from .config import settings
from .models import (
    QuestionGenerationResponse,
    QuestionGenerationRequest,
    HealthCheckResponse,
)
from .pdf_processor import PDFProcessor
from .question_generator import QuestionGenerator

# Create FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="AI-powered service to generate educational questions from PDF documents",
)

# Add CORS middleware (allows frontend apps to call this API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize processors
pdf_processor = PDFProcessor()
question_generator = QuestionGenerator()


@app.get("/", response_model=HealthCheckResponse)
async def root():
    """
    Root endpoint - Health check.

    Returns:
        Health status and app information
    """
    return HealthCheckResponse(
        status="healthy", app_name=settings.app_name, version=settings.app_version
    )


@app.get("/health", response_model=HealthCheckResponse)
async def health_check():
    """
    Health check endpoint.

    Returns:
        Health status of the service
    """
    return HealthCheckResponse(
        status="healthy", app_name=settings.app_name, version=settings.app_version
    )


@app.post("/generate-questions", response_model=QuestionGenerationResponse)
async def generate_questions(
    file: UploadFile = File(..., description="PDF file to process"),
    num_questions: int = Form(default=5, ge=1, le=20),
    difficulty: str = Form(default="medium", pattern="^(easy|medium|hard)$"),
    question_types: str = Form(
        default='["multiple_choice", "short_answer"]',
        description="JSON array of question types",
    ),
    include_answers: bool = Form(default=True),
    language: str = Form(default="en", pattern="^(ar|en)$", description="Language: ar for Arabic, en for English"),
):
    """
    Generate questions from a PDF file.

    This is the main endpoint of the service. Upload a PDF and get
    AI-generated questions back.

    Args:
        file: PDF file to process
        num_questions: Number of questions to generate (1-20)
        difficulty: Difficulty level (easy, medium, hard)
        question_types: JSON array of question types
        include_answers: Whether to include answer key
        language: Language for questions (ar=Arabic, en=English)

    Returns:
        QuestionGenerationResponse with generated questions

    Raises:
        HTTPException: If file is invalid or processing fails
    """
    # Validate file type
    if not file.filename.endswith(".pdf"):
        raise HTTPException(
            status_code=400, detail="Only PDF files are accepted"
        )

    try:
        # Read the PDF file
        pdf_bytes = await file.read()

        # Validate PDF
        if not pdf_processor.validate_pdf(pdf_bytes):
            raise HTTPException(status_code=400, detail="Invalid PDF file")

        # Extract text and metadata
        text = pdf_processor.extract_text(pdf_bytes)
        metadata = pdf_processor.extract_metadata(pdf_bytes)

        # Parse question_types from JSON string
        try:
            question_types_list = json.loads(question_types)
        except json.JSONDecodeError:
            question_types_list = ["multiple_choice", "short_answer"]

        # Generate questions using AI
        questions = question_generator.generate_questions(
            text=text,
            num_questions=num_questions,
            difficulty=difficulty,
            question_types=question_types_list,
            include_answers=include_answers,
            language=language,
        )

        # Build response
        response = QuestionGenerationResponse(
            questions=questions,
            pdf_title=metadata.get("title"),
            num_pages=metadata.get("num_pages", 0),
            total_questions=len(questions),
        )

        return response

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to process PDF: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn

    # Run the server
    uvicorn.run(
        "src.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug,  # Auto-reload on code changes in debug mode
    )
