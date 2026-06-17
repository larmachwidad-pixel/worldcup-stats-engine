# Use an official lightweight Python runtime
FROM python:3.11-slim

# Set system environment variables to optimize Python inside Docker
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set the working directory inside the container
WORKDIR /app

# Copy requirements first to leverage Docker caching speeds
COPY requirements.txt .

# Install dependencies cleanly without saving local cache
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code and data into the container
COPY ./app ./app
COPY ./data ./data

# Expose port 8000 for network access
EXPOSE 8000

# Command to run the FastAPI app via Uvicorn securely
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]