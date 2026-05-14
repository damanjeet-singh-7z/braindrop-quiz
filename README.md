# 🧠 BrainDrop Quiz

A terminal-based quiz game built in Python — containerized with Docker and tested automatically via GitHub Actions.

---

## Features

- **3 categories**: Science, Geography, General Knowledge
- **Score tracking**: Shows your result and pass/fail status (60% to pass)
- **Timed questions**: 10 seconds per question

---

## Project Structure

```
braindrop/
├── app.py               # Main quiz application
├── test_app.py          # Unit tests (pytest)
├── requirements.txt     # Python dependencies
├── Dockerfile           # Container build instructions
└── .github/
    └── workflows/
        └── ci.yml       # GitHub Actions CI pipeline
```

---

## How to Run

### Option 1 — With Docker

```bash
# Build the image
docker build -t braindrop:latest .

# Run the quiz
docker run -it braindrop:latest

# Run tests
docker run --rm braindrop:latest pytest test_app.py -v
```

### Option 2 — Without Docker (local Python)

```bash
pip install -r requirements.txt
python app.py
```

---

## CI/CD Pipeline (GitHub Actions)

Every push to `main` automatically:

1. Checks out the code
2. Builds the Docker image
3. Verifies the image exists
4. Runs all unit tests inside the container
5. Generates a code coverage report
6. Runs a smoke test to verify app config

---

## Running Tests Locally

```bash
pytest test_app.py -v
pytest test_app.py --cov=app --cov-report=term-missing
```
