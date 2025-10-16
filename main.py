## faulty Multi agentic system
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

from huggingface_hub import login
login("HuggingfaceAPIKey")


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

model = SentenceTransformer("BAAI/bge-small-en-v1.5")

print("Final Model Load")

from huggingface_hub import HfApi

api = HfApi()
print(api.whoami())  # This should print your username if logged in


# -------------------------
# Setup & Configuration
# -------------------------
st.set_page_config(
    page_title="Educational Assistant",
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
st.title("🎓 Educational Assistant")

# Create tabs
# tab1, tab2 = st.tabs(["📚 RAG Chatbot", "📝 Question Paper Generator"])
tab1, tab2, tab3 = st.tabs(["📚 RAG Chatbot", "📝 Question Paper Generator", "🎥 Video Generator"])



# TAB 1: RAG Chatbot
with tab1:
    # ... (existing RAG chatbot code) ...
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
        
        should_generate_audio = st.checkbox("Generate Audio Narration", value=True)  # Renamed variable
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
                if should_generate_audio:  # Using renamed variable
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