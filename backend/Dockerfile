# --- BUILD STAGE ---
# Use a lightweight Python image as the base
FROM python:3.11-slim-bookworm AS builder

# Set the working directory inside the container
WORKDIR /usr/src/app

# Set environment variables using the recommended key=value format
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install uv directly
RUN pip install uv

# Copy the requirements file from the host to the container
COPY requirements/base.txt ./requirements.txt

# Install dependencies using uv into the system-wide site-packages
RUN uv pip install --system -r requirements.txt

# --- FINAL STAGE ---
# Use the same base image
FROM python:3.11-slim-bookworm

# Set the working directory inside the container
WORKDIR /usr/src/app

# Copy application code from the host to the container
COPY . .

# Copy packages from the builder stage to the final image
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

EXPOSE 8000

# Command to run the application (overridden by docker-compose for development)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
