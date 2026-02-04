#!/bin/bash

# Jarvis Setup Script for Linux/Mac

echo "🤖 Jarvis AI Assistant - Setup Script"
echo "====================================="

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required"
    exit 1
fi

# Check Node.js
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is required"
    exit 1
fi

echo "✅ Python and Node.js found"

# Setup Backend
echo ""
echo "📦 Setting up Backend..."
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Create data directory
mkdir -p data/chroma

echo "✅ Backend setup complete"

# Setup Frontend
echo ""
echo "🎨 Setting up Frontend..."
cd ../frontend
npm install

echo "✅ Frontend setup complete"

echo ""
echo "🎉 Setup Complete!"
echo ""
echo "Next steps:"
echo "1. Install Ollama: https://ollama.ai"
echo "2. Run 'ollama pull llama2'"
echo "3. Start Ollama: 'ollama serve'"
echo ""
echo "In separate terminals:"
echo "4. cd backend && source venv/bin/activate && python -m uvicorn app.main:app --reload"
echo "5. cd frontend && npm run dev"
echo ""
echo "Then open http://localhost:5173"
