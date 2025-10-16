# Installation & Setup Guide

## Step-by-Step Installation

### 1. Install Core Dependencies
```bash
pip install streamlit python-dotenv
```

### 2. Install AI/ML Libraries
```bash
pip install google-generativeai sentence-transformers chromadb huggingface-hub
```

### 3. Install LangGraph Multi-Agent System (NEW)
```bash
pip install langchain==0.3.7 langchain-community==0.3.7 langchain_google_genai==2.0.4 duckduckgo_search==6.3.4 langgraph==0.2.48
```

### 4. Install Document Processing & Utilities
```bash
pip install PyPDF2 requests
```

### 5. Install Video Generation Libraries
```bash
pip install gtts moviepy
```

### OR Install Everything at Once
```bash
pip install -r requirements.txt
```

---

## Environment Setup

### Create .env file in project root
```bash
# Windows CMD
echo GOOGLE_API_KEY=your_api_key_here > .env

# Windows PowerShell
"GOOGLE_API_KEY=your_api_key_here" | Out-File -FilePath .env -Encoding utf8

# Git Bash / Linux / Mac
echo "GOOGLE_API_KEY=your_api_key_here" > .env
```

### Get Google API Key
1. Go to https://makersuite.google.com/app/apikey
2. Create API key
3. Copy and paste into .env file

---

## Running the Application

### Run Enhanced Version (with AI Career Assistant)
```bash
streamlit run main_final.py
```

### Run Original Version
```bash
streamlit run main.py
```

### The app will open in your browser at:
```
http://localhost:8501
```

---

## Verify Installation

### Check Python Version
```bash
python --version
# Should be 3.8 or higher
```

### Check Installed Packages
```bash
pip list | findstr langchain
pip list | findstr streamlit
pip list | findstr google-generativeai
```

### Test Imports
```bash
python -c "import langchain; import langgraph; import streamlit; print('All imports successful!')"
```

---

## Folder Structure After Installation

```
Summer Internship Project/
├── .env                    # Your API keys (create this)
├── requirements.txt        # Dependencies
├── README.md              # Full documentation
├── QUICKSTART.md          # Quick start guide
├── main_final.py          # Run this!
├── agents/                # AI agent system
│   ├── __init__.py
│   └── langgraph_agent.py
├── scripts/               # Utilities
├── tts/                   # Text-to-speech
├── chroma_db/            # Database
├── Agent_output/         # AI agent outputs (created on first run)
└── output/               # Generated videos (created on use)
```

---

## First Time Setup Checklist

- [ ] Python 3.8+ installed
- [ ] All packages installed (`pip install -r requirements.txt`)
- [ ] .env file created with GOOGLE_API_KEY
- [ ] HuggingFace token added (optional, for embeddings)
- [ ] Tested imports work
- [ ] Run `streamlit run main_final.py`
- [ ] Browser opens to http://localhost:8501
- [ ] All 4 tabs visible (RAG, Question Paper, Video, AI Career Assistant)

---

## Troubleshooting Installation

### Issue: "No module named 'langchain'"
```bash
pip install langchain==0.3.7
```

### Issue: "No module named 'langgraph'"
```bash
pip install langgraph==0.2.48
```

### Issue: "API key not found"
```bash
# Check if .env file exists
dir .env

# Check content
type .env

# Recreate if needed
echo GOOGLE_API_KEY=your_actual_key_here > .env
```

### Issue: "ImportError: DLL load failed"
```bash
# Reinstall problematic package
pip uninstall sentence-transformers
pip install sentence-transformers
```

### Issue: Streamlit won't start
```bash
# Update streamlit
pip install --upgrade streamlit

# Clear cache
streamlit cache clear
```

---

## Updating Dependencies

### Update All Packages
```bash
pip install --upgrade -r requirements.txt
```

### Update Specific Package
```bash
pip install --upgrade streamlit
```

---

## Optional: Virtual Environment

### Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python -m venv venv
source venv/bin/activate
```

### Install in Virtual Environment
```bash
pip install -r requirements.txt
```

### Deactivate
```bash
deactivate
```

---

## Testing the AI Career Assistant

### Quick Test
1. Run `streamlit run main_final.py`
2. Go to "🤖 AI Career Assistant" tab
3. Enter: "Explain what LangChain is"
4. Click "🚀 Process Query"
5. Should see output generated in seconds

### Check Output
```bash
# List generated files
dir Agent_output

# View a file
type Agent_output\Q&A_Session_*.md
```

---

## System Requirements

### Minimum
- **RAM**: 4 GB
- **Storage**: 2 GB free space
- **Internet**: Required (for AI APIs and search)
- **Python**: 3.8 or higher

### Recommended
- **RAM**: 8 GB or more
- **Storage**: 5 GB free space
- **Internet**: Stable broadband
- **Python**: 3.10 or higher

---

## Support

If you encounter issues:
1. Check this installation guide
2. Review README.md troubleshooting section
3. Verify all dependencies are installed
4. Check .env file is correctly formatted
5. Try running in a fresh virtual environment

---

**Installation complete! Ready to use the AI Career Assistant! 🚀**

Run: `streamlit run main_final.py`
