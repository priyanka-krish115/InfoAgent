# InfoAgent - AI Assistant 🤖

A clean, professional AI assistant powered by a 3-agent architecture (Router, Search, Executive) for enterprise data queries.

## ✅ Status: WORKING (Demo Mode)

The application is **fully functional** and ready to use in **DEMO MODE** (no API credits required).

## 🎯 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the Backend
```bash
python app.py
```

### 3. Open the Frontend
Open `index.html` in your browser or navigate to:
```
http://127.0.0.1:5500/index.html
```

## 🔄 Demo Mode vs Live Mode

### Current: DEMO MODE ✅
- **Status**: Active and working
- **No API calls**: Uses pre-computed responses
- **No credits needed**: Works immediately
- **Perfect for**: Testing, demos, presentations

### Switching to LIVE MODE

To use real Anthropic API (requires credits):

1. **Get your API key** from https://console.anthropic.com/

2. **Set up environment variable**:
   
   **Windows (PowerShell)**:
   ```powershell
   $env:ANTHROPIC_API_KEY="your-api-key-here"
   ```
   
   **Mac/Linux**:
   ```bash
   export ANTHROPIC_API_KEY="your-api-key-here"
   ```
   
   Or create a `.env` file (copy from `.env.example`):
   ```bash
   cp .env.example .env
   # Then edit .env and add your API key
   ```

3. **Update app.py** (Line 10):
   ```python
   DEMO_MODE = False  # Change from True to False
   ```

4. **Restart** the Flask server

## 📋 Available Demo Queries

Try these questions in the web interface:

1. **"What are the terms of the Series A offer?"** → Emails
2. **"What is our MRR?"** → Financials
3. **"How much runway do we have?"** → Financials
4. **"What happened in the Infosys demo?"** → Team Chat
5. **"Who is responsible for marketing?"** → Documents
6. **"What's on the product roadmap for Q2?"** → Documents

## 🏗️ Architecture

```
User Query → Router Agent → Search Agent → Executive Agent → Response
               (Decides         (Extracts      (Synthesizes
                source)          facts)         answer)
```

### Data Sources
- 📧 **Emails**: Investor communications, term sheets, partnerships
- 💬 **Team Chat**: Internal decisions, demo results, updates
- 📄 **Documents**: Company overview, roadmap, team structure
- 📊 **Financials**: MRR, ARR, burn rate, runway, unit economics

## 🔧 Files

- **app.py**: Flask backend with 3-agent system
- **index.html**: Beautiful UI with live metrics and agent visualization
- **requirements.txt**: Python dependencies

## 🐛 Troubleshooting

### Issue: "Cannot reach InfoAgent backend"
**Solution**: Make sure `python app.py` is running in a terminal

### Issue: "Error 401 - authentication_error"
**Solution**: You're in LIVE MODE without API credits. Either:
- Set `DEMO_MODE = True` in app.py, OR
- Add credits at https://console.anthropic.com/settings/billing

### Issue: Port 5000 already in use
**Solution**: 
```bash
# Find process using port 5000
netstat -ano | findstr :5000
# Kill the process (replace PID)
taskkill /PID <PID> /F
```

## 📊 Tech Stack

- **Backend**: Flask + CORS
- **AI**: Anthropic Claude (3-agent system)
- **Frontend**: Vanilla HTML/CSS/JavaScript
- **Design**: Custom dark theme with animated agent nodes

## 🎓 SNS GenAI Sprint - PS-3

Built for the SNS GenAI Sprint hackathon, Problem Statement PS-3.

---

**Made with ❤️ for startup founders who need instant answers from their data.**
