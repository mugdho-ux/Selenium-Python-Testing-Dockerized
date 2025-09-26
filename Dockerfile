# =========================
# 1. Base Image with Python
# =========================
FROM python:3.12-slim

# =========================
# 2. Install dependencies
# =========================
RUN apt-get update && apt-get install -y \
    wget \
    unzip \
    curl \
    gnupg \
    chromium \
    chromium-driver \
    && rm -rf /var/lib/apt/lists/*

# =========================
# 3. Set environment variables
# =========================
ENV PYTHONUNBUFFERED=1
ENV DISPLAY=:99
ENV PATH="/usr/lib/chromium:${PATH}"

# =========================
# 4. Create working directory
# =========================
WORKDIR /app

# =========================
# 5. Copy project files
# =========================
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# =========================
# 6. Run pytest by default
# =========================
CMD ["pytest", "-v", "--disable-warnings", "--maxfail=1"]
