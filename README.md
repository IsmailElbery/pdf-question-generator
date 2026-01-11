# 📚 PDF Question Generator - AI-Powered Educational Tool

An intelligent service that automatically generates educational questions from PDF documents using Claude AI. Perfect for educators, students, and content creators who want to quickly create quizzes, study guides, or assessments from textbooks and documents.

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green.svg)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## ✨ Features

- 📄 **PDF Processing** - Upload any PDF document and extract content
- 🤖 **AI-Powered** - Uses Claude AI to generate intelligent, contextual questions
- 🎯 **Multiple Question Types** - Supports multiple choice, short answer, and true/false questions
- 📊 **Difficulty Levels** - Generate questions at easy, medium, or hard difficulty
- 🌍 **Bilingual Support** - Generate questions in English or Arabic
- ✅ **Answer Keys** - Optional answer keys with detailed explanations
- ⚡ **Fast API** - RESTful API built with FastAPI for easy integration
- 📖 **Interactive Docs** - Automatic API documentation with Swagger UI

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- Anthropic API key (get one at [console.anthropic.com](https://console.anthropic.com/))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/pdf-question-generator.git
   cd pdf-question-generator
   ```

2. **Create and activate virtual environment**

   **Windows:**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # Git Bash
   # OR
   venv\Scripts\activate  # Command Prompt
   ```

   **macOS/Linux:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your API key**

   Copy the example environment file and add your API key:
   ```bash
   cp .env.example .env
   ```

   Then edit `.env` and replace `your_api_key_here` with your actual Anthropic API key:
   ```env
   ANTHROPIC_API_KEY=sk-ant-your-actual-key-here
   ```

5. **Run the service**
   ```bash
   python -m src.main
   ```

   The service will start at `http://localhost:8000`

## 📖 Usage

### Interactive API Documentation

Once the service is running, open your browser and navigate to:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### API Endpoints

#### Health Check
```bash
GET /health
```

#### Generate Questions
```bash
POST /generate-questions
```

**Parameters:**
- `file` (required): PDF file to process
- `num_questions` (optional): Number of questions (1-20, default: 5)
- `difficulty` (optional): Difficulty level - "easy", "medium", "hard" (default: "medium")
- `question_types` (optional): JSON array of types - ["multiple_choice", "short_answer", "true_false"]
- `include_answers` (optional): Include answer key (default: true)
- `language` (optional): Language - "en" for English, "ar" for Arabic (default: "en")

### Example Request (cURL)

```bash
curl -X POST "http://localhost:8000/generate-questions" \
  -F "file=@textbook.pdf" \
  -F "num_questions=10" \
  -F "difficulty=medium" \
  -F "include_answers=true" \
  -F "language=en"
```

### Example Request (Python)

```python
import requests

url = "http://localhost:8000/generate-questions"

with open("textbook.pdf", "rb") as pdf_file:
    files = {"file": pdf_file}
    data = {
        "num_questions": 10,
        "difficulty": "medium",
        "include_answers": True,
        "language": "en"
    }

    response = requests.post(url, files=files, data=data)
    questions = response.json()
    print(questions)
```

### Example Response

```json
{
  "questions": [
    {
      "question": "What is the primary function of the cardiovascular system?",
      "type": "multiple_choice",
      "options": [
        "A) Digest food",
        "B) Transport nutrients and oxygen",
        "C) Filter waste",
        "D) Produce hormones"
      ],
      "correct_answer": "B) Transport nutrients and oxygen",
      "explanation": "The cardiovascular system's main role is to circulate blood, delivering oxygen and nutrients throughout the body."
    },
    {
      "question": "Describe the process of photosynthesis in plants.",
      "type": "short_answer",
      "correct_answer": "Photosynthesis is the process by which plants convert light energy into chemical energy, using carbon dioxide and water to produce glucose and oxygen.",
      "explanation": "This process occurs in chloroplasts and is essential for plant growth and the oxygen cycle."
    }
  ],
  "pdf_title": "Biology Textbook - Chapter 3",
  "num_pages": 45,
  "total_questions": 10
}
```

## 🏗️ Project Structure

```
pdf-question-AIservice/
├── src/
│   ├── __init__.py              # Package initialization
│   ├── main.py                  # FastAPI application & endpoints
│   ├── config.py                # Configuration management
│   ├── models.py                # Pydantic data models
│   ├── pdf_processor.py         # PDF text extraction logic
│   └── question_generator.py   # AI question generation logic
├── tests/                       # Unit tests
├── .env                         # Environment variables (not in git)
├── .env.example                 # Example environment file
├── .gitignore                  # Git ignore rules
├── requirements.txt            # Python dependencies
├── QUICKSTART.md              # Quick start guide
├── example_usage.py           # Usage examples
└── README.md                  # This file
```

## 🛠️ Technologies Used

- **[FastAPI](https://fastapi.tiangolo.com/)** - Modern, fast Python web framework
- **[Anthropic Claude](https://www.anthropic.com/)** - Advanced AI model for natural language processing
- **[pypdf](https://pypi.org/project/pypdf/)** - PDF parsing and text extraction
- **[pdfplumber](https://github.com/jsvine/pdfplumber)** - Advanced PDF content extraction
- **[Pydantic](https://docs.pydantic.dev/)** - Data validation using Python type annotations
- **[Uvicorn](https://www.uvicorn.org/)** - Lightning-fast ASGI server

## 🎯 Use Cases

- **Educators** - Quickly generate quiz questions from textbook chapters
- **Students** - Create study questions from lecture notes and reading materials
- **Content Creators** - Generate assessment questions for online courses
- **Corporate Training** - Create training assessments from policy documents
- **Test Preparation** - Generate practice questions from study guides

## 🔧 Configuration

All configuration is managed through the `.env` file:

```env
# Anthropic API Configuration
ANTHROPIC_API_KEY=your_api_key_here

# Application Configuration
APP_NAME=PDF Question Generator
APP_VERSION=1.0.0
DEBUG=True

# Question Generation Settings
DEFAULT_NUM_QUESTIONS=5
MAX_NUM_QUESTIONS=20
```

## 📝 Development

### Running Tests

```bash
pytest tests/
```

### Code Formatting

```bash
black src/
```

### Type Checking

```bash
mypy src/
```

## 🚢 Deployment

### Deploy to Railway

1. Create a `railway.json` file:
```json
{
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "uvicorn src.main:app --host 0.0.0.0 --port $PORT",
    "restartPolicyType": "ON_FAILURE"
  }
}
```

2. Push to Railway:
```bash
railway login
railway init
railway up
```

### Deploy to Docker

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t pdf-question-generator .
docker run -p 8000:8000 -e ANTHROPIC_API_KEY=your_key pdf-question-generator
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📋 Future Enhancements

- [ ] Support for scanned PDFs using OCR
- [ ] Batch processing for multiple PDFs
- [ ] Question difficulty validation and adjustment
- [ ] Export to various formats (Word, JSON, CSV)
- [ ] Frontend web interface
- [ ] Caching for faster repeated processing
- [ ] Support for images and diagrams in questions
- [ ] Custom question templates
- [ ] Integration with Learning Management Systems (LMS)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [Claude AI](https://www.anthropic.com/) by Anthropic
- Inspired by the need to automate educational content creation
- Thanks to the FastAPI and Python communities

## 📧 Contact

For questions, suggestions, or issues, please open an issue on GitHub or contact me on [LinkedIn](https://www.linkedin.com/in/YOUR_PROFILE).

---

⭐ If you find this project useful, please consider giving it a star!

Made with ❤️ for educators and learners worldwide
