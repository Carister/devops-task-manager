
# Use an official Python runtime as the base image
FROM python:3.13-slim

# Set the working directory inside the container
WORKDIR /app

# Prevent Python from writing bytecode files
ENV PYTHONDONTWRITEBYTECODE=1

# Ensure Python output appears immediately in container logs
ENV PYTHONUNBUFFERED=1

# Copy dependency definitions first
COPY requirements.txt .

# Install application dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code
COPY app/ ./app/
COPY run.py .

# Expose the Flask application port
EXPOSE 5000

# Start the application using a production-capable WSGI server
CMD ["waitress-serve", "--listen=0.0.0.0:5000", "run:app"]
