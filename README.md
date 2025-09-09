# Simple ChatBot with Gemini API

A simple, friendly chatbot built with Flask and Google's Gemini API.

A very simple project where i didn't code not even a single line every thing fully AI generated that  in backend made api call for gemini it get the response which is displayed in the frontend , I just made it to experience the vibecoding

## Features

- Clean, modern UI with gradient design
- Real-time chat interface
- No conversation history tracking (simple and lightweight)
- Responsive design for mobile and desktop
- Error handling and loading states

## Quick Start (Easiest Method)

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the setup script:**
   ```bash
   python setup.py
   ```
   This will guide you through getting and setting up your Gemini API key.

3. **Start chatting!**
   The setup script will automatically start the chatbot, or you can run:
   ```bash
   python app.py
   ```

## Alternative Setup Methods

### Method 1: Windows Batch File
Double-click `start_chatbot.bat` - it will handle everything automatically.

### Method 2: Manual Setup
1. **Get your Gemini API key:**
   - Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a new API key
   - Copy the API key

2. **Set up your API key:**
   ```bash
   # Windows
   set GEMINI_API_KEY=your_api_key_here
   
   # Linux/Mac
   export GEMINI_API_KEY=your_api_key_here
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Open your browser:**
   - Go to `http://localhost:5000`
   - Start chatting!

## Usage

- Type your message in the input field
- Press Enter or click Send
- The bot will respond using Gemini AI
- No conversation history is saved - each message is independent

## Notes

- The Gemini API has rate limits for free usage
- Make sure to keep your API key secure
- The app runs on port 5000 by default

![Alt text](image.png)