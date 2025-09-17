#!/bin/bash

# AI-Powered Excel Mock Interviewer - Startup Script

echo "🚀 Starting AI-Powered Excel Mock Interviewer..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# # Check if .env file exists
# if [ ! -f .env ]; then
#     echo "⚠️  .env file not found. Creating from template..."
#     cp env.example .env
#     echo "📝 Please edit .env file and add your OpenAI API key before continuing."
#     echo "   You can get an API key from: https://platform.openai.com/api-keys"
#     read -p "Press Enter when you've updated the .env file..."
# fi

# # Check if OpenAI API key is set
# if ! grep -q "OPENAI_API_KEY=sk-" .env; then
#     echo "❌ OpenAI API key not found in .env file."
#     echo "   Please add your OpenAI API key to the .env file."
#     exit 1
# fi

echo "✅ Environment setup complete."

# Start the services
echo "🐳 Starting Docker services..."
docker-compose up -d

# Wait for services to be ready
echo "⏳ Waiting for services to start..."
sleep 10

# Check if services are running
if docker-compose ps | grep -q "Up"; then
    echo "✅ Services started successfully!"
    echo ""
    echo "🌐 Application URLs:"
    echo "   Frontend: http://localhost:3000"
    echo "   Backend API: http://localhost:8000"
    echo "   API Documentation: http://localhost:8000/docs"
    echo ""
    echo "📊 To view logs: docker-compose logs -f"
    echo "🛑 To stop: docker-compose down"
else
    echo "❌ Failed to start services. Check logs with: docker-compose logs"
    exit 1
fi
