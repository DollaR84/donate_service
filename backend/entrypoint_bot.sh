#!/bin/bash
set -e

graceful_shutdown() {
  echo "Shutting down bot..."
  exit 0
}
trap graceful_shutdown SIGTERM SIGINT

echo "Starting Telegram Bot..."
exec python -m bot.main "$@"
