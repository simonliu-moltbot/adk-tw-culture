FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Expose port for ADK Web UI
EXPOSE 8000

# Default command: Run ADK Web UI
CMD ["adk", "web", ".", "--port", "8000", "--host", "0.0.0.0"]
