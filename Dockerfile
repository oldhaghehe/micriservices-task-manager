# Stage 1: Builder
FROM python:3.11-slim-bullseye AS builder

WORKDIR /app

# Install dependencies
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Stage 2: Runner
FROM python:3.11-slim-bullseye

WORKDIR /app

# Install bash, sed, and postgresql-client for wait-for-it.sh script, line ending conversion, and psql command
RUN apt-get update && apt-get install -y bash sed postgresql-client --no-install-recommends && rm -rf /var/lib/apt/lists/*

# Copy only the installed packages from the builder stage
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin/flask /usr/local/bin/flask

# Copy wait-for-it script explicitly
COPY wait-for-it.sh /app/wait-for-it.sh
# Convert line endings to Unix format and make it executable
RUN sed -i 's/$//' /app/wait-for-it.sh && chmod +x /app/wait-for-it.sh

# Copy application code
COPY app/main.py app/main.py
COPY app/models.py app/models.py
COPY app/database.py app/database.py

# Expose the port the app runs on
EXPOSE 5001

# Run the application (entrypoint is now in docker-compose.yml)
# CMD ["python", "main.py"]
