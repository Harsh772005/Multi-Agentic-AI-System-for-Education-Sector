## Enhanced Multi-Agent System with Improved UI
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

dotenv.load_dotenv()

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

# -------------------------
# Setup & Configuration
# -------------------------
st.set_page_config(
    page_title="Educational Assistant Pro",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced CSS with modern design
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    .stApp {
        font-family: 'Poppins', sans-serif;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        min-height: 100vh;
    }
    
    .main-header {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        padding: 2rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        text-align: center;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .main-title {
        background: linear-gradient(45deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 3rem;
        font-weight: 700;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    .subtitle {
        color: #555;
        font-size: 1.2rem;
        margin-top: 0.5rem;
        font-weight: 400;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 10px;
        backdrop-filter: blur(10px);
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(255, 255, 255, 0.2);
        border-radius: 10px;
        color: white;
        font-weight: 500;
        border: none;
        padding: 12px 24px;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: rgba(255, 255, 255, 0.9) !important;
        color: #667eea !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }
    
    .card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        padding: 2rem;
        border-radius: 20px;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
    }
    
    .upload-zone {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        border: 2px dashed rgba(255, 255, 255, 0.8);
        border-radius: 15px;
        padding: 2rem;
        text-align: center;
        color: white;
        margin: 1rem 0;
        transition: all 0.3s ease;
    }
    
    .upload-zone:hover {
        border-color: white;
        background: linear-gradient(135deg, #f5576c 0%, #f093fb 100%);
    }
    
    .metric-card {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin: 1rem 0;
        box-shadow: 0 4px 20px rgba(79, 172, 254, 0.3);
    }
    
    .metric-number {
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0;
    }
    
    .metric-label {
        font-size: 1rem;
        opacity: 0.9;
        margin: 0;
    }
    
    .chat-container {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .chat-input {
        background: rgba(255, 255, 255, 0.9) !important;
        border: 2px solid #e0e0e0 !important;
        border-radius: 15px !important;
        padding: 15px !important;
        font-size: 1rem !important;
        transition: all 0.3s ease !important;
    }
    
    .chat-input:focus {
        border-color: #667eea !important;
        box-shadow: 0 0 15px rgba(102, 126, 234, 0.3) !important;
    }
    
    .stButton > button {
        background: linear-gradient(45deg, #667eea, #764ba2);
        color: white;
        border: none;
        border-radius: 15px;
        padding: 12px 30px;
        font-weight: 500;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        width: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 25px rgba(102, 126, 234, 0.4);
        background: linear-gradient(45deg, #764ba2, #667eea);
    }
    
    .success-alert {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(17, 153, 142, 0.3);
    }
    
    .warning-alert {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(245, 87, 108, 0.3);
    }
    
    .progress-container {
        background: rgba(255, 255, 255, 0.9);
        padding: 2rem;
        border-radius: 15px;
        margin: 1rem 0;
        backdrop-filter: blur(10px);
    }
    
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #667eea, #764ba2);
        border-radius: 10px;
    }
    
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
        gap: 2rem;
        margin: 2rem 0;
    }
    
    .feature-card {
        background: rgba(255, 255, 255, 0.95);
        padding: 2rem;
        border-radius: 20px;
        text-align: center;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        transition: all 0.3s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.15);
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    
    .feature-title {
        font-size: 1.5rem;
        font-weight: 600;
        margin-bottom: 1rem;
        color: #333;
    }
    
    .feature-description {
        color: #666;
        line-height: 1.6;
    }
    
    .sidebar-content {
        background: rgba(255, 255, 255, 0.95);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        backdrop-filter: blur(10px);
    }
    
    .stSelectbox > div > div {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 10px;
        border: 2px solid #e0e0e0;
    }
    
    .stSelectbox > div > div:focus-within {
        border-color: #667eea;
        box-shadow: 0 0 10px rgba(102, 126, 234, 0.3);
    }
    
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        padding: 12px;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 10px rgba(102, 126, 234, 0.3);
    }
    
    .download-button {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        color: white;
        padding: 12px 24px;
        border-radius: 10px;
        border: none;
        font-weight: 500;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(17, 153, 142, 0.3);
    }
    
    .download-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 25px rgba(17, 153, 142, 0.4);
    }
    
    .video-settings {
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.9), rgba(255, 255, 255, 0.7));
        padding: 2rem;
        border-radius: 20px;
        margin: 1rem 0;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.3);
    }
    
    .section-header {
        font-size: 1.8rem;
        font-weight: 600;
        color: #333;
        margin-bottom: 1.5rem;
        text-align: center;
        position: relative;
    }
    
    .section-header::after {
        content: '';
        position: absolute;
        bottom: -10px;
        left: 50%;
        transform: translateX(-50%);
        width: 60px;
        height: 3px;
        background: linear-gradient(90deg, #667eea, #764ba2);
        border-radius: 2px;
    }
    
    .stNumberInput > div > div > input {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 10px;
        border: 2px solid #e0e0e0;
    }
    
    .stCheckbox > label {
        background: rgba(255, 255, 255, 0.8);
        padding: 10px;
        border-radius: 10px;
        border: 1px solid rgba(255, 255, 255, 0.3);
    }
    
    .result-container {
        background: rgba(255, 255, 255, 0.95);
        padding: 2rem;
        border-radius: 20px;
        margin: 2rem 0;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    }
    
    .answer-text {
        line-height: 1.8;
        font-size: 1.1rem;
        color: #333;
        background: rgba(255, 255, 255, 0.7);
        padding: 1.5rem;
        border-radius: 15px;
        border-left: 4px solid #667eea;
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
    with st.spinner("Loading embedding model..."):
        return SentenceTransformer("BAAI/bge-small-en-v1.5")

def embed_texts(texts):
    if not isinstance(texts, list):
        texts = [texts]
    embedder = load_embedder()
    return embedder.encode(texts, normalize_embeddings=True).tolist()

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

# Custom header
st.markdown("""
    <div class="main-header">
        <h1 class="main-title">🎓 Educational Assistant Pro</h1>
        <p class="subtitle">Your AI-Powered Learning Companion with Advanced Features</p>
    </div>
""", unsafe_allow_html=True)

# Create tabs with enhanced styling
tab1, tab2, tab3 = st.tabs(["📚 Smart Q&A System", "📝 Question Paper Creator", "🎥 Video Content Generator"])

# TAB 1: RAG Chatbot
with tab1:
    st.markdown('<div class="section-header">Intelligent Document Q&A System</div>', unsafe_allow_html=True)
    
    # Sidebar for document management
    with st.sidebar:
        st.markdown("""
            <div class="sidebar-content">
                <h2 style="text-align: center; color: #667eea;">📎 Document Hub</h2>
            </div>
        """, unsafe_allow_html=True)
        
        uploaded_files = st.file_uploader(
            "📁 Upload Your Documents",
            type=["txt", "pdf"], 
            accept_multiple_files=True,
            help="Support for PDF and TXT files"
        )
        
        # Enhanced metrics display
        doc_count = len(rag_collection.get()["ids"])
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-number">{doc_count}</div>
                <div class="metric-label">Documents Processed</div>
            </div>
        """, unsafe_allow_html=True)

    # Main chat interface
    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown('<div class="chat-container">', unsafe_allow_html=True)
        query = st.text_input(
            "🔍 Ask me anything about your documents:",
            key="rag_query",
            placeholder="Enter your question here...",
        )
        
        search_col1, search_col2 = st.columns([1, 4])
        with search_col1:
            if st.button("🚀 Search", key="rag_search"):
                if query:
                    with st.spinner("🔍 Searching through your documents..."):
                        results = search_similar(query, rag_collection)
                        contexts = "\n\n".join(results["documents"][0]) if results["documents"] else ""
                        response = generate_answer(query, contexts)
                        
                    st.markdown('<div class="result-container">', unsafe_allow_html=True)
                    st.markdown("### 💡 Answer:")
                    st.markdown(f'<div class="answer-text">{response}</div>', unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        if uploaded_files:
            st.markdown("### 📂 Processing Files")
            for file in uploaded_files:
                with st.spinner(f"🔄 Processing {file.name}..."):
                    try:
                        if file.type == "application/pdf":
                            text = extract_text_from_pdf(file)
                        else:
                            text = file.read().decode("utf-8")
                        add_document(text, file.name, rag_collection)
                        
                        st.markdown(f"""
                            <div class="success-alert">
                                ✅ Successfully processed <strong>{file.name}</strong>
                            </div>
                        """, unsafe_allow_html=True)
                    except Exception as e:
                        st.markdown(f"""
                            <div class="warning-alert">
                                ❌ Error processing {file.name}: {str(e)}
                            </div>
                        """, unsafe_allow_html=True)

# TAB 2: Question Paper Generator
with tab2:
    st.markdown('<div class="section-header">Advanced Question Paper Generator</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 📄 Content Source")
        input_type = st.radio(
            "Select Input Method",
            ["📁 PDF Upload", "🌐 URL Link"],
            help="Choose how you want to provide the content"
        )
        
        content = None
        if input_type == "📁 PDF Upload":
            pdf_file = st.file_uploader(
                "Upload Educational Content (PDF)",
                type=['pdf'],
                key="qp_pdf",
                help="Upload your chapter or study material"
            )
            if pdf_file:
                with st.spinner("📖 Extracting content from PDF..."):
                    content = extract_text_from_pdf(pdf_file)
                st.success("✅ PDF content loaded successfully!")
        else:
            url = st.text_input(
                "🔗 Enter Content URL",
                placeholder="https://example.com/chapter",
                help="Provide a link to educational content"
            )
            if url:
                try:
                    with st.spinner("🌐 Fetching content from URL..."):
                        content = fetch_url_content(url)
                    st.success("✅ URL content loaded successfully!")
                except Exception as e:
                    st.markdown(f"""
                        <div class="warning-alert">
                            ❌ Error fetching URL: {str(e)}
                        </div>
                    """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="video-settings">', unsafe_allow_html=True)
        st.markdown("### ⚙️ Paper Configuration")
        
        num_questions = st.number_input(
            "📊 Number of Questions",
            min_value=5,
            max_value=50,
            value=10,
            help="Total questions in the paper"
        )
        
        difficulty = st.select_slider(
            "📈 Difficulty Level",
            options=["Easy", "Medium", "Hard"],
            value="Medium",
            help="Set the complexity level"
        )
        
        question_types = st.multiselect(
            "📝 Question Types",
            options=["Multiple Choice", "Short Answer", "Long Answer", "True/False"],
            default=["Multiple Choice", "Short Answer"],
            help="Select question formats"
        )
        
        total_marks = st.number_input(
            "🎯 Total Marks",
            min_value=10,
            max_value=100,
            value=50,
            help="Overall marks for the paper"
        )
        st.markdown('</div>', unsafe_allow_html=True)

    # Generate button
    if st.button("🎯 Generate Question Paper", key="generate_qp"):
        if content:
            with st.spinner("🔧 Creating your question paper..."):
                question_paper = generate_question_paper(
                    content, num_questions, difficulty, question_types, total_marks
                )
                
            st.markdown('<div class="result-container">', unsafe_allow_html=True)
            st.markdown("### 📋 Generated Question Paper")
            st.markdown(question_paper)
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Enhanced download button
            st.download_button(
                label="📥 Download Question Paper",
                data=question_paper,
                file_name="question_paper.txt",
                mime="text/plain",
                help="Download the generated question paper"
            )
        else:
            st.markdown("""
                <div class="warning-alert">
                    ⚠️ Please provide content through PDF or URL first.
                </div>
            """, unsafe_allow_html=True)

# TAB 3: Video Generator
with tab3:
    st.markdown('<div class="section-header">AI-Powered Educational Video Creator</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 🎬 Content Planning")
        
        topic = st.text_input(
            "🎯 Main Topic",
            placeholder="e.g., Artificial Intelligence, Quantum Physics",
            help="Enter the primary subject for your video"
        )
        
        # Dynamic subpoints input with better UI
        st.markdown("### 📝 Key Points to Cover")
        num_points = st.number_input(
            "Number of key points",
            min_value=1,
            max_value=10,
            value=3,
            help="How many main points to cover"
        )
        
        subpoints = []
        for i in range(num_points):
            point = st.text_input(
                f"Key Point {i+1}",
                key=f"subpoint_{i}",
                placeholder=f"Enter key point {i+1}...",
                help=f"Describe the {i+1}th main concept"
            )
            if point:
                subpoints.append(point)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="video-settings">', unsafe_allow_html=True)
        st.markdown("### 🎨 Production Settings")
        
        output_quality = st.select_slider(
            "🎥 Video Quality",
            options=["Draft", "Standard", "High Quality"],
            value="Standard",
            help="Choose output resolution and quality"
        )
        
        should_generate_audio = st.checkbox(
            "🔊 Generate Audio Narration",
            value=True,
            help="Include AI-generated voice narration"
        )
        
        use_custom_images = st.checkbox(
            "🖼️ Use Custom Images",
            value=False,
            help="Upload your own images instead of auto-generated ones"
        )
        
        if use_custom_images:
            uploaded_images = st.file_uploader(
                "📸 Upload Images (one per key point)",
                type=['jpg', 'png', 'jpeg'],
                accept_multiple_files=True,
                help="Upload images in order of your key points"
            )
        st.markdown('</div>', unsafe_allow_html=True)

    # Generate video button
    if st.button("🎬 Create Educational Video", key="generate_video"):
        if topic and len(subpoints) > 0:
            try:
                # Progress tracking container
                st.markdown('<div class="progress-container">', unsafe_allow_html=True)
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                # Create output directory
                topic_dir = os.path.normpath(os.path.join("output", topic.lower().replace(" ", "_")))
                os.makedirs(os.path.join(topic_dir, "audio"), exist_ok=True)
                os.makedirs(os.path.join(topic_dir, "images"), exist_ok=True)
                
                # Generate narration scripts
                status_text.markdown("🎯 **Step 1/5:** Generating narration scripts...")
                progress_bar.progress(20)
                narrations = generate_narrations(topic, subpoints)
                
                # Generate audio if enabled
                if should_generate_audio:
                    status_text.markdown("🎙️ **Step 2/5:** Creating audio narrations...")
                    progress_bar.progress(40)
                    generate_audio(narrations, output_dir=os.path.join(topic_dir, "audio"))
                
                # Handle images
                status_text.markdown("🖼️ **Step 3/5:** Processing visual content...")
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
                status_text.markdown("🎬 **Step 4/5:** Creating video segments...")
                progress_bar.progress(80)
                video_paths = generate_all_videos(subpoints, topic_dir)
                
                status_text.markdown("🔄 **Step 5/5:** Finalizing your video...")
                progress_bar.progress(90)
                final_path = os.path.join(topic_dir, f"final_{topic.lower().replace(' ', '_')}_video.mp4")
                merge_videos(video_paths, final_path)
                
                progress_bar.progress(100)
                status_text.markdown("🎉 **Complete!** Your educational video is ready!")
                
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Success message and download
                st.markdown("""
                    <div class="success-alert">
                        🎊 <strong>Video Generated Successfully!</strong><br>
                        Your educational video has been created and is ready for download.
                    </div>
                """, unsafe_allow_html=True)
                
                # Download button
                if os.path.exists(final_path):
                    with open(final_path, 'rb') as f:
                        st.download_button(
                            label="📥 Download Your Video",
                            data=f,
                            file_name=f"{topic}_educational_video.mp4",
                            mime="video/mp4",
                            help="Download your completed educational video"
                        )
                else:
                    st.markdown("""
                        <div class="warning-alert">
                            ❌ Video file not found after generation. Please try again.
                        </div>
                    """, unsafe_allow_html=True)
                
            except Exception as e:
                st.markdown(f"""
                    <div class="warning-alert">
                        ❌ <strong>Error generating video:</strong> {str(e)}
                    </div>
                """, unsafe_allow_html=True)
                import traceback
                with st.expander("🔍 View Detailed Error"):
                    st.code(traceback.format_exc())
        else:
            st.markdown("""
                <div class="warning-alert">
                    ⚠️ Please enter a topic and at least one key point to generate your video.
                </div>
            """, unsafe_allow_html=True)

# Footer
st.markdown("""
    <div style="margin-top: 3rem; padding: 2rem; text-align: center; background: rgba(255, 255, 255, 0.1); border-radius: 20px; backdrop-filter: blur(10px);">
        <p style="color: rgba(255, 255, 255, 0.8); margin: 0;">
            🎓 <strong>Educational Assistant Pro</strong> - Powered by AI for Enhanced Learning Experience
        </p>
    </div>
""", unsafe_allow_html=True)