# AI Career Assistant - Architecture & Workflow

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     STREAMLIT WEB INTERFACE                      │
│  ┌─────────┬─────────────┬───────────────┬──────────────────┐   │
│  │   RAG   │  Question   │     Video     │  AI Career       │   │
│  │ Chatbot │   Paper     │   Generator   │  Assistant (NEW) │   │
│  └─────────┴─────────────┴───────────────┴──────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                                    │
                    ┌───────────────┴───────────────┐
                    │                               │
                    ▼                               ▼
        ┌────────────────────┐         ┌────────────────────┐
        │  Existing Features │         │   NEW LANGGRAPH    │
        │                    │         │   MULTI-AGENT      │
        │  - RAG System      │         │      SYSTEM        │
        │  - QP Generator    │         │                    │
        │  - Video Creator   │         └────────┬───────────┘
        └────────────────────┘                  │
                                                │
                    ┌───────────────────────────┴─────────────────┐
                    │         LANGGRAPH WORKFLOW ENGINE           │
                    │                                             │
                    │  ┌─────────────────────────────────────┐   │
                    │  │   STATE MACHINE / ROUTING LAYER    │   │
                    │  └─────────────────────────────────────┘   │
                    └───────────────────────────────────────────┘
                                        │
        ┌───────────────┬───────────────┼───────────────┬──────────────┐
        │               │               │               │              │
        ▼               ▼               ▼               ▼              ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│CATEGORIZATION│ │   LEARNING   │ │    RESUME    │ │  INTERVIEW   │ │ JOB SEARCH   │
│     NODE     │ │   RESOURCE   │ │    MAKER     │ │    AGENT     │ │    AGENT     │
│              │ │    AGENT     │ │    AGENT     │ │              │ │              │
└──────┬───────┘ └──────┬───────┘ └──────┬───────┘ └──────┬───────┘ └──────┬───────┘
       │                │                │                │                │
       │                │                │                │                │
       │         ┌──────┴──────┐         │         ┌──────┴──────┐         │
       │         │             │         │         │             │         │
       │         ▼             ▼         │         ▼             ▼         │
       │    ┌─────────┐  ┌─────────┐    │    ┌─────────┐  ┌─────────┐    │
       │    │Tutorial │  │ Query   │    │    │  Mock   │  │Question │    │
       │    │ Agent   │  │  Bot    │    │    │Interview│  │  Bank   │    │
       │    └─────────┘  └─────────┘    │    └─────────┘  └─────────┘    │
       │                                 │                                 │
       └─────────────────────────────────┼─────────────────────────────────┘
                                         │
                                         ▼
                            ┌─────────────────────────┐
                            │   TOOLS & INTEGRATIONS  │
                            ├─────────────────────────┤
                            │ • Google Gemini AI      │
                            │   - gemini-1.5-pro      │
                            │   - gemini-1.5-flash    │
                            │ • DuckDuckGo Search     │
                            │ • Conversation Memory   │
                            │ • File System Output    │
                            └─────────────────────────┘
```

---

## User Query Flow

```
┌──────────────────────────────────────────────────────────────┐
│ STEP 1: USER INPUT                                           │
│ "Create a tutorial on LangChain for beginners"              │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────────────┐
│ STEP 2: CATEGORIZATION                                       │
│ AI analyzes query → Identifies as "Learning" (Category 1)   │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────────────┐
│ STEP 3: ROUTING                                              │
│ StateGraph routes to "handle_learning_resource" node        │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────────────┐
│ STEP 4: SUB-CATEGORIZATION                                   │
│ Further analysis → "Tutorial" (not just Q&A)                │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────────────┐
│ STEP 5: AGENT EXECUTION                                      │
│ Tutorial Agent activates:                                    │
│ • Uses Gemini-1.5-Pro model                                 │
│ • Searches web via DuckDuckGo                               │
│ • Generates comprehensive tutorial                          │
│ • Includes code examples and references                     │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────────────┐
│ STEP 6: OUTPUT GENERATION                                    │
│ Creates: Tutorial_20241011123456.md                         │
│ Saves to: Agent_output/ directory                           │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────────────┐
│ STEP 7: UI DISPLAY                                           │
│ • Displays markdown content                                 │
│ • Provides download button                                  │
│ • Shows success message                                     │
└──────────────────────────────────────────────────────────────┘
```

---

## Agent Decision Tree

```
                        USER QUERY
                            │
                            ▼
                    ┌───────────────┐
                    │  CATEGORIZER  │
                    └───────┬───────┘
                            │
        ┌───────────────────┼───────────────────┬──────────────┐
        │                   │                   │              │
    Category 1          Category 2          Category 3     Category 4
    Learning            Resume              Interview       Job Search
        │                   │                   │              │
        ▼                   ▼                   ▼              ▼
    ┌────────┐         ┌────────┐         ┌────────┐     ┌────────┐
    │ Learn  │         │ Resume │         │Interview│    │  Job   │
    │Handler │         │ Maker  │         │Handler │    │ Search │
    └───┬────┘         └────────┘         └───┬────┘    └────────┘
        │                                      │
    ┌───┴────┐                            ┌────┴─────┐
    │        │                            │          │
Tutorial  Question                     Mock      Questions
 Agent     Bot                      Interview     Bank
```

---

## Data Flow in Multi-Agent System

```
INPUT → PROCESSING → AGENT SELECTION → EXECUTION → OUTPUT

┌─────────┐     ┌──────────┐     ┌────────┐     ┌─────────┐     ┌────────┐
│         │     │          │     │        │     │         │     │        │
│  User   │────▶│  Gemini  │────▶│ Route  │────▶│ Agent   │────▶│  .md   │
│  Query  │     │  Analyze │     │Decision│     │ Execute │     │  File  │
│         │     │          │     │        │     │         │     │        │
└─────────┘     └──────────┘     └────────┘     └────┬────┘     └────────┘
                                                      │
                                              ┌───────┴────────┐
                                              │                │
                                         ┌────▼───┐      ┌────▼───┐
                                         │ Gemini │      │  Web   │
                                         │   AI   │      │ Search │
                                         └────────┘      └────────┘
```

---

## State Management Flow

```
STATE OBJECT:
{
    "query": "User's input",
    "category": "Identified category",
    "response": "Output file path"
}

                    Initial State
                    {"query": "..."}
                           │
                           ▼
                    Categorization
                    Add: {"category": "1"}
                           │
                           ▼
                    Route Learning
                    Update: {"category": "Tutorial"}
                           │
                           ▼
                    Tutorial Agent
                    Add: {"response": "Tutorial_*.md"}
                           │
                           ▼
                    Final State
                    {
                        "query": "Create tutorial...",
                        "category": "Tutorial",
                        "response": "Tutorial_123.md"
                    }
```

---

## Component Interaction Diagram

```
┌───────────────────────────────────────────────────────────────┐
│                      MAIN_FINAL.PY                            │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │              Streamlit UI Layer                         │  │
│  │  • Tabs, Input fields, Buttons                          │  │
│  │  • Display results, Download options                    │  │
│  └────────────────────┬────────────────────────────────────┘  │
│                       │                                        │
│                       ▼                                        │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │         run_user_query(query)                           │  │
│  │         ↓                                                │  │
│  │    Calls agents/langgraph_agent.py                      │  │
│  └────────────────────┬────────────────────────────────────┘  │
└───────────────────────┼────────────────────────────────────────┘
                        │
                        ▼
┌───────────────────────────────────────────────────────────────┐
│              AGENTS/LANGGRAPH_AGENT.PY                        │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │  LangGraph Workflow (StateGraph)                        │  │
│  │  • Nodes: categorize, route, agents                     │  │
│  │  • Edges: conditional routing                           │  │
│  │  • State: TypedDict management                          │  │
│  └────────────────────┬────────────────────────────────────┘  │
│                       │                                        │
│                       ▼                                        │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │  Agent Classes                                          │  │
│  │  • LearningResourceAgent                                │  │
│  │  • ResumeMaker                                           │  │
│  │  • InterviewAgent                                        │  │
│  │  • JobSearch                                             │  │
│  └────────────────────┬────────────────────────────────────┘  │
│                       │                                        │
│                       ▼                                        │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │  External Services                                      │  │
│  │  • ChatGoogleGenerativeAI (Gemini)                      │  │
│  │  • DuckDuckGoSearchResults                              │  │
│  │  • File System (save_file)                              │  │
│  └─────────────────────────────────────────────────────────┘  │
└───────────────────────────────────────────────────────────────┘
```

---

## Comparison: Before vs After

### Before (Original System)
```
User → Streamlit UI → Direct Gemini API Call → Response
       
Features:
• RAG Chatbot
• Question Paper Generator  
• Video Generator

Limitation: One-size-fits-all approach
```

### After (With Multi-Agent System)
```
User → Streamlit UI → LangGraph Router → Specialized Agent → Expert Response

Features:
• RAG Chatbot
• Question Paper Generator
• Video Generator
• AI Career Assistant ⭐
  ├─ Learning Resource Agent
  ├─ Resume Maker Agent
  ├─ Interview Agent
  └─ Job Search Agent

Advantage: Specialized expertise for each domain
```

---

## Agent Specialization Matrix

```
┌─────────────────┬──────────────┬────────────┬──────────────┬────────────┐
│     Agent       │     Model    │   Tools    │  Output Type │  Use Case  │
├─────────────────┼──────────────┼────────────┼──────────────┼────────────┤
│ Tutorial Agent  │ Gemini-1.5   │ Web Search │ Tutorial.md  │ Learning   │
│                 │ Pro          │            │ with code    │            │
├─────────────────┼──────────────┼────────────┼──────────────┼────────────┤
│ Query Bot       │ Gemini-1.5   │ None       │ Q&A_Session  │ Questions  │
│                 │ Pro          │            │ .md          │            │
├─────────────────┼──────────────┼────────────┼──────────────┼────────────┤
│ Resume Maker    │ Gemini-1.5   │ Web Search │ Resume.md    │ Job Apps   │
│                 │ Pro          │            │ (ATS ready)  │            │
├─────────────────┼──────────────┼────────────┼──────────────┼────────────┤
│ Mock Interview  │ Gemini-1.5   │ None       │ Mock_Int.md  │ Practice   │
│                 │ Flash        │            │ with eval    │            │
├─────────────────┼──────────────┼────────────┼──────────────┼────────────┤
│ Question Bank   │ Gemini-1.5   │ Web Search │ Interview_Q  │ Prep       │
│                 │ Flash        │            │ .md          │            │
├─────────────────┼──────────────┼────────────┼──────────────┼────────────┤
│ Job Search      │ Gemini-1.5   │ Web Search │ Job_Search   │ Job Hunt   │
│                 │ Pro          │            │ .md          │            │
└─────────────────┴──────────────┴────────────┴──────────────┴────────────┘
```

---

## Technology Stack Layers

```
┌─────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER                    │
│                    Streamlit Web UI                      │
└───────────────────────┬─────────────────────────────────┘
                        │
┌───────────────────────┴─────────────────────────────────┐
│                  APPLICATION LAYER                       │
│         LangGraph Multi-Agent Orchestration             │
│         • StateGraph workflow                           │
│         • Conditional routing                           │
│         • Agent coordination                            │
└───────────────────────┬─────────────────────────────────┘
                        │
┌───────────────────────┴─────────────────────────────────┐
│                    AGENT LAYER                          │
│         Specialized AI Agents                           │
│         • Learning Resource Agent                       │
│         • Resume Maker Agent                            │
│         • Interview Agent                               │
│         • Job Search Agent                              │
└───────────────────────┬─────────────────────────────────┘
                        │
┌───────────────────────┴─────────────────────────────────┐
│                   INTEGRATION LAYER                      │
│         LangChain Tools & Utilities                     │
│         • AgentExecutor                                 │
│         • ChatPromptTemplate                            │
│         • Message history management                    │
└───────────────────────┬─────────────────────────────────┘
                        │
┌───────────────────────┴─────────────────────────────────┐
│                   SERVICE LAYER                         │
│         External Services                               │
│         • Google Gemini AI API                          │
│         • DuckDuckGo Search API                         │
└───────────────────────┬─────────────────────────────────┘
                        │
┌───────────────────────┴─────────────────────────────────┐
│                    DATA LAYER                           │
│         • Markdown file outputs                         │
│         • ChromaDB (for RAG feature)                    │
│         • Environment variables (.env)                  │
└─────────────────────────────────────────────────────────┘
```

---

## Why LangGraph for This System?

### Traditional Approach Problems:
```
❌ Single AI model tries to handle everything
❌ No specialization
❌ Generic responses
❌ Hard to maintain and extend
```

### LangGraph Solution:
```
✅ State machine for intelligent routing
✅ Specialized agents for each domain
✅ Expert-level responses
✅ Modular and extensible
✅ Visual workflow representation
```

---

## File Organization

```
Project Root/
│
├── UI Layer
│   ├── main_final.py          ← Entry point
│   └── main.py                ← Original version
│
├── Agent System
│   └── agents/
│       ├── __init__.py
│       └── langgraph_agent.py ← Multi-agent logic
│
├── Supporting Modules
│   ├── scripts/               ← Video generation
│   └── tts/                   ← Text-to-speech
│
├── Data Storage
│   ├── chroma_db/             ← Vector database
│   ├── Agent_output/          ← AI agent outputs
│   └── output/                ← Generated videos
│
└── Configuration
    ├── .env                   ← API keys
    ├── requirements.txt       ← Dependencies
    ├── README.md              ← Full docs
    ├── QUICKSTART.md          ← Quick guide
    └── INSTALL.md             ← Installation
```

---

**This architecture enables intelligent, specialized, and scalable AI assistance! 🚀**
