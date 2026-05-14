# ── Stage 1: Base image ───────────────────────────────────────────────────────
FROM python:3.11-slim

# Set a label for identification
LABEL name="braindrop-quiz" \
      description="BrainDrop - Terminal Quiz Game" \
      version="1.0"

# Set working directory inside the container
WORKDIR /app

# ── Stage 2: Install dependencies ────────────────────────────────────────────
# Copy only requirements first (Docker layer cache — avoids reinstalling
# packages every time only app code changes)
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# ── Stage 3: Copy application source ─────────────────────────────────────────
COPY app.py .
COPY test_app.py .

# ── Stage 4: Default command ──────────────────────────────────────────────────
# Run the quiz app by default
CMD ["python", "app.py"]
