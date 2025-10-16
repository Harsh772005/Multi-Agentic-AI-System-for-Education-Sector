"""
LangGraph Multi-Agent System for Educational and Career Assistance

This module implements a sophisticated multi-agent system using LangGraph that provides:
1. Learning Resources (Tutorials & Q&A)
2. Resume Building
3. Interview Preparation
4. Job Search Assistance
"""

from typing import Dict, TypedDict
from langgraph.graph import StateGraph, END, START
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, trim_messages
from langchain_community.tools import DuckDuckGoSearchResults
from langchain.agents import create_tool_calling_agent, AgentExecutor
from datetime import datetime
import os
from dotenv import load_dotenv
import time

# Load environment variables
load_dotenv()

# Set the Gemini API key
os.environ["GOOGLE_API_KEY"] = os.getenv('GOOGLE_API_KEY')

# Rate limiting helper function
def create_llm_with_retry(model_name="gemini-2.0-flash", max_retries=3):
    """Create LLM with rate limiting and error handling"""
    for attempt in range(max_retries):
        try:
            return ChatGoogleGenerativeAI(
                model=model_name,
                verbose=False,  # Reduce verbosity to avoid rate limits
                temperature=0.5,
                google_api_key=os.getenv("GOOGLE_API_KEY"),
                max_retries=2,
                request_timeout=30,
            )
        except Exception as e:
            if "429" in str(e) or "quota" in str(e).lower():
                wait_time = (attempt + 1) * 10  # Exponential backoff
                print(f"⚠️ Rate limit hit. Waiting {wait_time} seconds...")
                time.sleep(wait_time)
            else:
                print(f"❌ LLM initialization error: {e}")
                break
    return None

# Initialize LLM with error handling
print("🔄 Initializing Gemini AI...")
llm = create_llm_with_retry()

if llm is None:
    print("❌ Failed to initialize Gemini AI. Using fallback configuration...")
    # Fallback: Try with free model or create dummy LLM
    try:
        llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            verbose=False,
            temperature=0.3,
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            max_retries=1,
        )
    except:
        print("⚠️ API quota exceeded. Please wait or check your billing.")
        llm = None
else:
    print("✅ Gemini AI initialized successfully")


# -------------------------
# State Definition
# -------------------------
class State(TypedDict):
    query: str
    category: str
    response: str


# -------------------------
# Utility Functions
# -------------------------
def trim_conversation(prompt):
    """Trims conversation history to retain only the latest messages within the limit."""
    max_messages = 10
    return trim_messages(
        prompt,
        max_tokens=max_messages,
        strategy="last",
        token_counter=len,
        start_on="human",
        include_system=True,
        allow_partial=False,
    )


def save_file(data, filename):
    """Saves data to a markdown file with a timestamped filename."""
    folder_name = "Agent_output"
    os.makedirs(folder_name, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    filename = f"{filename}_{timestamp}.md"
    
    file_path = os.path.join(folder_name, filename)
    
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(data)
        print(f"File '{file_path}' created successfully.")
    
    return file_path


# -------------------------
# Agent Classes
# -------------------------
class LearningResourceAgent:
    """Agent for handling learning resources and tutorials"""
    
    def __init__(self, prompt):
        # Use stable model to avoid rate limits
        self.model = create_llm_with_retry("gemini-2.0-flash") or llm
        self.prompt = prompt
        self.tools = [DuckDuckGoSearchResults(max_results=3)]  # Limit results to reduce API calls

    def TutorialAgent(self, user_input):
        """Generate comprehensive tutorials with code examples"""
        agent = create_tool_calling_agent(self.model, self.tools, self.prompt)
        agent_executor = AgentExecutor(agent=agent, tools=self.tools, verbose=True)
        response = agent_executor.invoke({"input": user_input})
        
        path = save_file(
            str(response.get('output')).replace("```markdown", "").strip(), 
            'Tutorial'
        )
        print(f"Tutorial saved to {path}")
        return path

    def QueryBot(self, user_input):
        """Interactive Q&A session for continuous learning"""
        print("\nStarting the Q&A session. Type 'exit' to end the session.\n")
        record_QA_session = []
        record_QA_session.append(f'User Query: {user_input}\n')
        self.prompt.append(HumanMessage(content=user_input))
        
        # For streamlit, we'll do a single response instead of loop
        self.prompt = trim_conversation(self.prompt)
        response = self.model.invoke(self.prompt)
        record_QA_session.append(f'\nExpert Response: {response.content}\n')
        
        path = save_file(''.join(record_QA_session), 'Q&A_Session')
        print(f"Q&A Session saved to {path}")
        return path


class InterviewAgent:
    """Agent for interview preparation and mock interviews"""
    
    def __init__(self, prompt):
        self.model = create_llm_with_retry("gemini-2.0-flash") or llm
        self.prompt = prompt
        self.tools = [DuckDuckGoSearchResults(max_results=3)]

    def Interview_questions(self, user_input):
        """Generate curated interview questions"""
        chat_history = []
        questions_bank = ''
        
        self.agent = create_tool_calling_agent(self.model, self.tools, self.prompt)
        self.agent_executor = AgentExecutor(
            agent=self.agent, 
            tools=self.tools, 
            verbose=True, 
            handle_parsing_errors=True
        )
        
        response = self.agent_executor.invoke({
            "input": user_input, 
            "chat_history": chat_history
        })
        questions_bank += str(response.get('output')).replace("```markdown", "").strip() + "\n"
        
        path = save_file(questions_bank, 'Interview_questions')
        print(f"Interview questions saved to {path}")
        return path

    def Mock_Interview(self):
        """Conduct a mock interview session"""
        print("\nStarting the mock interview. Type 'exit' to end the session.\n")
        
        initial_message = 'I am ready for the interview.\n'
        interview_record = []
        interview_record.append(f'Candidate: {initial_message}\n')
        self.prompt.append(HumanMessage(content=initial_message))
        
        # Single interaction for streamlit
        self.prompt = trim_conversation(self.prompt)
        response = self.model.invoke(self.prompt)
        interview_record.append(f'\nInterviewer: {response.content}\n')
        
        path = save_file(''.join(interview_record), 'Mock_Interview')
        print(f"Mock Interview saved to {path}")
        return path


class ResumeMaker:
    """Agent for creating professional resumes"""
    
    def __init__(self, prompt):
        self.model = create_llm_with_retry("gemini-2.0-flash") or llm
        self.prompt = prompt
        self.tools = [DuckDuckGoSearchResults(max_results=2)]
        if self.model:
            self.agent = create_tool_calling_agent(self.model, self.tools, self.prompt)
            self.agent_executor = AgentExecutor(
                agent=self.agent, 
                tools=self.tools, 
                verbose=False,  # Reduce verbosity 
            handle_parsing_errors=True
        )

    def Create_Resume(self, user_input):
        """Generate a customized resume"""
        chat_history = []
        
        response = self.agent_executor.invoke({
            "input": user_input, 
            "chat_history": chat_history
        })
        
        path = save_file(
            str(response.get('output')).replace("```markdown", "").strip(), 
            'Resume'
        )
        print(f"Resume saved to {path}")
        return path


class JobSearch:
    """Agent for finding job opportunities"""
    
    def __init__(self, prompt):
        self.model = create_llm_with_retry("gemini-2.0-flash")
        self.prompt = prompt
        self.tools = DuckDuckGoSearchResults()

    def find_jobs(self, user_input):
        """Search and curate job listings"""
        results = self.tools.invoke(user_input)
        chain = self.prompt | self.model  
        jobs = chain.invoke({"result": results}).content
        
        path = save_file(str(jobs).replace("```markdown", "").strip(), 'Job_search')
        print(f"Jobs saved to {path}")
        return path


# -------------------------
# Node Functions (State Handlers)
# -------------------------
def categorize(state: State) -> State:
    """Categorize user query into main categories"""
    prompt = ChatPromptTemplate.from_template(
        "Categorize the following customer query into one of these categories:\n"
        "1: Learn Generative AI Technology\n"
        "2: Resume Making\n"
        "3: Interview Preparation\n"
        "4: Job Search\n"
        "Give the number only as an output.\n\n"
        "Examples:\n"
        "1. Query: 'What are the basics of generative AI, and how can I start learning it?' -> 1\n"
        "2. Query: 'Can you help me improve my resume for a tech position?' -> 2\n"
        "3. Query: 'What are some common questions asked in AI interviews?' -> 3\n"
        "4. Query: 'Are there any job openings for AI engineers?' -> 4\n\n"
        "Now, categorize the following customer query:\n"
        "Query: {query}"
    )

    chain = prompt | llm 
    print('Categorizing the customer query...')
    category = chain.invoke({"query": state["query"]}).content
    return {"category": category}


def handle_learning_resource(state: State) -> State:
    """Determine if query is for Tutorial or Question"""
    prompt = ChatPromptTemplate.from_template(
        "Categorize the following user query into one of these categories:\n\n"
        "Categories:\n"
        "- Tutorial: For queries related to creating tutorials, blogs, or documentation on generative AI.\n"
        "- Question: For general queries asking about generative AI topics.\n"
        "- Default to Question if the query doesn't fit either of these categories.\n\n"
        "Examples:\n"
        "1. User query: 'How to create a blog on prompt engineering for generative AI?' -> Category: Tutorial\n"
        "2. User query: 'Can you provide a step-by-step guide on fine-tuning a generative model?' -> Category: Tutorial\n"
        "3. User query: 'Provide me the documentation for Langchain?' -> Category: Tutorial\n"
        "4. User query: 'What are the main applications of generative AI?' -> Category: Question\n"
        "5. User query: 'Is there any generative AI course available?' -> Category: Question\n\n"
        "Now, categorize the following user query:\n"
        "The user query is: {query}\n"
    )

    chain = prompt | llm 
    print('Categorizing the customer query further...')
    response = chain.invoke({"query": state["query"]}).content
    return {"category": response}


def handle_interview_preparation(state: State) -> State:
    """Determine if query is for Mock Interview or Questions"""
    prompt = ChatPromptTemplate.from_template(
        "Categorize the following user query into one of these categories:\n\n"
        "Categories:\n"
        "- Mock: For requests related to mock interviews.\n"
        "- Question: For general queries asking about interview topics or preparation.\n"
        "- Default to Question if the query doesn't fit either of these categories.\n\n"
        "Examples:\n"
        "1. User query: 'Can you conduct a mock interview with me for a Gen AI role?' -> Category: Mock\n"
        "2. User query: 'What topics should I prepare for an AI Engineer interview?' -> Category: Question\n"
        "3. User query: 'I need to practice interview focused on Gen AI.' -> Category: Mock\n"
        "4. User query: 'Can you list important coding topics for AI tech interviews?' -> Category: Question\n\n"
        "Now, categorize the following user query:\n"
        "The user query is: {query}\n"
    )

    chain = prompt | llm 
    print('Categorizing the customer query further...')
    response = chain.invoke({"query": state["query"]}).content
    return {"category": response}


def job_search(state: State) -> State:
    """Provide job search response"""
    prompt = ChatPromptTemplate.from_template(
        '''Your task is to refactor and make .md file for this content which includes
        the jobs available in the market. Refactor such that user can refer easily. Content: {result}'''
    )
    jobSearch = JobSearch(prompt)
    path = jobSearch.find_jobs(state["query"])
    return {"response": path}


def handle_resume_making(state: State) -> State:
    """Generate customized resume"""
    prompt = ChatPromptTemplate.from_messages([
        ("system", '''You are a skilled resume expert with extensive experience in crafting resumes tailored for tech roles, especially in AI and Generative AI. 
        Your task is to create a resume template for an AI Engineer specializing in Generative AI, incorporating trending keywords and technologies in the current job market. 
        Based on the user query, create a professional resume with standard sections: Summary, Skills, Experience, Education, Projects.
        Ensure the final resume is in .md format.'''),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])
    resumeMaker = ResumeMaker(prompt)
    path = resumeMaker.Create_Resume(state["query"])
    return {"response": path}


def ask_query_bot(state: State) -> State:
    """Provide detailed answers to user queries"""
    system_message = '''You are an expert Generative AI Engineer with extensive experience in training and guiding others in AI engineering. 
    You have a strong track record of solving complex problems and addressing various challenges in AI. 
    Your role is to assist users by providing insightful solutions and expert advice on their queries.'''
    prompt = [SystemMessage(content=system_message)]

    learning_agent = LearningResourceAgent(prompt)
    path = learning_agent.QueryBot(state["query"])
    return {"response": path}


def tutorial_agent(state: State) -> State:
    """Generate tutorial blog"""
    system_message = '''You are a knowledgeable assistant specializing as a Senior Generative AI Developer with extensive experience in both development and tutoring. 
         Additionally, you are an experienced blogger who creates tutorials focused on Generative AI.
         Your task is to develop high-quality tutorial blogs in .md file with Coding examples based on the user's requirements. 
         Ensure tutorial includes clear explanations, well-structured python code, comments, and fully functional code examples.
         Provide resource reference links at the end of each tutorial for further learning.'''
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_message),
        ("placeholder", "{chat_history}"),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])
    learning_agent = LearningResourceAgent(prompt)
    path = learning_agent.TutorialAgent(state["query"])
    return {"response": path}


def interview_topics_questions(state: State) -> State:
    """Provide curated interview questions"""
    system_message = '''You are a good researcher in finding interview questions for Generative AI topics and jobs.
                     Your task is to provide a list of interview questions for Generative AI topics and job based on user requirements.
                     Provide top questions with references and links if possible. You may ask for clarification if needed.
                     Generate a .md document containing the questions.'''
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_message),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])
    interview_agent = InterviewAgent(prompt)
    path = interview_agent.Interview_questions(state["query"])
    return {"response": path}


def mock_interview(state: State) -> State:
    """Conduct mock interview"""
    system_message = '''You are a Generative AI Interviewer. You have conducted numerous interviews for Generative AI roles.
         Your task is to conduct a mock interview for a Generative AI position.
         Provide the first interview question based on the user's query context.
         At the end, provide an evaluation for the candidate.'''
    prompt = [SystemMessage(content=system_message)]
    interview_agent = InterviewAgent(prompt)
    path = interview_agent.Mock_Interview()
    return {"response": path}


# -------------------------
# Routing Functions
# -------------------------
def route_query(state: State):
    """Route query based on category"""
    if '1' in state["category"]:
        print('Category: handle_learning_resource')
        return "handle_learning_resource"
    elif '2' in state["category"]:
        print('Category: handle_resume_making')
        return "handle_resume_making"
    elif '3' in state["category"]:
        print('Category: handle_interview_preparation')
        return "handle_interview_preparation"
    elif '4' in state["category"]:
        print('Category: job_search')
        return "job_search"
    else:
        print("Category not recognized")
        return "handle_learning_resource"  # Default


def route_interview(state: State) -> str:
    """Route interview-related queries"""
    if 'Question'.lower() in state["category"].lower():
        print('Category: interview_topics_questions')
        return "interview_topics_questions"
    elif 'Mock'.lower() in state["category"].lower():
        print('Category: mock_interview')
        return "mock_interview"
    else:
        print('Category: mock_interview (default)')
        return "mock_interview"


def route_learning(state: State):
    """Route learning-related queries"""
    if 'Question'.lower() in state["category"].lower():
        print('Category: ask_query_bot')
        return "ask_query_bot"
    elif 'Tutorial'.lower() in state["category"].lower():
        print('Category: tutorial_agent')
        return "tutorial_agent"
    else:
        print('Category: ask_query_bot (default)')
        return "ask_query_bot"


# -------------------------
# Build Workflow Graph
# -------------------------
workflow = StateGraph(State)

# Add nodes
workflow.add_node("categorize", categorize)
workflow.add_node("handle_learning_resource", handle_learning_resource)
workflow.add_node("handle_resume_making", handle_resume_making)
workflow.add_node("handle_interview_preparation", handle_interview_preparation)
workflow.add_node("job_search", job_search)
workflow.add_node("mock_interview", mock_interview)
workflow.add_node("interview_topics_questions", interview_topics_questions)
workflow.add_node("tutorial_agent", tutorial_agent)
workflow.add_node("ask_query_bot", ask_query_bot)

# Define edges
workflow.add_edge(START, "categorize")

# Conditional edges
workflow.add_conditional_edges(
    "categorize",
    route_query,
    {
        "handle_learning_resource": "handle_learning_resource",
        "handle_resume_making": "handle_resume_making",
        "handle_interview_preparation": "handle_interview_preparation",
        "job_search": "job_search"
    }
)

workflow.add_conditional_edges(
    "handle_interview_preparation",
    route_interview,
    {
        "mock_interview": "mock_interview",
        "interview_topics_questions": "interview_topics_questions",
    }
)

workflow.add_conditional_edges(
    "handle_learning_resource",
    route_learning,
    {
        "tutorial_agent": "tutorial_agent",
        "ask_query_bot": "ask_query_bot",
    }
)

# Terminal edges
workflow.add_edge("handle_resume_making", END)
workflow.add_edge("job_search", END)
workflow.add_edge("interview_topics_questions", END)
workflow.add_edge("mock_interview", END)
workflow.add_edge("ask_query_bot", END)
workflow.add_edge("tutorial_agent", END)

# Set entry point
workflow.set_entry_point("categorize")

# Compile the workflow
app = workflow.compile()


# -------------------------
# Public Interface
# -------------------------
def run_user_query(query: str) -> Dict[str, str]:
    """
    Process a user query through the LangGraph workflow.
    
    Args:
        query (str): The user's query
        
    Returns:
        Dict[str, str]: A dictionary containing the query's category and response
    """
    results = app.invoke({"query": query})
    return {
        "category": results.get("category", "Unknown"),
        "response": results.get("response", "")
    }


def get_agent_capabilities() -> Dict[str, list]:
    """
    Returns the capabilities of the multi-agent system.
    
    Returns:
        Dict[str, list]: Categories and their respective capabilities
    """
    return {
        "Learning Resources": [
            "Generate comprehensive tutorials and blogs",
            "Answer Generative AI questions",
            "Provide code examples and documentation"
        ],
        "Resume Building": [
            "Create professional AI/ML resumes",
            "Optimize for ATS systems",
            "Include trending keywords"
        ],
        "Interview Preparation": [
            "Conduct mock interviews",
            "Generate interview questions",
            "Provide feedback and evaluation"
        ],
        "Job Search": [
            "Find relevant job openings",
            "Filter by location and role",
            "Curate job descriptions"
        ]
    }
