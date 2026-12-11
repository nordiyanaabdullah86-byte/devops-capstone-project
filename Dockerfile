FROM python:3.9-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code
COPY service/ ./service/

# Create non-root user
RUN useradd --uid 1000 --create-home appuser
USER appuser

EXPOSE 8080

# Run Gunicorn server
CMD ["gunicorn", "--bind=0.0.0.0:8080", "--log-level=info", "service:app"]
