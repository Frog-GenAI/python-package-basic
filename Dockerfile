FROM yaronl55.jfrog.io/docker/python:3.11-slim

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy package configuration and source
COPY pyproject.toml .
COPY src/ ./src/

# Install the package
RUN pip install --no-cache-dir -e .

# Create a simple entry point that uses the package
COPY docker-entrypoint.py .

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD python -c "import frog_utils; print('healthy')" || exit 1

# Run the entry point
CMD ["python", "docker-entrypoint.py"]

