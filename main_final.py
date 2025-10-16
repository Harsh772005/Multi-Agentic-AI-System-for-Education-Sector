## Enhanced Multi-Agentic System with LangGraph Integration
import os
import streamlit as st
import google.generativeai as genai
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings
import time
import textwrap
import dotenv
import PyPDF2
from io import BytesIO
import requests
from urllib.parse import urlparse

# Add these imports at the top
from scripts.generate_script_gemini import generate_narrations, generate_image_prompt
from tts.generate_audio_gtts import generate_audio
from scripts.image_search_google import fetch_and_store_images
from scripts.video_generator import generate_all_videos, merge_videos

# Import the new LangGraph agent system
from agents.langgraph_agent import run_user_query, get_agent_capabilities

dotenv.load_dotenv()

from huggingface_hub import login
login("HuggingFaceAPIKey")


# -------------------------
# Database Configuration
# -------------------------
try:
    # Create Chroma client with explicit tenant & database
    chroma_client = chromadb.PersistentClient(
        path="./chroma_db",
        tenant="default_tenant",
        database="default_database",
        settings=Settings(
            anonymized_telemetry=False,
            is_persistent=True
        )
    )

    # Ensure tenant + database exist (safe check for fresh runs)
    try:
        chroma_client.create_tenant("default_tenant")
    except Exception:
        pass  # already exists

    try:
        chroma_client.create_database("default_database")
    except Exception:
        pass  # already exists

    # Create collections for both RAG and Question Paper
    rag_collection = chroma_client.get_or_create_collection(
        name="document_store",
        metadata={"hnsw:space": "cosine"}
    )
    qp_collection = chroma_client.get_or_create_collection(
        name="question_papers",
        metadata={"hnsw:space": "cosine"}
    )

except Exception as e:
    st.error(f"Failed to initialize ChromaDB: {str(e)}")
    st.stop()


from sentence_transformers import SentenceTransformer
import torch
import os

# Fix for SentenceTransformer loading issue with meta tensors
def load_sentence_transformer_safe():
    """Safely load SentenceTransformer with proper meta tensor handling"""
    
    # List of models to try in order of preference
    models_to_try = [
        "sentence-transformers/all-MiniLM-L6-v2",  # Most stable
        "sentence-transformers/all-mpnet-base-v2", # Good alternative
        "paraphrase-MiniLM-L6-v2"  # Lightweight fallback
    ]
    
    for model_name in models_to_try:
        try:
            print(f"🔄 Trying to load {model_name}...")
            
            # Method 1: Force CPU and disable caching to avoid meta tensor issues
            model = SentenceTransformer(
                model_name, 
                device="cpu",
                cache_folder=None,  # Don't use cache
                trust_remote_code=False
            )
            
            # Test the model with a simple encoding
            test_embedding = model.encode(["test"], normalize_embeddings=True)
            print(f"✅ {model_name} loaded successfully on CPU")
            return model
            
        except Exception as e:
            print(f"⚠️ {model_name} failed: {str(e)[:100]}...")
            continue
    
    # If all models fail, create a dummy encoder
    print("❌ All SentenceTransformer models failed, using dummy encoder")
    
    class DummyEncoder:
        def encode(self, texts, normalize_embeddings=True, **kwargs):
            import numpy as np
            if isinstance(texts, str):
                texts = [texts]
            # Return consistent dummy embeddings
            return np.random.RandomState(42).rand(len(texts), 384)
        
        def get_sentence_embedding_dimension(self):
            return 384
    
    return DummyEncoder()

# Load the model once at startup
try:
    model = load_sentence_transformer_safe()
    print("✅ Sentence embedding model initialized")
except Exception as e:
    print(f"❌ Critical error loading sentence transformer: {e}")
    model = None

print("Final Model Load")

from huggingface_hub import HfApi

try:
    api = HfApi()
    print(api.whoami())  # This should print your username if logged in
except Exception as e:
    print(f"⚠️ HuggingFace API connection issue: {e}")


# -------------------------
# Setup & Configuration
# -------------------------
st.set_page_config(
    page_title="Educational Assistant with AI Agents",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced CSS
st.markdown("""
    <style>
    .stApp {
        max-width: 1200px;
        margin: 0 auto;
    }
    .upload-section {
        padding: 20px;
        border-radius: 10px;
        background-color: #f0f2f6;
    }
    .chat-message {
        padding: 15px;
        border-radius: 10px;
        margin-bottom: 10px;
    }
    .question-paper {
        padding: 20px;
        border: 1px solid #ddd;
        border-radius: 5px;
    }
    .agent-card {
        padding: 15px;
        border-radius: 8px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# API Configuration
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    st.error("❌ Please set GOOGLE_API_KEY in your environment")
    st.stop()

genai.configure(api_key=GOOGLE_API_KEY)

# -------------------------
# Helper Functions
# -------------------------
@st.cache_resource
def load_embedder():
    """Return the pre-loaded global model or create a simple fallback"""
    global model
    if model is not None:
        return model
    
    # If global model failed, create a simple fallback
    print("🔄 Creating fallback embedder...")
    
    class SimpleEmbedder:
        def __init__(self):
            self.dimension = 384
            
        def encode(self, texts, normalize_embeddings=True, **kwargs):
            import numpy as np
            if isinstance(texts, str):
                texts = [texts]
            # Create consistent embeddings based on text hash
            embeddings = []
            for text in texts:
                # Simple hash-based embedding for consistency
                text_hash = hash(text.lower()) % (2**31)  # Ensure positive
                np.random.seed(text_hash)  # Consistent embeddings for same text
                embedding = np.random.rand(self.dimension)
                if normalize_embeddings:
                    embedding = embedding / np.linalg.norm(embedding)
                embeddings.append(embedding)
            return np.array(embeddings)
    
    return SimpleEmbedder()

def embed_texts(texts):
    """Safely embed texts using the loaded model"""
    if not isinstance(texts, list):
        texts = [texts]
    
    try:
        embedder = load_embedder()
        embeddings = embedder.encode(texts, normalize_embeddings=True)
        
        # Ensure we return a list format
        if hasattr(embeddings, 'tolist'):
            return embeddings.tolist()
        else:
            return embeddings
            
    except Exception as e:
        print(f"⚠️ Embedding failed, using fallback: {e}")
        # Simple fallback embedding based on text length and content
        import numpy as np
        fallback_embeddings = []
        
        for text in texts:
            # Create a simple but consistent embedding
            text_features = [
                len(text),  # Length
                len(text.split()),  # Word count
                hash(text.lower()[:100]) % 1000,  # Text hash (limited)
                text.count(' '),  # Space count
            ]
            
            # Pad/trim to 384 dimensions
            embedding = np.zeros(384)
            for i, feature in enumerate(text_features):
                if i < 384:
                    embedding[i] = feature / 1000.0  # Normalize
            
            # Add some pseudo-random elements based on text
            np.random.seed(hash(text) % (2**31))
            embedding[4:] = np.random.rand(380) * 0.1  # Small random values
            
            # Normalize
            embedding = embedding / (np.linalg.norm(embedding) + 1e-8)
            fallback_embeddings.append(embedding.tolist())
        
        return fallback_embeddings

def chunk_text(text, chunk_size=1000):
    return textwrap.wrap(text, chunk_size, break_long_words=False)

def add_document(text, doc_id, collection):
    chunks = chunk_text(text)
    for i, chunk in enumerate(chunks):
        chunk_id = f"{doc_id}_chunk_{i}"
        collection.add(
            documents=[chunk],
            embeddings=embed_texts([chunk]),
            ids=[chunk_id]
        )
    return len(chunks)

def search_similar(query, collection, top_k=3):
    query_embedding = embed_texts([query])
    return collection.query(
        query_embeddings=query_embedding,
        n_results=top_k
    )

def extract_text_from_pdf(pdf_file):
    pdf_reader = PyPDF2.PdfReader(BytesIO(pdf_file.read()))
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

def fetch_url_content(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.text

def generate_answer(query, contexts):
    prompt = f"""
    You are a helpful and knowledgeable assistant. Based on the provided context, 
    answer the question thoroughly and accurately. If you're unsure or the information 
    is not in the context, please say "I don't have enough information to answer that question."

    Context:
    {contexts}

    Question: {query}
    Answer:
    """
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content(prompt)
    return response.text

def generate_question_paper(content, num_questions, difficulty, question_types, total_marks):
    prompt = f"""
    Generate a question paper based on the following parameters:
    - Content: {content[:3000]}...
    - Number of questions: {num_questions}
    - Difficulty level: {difficulty}
    - Question types: {', '.join(question_types)}
    - Total marks: {total_marks}

    Format:
    - Each question should start with Q1, Q2, etc.
    - Include marks in brackets [5]
    - For multiple choice questions, include 4 options (a, b, c, d)
    """
    model = genai.GenerativeModel("gemini-pro")
    response = model.generate_content(prompt)
    return response.text

# -------------------------
# Main UI
# -------------------------
st.title("🎓 Advanced Educational Assistant with AI Agents")

# Create tabs with new AI Agent tab
tab1, tab2, tab3, tab4 = st.tabs([
    "📚 RAG Chatbot", 
    "📝 Question Paper Generator", 
    "🎥 Video Generator",
    "🤖 AI Career Assistant"
])



# TAB 1: RAG Chatbot
with tab1:
    st.subheader("Document Q&A System")
    
    # Sidebar for document management
    with st.sidebar:
        st.header("📎 Document Management")
        st.markdown("---")
        
        uploaded_files = st.file_uploader(
            "Upload Documents",
            type=["txt", "pdf"], 
            accept_multiple_files=True
        )
        
        st.metric("Total Documents", len(rag_collection.get()["ids"]))

    # Chat interface
    col1, col2 = st.columns([2, 1])

    with col1:
        query = st.text_input("Ask your question:", key="rag_query")
        if st.button("🔍 Search", key="rag_search"):
            if query:
                results = search_similar(query, rag_collection)
                contexts = "\n\n".join(results["documents"][0]) if results["documents"] else ""
                response = generate_answer(query, contexts)
                st.write("Answer:", response)

    with col2:
        if uploaded_files:
            for file in uploaded_files:
                with st.spinner(f"Processing {file.name}..."):
                    if file.type == "application/pdf":
                        text = extract_text_from_pdf(file)
                    else:
                        text = file.read().decode("utf-8")
                    add_document(text, file.name, rag_collection)
                    st.success(f"✅ Processed {file.name}")

# TAB 2: Question Paper Generator
with tab2:
    st.subheader("Question Paper Generator")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        input_type = st.radio("Select Input Type", ["PDF Upload", "URL"])
        
        if input_type == "PDF Upload":
            pdf_file = st.file_uploader("Upload Chapter PDF", type=['pdf'], key="qp_pdf")
            if pdf_file:
                content = extract_text_from_pdf(pdf_file)
        else:
            url = st.text_input("Enter Chapter URL")
            if url:
                try:
                    content = fetch_url_content(url)
                except Exception as e:
                    st.error(f"Error fetching URL: {str(e)}")
                    content = None

    with col2:
        num_questions = st.number_input("Number of Questions", 5, 50, 10)
        difficulty = st.select_slider("Difficulty", ["Easy", "Medium", "Hard"])
        question_types = st.multiselect(
            "Question Types",
            ["Multiple Choice", "Short Answer", "Long Answer"],
            ["Multiple Choice"]
        )
        total_marks = st.number_input("Total Marks", 10, 100, 50)

    if st.button("Generate Question Paper"):
        if 'content' in locals() and content:
            with st.spinner("Generating question paper..."):
                question_paper = generate_question_paper(
                    content, num_questions, difficulty, question_types, total_marks
                )
                st.markdown("### Generated Question Paper")
                st.markdown(question_paper)
                
                # Download button
                st.download_button(
                    "Download Question Paper",
                    question_paper,
                    file_name="question_paper.txt",
                    mime="text/plain"
                )
        else:
            st.warning("Please provide content through PDF or URL first.")




# TAB 3: Video Generator
with tab3:
    st.subheader("Educational Video Generator")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        topic = st.text_input("Enter Main Topic", placeholder="e.g., Artificial Intelligence")
        
        # Dynamic subpoints input
        st.subheader("Subpoints")
        num_points = st.number_input("Number of subpoints", 1, 10, 3)
        subpoints = []
        for i in range(num_points):
            point = st.text_input(f"Subpoint {i+1}", key=f"subpoint_{i}")
            if point:
                subpoints.append(point)
    
    with col2:
        st.markdown("### Output Settings")
        output_quality = st.select_slider(
            "Video Quality",
            options=["Draft", "Standard", "High Quality"],
            value="Standard"
        )
        
        should_generate_audio = st.checkbox("Generate Audio Narration", value=True)
        use_custom_images = st.checkbox("Use Custom Images", value=False)
        
        if use_custom_images:
            uploaded_images = st.file_uploader(
                "Upload Images (one per subpoint)",
                type=['jpg', 'png', 'jpeg'],
                accept_multiple_files=True
            )

    if st.button("🎬 Generate Video", key="generate_video"):
        if topic and len(subpoints) > 0:
            try:
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                # Create output directory
                topic_dir = os.path.normpath(os.path.join("output", topic.lower().replace(" ", "_")))
                os.makedirs(os.path.join(topic_dir, "audio"), exist_ok=True)
                os.makedirs(os.path.join(topic_dir, "images"), exist_ok=True)
                
                # Generate narration scripts
                status_text.text("Generating narration scripts...")
                progress_bar.progress(20)
                narrations = generate_narrations(topic, subpoints)
                
                # Generate audio if enabled
                if should_generate_audio:
                    status_text.text("Generating audio narrations...")
                    progress_bar.progress(40)
                    generate_audio(narrations, output_dir=os.path.join(topic_dir, "audio"))
                
                # Handle images
                status_text.text("Processing images...")
                progress_bar.progress(60)
                for i, point in enumerate(subpoints, start=1):
                    prompt = generate_image_prompt(topic, point)
                    fetch_and_store_images(
                        query=prompt,
                        topic=topic,
                        subpoint_index=i,
                        num_images=1,
                        output_base_dir=os.path.join(topic_dir, "images")
                    )
                
                # Generate and merge videos
                status_text.text("Creating video clips...")
                progress_bar.progress(80)
                video_paths = generate_all_videos(subpoints, topic_dir)
                
                status_text.text("Merging video clips...")
                progress_bar.progress(90)
                final_path = os.path.join(topic_dir, f"final_{topic.lower().replace(' ', '_')}_video.mp4")
                merge_videos(video_paths, final_path)
                
                progress_bar.progress(100)
                status_text.text("✅ Video generation complete!")
                
                # Show download button
                if os.path.exists(final_path):
                    with open(final_path, 'rb') as f:
                        st.download_button(
                            label="Download Video",
                            data=f,
                            file_name=f"{topic}_educational_video.mp4",
                            mime="video/mp4"
                        )
                else:
                    st.error("Video file not found after generation")
                
            except Exception as e:
                st.error(f"Error generating video: {str(e)}")
                import traceback
                st.error(f"Detailed error: {traceback.format_exc()}")
        else:
            st.warning("Please enter a topic and at least one subpoint.")


# TAB 4: AI Career Assistant (NEW LANGGRAPH AGENT)
with tab4:
    st.subheader("🤖 AI-Powered Career Assistant")
    
    st.markdown("""
    <div class="agent-card">
        <h3>🎯 What can this AI Agent do?</h3>
        <p>This intelligent multi-agent system helps you with:</p>
        <ul>
            <li>📚 Learning Generative AI Technology (Tutorials & Q&A)</li>
            <li>📄 Resume Making for Tech Roles</li>
            <li>💼 Interview Preparation (Mock Interviews & Questions)</li>
            <li>🔍 Job Search Assistance</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Display agent capabilities
    st.markdown("---")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 📖 Learning Resources
        - **Tutorial Agent**: Generate comprehensive tutorials, blogs, and documentation
        - **Query Bot**: Get expert answers to your Generative AI questions
        - Real-time web search integration
        """)
        
        st.markdown("""
        ### 💼 Interview Prep
        - **Mock Interview**: Practice with AI interviewer
        - **Question Bank**: Get curated interview questions
        - Performance evaluation and feedback
        """)
    
    with col2:
        st.markdown("""
        ### 📄 Resume Building
        - AI-powered resume generation
        - Tailored for AI/ML tech roles
        - Industry-standard formatting
        - Keyword optimization
        """)
        
        st.markdown("""
        ### 🔍 Job Search
        - Find relevant job openings
        - Location-based search
        - Role-specific filtering
        - Market insights
        """)
    
    st.markdown("---")
    
    # User interaction area
    st.markdown("### 💬 Start Your Journey")
    
    user_query = st.text_area(
        "What would you like help with today?",
        placeholder="Examples:\n- Create a tutorial on LangChain\n- Help me prepare for an AI interview\n- Build my resume for GenAI engineer role\n- Find AI jobs in California",
        height=120
    )
    
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        process_query = st.button("🚀 Process Query", use_container_width=True)
    
    with col2:
        clear_output = st.button("🗑️ Clear", use_container_width=True)
    
    if clear_output:
        st.rerun()
    
    if process_query and user_query:
        with st.spinner("🤖 AI Agent is processing your request..."):
            try:
                # Run the LangGraph agent
                result = run_user_query(user_query)
                
                st.success("✅ Agent completed the task!")
                
                # Display category
                st.markdown(f"**Identified Category:** {result['category']}")
                
                # Display response
                st.markdown("### 📄 Output")
                
                # Check if response is a file path
                if result['response'] and os.path.exists(result['response']):
                    with open(result['response'], 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    st.markdown(content)
                    
                    # Download button
                    st.download_button(
                        label="📥 Download Output",
                        data=content,
                        file_name=os.path.basename(result['response']),
                        mime="text/markdown"
                    )
                else:
                    st.info("No output file generated. The agent may be waiting for interactive input.")
                    st.write(result['response'])
                    
            except Exception as e:
                st.error(f"Error processing query: {str(e)}")
                import traceback
                st.error(f"Details: {traceback.format_exc()}")
    
    elif process_query and not user_query:
        st.warning("⚠️ Please enter a query to process.")
    
    # Agent workflow visualization section
    with st.expander("🔍 View Agent Workflow Architecture"):
        st.markdown("""
        ### How the Multi-Agent System Works
        
        The system uses **LangGraph** to orchestrate multiple specialized agents:
        
        1. **Categorization Node**: Analyzes your query and routes it to the appropriate agent
        2. **Learning Resource Agent**: Handles tutorials and educational content
        3. **Resume Maker Agent**: Creates professional resumes
        4. **Interview Agent**: Conducts mock interviews and provides questions
        5. **Job Search Agent**: Searches and curates job listings
        
        Each agent is powered by:
        - Google Gemini AI (gemini-2.5-pro/flash)
        - DuckDuckGo Search for real-time information
        - Conversation history management
        - Markdown output generation
        """)
        
        st.info("💡 The agents work together in a state machine, ensuring your query is handled by the most qualified specialist.")



# Add this CSS to improve the UI
st.markdown("""
<style>
.stButton > button {
    width: 100%;
    margin-top: 1rem;
}
.stProgress > div > div > div {
    background-color: #00cc00;
}
.success-message {
    padding: 1rem;
    border-radius: 0.5rem;
    background-color: #dcffe4;
    border: 1px solid #00cc00;
}
</style>
""", unsafe_allow_html=True)
