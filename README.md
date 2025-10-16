# 🎓 Advanced Educational Assistant with Multi-Agent AI System

## 📌 Project Overview

This is a comprehensive **Educational Assistant Platform** that combines multiple AI-powered features to support students, educators, and job seekers. The platform integrates **RAG (Retrieval-Augmented Generation)**, **Question Paper Generation**, **Educational Video Creation**, and an advanced **Multi-Agent Career Assistant** powered by LangGraph.

---

## 🚀 Key Features

### 1. 📚 **RAG Chatbot** (Document Q&A System)
- Upload PDF and text documents
- Ask questions about uploaded content
- Get AI-powered answers using ChromaDB vector database
- Semantic search with sentence transformers
- Context-aware responses using Google Gemini AI

### 2. 📝 **Question Paper Generator**
- Generate custom question papers from PDF/URL content
- Configurable parameters:
  - Number of questions
  - Difficulty level (Easy, Medium, Hard)
  - Question types (MCQ, Short Answer, Long Answer)
  - Total marks allocation
- Export as downloadable text files

### 3. 🎥 **Educational Video Generator**
- Create educational videos from topics and subpoints
- Automated workflow:
  - Script generation using Gemini AI
  - Audio narration with Google Text-to-Speech
  - Image search and retrieval
  - Video compilation with MoviePy
- Customizable quality settings
- Support for custom images

### 4. 🤖 **AI Career Assistant** (Multi-Agent System) ⭐ **NEW**

The revolutionary multi-agent system powered by **LangGraph** that provides intelligent career and learning assistance.

#### What is the Multi-Agent System?

The AI Career Assistant is an intelligent orchestration of specialized AI agents that work together to help users with:

- **📖 Learning Generative AI Technology**
- **📄 Resume Building for Tech Roles**
- **💼 Interview Preparation**
- **🔍 Job Search Assistance**

---

## 🧠 How the Multi-Agent System Works

### Architecture Overview

The system uses **LangGraph**, a framework for building stateful, multi-agent AI applications. It implements a **state machine** pattern where different specialized agents handle specific tasks.

```
User Query → Categorization → Specialized Agent → Output
```

### Agent Workflow

```mermaid
graph TD
    A[User Query] --> B[Categorization Node]
    B --> C{Route Query}
    C -->|Learning| D[Learning Resource Handler]
    C -->|Resume| E[Resume Maker]
    C -->|Interview| F[Interview Prep Handler]
    C -->|Job Search| G[Job Search Agent]
    
    D --> H{Tutorial or Q&A?}
    H -->|Tutorial| I[Tutorial Agent]
    H -->|Question| J[Query Bot]
    
    F --> K{Mock or Questions?}
    K -->|Mock| L[Mock Interview Agent]
    K -->|Questions| M[Question Bank Agent]
    
    I --> N[Output File]
    J --> N
    E --> N
    G --> N
    L --> N
    M --> N
```

### Specialized Agents

#### 1. **Learning Resource Agent** 📖
**Purpose**: Helps users learn Generative AI concepts

**Capabilities**:
- **Tutorial Agent**: Creates comprehensive tutorials with:
  - Detailed explanations
  - Python code examples with comments
  - Best practices and patterns
  - Resource links for further learning
  - Markdown formatted output

- **Query Bot**: Provides interactive Q&A:
  - Expert-level answers on Generative AI topics
  - Real-time web search integration
  - Conversational context maintenance
  - Session history tracking

**Technologies**:
- Google Gemini-1.5-Pro for content generation
- DuckDuckGo Search for real-time information
- LangChain for agent orchestration

#### 2. **Resume Maker Agent** 📄
**Purpose**: Creates professional resumes for AI/ML roles

**Capabilities**:
- Tailored for AI Engineer and Generative AI positions
- Includes trending keywords and technologies
- Industry-standard formatting
- ATS (Applicant Tracking System) optimization
- Sections: Summary, Skills, Experience, Education, Projects

**Technologies**:
- Gemini-1.5-Pro for content generation
- Prompt engineering for resume structure
- Markdown output for easy formatting

#### 3. **Interview Agent** 💼
**Purpose**: Prepares users for technical interviews

**Capabilities**:
- **Mock Interview Mode**:
  - Conducts realistic interview sessions
  - Asks role-specific questions
  - Provides performance evaluation
  - Generates feedback report

- **Question Bank Mode**:
  - Curates interview questions by topic
  - Includes reference materials
  - Covers technical and behavioral questions
  - Organized by difficulty and category

**Technologies**:
- Gemini-1.5-Flash for interactive responses
- Conversation history management
- Web search for latest interview trends

#### 4. **Job Search Agent** 🔍
**Purpose**: Finds relevant job opportunities

**Capabilities**:
- Location-based job search
- Role-specific filtering
- Company information aggregation
- Market insights and trends
- Formatted job listings with details

**Technologies**:
- DuckDuckGo Search API
- Gemini AI for content curation
- Real-time web scraping

---

## 🔧 Technical Stack

### Core Technologies
- **Python 3.8+**
- **Streamlit** - Web UI framework
- **LangGraph** - Multi-agent orchestration
- **LangChain** - Agent framework and tools
- **Google Gemini AI** - Large Language Model
- **ChromaDB** - Vector database
- **Sentence Transformers** - Text embeddings

### AI/ML Libraries
- `google-generativeai` - Gemini API
- `langchain==0.3.7` - Agent framework
- `langchain-community==0.3.7` - Community integrations
- `langchain_google_genai==2.0.4` - Gemini integration
- `langgraph==0.2.48` - Multi-agent graphs
- `sentence-transformers` - Embeddings
- `chromadb` - Vector store

### Utilities
- `streamlit` - Web interface
- `PyPDF2` - PDF processing
- `requests` - HTTP requests
- `python-dotenv` - Environment management
- `duckduckgo_search==6.3.4` - Web search
- `gtts` - Text-to-speech
- `moviepy` - Video generation

---

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Google API Key for Gemini AI

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd "Summer Internship Project"
```

### Step 2: Install Dependencies
```bash
pip install streamlit google-generativeai sentence-transformers chromadb PyPDF2 requests python-dotenv huggingface-hub gtts moviepy
```

### Step 3: Install LangGraph Agent Dependencies
```bash
pip install langchain==0.3.7 langchain-community==0.3.7 langchain_google_genai==2.0.4 duckduckgo_search==6.3.4 langgraph==0.2.48
```

### Step 4: Set Up Environment Variables
Create a `.env` file in the project root:
```env
GOOGLE_API_KEY=your_google_gemini_api_key_here
```

### Step 5: Run the Application
```bash
# For the enhanced version with multi-agent system
streamlit run main_final.py

# For the original version
streamlit run main.py
```

---

## 📂 Project Structure

```
Summer Internship Project/
│
├── main.py                      # Original application
├── main_final.py                # Enhanced version with LangGraph agents
├── enhanced_multi_agent_system.py
├── main_enhanced_ui.py
│
├── agents/                      # Multi-agent system module
│   ├── __init__.py
│   └── langgraph_agent.py      # LangGraph agent implementation
│
├── scripts/
│   ├── generate_script_gemini.py  # Script generation for videos
│   ├── image_search_google.py     # Image search utility
│   └── video_generator.py         # Video compilation
│
├── tts/
│   └── generate_audio_gtts.py     # Text-to-speech generation
│
├── chroma_db/                   # Vector database storage
│   └── chroma.sqlite3
│
├── Agent_output/                # Output from LangGraph agents
│   ├── Tutorial_*.md
│   ├── Resume_*.md
│   ├── Interview_questions_*.md
│   ├── Mock_Interview_*.md
│   └── Job_search_*.md
│
└── output/                      # Generated videos
    └── [topic_name]/
        ├── audio/
        ├── images/
        └── videos/
```

---

## 🎯 Usage Guide

### Using the RAG Chatbot
1. Navigate to the "📚 RAG Chatbot" tab
2. Upload PDF or text documents via the sidebar
3. Ask questions in the text input
4. Receive AI-generated answers based on your documents

### Generating Question Papers
1. Go to "📝 Question Paper Generator" tab
2. Upload a PDF or enter a URL
3. Configure:
   - Number of questions
   - Difficulty level
   - Question types
   - Total marks
4. Click "Generate Question Paper"
5. Download the generated paper

### Creating Educational Videos
1. Open "🎥 Video Generator" tab
2. Enter your main topic
3. Add subpoints (up to 10)
4. Configure:
   - Video quality
   - Audio narration
   - Custom images (optional)
5. Click "🎬 Generate Video"
6. Download the final video

### Using the AI Career Assistant 🤖
1. Navigate to "🤖 AI Career Assistant" tab
2. Review the agent capabilities
3. Enter your query in the text area

**Example Queries**:
- **Learning**: "Create a tutorial on LangChain for beginners"
- **Resume**: "Build my resume for a Machine Learning Engineer position with 2 years experience in NLP"
- **Interview**: "Give me interview questions for a Generative AI role at Google"
- **Job Search**: "Find AI Engineer jobs in San Francisco"

4. Click "🚀 Process Query"
5. Wait for the agent to process (categorization → routing → specialized agent)
6. View the generated output
7. Download the markdown file

---

## 🔍 How Each Agent Helps You

### 📖 Learning Resource Agent
**When to use**: You want to learn something new or get answers

**Example Use Cases**:
- "Explain how transformers work in NLP"
- "Create a tutorial on fine-tuning Gemini API"
- "What is RAG and how does it work?"
- "Write documentation for LangGraph basics"

**Output**: Markdown files with detailed explanations, code examples, and references

---

### 📄 Resume Maker Agent
**When to use**: You need a professional resume for AI/ML roles

**Example Use Cases**:
- "Create a resume for a Generative AI Engineer with 3 years experience"
- "Build my resume highlighting Python, PyTorch, and LLM experience"
- "I need a resume for an AI Research Scientist position"

**Output**: Professional resume in markdown format with:
- Executive summary
- Technical skills
- Work experience
- Education
- Projects
- Keywords optimized for ATS

---

### 💼 Interview Agent
**When to use**: Preparing for technical interviews

**Example Use Cases**:

**Mock Interview**:
- "Conduct a mock interview for Senior ML Engineer role"
- "Practice interview for Generative AI position at a startup"

**Question Bank**:
- "Give me 20 interview questions on LangChain"
- "What questions should I prepare for RAG implementation interviews?"
- "List behavioral questions for AI leadership roles"

**Output**: 
- Mock Interview: Q&A transcript with evaluation
- Questions: Categorized list with answers and references

---

### 🔍 Job Search Agent
**When to use**: Looking for job opportunities

**Example Use Cases**:
- "Find Machine Learning Engineer jobs in New York"
- "Search for remote Generative AI positions"
- "List AI startups hiring in California"

**Output**: Curated job listings with:
- Company names
- Job titles
- Locations
- Key requirements
- Application links

---

## 🔬 How the LangGraph System Works

### State Management
The system uses a **TypedDict State** to maintain context:

```python
class State(TypedDict):
    query: str      # User's input
    category: str   # Identified category
    response: str   # Agent's output (file path)
```

### Workflow Execution

1. **Initialization**: User submits query
2. **Categorization**: AI analyzes query and assigns category (1-4)
3. **Routing**: StateGraph routes to appropriate handler
4. **Sub-categorization** (if needed): Further classification
5. **Agent Execution**: Specialized agent processes the request
6. **Output Generation**: Creates markdown file with results
7. **Return**: File path returned to UI for display/download

### Agent Tools

Each agent has access to:
- **DuckDuckGo Search**: Real-time web information
- **Gemini AI Models**: 
  - gemini-1.5-pro (complex tasks)
  - gemini-1.5-flash (quick responses)
- **Conversation Memory**: Maintains context across interactions
- **File System**: Saves outputs to `Agent_output/` directory

---

## 🎨 Features of the Multi-Agent System

### ✅ Intelligent Query Routing
- Automatic categorization using AI
- Context-aware routing decisions
- Fallback handling for ambiguous queries

### ✅ Specialized Expertise
- Each agent is an expert in its domain
- Optimized prompts for specific tasks
- Tailored outputs for different use cases

### ✅ Real-time Information
- Web search integration
- Up-to-date job listings
- Latest interview trends
- Current technology references

### ✅ Structured Outputs
- Markdown formatted files
- Timestamped for version control
- Easy to read and share
- Downloadable from UI

### ✅ Scalable Architecture
- Easy to add new agents
- Modular design
- State-based workflow
- Clear separation of concerns

---

## 🛠️ Configuration

### Environment Variables
```env
# Required
GOOGLE_API_KEY=your_api_key_here

# Optional (for HuggingFace)
HF_TOKEN=your_huggingface_token
```

### Agent Configuration
Modify `agents/langgraph_agent.py` to customize:
- Agent prompts
- Model selection (gemini-1.5-pro vs flash)
- Temperature settings
- Max conversation history
- Output file naming

### UI Configuration
Modify `main_final.py` to adjust:
- Tab names and order
- Color themes
- Layout preferences
- Button labels

---

## 📊 Output Examples

### Tutorial Output
```markdown
# LangChain Tutorial for Beginners

## Introduction
LangChain is a framework for developing applications powered by language models...

## Installation
```python
pip install langchain
```

## Basic Usage
...
```

### Resume Output
```markdown
# JOHN DOE
**AI Engineer | Machine Learning Specialist**

## Summary
Experienced AI Engineer with 3+ years specializing in Generative AI...

## Skills
- Python, PyTorch, TensorFlow
- LangChain, LlamaIndex, LangGraph
- RAG, Fine-tuning, Prompt Engineering
...
```

### Interview Questions Output
```markdown
# Generative AI Interview Questions

## Technical Questions

1. **Explain the architecture of GPT models**
   - Answer: GPT uses transformer decoder architecture...
   
2. **What is RAG and when would you use it?**
   - Answer: Retrieval-Augmented Generation...
...
```

---

## 🐛 Troubleshooting

### Common Issues

**Issue**: "GOOGLE_API_KEY not found"
**Solution**: Create `.env` file with your API key

**Issue**: Agent output not displaying
**Solution**: Check `Agent_output/` folder permissions

**Issue**: Import errors for langchain
**Solution**: Install exact versions:
```bash
pip install langchain==0.3.7 langchain-community==0.3.7
```

**Issue**: Video generation fails
**Solution**: Ensure moviepy and ffmpeg are properly installed

---

## 🔐 Security Considerations

- Never commit `.env` file to version control
- Keep API keys secure
- Use environment variables for sensitive data
- Regularly rotate API keys
- Monitor API usage for cost control

---

## 🚀 Future Enhancements

### Planned Features
- [ ] Multi-language support
- [ ] Voice input for queries
- [ ] Advanced analytics dashboard
- [ ] Integration with LinkedIn for resume
- [ ] Real-time collaborative editing
- [ ] Agent performance metrics
- [ ] Custom agent creation interface

### Agent Improvements
- [ ] Memory persistence across sessions
- [ ] Multi-turn conversations in UI
- [ ] Feedback loop for agent improvement
- [ ] A/B testing for prompts
- [ ] Custom knowledge bases per agent

---

## 📚 References & Resources

### LangGraph & LangChain
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [LangChain Documentation](https://python.langchain.com/)
- [Agent Patterns](https://python.langchain.com/docs/modules/agents/)

### Google Gemini AI
- [Gemini API Documentation](https://ai.google.dev/docs)
- [Best Practices](https://ai.google.dev/gemini-api/docs/best-practices)

### ChromaDB
- [ChromaDB Documentation](https://docs.trychroma.com/)

---

## 👥 Contributors

- **Harsh Bhanushali** - Initial work and development

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🙏 Acknowledgments

- Google for Gemini AI API
- LangChain team for the amazing framework
- Streamlit for the intuitive UI framework
- ChromaDB for vector storage capabilities
- Open source community for various tools and libraries

---

## 📞 Support

For questions, issues, or suggestions:
- Open an issue on GitHub
- Contact: [Your Email]
- Documentation: [Wiki Link]

---

**Made with ❤️ for education and career development**

---

## 🎓 Learning Path Recommendation

If you're new to this project, follow this learning path:

1. **Start Simple**: Use the RAG Chatbot to understand document Q&A
2. **Generate Content**: Try the Question Paper Generator
3. **Create Videos**: Experiment with the Video Generator
4. **Master Agents**: Explore the AI Career Assistant features
5. **Customize**: Modify agents and prompts for your needs

---

## 💡 Tips for Best Results

### For Learning Queries
- Be specific about the topic
- Mention if you need code examples
- Specify the depth of explanation needed

### For Resumes
- Include your experience level
- Mention specific technologies
- Specify the target role

### For Interviews
- Mention the company type (startup, FAANG, etc.)
- Specify the role level (junior, senior, etc.)
- Include specific topics to focus on

### For Job Search
- Always mention location
- Specify experience level
- Include preferred technologies/domains

---

**Happy Learning and Career Building! 🚀**
