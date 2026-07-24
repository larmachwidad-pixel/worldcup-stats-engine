# Use an official lightweight Python runtime
FROM python:3.11-slim

# Set system environment variables to optimize Python inside Docker
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set the working directory inside the container
WORKDIR /app
ENV PYTHONPATH=/app
# Copy dependency manifest first to leverage Docker caching
COPY requirements.txt .

# Install Python dependencies without local cache
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code and data into the container
COPY ./app ./app
COPY ./data ./data

# Create a non-root runtime user for security
RUN adduser --disabled-password --gecos "" appuser \
    && chown -R appuser:appuser /app
USER appuser

# Expose application port
EXPOSE 8000

# Run Uvicorn with recommended production flags
CMD [ "uvicorn", "app.main:app", "--host","0.0.0.0", "--port", "8000", "--proxy-headers","--forwarded-allow-ips","*" ]
