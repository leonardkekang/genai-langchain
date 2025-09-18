# Base Python image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Python packages
RUN pip install --no-cache-dir langchain-openai openai

# Copy code
COPY app.py /app/app.py

# Run app
CMD ["python", "app.py"]
