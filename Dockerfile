# 1. Start from a small official Python image
FROM python:3.12-slim

# 2. Work inside /app in the container
WORKDIR /app

# 3. Install dependencies first (Docker caches this layer)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the app code
COPY app.py .

# 5. Security: don't run as root
RUN useradd --create-home appuser
USER appuser

# 6. Start the app
EXPOSE 8000
CMD ["python", "app.py"]
