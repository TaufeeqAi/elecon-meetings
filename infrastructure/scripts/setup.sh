#!/bin/bash

echo "Setting up local development environment..."

# Check if .env file exists, if not, copy from .env.example
if [ ! -f ./backend/.env ]; then
    echo "Creating .env file from .env.example..."
    cp ./backend/.env.example ./backend/.env
else
    echo ".env file already exists."
fi

echo "Setup complete. You can now run 'start-dev.sh'."