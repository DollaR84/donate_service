FROM python:3.12-slim AS builder

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

RUN apt-get update && apt-get install -y --no-install-recommends \
  gcc \
  build-essential \
  libpq-dev \
  && apt-get clean \
  && rm -rf /var/lib/apt/lists/*

# Copy requirements.txt into the local user
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --upgrade pip \
  && pip install --user --no-cache-dir -r requirements.txt


FROM python:3.12-slim AS base

ENV PYTHONOPTIMIZE=1
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Add the path to the installed Python binaries to PATH
ENV PATH=/home/appuser/.local/bin:$PATH

# Set the working directory in the container to /app
WORKDIR /app

# We install only the system libraries needed for work (without compilers)
RUN apt-get update && apt-get install -y --no-install-recommends \
  libpq5 \
  curl \
  postgresql-client \
  ca-certificates \
  && apt-get clean \
  && rm -rf /var/lib/apt/lists/*

# Create a user and group
RUN addgroup --gid 1000 appgroup && adduser --uid 1000 --gid 1000 --disabled-password appuser

# Copy the installed libraries from the builder to the new user’s folder
COPY --from=builder --chown=appuser:appgroup /root/.local /home/appuser/.local

# Copy the launch script
COPY --chown=appuser:appgroup entrypoint.sh /app/
RUN chmod +x /app/entrypoint.sh

USER appuser


FROM base AS app

# copy source code
COPY --chown=appuser:appgroup src/ .

# Establish the rights to the directory
RUN mkdir -p /app/migrations/versions && chown -R 1000:1000 /app/migrations

# Switching to an unheard of user
USER 1000

# Make port 8000 available to the world outside this container
EXPOSE 8000

# Run the application
ENTRYPOINT ["/app/entrypoint.sh"]
CMD ["--workers", "4"]


FROM base AS bot

COPY --chown=appuser:appgroup src/ .

USER 1000

COPY --chown=appuser:appgroup entrypoint_bot.sh /app/
RUN chmod +x /app/entrypoint_bot.sh

ENTRYPOINT ["/app/entrypoint_bot.sh"]
