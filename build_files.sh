#!/bin/bash
# ── Swasthya Setu — Vercel/Railway Build Script ───────────────────────────────
# This runs automatically on every deploy.

set -e  # Stop on first error

echo "============================================"
echo "  Swasthya Setu — Production Build Started"
echo "============================================"

echo ""
echo "==> [1/4] Installing Python dependencies..."
pip install -r requirements.txt --quiet

echo ""
echo "==> [2/4] Collecting static files..."
python manage.py collectstatic --noinput --clear

echo ""
echo "==> [3/4] Running database migrations..."
python manage.py migrate --noinput

echo ""
echo "==> [4/4] Build complete!"
echo "============================================"
echo "  Swasthya Setu is ready for deployment!"
echo "============================================"
