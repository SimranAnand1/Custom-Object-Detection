# Base image
FROM python:3.10-slim

# Set work directory
WORKDIR /app

# Copy all files
COPY . .

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    libgl1-mesa-glx \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Expose Streamlit and FastAPI ports
EXPOSE 8501 8000

# Command for running both (optional: can override via docker-compose or cmd)
CMD ["streamlit", "run", "app.py"]
