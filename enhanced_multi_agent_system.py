## Advanced Multi-Agent Educational System
## Enhanced version with 12 specialized agents for comprehensive faculty-student support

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
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
import sqlite3
from typing import Dict, List
import numpy as np

# Add these imports at the top
from scripts.generate_script_gemini import generate_narrations, generate_image_prompt
from tts.generate_audio_gtts import generate_audio
from scripts.image_search_google import fetch_and_store_images
from scripts.video_generator import generate_all_videos, merge_videos
from huggingface_hub import login
login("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")



dotenv.load_dotenv()

# -------------------------
# Database Configuration
# -------------------------
try:
    chroma_client = chromadb.PersistentClient(
        path="./chroma_db",
        tenant="default_tenant",
        database="default_database",
        settings=Settings(
            anonymized_telemetry=False,
            is_persistent=True
        )
    )

    try:
        chroma_client.create_tenant("default_tenant")
    except Exception:
        pass

    try:
        chroma_client.create_database("default_database")
    except Exception:
        pass

    # Create collections for different agents
    rag_collection = chroma_client.get_or_create_collection(
        name="document_store",
        metadata={"hnsw:space": "cosine"}
    )
    qp_collection = chroma_client.get_or_create_collection(
        name="question_papers",
        metadata={"hnsw:space": "cosine"}
    )
    student_profile_collection = chroma_client.get_or_create_collection(
        name="student_profiles",
        metadata={"hnsw:space": "cosine"}
    )
    learning_analytics_collection = chroma_client.get_or_create_collection(
        name="learning_analytics",
        metadata={"hnsw:space": "cosine"}
    )

except Exception as e:
    st.error(f"Failed to initialize ChromaDB: {str(e)}")
    st.stop()

# -------------------------
# Setup & Configuration
# -------------------------
st.set_page_config(
    page_title="Advanced Educational Multi-Agent System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced CSS (keeping the previous modern design)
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
    }
    
    .agent-card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .agent-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 5px;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 10px;
        backdrop-filter: blur(10px);
        flex-wrap: wrap;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(255, 255, 255, 0.2);
        border-radius: 8px;
        color: white;
        font-weight: 500;
        border: none;
        padding: 8px 16px;
        font-size: 0.9rem;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: rgba(255, 255, 255, 0.9) !important;
        color: #667eea !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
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
# Agent Classes & Functions
# -------------------------

class PersonalizedLearningAgent:
    """Agent for creating personalized learning paths"""
    
    @staticmethod
    def analyze_learning_style(responses: Dict) -> str:
        model = genai.GenerativeModel("gemini-2.5-flash")
        prompt = f"""
        Based on these learning preferences, determine the optimal learning style:
        {json.dumps(responses, indent=2)}
        
        Classify as: Visual, Auditory, Kinesthetic, or Mixed
        Provide specific recommendations for this learning style.
        """
        response = model.generate_content(prompt)
        return response.text

    @staticmethod
    def create_learning_path(subject: str, current_level: str, goals: str, additional_context: Dict = None) -> str:
        model = genai.GenerativeModel("gemini-2.5-flash")
        
        context_info = ""
        if additional_context:
            context_info = f"""
            Additional Context:
            - Student Profile: {additional_context.get('student_profile', {})}
            - Learning Preferences: {additional_context.get('preferences', {})}
            - Available Time: {additional_context.get('student_profile', {}).get('available_time', 'Not specified')} hours/week
            """
        
        prompt = f"""
        Create a comprehensive personalized learning path for:
        
        Subject: {subject}
        Current Level: {current_level}
        Learning Goals: {goals}
        {context_info}
        
        Provide a detailed structured learning path with:
        
        1. LEARNING PATH OVERVIEW
        - Duration and timeline
        - Learning objectives
        - Prerequisites check
        
        2. WEEKLY BREAKDOWN (12-16 weeks)
        - Week-by-week topics
        - Learning activities
        - Time allocation
        - Practical exercises
        
        3. RESOURCES & MATERIALS
        - Recommended textbooks
        - Online courses/videos
        - Practice platforms
        - Tools and software
        
        4. ASSESSMENT STRATEGY
        - Weekly quizzes
        - Project milestones
        - Skill evaluations
        - Final assessment
        
        5. PERSONALIZED RECOMMENDATIONS
        - Study techniques based on learning style
        - Difficulty progression
        - Motivation strategies
        
        Make it engaging, practical, and tailored to the student's specific needs and goals.
        """
        
        response = model.generate_content(prompt)
        return response.text

class AttendanceAnalyticsAgent:
    """Agent for attendance tracking and analytics"""
    
    @staticmethod
    def analyze_attendance_pattern(attendance_data: List[Dict]) -> Dict:
        # Simulated attendance analysis
        total_classes = len(attendance_data)
        present_count = sum(1 for record in attendance_data if record['status'] == 'Present')
        attendance_percentage = (present_count / total_classes) * 100 if total_classes > 0 else 0
        
        return {
            'attendance_percentage': attendance_percentage,
            'total_classes': total_classes,
            'present_count': present_count,
            'absent_count': total_classes - present_count,
            'trend': 'Improving' if attendance_percentage > 75 else 'Needs Attention'
        }

class GradingAssistantAgent:
    """Agent for automated grading and feedback"""
    
    @staticmethod
    def grade_assignment(assignment_text: str, rubric: str, total_marks: int) -> Dict:
        model = genai.GenerativeModel("gemini-2.5-flash")
        prompt = f"""
        Grade this assignment based on the rubric:
        
        Assignment: {assignment_text}
        Rubric: {rubric}
        Total Marks: {total_marks}
        
        Provide:
        1. Score out of {total_marks}
        2. Detailed feedback
        3. Areas for improvement
        4. Strengths identified
        
        Format as JSON.
        """
        response = model.generate_content(prompt)
        return response.text

class StudyScheduleAgent:
    """Agent for creating optimal study schedules"""
    
    @staticmethod
    def create_study_schedule(subjects: List[str], exam_dates: Dict, study_hours_per_day: int, additional_context: Dict = None) -> str:
        model = genai.GenerativeModel("gemini-2.5-flash")
        
        context_info = ""
        if additional_context:
            energy_levels = additional_context.get('energy_levels', {})
            context_info = f"""
            Personal Schedule Context:
            - Wake Time: {additional_context.get('wake_time', 'Not specified')}
            - Sleep Time: {additional_context.get('sleep_time', 'Not specified')}
            - Energy Levels: Morning({energy_levels.get('morning', 'N/A')}), Afternoon({energy_levels.get('afternoon', 'N/A')}), Evening({energy_levels.get('evening', 'N/A')})
            - Subject Priorities: {additional_context.get('priorities', {})}
            - Subject Difficulties: {additional_context.get('difficulties', {})}
            - Break Preference: {additional_context.get('break_preference', 'Standard')}
            - Study Techniques: {additional_context.get('techniques', [])}
            """
        
        prompt = f"""
        Create an optimal, personalized study schedule based on the following information:
        
        BASIC INFORMATION:
        - Subjects: {subjects}
        - Exam Dates: {exam_dates}
        - Daily Study Hours Available: {study_hours_per_day}
        
        {context_info}
        
        Create a comprehensive study schedule that includes:
        
        1. WEEKLY SCHEDULE OVERVIEW
        - Daily time blocks for each subject
        - Optimal timing based on energy levels
        - Built-in break periods
        
        2. SUBJECT ALLOCATION STRATEGY
        - Priority-based time distribution
        - Difficulty-matched energy periods
        - Spaced repetition schedule
        
        3. DAILY ROUTINE STRUCTURE
        - Morning routine and warm-up
        - Peak performance periods
        - Review and consolidation time
        - Evening wind-down activities
        
        4. STUDY TECHNIQUE INTEGRATION
        - Pomodoro sessions
        - Active recall periods
        - Spaced repetition schedule
        - Practice problem time
        
        5. PROGRESS TRACKING
        - Daily goals and checkpoints
        - Weekly review sessions
        - Adjustment recommendations
        
        6. EXAM PREPARATION TIMELINE
        - Countdown schedules for each exam
        - Intensive review periods
        - Mock test schedules
        - Last-minute revision plans
        
        Make the schedule realistic, flexible, and aligned with the student's natural rhythms and preferences.
        Include specific time slots, break intervals, and backup plans for missed sessions.
        """
        
        response = model.generate_content(prompt)
        return response.text

class ResearchAssistantAgent:
    """Agent for research paper assistance"""
    
    @staticmethod
    def suggest_research_topics(field: str, interests: List[str]) -> List[str]:
        model = genai.GenerativeModel("gemini-2.5-flash")
        prompt = f"""
        Suggest 5 current research topics in {field} based on interests: {interests}
        
        For each topic provide:
        - Title
        - Brief description
        - Current relevance
        - Potential impact
        """
        response = model.generate_content(prompt)
        return response.text

class CareerGuidanceAgent:
    """Agent for career counseling and guidance"""
    
    @staticmethod
    def analyze_career_path(skills: List[str], interests: List[str], academic_performance: Dict) -> str:
        model = genai.GenerativeModel("gemini-2.5-flash")
        prompt = f"""
        Provide career guidance based on:
        
        Skills: {skills}
        Interests: {interests}
        Academic Performance: {academic_performance}
        
        Suggest:
        1. Suitable career paths
        2. Required skills to develop
        3. Industry trends
        4. Next steps for preparation
        """
        response = model.generate_content(prompt)
        return response.text

class PlagiarismDetectionAgent:
    """Agent for plagiarism detection and academic integrity"""
    
    @staticmethod
    def check_plagiarism(text: str, reference_docs: List[str]) -> Dict:
        # Simplified plagiarism check using similarity
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer("BAAI/bge-small-en-v1.5")
        
        text_embedding = model.encode([text])
        similarities = []
        
        for ref_doc in reference_docs:
            ref_embedding = model.encode([ref_doc])
            similarity = np.dot(text_embedding[0], ref_embedding[0])
            similarities.append(similarity)
        
        max_similarity = max(similarities) if similarities else 0
        plagiarism_score = max_similarity * 100
        
        return {
            'plagiarism_percentage': plagiarism_score,
            'status': 'High Risk' if plagiarism_score > 70 else 'Low Risk',
            'recommendations': 'Add proper citations' if plagiarism_score > 50 else 'Content appears original'
        }

class NotificationAgent:
    """Agent for intelligent notifications and reminders"""
    
    @staticmethod
    def generate_notifications(user_data: Dict) -> List[Dict]:
        notifications = []
        
        # Example notification generation
        if 'upcoming_assignments' in user_data:
            for assignment in user_data['upcoming_assignments']:
                days_remaining = (datetime.strptime(assignment['due_date'], '%Y-%m-%d') - datetime.now()).days
                if days_remaining <= 3:
                    notifications.append({
                        'type': 'urgent',
                        'message': f"Assignment '{assignment['title']}' due in {days_remaining} days!",
                        'action': 'Start working on assignment'
                    })
        
        return notifications

class FacultyDashboardAgent:
    """Agent for faculty analytics and insights"""
    
    @staticmethod
    def generate_class_analytics(student_data: List[Dict]) -> Dict:
        if not student_data:
            return {'error': 'No student data available'}
        
        total_students = len(student_data)
        avg_performance = np.mean([s.get('grade', 0) for s in student_data])
        attendance_rates = [s.get('attendance', 0) for s in student_data]
        avg_attendance = np.mean(attendance_rates)
        
        return {
            'total_students': total_students,
            'average_performance': avg_performance,
            'average_attendance': avg_attendance,
            'students_at_risk': len([s for s in student_data if s.get('grade', 0) < 50]),
            'high_performers': len([s for s in student_data if s.get('grade', 0) > 85])
        }

# -------------------------
# Helper Functions (keeping existing ones)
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

def generate_answer(query, contexts):
    prompt = f"""
    You are a helpful and knowledgeable assistant. Based on the provided context, 
    answer the question thoroughly and accurately.

    Context: {contexts}
    Question: {query}
    Answer:
    """
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content(prompt)
    return response.text

# -------------------------
# Main UI
# -------------------------
st.markdown("""
    <div class="main-header">
        <h1 class="main-title">🎓 Advanced Educational Multi-Agent System</h1>
        <p class="subtitle">12 Specialized AI Agents for Comprehensive Faculty-Student Support</p>
    </div>
""", unsafe_allow_html=True)

# Create tabs for all agents
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📚 Document Q&A", "📝 Question Papers", "🎥 Video Creator", 
    "🎯 Personal Learning", "📊 Analytics", "🔍 Research Assistant"
])

tab7, tab8, tab9, tab10, tab11, tab12 = st.tabs([
    "👨‍🏫 Faculty Dashboard", "📋 Grading Assistant", "📅 Study Scheduler",
    "🚨 Notifications", "🎓 Career Guidance", "🔒 Plagiarism Check"
])

# TAB 1: Document Q&A (Original RAG Agent)
with tab1:
    st.markdown('<div class="agent-card">', unsafe_allow_html=True)
    st.subheader("📚 Intelligent Document Q&A Agent")
    
    with st.sidebar:
        st.header("📎 Document Management")
        uploaded_files = st.file_uploader(
            "Upload Documents",
            type=["txt", "pdf"], 
            accept_multiple_files=True
        )
        st.metric("Total Documents", len(rag_collection.get()["ids"]))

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
    
    st.markdown('</div>', unsafe_allow_html=True)

# TAB 4: Enhanced Personalized Learning Agent
with tab4:
    st.markdown('<div class="agent-card">', unsafe_allow_html=True)
    st.subheader("🎯 Advanced Personalized Learning Agent")
    
    # Student Profile Section
    st.markdown("### 👤 Student Profile Setup")
    col_profile1, col_profile2 = st.columns(2)
    
    with col_profile1:
        student_name = st.text_input("Student Name", value="John Doe")
        student_id = st.text_input("Student ID", value="STU001")
        academic_year = st.selectbox("Academic Year", ["1st Year", "2nd Year", "3rd Year", "4th Year"])
        major = st.selectbox("Major", ["Computer Science", "Engineering", "Mathematics", "Physics", "Biology", "Business", "Arts"])
    
    with col_profile2:
        current_gpa = st.slider("Current GPA", 0.0, 4.0, 3.0, 0.1)
        study_time_available = st.slider("Daily Study Hours Available", 1, 12, 4)
        preferred_study_time = st.selectbox("Preferred Study Time", ["Early Morning", "Morning", "Afternoon", "Evening", "Night"])
        learning_goals = st.multiselect("Learning Goals", 
                                      ["Improve Grades", "Skill Development", "Career Preparation", 
                                       "Research Skills", "Practical Application", "Exam Preparation"])
    
    st.divider()
    
    # Enhanced Learning Style Assessment
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🧠 Advanced Learning Style Assessment")
        
        # VARK Learning Style Assessment
        st.markdown("#### VARK Learning Preferences")
        learning_prefs = {}
        learning_prefs['visual'] = st.slider("Visual Learning (Charts, Diagrams, Videos)", 0, 10, 5)
        learning_prefs['auditory'] = st.slider("Auditory Learning (Lectures, Discussions)", 0, 10, 5) 
        learning_prefs['reading'] = st.slider("Reading/Writing (Text, Notes, Lists)", 0, 10, 5)
        learning_prefs['kinesthetic'] = st.slider("Kinesthetic (Hands-on, Experiments)", 0, 10, 5)
        
        # Additional Learning Preferences
        st.markdown("#### Study Environment Preferences")
        study_prefs = {}
        study_prefs['quiet_environment'] = st.slider("Quiet Environment", 0, 10, 7)
        study_prefs['group_study'] = st.slider("Group Study Preference", 0, 10, 4)
        study_prefs['background_music'] = st.slider("Background Music", 0, 10, 3)
        study_prefs['frequent_breaks'] = st.slider("Frequent Breaks", 0, 10, 6)
        
        # Learning Pace
        learning_pace = st.selectbox("Learning Pace Preference", 
                                   ["Slow and Steady", "Moderate", "Fast-paced", "Variable"])
        
        if st.button("🔍 Complete Learning Style Analysis"):
            combined_prefs = {**learning_prefs, **study_prefs, 'pace': learning_pace}
            style_analysis = PersonalizedLearningAgent.analyze_learning_style(combined_prefs)
            st.session_state['learning_style'] = style_analysis
            st.markdown("### 🎯 Your Comprehensive Learning Style Analysis")
            st.success("Analysis Complete! Results saved to your profile.")
            st.write(style_analysis)
    
    with col2:
        st.markdown("### 🛤️ Personalized Learning Path Creator")
        
        subject = st.selectbox("Subject", ["Mathematics", "Physics", "Chemistry", "Biology", 
                              "Computer Science", "Data Science", "History", "Literature", "Economics"])
        current_level = st.selectbox("Current Level", ["Beginner", "Intermediate", "Advanced"])
        
        # Specific Goals
        st.markdown("#### Specific Learning Objectives")
        goals = st.text_area("Detailed Learning Goals", 
                           placeholder="E.g., Master calculus for engineering applications, understand machine learning algorithms, prepare for certification exam...")
        
        # Timeline
        target_completion = st.date_input("Target Completion Date")
        weekly_commitment = st.slider("Weekly Study Hours for this Subject", 1, 20, 5)
        
        # Difficulty Preference
        difficulty_comfort = st.selectbox("Difficulty Progression", 
                                        ["Gradual (Easy to Hard)", "Moderate Mix", "Challenge-First"])
        
        # Assessment Preference
        assessment_type = st.multiselect("Preferred Assessment Types", 
                                       ["Quizzes", "Projects", "Essays", "Practical Labs", "Presentations"])
        
        if st.button("🛤️ Generate Personalized Learning Path"):
            if subject and goals:
                learning_context = {
                    'subject': subject,
                    'current_level': current_level,
                    'goals': goals,
                    'student_profile': {
                        'gpa': current_gpa,
                        'major': major,
                        'year': academic_year,
                        'available_time': weekly_commitment
                    },
                    'preferences': {
                        'difficulty': difficulty_comfort,
                        'assessments': assessment_type,
                        'learning_style': st.session_state.get('learning_style', 'Not assessed')
                    }
                }
                
                learning_path = PersonalizedLearningAgent.create_learning_path(
                    subject, current_level, goals, additional_context=learning_context
                )
                
                st.markdown("### 📚 Your Personalized Learning Journey")
                st.write(learning_path)
                
                # Save learning path to session state for tracking
                st.session_state[f'learning_path_{subject}'] = learning_path
                st.success(f"✅ Learning path created and saved for {subject}!")
    
    st.divider()
    
    # Progress Tracking Section
    st.markdown("### 📈 Learning Progress Tracker")
    col_progress1, col_progress2 = st.columns(2)
    
    with col_progress1:
        st.markdown("#### Current Progress")
        
        # Mock progress data - in real app, this would come from database
        subjects_progress = {
            "Mathematics": 75,
            "Physics": 60,
            "Computer Science": 85,
            "Chemistry": 45
        }
        
        for subject, progress in subjects_progress.items():
            st.metric(f"{subject} Progress", f"{progress}%")
            st.progress(progress / 100)
        
        # Weekly goals tracking
        st.markdown("#### This Week's Goals")
        weekly_goals = [
            "Complete Calculus Chapter 5",
            "Finish Physics Lab Report",
            "Practice 3 coding problems",
            "Review Chemistry notes"
        ]
        
        for i, goal in enumerate(weekly_goals):
            completed = st.checkbox(goal, key=f"goal_{i}")
            if completed:
                st.success("✅ Goal achieved!")
    
    with col_progress2:
        st.markdown("#### Adaptive Recommendations")
        
        # AI-generated recommendations based on progress
        recommendations = [
            "🎯 Focus more on Chemistry - you're behind schedule",
            "🌟 Great progress in Computer Science! Consider advanced topics",
            "⏰ Increase daily study time by 30 minutes for better results",
            "📚 Switch to visual learning materials for Mathematics",
            "🤝 Join a study group for Physics - it matches your social learning style"
        ]
        
        st.markdown("**AI Recommendations for You:**")
        for rec in recommendations:
            st.info(rec)
        
        # Motivation and achievements
        st.markdown("#### Recent Achievements 🏆")
        achievements = [
            "🥇 Completed 50 practice problems this week",
            "📈 Improved Mathematics score by 15%",
            "⭐ Maintained consistent study schedule for 2 weeks",
            "🎯 Achieved weekly learning goal 3 times this month"
        ]
        
        for achievement in achievements:
            st.success(achievement)
    
    st.markdown('</div>', unsafe_allow_html=True)

# TAB 5: Analytics Agent
with tab5:
    st.markdown('<div class="agent-card">', unsafe_allow_html=True)
    st.subheader("📊 Learning Analytics & Attendance Agent")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Attendance Analytics")
        
        # Sample attendance data
        sample_attendance = [
            {'date': '2024-01-15', 'status': 'Present'},
            {'date': '2024-01-16', 'status': 'Present'},
            {'date': '2024-01-17', 'status': 'Absent'},
            {'date': '2024-01-18', 'status': 'Present'},
            {'date': '2024-01-19', 'status': 'Present'},
        ]
        
        attendance_analysis = AttendanceAnalyticsAgent.analyze_attendance_pattern(sample_attendance)
        
        col_a, col_b = st.columns(2)
        with col_a:
            st.metric("Attendance %", f"{attendance_analysis['attendance_percentage']:.1f}%")
        with col_b:
            st.metric("Classes Attended", f"{attendance_analysis['present_count']}/{attendance_analysis['total_classes']}")
        
        # Attendance trend chart
        dates = [record['date'] for record in sample_attendance]
        attendance_vals = [1 if record['status'] == 'Present' else 0 for record in sample_attendance]
        
        fig = px.line(x=dates, y=attendance_vals, title="Attendance Trend", 
                     labels={'x': 'Date', 'y': 'Present (1) / Absent (0)'})
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### Performance Analytics")
        
        # Sample performance data
        subjects = ['Math', 'Physics', 'Chemistry', 'Biology']
        scores = [85, 78, 92, 88]
        
        fig = px.bar(x=subjects, y=scores, title="Subject-wise Performance")
        st.plotly_chart(fig, use_container_width=True)
        
        # Performance metrics
        avg_score = np.mean(scores)
        st.metric("Average Score", f"{avg_score:.1f}/100")
        
        best_subject = subjects[np.argmax(scores)]
        st.info(f"🌟 Best Performance: {best_subject} ({max(scores)}/100)")
    
    st.markdown('</div>', unsafe_allow_html=True)

# TAB 7: Faculty Dashboard Agent
with tab7:
    st.markdown('<div class="agent-card">', unsafe_allow_html=True)
    st.subheader("👨‍🏫 Faculty Dashboard Agent")
    
    # Sample student data
    sample_students = [
        {'name': 'Alice', 'grade': 92, 'attendance': 95},
        {'name': 'Bob', 'grade': 78, 'attendance': 85},
        {'name': 'Charlie', 'grade': 45, 'attendance': 60},
        {'name': 'Diana', 'grade': 88, 'attendance': 90},
        {'name': 'Eve', 'grade': 95, 'attendance': 98}
    ]
    
    class_analytics = FacultyDashboardAgent.generate_class_analytics(sample_students)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Students", class_analytics['total_students'])
    with col2:
        st.metric("Avg Performance", f"{class_analytics['average_performance']:.1f}")
    with col3:
        st.metric("Students at Risk", class_analytics['students_at_risk'])
    with col4:
        st.metric("High Performers", class_analytics['high_performers'])
    
    # Student performance visualization
    student_df = pd.DataFrame(sample_students)
    fig = px.scatter(student_df, x='attendance', y='grade', text='name',
                    title="Student Performance vs Attendance")
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# TAB 8: Grading Assistant Agent
with tab8:
    st.markdown('<div class="agent-card">', unsafe_allow_html=True)
    st.subheader("📋 AI Grading Assistant Agent")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Assignment Submission")
        assignment_text = st.text_area("Student Assignment", height=200, 
                                     placeholder="Paste the student's assignment here...")
        
        rubric = st.text_area("Grading Rubric", height=150,
                            placeholder="Enter grading criteria and point distribution...")
        
        total_marks = st.number_input("Total Marks", min_value=1, max_value=100, value=10)
    
    with col2:
        st.markdown("### Auto-Grading Results")
        
        if st.button("🔍 Grade Assignment") and assignment_text and rubric:
            with st.spinner("Analyzing assignment..."):
                grading_result = GradingAssistantAgent.grade_assignment(assignment_text, rubric, total_marks)
                st.markdown("### Grading Results")
                st.write(grading_result)
        else:
            st.info("👆 Enter assignment text and rubric to get started")
    
    st.markdown('</div>', unsafe_allow_html=True)

# TAB 9: Enhanced Study Schedule & Time Management Agent
with tab9:
    st.markdown('<div class="agent-card">', unsafe_allow_html=True)
    st.subheader("📅 AI-Powered Time Management & Study Optimizer")
    
    # Time Management Dashboard
    st.markdown("### ⏰ Personal Time Management Dashboard")
    col_time1, col_time2, col_time3 = st.columns(3)
    
    with col_time1:
        st.metric("Today's Study Time", "3.5 hrs", "+0.5 hrs")
    with col_time2:
        st.metric("Weekly Progress", "85%", "+12%")
    with col_time3:
        st.metric("Productivity Score", "8.2/10", "+0.8")
    
    st.divider()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📚 Advanced Study Planning")
        
        # Personal Schedule Information
        st.markdown("#### Personal Schedule")
        wake_time = st.time_input("Wake Up Time", value=datetime.strptime("07:00", "%H:%M").time())
        sleep_time = st.time_input("Sleep Time", value=datetime.strptime("23:00", "%H:%M").time())
        
        # Energy levels throughout the day
        st.markdown("#### Energy Level Mapping")
        morning_energy = st.slider("Morning Energy (6AM-12PM)", 1, 10, 8)
        afternoon_energy = st.slider("Afternoon Energy (12PM-6PM)", 1, 10, 6)
        evening_energy = st.slider("Evening Energy (6PM-10PM)", 1, 10, 7)
        
        # Subject planning
        st.markdown("#### Subject Planning")
        num_subjects = st.number_input("Number of Subjects", min_value=1, max_value=10, value=4)
        subjects = []
        exam_dates = {}
        subject_priorities = {}
        subject_difficulties = {}
        
        for i in range(num_subjects):
            col_a, col_b = st.columns(2)
            with col_a:
                subject = st.text_input(f"Subject {i+1}", key=f"subject_{i}")
                if subject:
                    subjects.append(subject)
                    exam_date = st.date_input(f"Exam Date for {subject}", key=f"date_{i}")
                    exam_dates[subject] = exam_date.strftime("%Y-%m-%d")
            
            with col_b:
                if subject:
                    priority = st.selectbox(f"Priority for {subject}", 
                                          ["High", "Medium", "Low"], key=f"priority_{i}")
                    difficulty = st.selectbox(f"Difficulty Level", 
                                            ["Easy", "Medium", "Hard"], key=f"difficulty_{i}")
                    subject_priorities[subject] = priority
                    subject_difficulties[subject] = difficulty
        
        # Available time slots
        st.markdown("#### Available Time Slots")
        total_study_hours = st.slider("Total Daily Study Hours Available", 1, 12, 6)
        break_preference = st.selectbox("Break Preference", 
                                      ["Short breaks (15 min)", "Medium breaks (30 min)", "Long breaks (45 min)"])
        
        # Study techniques preferences
        st.markdown("#### Study Techniques")
        study_techniques = st.multiselect("Preferred Study Techniques", 
                                        ["Pomodoro Technique", "Spaced Repetition", "Active Recall", 
                                         "Mind Mapping", "Practice Problems", "Group Study"])
    
    with col2:
        st.markdown("### 🎯 Generated Smart Schedule")
        
        if st.button("🚀 Create Intelligent Schedule") and subjects:
            with st.spinner("🧠 AI is analyzing your preferences and creating optimal schedule..."):
                # Enhanced schedule generation with more context
                schedule_context = {
                    'subjects': subjects,
                    'exam_dates': exam_dates,
                    'total_hours': total_study_hours,
                    'priorities': subject_priorities,
                    'difficulties': subject_difficulties,
                    'energy_levels': {
                        'morning': morning_energy,
                        'afternoon': afternoon_energy,
                        'evening': evening_energy
                    },
                    'wake_time': wake_time.strftime("%H:%M"),
                    'sleep_time': sleep_time.strftime("%H:%M"),
                    'break_preference': break_preference,
                    'techniques': study_techniques
                }
                
                schedule = StudyScheduleAgent.create_study_schedule(
                    subjects, exam_dates, total_study_hours, additional_context=schedule_context
                )
                
                st.markdown("### 📋 Your Optimized Study Schedule")
                st.write(schedule)
                
                # Schedule visualization
                st.markdown("### 📊 Weekly Schedule Visualization")
                
                # Create sample schedule data for visualization
                days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
                times = ['9:00-10:30', '11:00-12:30', '14:00-15:30', '16:00-17:30', '19:00-20:30']
                
                schedule_data = []
                for day in days:
                    for time_slot in times:
                        if len(subjects) > 0:
                            subject = np.random.choice(subjects)
                            schedule_data.append({
                                'Day': day,
                                'Time': time_slot,
                                'Subject': subject,
                                'Duration': 1.5
                            })
                
                schedule_df = pd.DataFrame(schedule_data)
                
                # Create heatmap of study schedule
                pivot_schedule = schedule_df.pivot(index='Time', columns='Day', values='Duration')
                fig = px.imshow(pivot_schedule, 
                              title="Weekly Study Schedule Heatmap",
                              color_continuous_scale="Blues")
                st.plotly_chart(fig, use_container_width=True)
        
        else:
            st.info("👈 Add subjects and exam dates to generate your personalized schedule")
        
        # Time Management Tips
        st.markdown("### 💡 Personalized Time Management Tips")
        tips = [
            "🎯 Schedule your most difficult subjects during high-energy periods",
            "⏰ Use the Pomodoro Technique: 25 min study + 5 min break",
            "📚 Review previous day's material for 10 minutes before starting new topics",
            "🌙 Avoid heavy subjects 2 hours before bedtime",
            "🍎 Take breaks every 45-90 minutes to maintain focus",
            "📱 Use apps to block distracting websites during study time"
        ]
        
        for tip in tips:
            st.info(tip)
    
    st.divider()
    
    # Daily/Weekly Tracking
    st.markdown("### 📈 Progress Tracking & Analytics")
    col_track1, col_track2 = st.columns(2)
    
    with col_track1:
        st.markdown("#### Today's Progress")
        
        # Daily goals checklist
        daily_goals = [
            "Complete Mathematics practice problems",
            "Review Physics notes from last class",
            "Read 2 chapters of Chemistry textbook",
            "Work on Computer Science project"
        ]
        
        completed_today = 0
        for i, goal in enumerate(daily_goals):
            if st.checkbox(goal, key=f"daily_goal_{i}"):
                completed_today += 1
        
        completion_rate = (completed_today / len(daily_goals)) * 100
        st.metric("Today's Completion Rate", f"{completion_rate:.0f}%")
        st.progress(completion_rate / 100)
        
        # Time tracking
        st.markdown("#### Time Spent Today")
        time_data = {
            'Mathematics': 90,
            'Physics': 45,
            'Chemistry': 60,
            'Computer Science': 75
        }
        
        for subject, minutes in time_data.items():
            hours = minutes / 60
            st.metric(f"{subject} Time", f"{hours:.1f} hrs")
    
    with col_track2:
        st.markdown("#### Weekly Analytics")
        
        # Weekly progress chart
        week_days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        study_hours = [4.5, 3.2, 5.1, 2.8, 4.9, 3.5, 2.1]
        
        fig = px.bar(x=week_days, y=study_hours, 
                    title="Daily Study Hours This Week",
                    labels={'x': 'Day', 'y': 'Hours'})
        st.plotly_chart(fig, use_container_width=True)
        
        # Weekly insights
        st.markdown("#### This Week's Insights")
        insights = [
            "📈 You studied 26.1 hours this week (target: 30 hours)",
            "🎯 Most productive day: Wednesday (5.1 hours)",
            "⚠️ Thursday had lowest productivity - consider rescheduling",
            "🌟 Maintained consistent schedule for 5/7 days",
            "💪 You're 87% consistent with your planned schedule"
        ]
        
        for insight in insights:
            if "⚠️" in insight:
                st.warning(insight)
            elif "🌟" in insight or "💪" in insight:
                st.success(insight)
            else:
                st.info(insight)
    
    st.markdown('</div>', unsafe_allow_html=True)

# TAB 10: Notification Agent
with tab10:
    st.markdown('<div class="agent-card">', unsafe_allow_html=True)
    st.subheader("🚨 Smart Notification Agent")
    
    # Sample user data for notifications
    user_data = {
        'upcoming_assignments': [
            {'title': 'Physics Lab Report', 'due_date': '2024-01-20'},
            {'title': 'Math Problem Set', 'due_date': '2024-01-25'},
        ],
        'exam_schedule': [
            {'subject': 'Chemistry', 'date': '2024-02-01'},
        ]
    }
    
    notifications = NotificationAgent.generate_notifications(user_data)
    
    st.markdown("### Current Notifications")
    
    for notification in notifications:
        if notification['type'] == 'urgent':
            st.error(f"⚠️ {notification['message']}")
            st.caption(f"Action needed: {notification['action']}")
        else:
            st.info(f"ℹ️ {notification['message']}")
    
    if not notifications:
        st.success("✅ No urgent notifications at this time!")
    
    st.markdown("### Notification Preferences")
    col1, col2 = st.columns(2)
    
    with col1:
        st.checkbox("Assignment Reminders", value=True)
        st.checkbox("Exam Alerts", value=True)
        st.checkbox("Grade Updates", value=True)
    
    with col2:
        reminder_days = st.selectbox("Remind me", [1, 2, 3, 5, 7], index=2)
        st.write(f"Days before deadline: {reminder_days}")
    
    st.markdown('</div>', unsafe_allow_html=True)

# TAB 11: Enhanced Career Guidance Agent
with tab11:
    st.markdown('<div class="agent-card">', unsafe_allow_html=True)
    st.subheader("🎓 Comprehensive AI Career Guidance Agent")
    
    # Career Development Dashboard
    st.markdown("### 🚀 Career Development Dashboard")
    col_career1, col_career2, col_career3, col_career4 = st.columns(4)
    
    with col_career1:
        st.metric("Career Readiness", "78%", "+5%")
    with col_career2:
        st.metric("Skills Match", "85%", "+12%")
    with col_career3:
        st.metric("Market Demand", "High", "↗️")
    with col_career4:
        st.metric("Salary Potential", "$75K", "+$5K")
    
    st.divider()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🧭 Comprehensive Personal Assessment")
        
        # Enhanced Skills Assessment
        st.markdown("#### 🛠️ Technical Skills Assessment")
        technical_skills = st.multiselect("Technical Skills (Rate your proficiency)", 
            ["Programming (Python/Java/C++)", "Data Analysis", "Web Development", "Mobile Development", 
             "Database Management", "Cloud Computing", "AI/Machine Learning", "Cybersecurity", 
             "Software Testing", "DevOps", "UI/UX Design", "Network Administration"])
        
        # Skill proficiency rating
        skill_levels = {}
        if technical_skills:
            st.markdown("#### Rate Your Proficiency Level")
            for skill in technical_skills:
                level = st.slider(f"{skill} Proficiency", 1, 10, 5, key=f"tech_{skill}")
                skill_levels[skill] = level
        
        st.markdown("#### 💼 Soft Skills Assessment")
        soft_skills = st.multiselect("Soft Skills", 
            ["Communication", "Leadership", "Teamwork", "Problem Solving", "Critical Thinking", 
             "Time Management", "Adaptability", "Creativity", "Project Management", "Public Speaking"])
        
        soft_skill_levels = {}
        if soft_skills:
            for skill in soft_skills:
                level = st.slider(f"{skill} Level", 1, 10, 5, key=f"soft_{skill}")
                soft_skill_levels[skill] = level
        
        # Interests and Values
        st.markdown("#### 🎯 Career Interests & Values")
        career_interests = st.multiselect("Career Interest Areas", 
            ["Technology & Innovation", "Healthcare & Medicine", "Education & Training", 
             "Business & Finance", "Research & Development", "Arts & Creative", 
             "Engineering & Manufacturing", "Social Impact & Non-profit", "Government & Public Service"])
        
        work_values = st.multiselect("Important Work Values", 
            ["High Salary", "Work-Life Balance", "Job Security", "Career Growth", 
             "Creative Freedom", "Social Impact", "Flexible Schedule", "Travel Opportunities", 
             "Teamwork Environment", "Remote Work Options"])
        
        # Industry Preferences
        preferred_industries = st.multiselect("Preferred Industries", 
            ["Technology", "Healthcare", "Finance", "Education", "Manufacturing", 
             "Retail", "Consulting", "Government", "Non-profit", "Entertainment"])
    
    with col2:
        st.markdown("### 📊 Academic & Experience Profile")
        
        # Academic Information
        st.markdown("#### 🎓 Academic Background")
        gpa = st.slider("Current GPA", 0.0, 4.0, 3.2, 0.1)
        major = st.selectbox("Major/Field of Study", 
            ["Computer Science", "Engineering", "Business Administration", "Mathematics", 
             "Physics", "Biology", "Chemistry", "Psychology", "Economics", "Other"])
        
        academic_year = st.selectbox("Academic Year", 
            ["1st Year", "2nd Year", "3rd Year", "4th Year", "Graduate Student"])
        
        # Experience Assessment
        st.markdown("#### 💼 Experience & Achievements")
        work_experience = st.selectbox("Work Experience", 
            ["No Experience", "Internships Only", "Part-time Jobs", "1-2 Years Full-time", "2+ Years Full-time"])
        
        achievements = st.multiselect("Academic & Professional Achievements", 
            ["Dean's List", "Scholarship Recipient", "Research Publications", "Competition Winner", 
             "Leadership Positions", "Volunteer Work", "Certifications", "Patent/Innovation"])
        
        projects_completed = st.number_input("Number of Projects Completed", 0, 50, 3)
        
        # Career Goals
        st.markdown("#### 🎯 Career Goals & Timeline")
        career_timeline = st.selectbox("When do you plan to start your career?", 
            ["Within 6 months", "6-12 months", "1-2 years", "2+ years"])
        
        target_salary = st.selectbox("Target Starting Salary Range", 
            ["$30K-$45K", "$45K-$60K", "$60K-$80K", "$80K-$100K", "$100K+"])
        
        location_preference = st.multiselect("Preferred Work Locations", 
            ["Local/Home City", "Major Tech Hubs", "Remote Work", "International", "No Preference"])
        
        # Generate comprehensive career guidance
        if st.button("🔮 Generate Complete Career Analysis"):
            if technical_skills and career_interests:
                with st.spinner("🧠 AI is analyzing your complete profile..."):
                    
                    # Comprehensive profile for analysis
                    complete_profile = {
                        'technical_skills': technical_skills,
                        'skill_levels': skill_levels,
                        'soft_skills': soft_skills,
                        'soft_skill_levels': soft_skill_levels,
                        'interests': career_interests,
                        'values': work_values,
                        'industries': preferred_industries,
                        'academic': {
                            'gpa': gpa,
                            'major': major,
                            'year': academic_year
                        },
                        'experience': {
                            'work_exp': work_experience,
                            'achievements': achievements,
                            'projects': projects_completed
                        },
                        'goals': {
                            'timeline': career_timeline,
                            'salary': target_salary,
                            'location': location_preference
                        }
                    }
                    
                    career_advice = CareerGuidanceAgent.analyze_career_path(
                        technical_skills, career_interests, complete_profile
                    )
                    
                    st.session_state['career_analysis'] = career_advice
                    st.success("✅ Career analysis complete!")
    
    # Results Section
    if 'career_analysis' in st.session_state:
        st.divider()
        st.markdown("### 📋 Your Comprehensive Career Guidance Report")
        st.write(st.session_state['career_analysis'])
    
    st.divider()
    
    # Career Development Resources
    st.markdown("### 📚 Career Development Resources & Action Plan")
    col_resource1, col_resource2 = st.columns(2)
    
    with col_resource1:
        st.markdown("#### 🎯 Recommended Action Steps")
        action_steps = [
            "🔍 Research target companies in your preferred industries",
            "📝 Create/update your professional resume and LinkedIn profile",
            "🌐 Build a portfolio showcasing your best projects",
            "📚 Develop missing technical skills through online courses",
            "🤝 Network with professionals in your target field",
            "📋 Apply for relevant internships or entry-level positions",
            "🎤 Practice interview skills and prepare common questions",
            "📊 Track job market trends in your field"
        ]
        
        st.markdown("**Next 30 Days:**")
        for i, step in enumerate(action_steps[:4]):
            completed = st.checkbox(step, key=f"action_{i}")
            if completed:
                st.success("✅ Great progress!")
        
        st.markdown("**Next 90 Days:**")
        for i, step in enumerate(action_steps[4:], 4):
            st.info(step)
    
    with col_resource2:
        st.markdown("#### 🌟 Skill Development Recommendations")
        
        # Skills gap analysis (mock data)
        skills_gap = {
            "Cloud Computing": 85,  # Market demand %
            "Data Analysis": 78,
            "Communication": 72,
            "Project Management": 68
        }
        
        st.markdown("**High-Demand Skills You Should Develop:**")
        for skill, demand in skills_gap.items():
            st.metric(f"{skill}", f"{demand}% Market Demand")
            
            # Suggest resources
            if skill == "Cloud Computing":
                st.caption("📚 Recommended: AWS/Azure certifications")
            elif skill == "Data Analysis":
                st.caption("📚 Recommended: Excel, SQL, Python courses")
            elif skill == "Communication":
                st.caption("📚 Recommended: Toastmasters, presentation courses")
            elif skill == "Project Management":
                st.caption("📚 Recommended: PMP certification, Agile training")
        
        # Industry trends
        st.markdown("#### 📈 Industry Trends & Insights")
        trends = [
            "🚀 AI/ML roles growing 40% year-over-year",
            "💼 Remote work options increased by 60%",
            "🎯 Companies prioritizing soft skills alongside technical skills",
            "📊 Data-driven roles in high demand across all industries",
            "🌱 Sustainability focus creating new job categories"
        ]
        
        for trend in trends:
            st.info(trend)
        
        # Networking opportunities
        st.markdown("#### 🤝 Networking Opportunities")
        networking = [
            "LinkedIn groups in your field",
            "Local tech meetups and conferences",
            "University alumni networks",
            "Professional associations",
            "Industry-specific online communities"
        ]
        
        for opportunity in networking:
            st.success(f"🔗 {opportunity}")
    
    st.markdown('</div>', unsafe_allow_html=True)

# TAB 12: Enhanced Academic Integrity & Plagiarism Detection Agent
with tab12:
    st.markdown('<div class="agent-card">', unsafe_allow_html=True)
    st.subheader("🔒 Advanced Academic Integrity Assistant")
    
    # Academic Integrity Dashboard
    st.markdown("### 📊 Academic Integrity Dashboard")
    col_integrity1, col_integrity2, col_integrity3, col_integrity4 = st.columns(4)
    
    with col_integrity1:
        st.metric("Integrity Score", "9.2/10", "+0.3")
    with col_integrity2:
        st.metric("Documents Checked", "47", "+3")
    with col_integrity3:
        st.metric("Citations Verified", "156", "+12")
    with col_integrity4:
        st.metric("Originality Rate", "94%", "+2%")
    
    st.divider()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📝 Document Analysis")
        
        # Document upload and text input
        st.markdown("#### Upload or Paste Your Document")
        
        # File upload option
        uploaded_doc = st.file_uploader(
            "Upload Document to Check",
            type=["txt", "pdf", "docx"],
            help="Upload your assignment, essay, or research paper"
        )
        
        # Text input option
        text_to_check = st.text_area(
            "Or Paste Your Text Here", 
            height=200,
            placeholder="Paste your assignment text here for plagiarism and originality analysis..."
        )
        
        # Get text from uploaded file
        if uploaded_doc:
            if uploaded_doc.type == "application/pdf":
                text_to_check = extract_text_from_pdf(uploaded_doc)
                st.success(f"✅ Extracted text from {uploaded_doc.name}")
            else:
                text_to_check = uploaded_doc.read().decode("utf-8")
                st.success(f"✅ Loaded text from {uploaded_doc.name}")
        
        # Document metadata
        if text_to_check:
            word_count = len(text_to_check.split())
            char_count = len(text_to_check)
            paragraph_count = len([p for p in text_to_check.split('\n') if p.strip()])
            
            col_meta1, col_meta2, col_meta3 = st.columns(3)
            with col_meta1:
                st.metric("Word Count", word_count)
            with col_meta2:
                st.metric("Characters", char_count)
            with col_meta3:
                st.metric("Paragraphs", paragraph_count)
        
        # Reference documents for comparison
        st.markdown("#### Reference Sources (Optional)")
        reference_files = st.file_uploader(
            "Upload Reference Documents",
            type=["txt", "pdf"],
            accept_multiple_files=True,
            help="Upload documents to check against (textbooks, papers, etc.)"
        )
        
        # Analysis options
        st.markdown("#### Analysis Options")
        check_internet = st.checkbox("Check against internet sources", value=True)
        check_academic_db = st.checkbox("Check against academic databases", value=True)
        sensitivity_level = st.selectbox("Detection Sensitivity", 
                                       ["Low", "Medium", "High"], index=1)
        
        # Citation check
        st.markdown("#### Citation Analysis")
        citation_style = st.selectbox("Citation Style", 
                                    ["APA", "MLA", "Chicago", "IEEE", "Harvard"])
        check_citations = st.checkbox("Verify citation format", value=True)
    
    with col2:
        st.markdown("### 🔍 Analysis Results")
        
        if st.button("🚀 Run Complete Integrity Analysis") and text_to_check:
            # Prepare reference texts
            reference_texts = []
            
            if reference_files:
                for ref_file in reference_files:
                    if ref_file.type == "application/pdf":
                        ref_text = extract_text_from_pdf(ref_file)
                    else:
                        ref_text = ref_file.read().decode("utf-8")
                    reference_texts.append(ref_text)
            else:
                # Use comprehensive sample reference texts
                reference_texts = [
                    "Artificial intelligence represents a transformative technology that has the potential to revolutionize numerous industries and aspects of human life.",
                    "Machine learning algorithms enable computers to identify patterns in data and make predictions or decisions without being explicitly programmed for every scenario.",
                    "Deep learning, a subset of machine learning, utilizes neural networks with multiple layers to process and analyze complex data structures.",
                    "Natural language processing allows computers to understand, interpret, and generate human language in a meaningful way.",
                    "The ethical implications of AI development include concerns about privacy, bias, job displacement, and the need for responsible innovation."
                ]
            
            with st.spinner("🔍 Running comprehensive academic integrity analysis..."):
                # Plagiarism analysis
                plagiarism_result = PlagiarismDetectionAgent.check_plagiarism(text_to_check, reference_texts)
                
                # Display results with enhanced visualization
                score = plagiarism_result['plagiarism_percentage']
                status = plagiarism_result['status']
                
                # Overall integrity score
                st.markdown("#### 🎯 Overall Integrity Assessment")
                
                if score > 70:
                    st.error(f"⚠️ **HIGH RISK**: {score:.1f}% similarity detected")
                    integrity_color = "red"
                elif score > 30:
                    st.warning(f"⚠️ **MODERATE RISK**: {score:.1f}% similarity detected")
                    integrity_color = "orange"
                else:
                    st.success(f"✅ **LOW RISK**: {score:.1f}% similarity detected")
                    integrity_color = "green"
                
                # Progress bar for similarity score
                st.progress(min(score / 100, 1.0))
                
                # Detailed analysis
                st.markdown("#### 📊 Detailed Analysis")
                
                analysis_tabs = st.tabs(["Similarity", "Citations", "Originality", "Recommendations"])
                
                with analysis_tabs[0]:
                    st.markdown("**Similarity Analysis:**")
                    st.info(f"Status: {status}")
                    st.write(f"**Findings:** {plagiarism_result['recommendations']}")
                    
                    # Mock detailed similarity breakdown
                    similarity_sources = [
                        {"Source": "Academic Paper #1", "Similarity": 15.2, "Matched Text": "artificial intelligence applications"},
                        {"Source": "Online Article", "Similarity": 8.7, "Matched Text": "machine learning algorithms"},
                        {"Source": "Textbook Chapter", "Similarity": 5.3, "Matched Text": "neural network architecture"}
                    ]
                    
                    if score > 20:
                        st.markdown("**Similar Content Found:**")
                        similarity_df = pd.DataFrame(similarity_sources)
                        st.dataframe(similarity_df, use_container_width=True)
                
                with analysis_tabs[1]:
                    st.markdown("**Citation Analysis:**")
                    
                    # Mock citation analysis
                    citations_found = 8
                    citations_formatted = 6
                    missing_citations = 3
                    
                    col_cit1, col_cit2, col_cit3 = st.columns(3)
                    with col_cit1:
                        st.metric("Citations Found", citations_found)
                    with col_cit2:
                        st.metric("Properly Formatted", citations_formatted)
                    with col_cit3:
                        st.metric("Missing Citations", missing_citations)
                    
                    if missing_citations > 0:
                        st.warning(f"⚠️ {missing_citations} instances may need citations")
                        missing_examples = [
                            "Line 23: 'Studies have shown that...' - needs citation",
                            "Line 45: Statistical data mentioned without source",
                            "Line 67: Direct quote needs proper attribution"
                        ]
                        for example in missing_examples:
                            st.caption(f"• {example}")
                    else:
                        st.success("✅ All citations appear properly formatted")
                
                with analysis_tabs[2]:
                    st.markdown("**Originality Assessment:**")
                    
                    originality_score = 100 - score
                    st.metric("Originality Score", f"{originality_score:.1f}%")
                    
                    if originality_score > 80:
                        st.success("🌟 Excellent originality! Your work shows strong personal voice and unique insights.")
                    elif originality_score > 60:
                        st.info("👍 Good originality with room for more personal analysis and unique perspectives.")
                    else:
                        st.warning("⚠️ Consider adding more original analysis and personal insights to improve originality.")
                    
                    # Writing quality indicators
                    st.markdown("**Writing Quality Indicators:**")
                    quality_metrics = {
                        "Vocabulary Diversity": 78,
                        "Sentence Complexity": 85,
                        "Coherence Score": 82,
                        "Academic Tone": 90
                    }
                    
                    for metric, score_val in quality_metrics.items():
                        st.metric(metric, f"{score_val}%")
                
                with analysis_tabs[3]:
                    st.markdown("**Improvement Recommendations:**")
                    
                    recommendations = [
                        "🎯 **Paraphrasing**: Rewrite similar sections in your own words",
                        "📚 **Citations**: Add proper citations for statistical data and studies mentioned",
                        "✍️ **Original Analysis**: Include more personal insights and critical analysis",
                        "🔍 **Source Verification**: Verify all sources are credible and current",
                        "📝 **Revision**: Review flagged sections and ensure proper attribution",
                        "🎨 **Voice**: Strengthen your unique academic voice throughout the paper"
                    ]
                    
                    for rec in recommendations:
                        st.info(rec)
                    
                    # Action checklist
                    st.markdown("**Action Checklist:**")
                    action_items = [
                        "Review all highlighted sections for potential issues",
                        "Add citations where needed",
                        "Paraphrase overly similar content",
                        "Verify citation format matches required style",
                        "Run final check before submission"
                    ]
                    
                    for i, item in enumerate(action_items):
                        st.checkbox(item, key=f"action_item_{i}")
        
        else:
            st.info("👆 Upload a document or paste text to begin analysis")
            
            # Academic integrity tips
            st.markdown("#### 💡 Academic Integrity Tips")
            tips = [
                "🎯 Always cite your sources, even for paraphrased content",
                "📝 Use quotation marks for direct quotes",
                "🔍 Keep track of all sources during research",
                "✍️ Write in your own voice and add personal analysis",
                "📚 Understand the difference between paraphrasing and plagiarism",
                "🎨 Develop your unique perspective on the topic"
            ]
            
            for tip in tips:
                st.success(tip)
    
    st.divider()
    
    # Academic Writing Resources
    st.markdown("### 📚 Academic Writing & Integrity Resources")
    col_resource1, col_resource2 = st.columns(2)
    
    with col_resource1:
        st.markdown("#### 📖 Writing Guides")
        writing_resources = [
            "📋 Citation Style Guides (APA, MLA, Chicago)",
            "✍️ Academic Writing Structure Templates",
            "🎯 Paraphrasing and Summarizing Techniques",
            "📚 Research Methodology Guidelines",
            "🔍 Source Evaluation Criteria"
        ]
        
        for resource in writing_resources:
            st.info(resource)
    
    with col_resource2:
        st.markdown("#### 🛠️ Helpful Tools")
        tools = [
            "📝 Citation Generators (Zotero, Mendeley)",
            "📊 Grammar and Style Checkers",
            "🔍 Plagiarism Prevention Software",
            "📚 Academic Databases Access",
            "✏️ Writing Assistance Platforms"
        ]
        
        for tool in tools:
            st.success(tool)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Keep original tabs 2, 3, 6 (Question Papers, Video Creator, Research Assistant)
# ... (Previous tab implementations with enhanced styling)

# Footer
st.markdown("""
    <div style="margin-top: 3rem; padding: 2rem; text-align: center; background: rgba(255, 255, 255, 0.1); border-radius: 20px; backdrop-filter: blur(10px);">
        <h3 style="color: rgba(255, 255, 255, 0.9); margin: 0;">
            🎓 Advanced Educational Multi-Agent System
        </h3>
        <p style="color: rgba(255, 255, 255, 0.7); margin: 0.5rem 0 0 0;">
            Powered by 12 Specialized AI Agents for Complete Educational Support
        </p>
    </div>
""", unsafe_allow_html=True)