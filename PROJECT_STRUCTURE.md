# 📁 Complete Project Structure

## File Tree

```
Summer Internship Project/
│
├── 📄 Configuration Files
│   ├── .env                           # API keys (YOU CREATE THIS)
│   ├── requirements.txt               # Python dependencies
│   └── .gitignore                     # Git ignore rules
│
├── 🚀 Main Applications
│   ├── main.py                        # Original version (3 features)
│   ├── main_final.py                  # Enhanced version (3 + AI agents) ⭐
│   ├── main_enhanced_ui.py            # UI enhancements
│   └── enhanced_multi_agent_system.py # Experimental version
│
├── 🤖 AI Agent System (NEW)
│   └── agents/
│       ├── __init__.py                # Package initialization
│       └── langgraph_agent.py         # Multi-agent logic (900+ lines)
│           ├── LearningResourceAgent
│           ├── ResumeMaker
│           ├── InterviewAgent
│           ├── JobSearch
│           └── LangGraph Workflow
│
├── 🛠️ Utility Scripts
│   └── scripts/
│       ├── generate_script_gemini.py  # Video script generation
│       ├── image_search_google.py     # Image fetching
│       ├── video_generator.py         # Video compilation
│       └── __pycache__/
│
├── 🔊 Text-to-Speech
│   └── tts/
│       ├── generate_audio_gtts.py     # Audio generation
│       └── __pycache__/
│
├── 💾 Database
│   └── chroma_db/
│       └── chroma.sqlite3             # Vector database
│
├── 📂 Output Directories (Created on run)
│   ├── Agent_output/                  # AI agent outputs
│   │   ├── Tutorial_*.md
│   │   ├── Resume_*.md
│   │   ├── Interview_questions_*.md
│   │   ├── Mock_Interview_*.md
│   │   └── Job_search_*.md
│   │
│   └── output/                        # Video outputs
│       └── [topic_name]/
│           ├── audio/
│           ├── images/
│           └── videos/
│
├── 📚 Documentation
│   ├── README.md                      # Complete documentation (600+ lines)
│   ├── QUICKSTART.md                  # Quick start guide
│   ├── INSTALL.md                     # Installation instructions
│   ├── ARCHITECTURE.md                # Technical architecture
│   ├── COMPARISON.md                  # Before vs After
│   └── PROJECT_SUMMARY.md             # Project summary
│
└── 📦 Legacy/Other
    └── Topic_to_video_generator/
        ├── main.py
        ├── requirements.txt
        └── .env
```

---

## File Purposes & Sizes

### Entry Points (Which file to run?)

| File | Purpose | Use When | Features |
|------|---------|----------|----------|
| `main_final.py` | **RECOMMENDED** ⭐ | You want everything | 3 original + 4 AI agents |
| `main.py` | Original version | You want simplicity | 3 original features only |
| `enhanced_multi_agent_system.py` | Standalone agent | Testing agents only | Agents without UI |

---

### Core Files Description

#### 🚀 main_final.py (Primary Application)
**Lines**: ~450
**Purpose**: Complete educational assistant with AI Career Assistant
**Contains**:
- Streamlit UI (4 tabs)
- RAG Chatbot integration
- Question Paper Generator
- Video Generator
- AI Career Assistant (calls agents/langgraph_agent.py)

**Run**: `streamlit run main_final.py`

---

#### 🤖 agents/langgraph_agent.py (The Brain)
**Lines**: ~900+
**Purpose**: Multi-agent system logic
**Contains**:
- 4 Agent Classes
- LangGraph workflow
- State management
- Routing logic
- Tool integrations

**Key Components**:
```python
# Agent Classes
- LearningResourceAgent
  ├── TutorialAgent()
  └── QueryBot()

- ResumeMaker
  └── Create_Resume()

- InterviewAgent
  ├── Interview_questions()
  └── Mock_Interview()

- JobSearch
  └── find_jobs()

# Workflow Nodes
- categorize()
- handle_learning_resource()
- handle_resume_making()
- handle_interview_preparation()
- job_search()
- tutorial_agent()
- ask_query_bot()
- interview_topics_questions()
- mock_interview()

# Routing Functions
- route_query()
- route_interview()
- route_learning()
```

---

#### 🛠️ scripts/generate_script_gemini.py
**Purpose**: Video script generation
**Functions**:
- `generate_narrations()` - Creates narration scripts
- `generate_image_prompt()` - Creates search queries

---

#### 🔊 tts/generate_audio_gtts.py
**Purpose**: Text-to-speech conversion
**Functions**:
- `generate_audio()` - Converts text to MP3

---

#### 🎥 scripts/video_generator.py
**Purpose**: Video compilation
**Functions**:
- `generate_video()` - Create video from image + audio
- `generate_all_videos()` - Batch processing
- `merge_videos()` - Combine clips

---

#### 🖼️ scripts/image_search_google.py
**Purpose**: Image fetching
**Functions**:
- `fetch_and_store_images()` - Downloads images

---

### Documentation Files

#### 📖 README.md (Comprehensive Guide)
**Lines**: ~600+
**Sections**:
1. Project Overview
2. Features Description
3. Multi-Agent System Explanation
4. Installation Guide
5. Usage Instructions
6. Examples
7. Troubleshooting
8. Architecture Details

**When to read**: First time setup, understanding everything

---

#### ⚡ QUICKSTART.md (Fast Start)
**Lines**: ~400+
**Sections**:
1. What is the new agent?
2. How it works
3. Simple examples
4. Installation (3 steps)
5. Sample queries

**When to read**: Want to start quickly

---

#### 💿 INSTALL.md (Setup Guide)
**Lines**: ~200+
**Sections**:
1. Step-by-step installation
2. Environment setup
3. Verification steps
4. Troubleshooting

**When to read**: Installation problems

---

#### 🏗️ ARCHITECTURE.md (Technical Deep Dive)
**Lines**: ~500+
**Sections**:
1. System diagrams
2. Workflow visualizations
3. Component interactions
4. Technology stack

**When to read**: Want to understand how it works

---

#### 🔄 COMPARISON.md (Before & After)
**Lines**: ~400+
**Sections**:
1. Visual comparisons
2. Feature tables
3. Use case coverage
4. Migration guide

**When to read**: Deciding which version to use

---

#### 📊 PROJECT_SUMMARY.md (Quick Overview)
**Lines**: ~300+
**Sections**:
1. Quick overview
2. Agent descriptions
3. Key metrics
4. Success stories

**When to read**: Need a summary

---

## Dependencies by Category

### Core Framework
```python
streamlit>=1.28.0           # Web UI
python-dotenv>=1.0.0        # Environment management
```

### AI/ML
```python
google-generativeai>=0.3.0  # Gemini API
sentence-transformers       # Embeddings
chromadb>=0.4.0            # Vector database
huggingface-hub>=0.19.0    # Model hub
```

### LangGraph Multi-Agent
```python
langchain==0.3.7           # Agent framework
langchain-community==0.3.7  # Community tools
langchain_google_genai==2.0.4  # Gemini integration
langgraph==0.2.48          # Multi-agent graphs
duckduckgo_search==6.3.4   # Web search
```

### Utilities
```python
requests>=2.31.0           # HTTP requests
PyPDF2>=3.0.0             # PDF processing
```

### Media Processing
```python
gtts>=2.4.0               # Text-to-speech
moviepy>=1.0.3            # Video generation
```

---

## Installation Order

### Minimal (RAG + Questions + Video only)
```bash
pip install streamlit google-generativeai sentence-transformers chromadb PyPDF2 requests python-dotenv gtts moviepy
```

### Complete (Everything including AI Agents)
```bash
# Install minimal first
pip install streamlit google-generativeai sentence-transformers chromadb PyPDF2 requests python-dotenv gtts moviepy

# Add LangGraph agents
pip install langchain==0.3.7 langchain-community==0.3.7 langchain_google_genai==2.0.4 duckduckgo_search==6.3.4 langgraph==0.2.48
```

### One Command (Recommended)
```bash
pip install -r requirements.txt
```

---

## File Sizes (Approximate)

```
main_final.py           ~30 KB
agents/langgraph_agent.py  ~60 KB
README.md              ~50 KB
QUICKSTART.md          ~30 KB
ARCHITECTURE.md        ~40 KB
COMPARISON.md          ~35 KB
requirements.txt       ~1 KB
```

---

## What Gets Created When You Run?

### First Run
```
Agent_output/          # Created automatically
└── (empty)
```

### After Using AI Agents
```
Agent_output/
├── Tutorial_20241011120000.md
├── Resume_20241011121500.md
├── Interview_questions_20241011123000.md
├── Mock_Interview_20241011124500.md
└── Job_search_20241011130000.md
```

### After Generating Videos
```
output/
└── artificial_intelligence/
    ├── audio/
    │   ├── 01_subpoint1.mp3
    │   ├── 02_subpoint2.mp3
    │   └── 03_subpoint3.mp3
    ├── images/
    │   ├── 01_subpoint1.jpg
    │   ├── 02_subpoint2.jpg
    │   └── 03_subpoint3.jpg
    └── videos/
        └── final_artificial_intelligence_video.mp4
```

---

## Which Files Can You Modify?

### ✅ Safe to Modify
- `main_final.py` - Customize UI
- `agents/langgraph_agent.py` - Change prompts, add agents
- `.env` - Add your API keys
- Any documentation files

### ⚠️ Modify with Caution
- `scripts/*.py` - May break video generation
- `tts/*.py` - May break audio

### ❌ Don't Modify
- `chroma_db/chroma.sqlite3` - Database file
- `__pycache__/` - Python cache

---

## Backup Important Files

Before making changes, backup:
```bash
# Create backup directory
mkdir backup

# Copy important files
copy main_final.py backup\
copy agents\langgraph_agent.py backup\
copy .env backup\
```

---

## Git Repository Structure

### Should Commit
- ✅ `main_final.py`
- ✅ `agents/`
- ✅ `scripts/`
- ✅ `tts/`
- ✅ `requirements.txt`
- ✅ All `.md` documentation files

### Should NOT Commit
- ❌ `.env` (contains API keys!)
- ❌ `chroma_db/` (database files)
- ❌ `Agent_output/` (generated files)
- ❌ `output/` (video outputs)
- ❌ `__pycache__/` (Python cache)

### .gitignore Template
```
.env
chroma_db/
Agent_output/
output/
__pycache__/
*.pyc
*.pyo
.DS_Store
```

---

## Development Workflow

### Starting Development
```bash
# 1. Clone/Download project
git clone <repo-url>
cd "Summer Internship Project"

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create .env
echo GOOGLE_API_KEY=your_key > .env

# 4. Run application
streamlit run main_final.py
```

### Adding New Agent
```bash
# 1. Edit agents/langgraph_agent.py
# 2. Add new agent class
# 3. Add node to workflow
# 4. Add routing logic
# 5. Test
# 6. Update documentation
```

---

## File Relationships

```
main_final.py
    ↓ imports
agents/langgraph_agent.py
    ↓ uses
├── langchain (framework)
├── langgraph (workflow)
├── google-generativeai (AI)
└── duckduckgo_search (web search)

main_final.py
    ↓ also imports
├── scripts/generate_script_gemini.py
├── scripts/image_search_google.py
├── scripts/video_generator.py
└── tts/generate_audio_gtts.py
```

---

## Quick Navigation Guide

**Want to...**

### Learn what the project does
→ Read `PROJECT_SUMMARY.md` (5 min)

### Get started quickly
→ Read `QUICKSTART.md` (10 min)
→ Run `streamlit run main_final.py`

### Install everything
→ Follow `INSTALL.md`

### Understand architecture
→ Read `ARCHITECTURE.md`

### Decide which version
→ Read `COMPARISON.md`

### Get complete info
→ Read `README.md` (30 min)

### Modify agents
→ Edit `agents/langgraph_agent.py`

### Change UI
→ Edit `main_final.py`

### Troubleshoot
→ Check `INSTALL.md` troubleshooting section

---

## Folder Ownership

| Folder/File | Created By | Modified By | Purpose |
|-------------|-----------|-------------|---------|
| `agents/` | Developer | User (optional) | Agent logic |
| `scripts/` | Developer | User (optional) | Utilities |
| `chroma_db/` | ChromaDB | ChromaDB | Database |
| `Agent_output/` | Agents | Agents | AI outputs |
| `output/` | Video gen | Video gen | Videos |
| `.env` | User | User | Config |

---

## Size Requirements

### Disk Space
- Installation: ~500 MB (with all dependencies)
- Database: ~10-100 MB (grows with use)
- Agent outputs: ~1-10 MB per file
- Videos: ~10-50 MB per video

### Memory (RAM)
- Minimal: 2 GB
- Recommended: 4 GB+
- For video generation: 8 GB+

---

## Important Paths

### Configuration
```
.env                           # Your API keys
requirements.txt               # Dependencies
```

### Execution
```
main_final.py                  # Run this
agents/langgraph_agent.py      # Agent brain
```

### Outputs
```
Agent_output/                  # AI agent files
output/[topic]/                # Videos
```

### Documentation
```
README.md                      # Start here
QUICKSTART.md                  # Fast start
```

---

**🎯 Now you understand the complete project structure! Ready to start? 🚀**

**Run**: `streamlit run main_final.py`
