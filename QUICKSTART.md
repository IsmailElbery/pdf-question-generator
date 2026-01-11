# Quick Start Guide

## Step 1: Add Your API Key

Open the `.env` file and paste your Claude API key:

```bash
ANTHROPIC_API_KEY=sk-ant-your-actual-api-key-here
```

Save the file after adding your key.

## Step 2: Start the Server

In your terminal (Git Bash), run:

```bash
cd /c/ismail/pdf-question-service
source venv/Scripts/activate
python -m src.main
```

You should see:
```
INFO:     Started server process
INFO:     Uvicorn running on http://0.0.0.0:8000
```

## Step 3: Test the API

### Option A: Using the Interactive Docs (Easiest!)

1. Open your browser
2. Go to: `http://localhost:8000/docs`
3. Click on `POST /generate-questions`
4. Click "Try it out"
5. Upload a PDF file
6. Click "Execute"
7. See your generated questions below!

### Option B: Using curl (Command Line)

```bash
curl -X POST "http://localhost:8000/generate-questions" \
  -F "file=@/path/to/your/textbook.pdf" \
  -F "num_questions=5" \
  -F "difficulty=medium" \
  -F "include_answers=true"
```

## Understanding the Code

### Main Files:

1. **src/main.py** - The FastAPI application (endpoints, routes)
2. **src/pdf_processor.py** - Extracts text from PDFs
3. **src/question_generator.py** - Uses Claude AI to generate questions
4. **src/models.py** - Data structures (request/response formats)
5. **src/config.py** - Loads settings from .env file

### How it Works:

```
User uploads PDF → Extract text → Send to Claude AI → Parse questions → Return JSON
```

## Common Issues

### "Failed to load settings"
- Make sure your API key is in the `.env` file
- Check that there's no space before or after the key

### "Port already in use"
- Another program is using port 8000
- Change the port in `src/main.py` line 130 to 8001 or another port

### "Module not found"
- Make sure you activated the virtual environment: `source venv/Scripts/activate`
- You should see `(venv)` at the start of your command line

## Next Steps

### Learn the Code:

1. Read through `src/main.py` - understand the API endpoints
2. Look at `src/pdf_processor.py` - see how PDFs are processed
3. Explore `src/question_generator.py` - understand AI integration
4. Modify the prompt in `question_generator.py` to change question style

### Extend the Project:

1. Add new question types
2. Support images from PDFs
3. Create a simple web frontend
4. Add database to save questions
5. Deploy to cloud (Heroku, AWS, etc.)

## Learning Resources

- **FastAPI**: https://fastapi.tiangolo.com/tutorial/
- **Python Type Hints**: https://docs.python.org/3/library/typing.html
- **Anthropic API**: https://docs.anthropic.com/
- **REST APIs**: https://restfulapi.net/

## Questions?

Read through the code comments - they explain what each part does!
Try modifying small things and see what happens.
Learning by experimenting is the best way!
