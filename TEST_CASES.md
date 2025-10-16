# 🧪 AI Career Assistant - Test Cases & Examples

## Test Case Guide for Multi-Agent System

This document provides comprehensive test cases to validate and demonstrate the AI Career Assistant functionality.

---

## 🎯 Test Categories

1. **Learning Resource Agent Tests**
   - Tutorial Generation
   - Q&A Sessions

2. **Resume Maker Agent Tests**
   - Entry-Level Resumes
   - Mid-Level Resumes
   - Senior-Level Resumes

3. **Interview Agent Tests**
   - Mock Interviews
   - Question Banks

4. **Job Search Agent Tests**
   - Location-Based Search
   - Role-Specific Search

5. **Edge Cases & Error Handling**

---

## 📖 Category 1: Learning Resource Agent

### Test Case 1.1: Tutorial Generation - Basic Topic
**Input Query:**
```
Create a tutorial on LangChain basics for beginners
```

**Expected Behavior:**
- Categorized as: Learning (1) → Tutorial
- Agent: Tutorial Agent
- Web search: Yes
- Output: `Tutorial_[timestamp].md`

**Expected Output Structure:**
```markdown
# LangChain Tutorial for Beginners

## Introduction
[Explanation of what LangChain is]

## Installation
```python
pip install langchain
```

## Basic Concepts
[Core concepts explained]

## Code Examples
[Python code with comments]

## Best Practices
[Tips and recommendations]

## Resources
[Links to documentation]
```

**How to Verify:**
1. Check if file created in `Agent_output/`
2. Verify markdown formatting
3. Check for code examples
4. Verify web search was used (latest info)

---

### Test Case 1.2: Tutorial Generation - Advanced Topic
**Input Query:**
```
Write a comprehensive tutorial on implementing RAG (Retrieval Augmented Generation) with LangChain and ChromaDB, including code examples
```

**Expected Behavior:**
- More detailed output
- Multiple code examples
- Architecture explanations
- Integration details

**Expected Output Includes:**
- RAG concept explanation
- ChromaDB setup code
- LangChain integration
- Complete working example
- Best practices

---

### Test Case 1.3: Q&A Session - Simple Question
**Input Query:**
```
What is prompt engineering and why is it important?
```

**Expected Behavior:**
- Categorized as: Learning (1) → Question
- Agent: Query Bot
- Web search: No (can answer from knowledge)
- Output: `Q&A_Session_[timestamp].md`

**Expected Output Structure:**
```markdown
User Query: What is prompt engineering and why is it important?

Expert Response: 
Prompt engineering is [detailed explanation]
- Key principles...
- Importance...
- Examples...
```

---

### Test Case 1.4: Q&A Session - Technical Question
**Input Query:**
```
Explain the difference between LangChain and LlamaIndex, and when to use each
```

**Expected Behavior:**
- Detailed comparison
- Use cases for each
- Pros and cons

---

### Test Case 1.5: Documentation Request
**Input Query:**
```
Provide documentation for using Google Gemini API with Python
```

**Expected Behavior:**
- Categorized as: Tutorial
- Includes installation steps
- Code examples
- API key setup
- Common use cases

---

## 📄 Category 2: Resume Maker Agent

### Test Case 2.1: Entry-Level Resume
**Input Query:**
```
Create a resume for a fresh graduate applying for Machine Learning Engineer position. Skills: Python, TensorFlow, PyTorch, scikit-learn. Has 2 internship projects in computer vision and NLP
```

**Expected Behavior:**
- Categorized as: Resume Making (2)
- Agent: Resume Maker
- Output: `Resume_[timestamp].md`

**Expected Output Structure:**
```markdown
# [NAME]
Machine Learning Engineer | Fresh Graduate

## Summary
Recent graduate with hands-on experience in...

## Education
Bachelor of Science in Computer Science | [Year]

## Technical Skills
- Languages: Python, SQL
- Frameworks: TensorFlow, PyTorch, scikit-learn
- Tools: Git, Docker, Jupyter

## Projects
### Computer Vision Project
[Description with impact]

### NLP Project
[Description with impact]

## Internships
[Relevant experience]

## Certifications
[If applicable]
```

**How to Verify:**
1. Check ATS-friendly formatting
2. Verify skills are highlighted
3. Check for action verbs
4. Verify markdown structure

---

### Test Case 2.2: Mid-Level Resume
**Input Query:**
```
Build my resume: ML Engineer with 3 years experience at tech companies. Expertise in LLMs, fine-tuning, RAG systems. Led 2 projects. Skills: Python, LangChain, OpenAI API, AWS SageMaker
```

**Expected Output Includes:**
- Professional summary emphasizing experience
- Leadership experiences
- Quantifiable achievements
- Advanced skills section
- Project impact metrics

---

### Test Case 2.3: Senior/Specialized Resume
**Input Query:**
```
Create resume for Senior Generative AI Engineer position. 5+ years experience. Led teams, deployed production LLM systems, published research papers. Expert in transformer architectures, prompt engineering, and MLOps
```

**Expected Output Includes:**
- Executive summary
- Leadership and mentoring
- Publications section
- Technical expertise depth
- Strategic accomplishments

---

### Test Case 2.4: Career Transition Resume
**Input Query:**
```
Resume for transitioning from Software Engineer to AI/ML Engineer. 4 years backend development, completed AI bootcamp, built 3 ML projects
```

**Expected Output Features:**
- Transferable skills highlighted
- Recent AI projects emphasized
- Learning journey shown
- Relevant certifications

---

## 💼 Category 3: Interview Agent

### Test Case 3.1: Mock Interview - Entry Level
**Input Query:**
```
Conduct a mock interview for Junior Machine Learning Engineer position
```

**Expected Behavior:**
- Categorized as: Interview (3) → Mock
- Agent: Mock Interview Agent
- Output: `Mock_Interview_[timestamp].md`

**Expected Output Structure:**
```markdown
Candidate: I am ready for the interview.

Interviewer: Great! Let's begin. Can you explain what supervised learning is and give an example of when you would use it?

[First question from AI interviewer]
```

**Expected Question Types:**
- Basic ML concepts
- Python programming
- Simple algorithms
- Behavioral questions

---

### Test Case 3.2: Mock Interview - Senior Level
**Input Query:**
```
Mock interview for Senior Generative AI Engineer at a FAANG company
```

**Expected Question Complexity:**
- System design questions
- Advanced ML concepts
- Leadership scenarios
- Trade-off discussions
- Production deployment

---

### Test Case 3.3: Question Bank - Specific Topic
**Input Query:**
```
Give me 20 interview questions on transformers and attention mechanisms
```

**Expected Behavior:**
- Categorized as: Interview (3) → Question
- Agent: Interview Topics Questions
- Output: `Interview_questions_[timestamp].md`

**Expected Output Structure:**
```markdown
# Interview Questions: Transformers and Attention Mechanisms

## Technical Questions

### 1. What is the self-attention mechanism?
**Answer**: [Detailed explanation]
**Follow-up**: [Related concepts]

### 2. Explain the architecture of transformers
**Answer**: [Detailed explanation with components]

[... continues for 20 questions ...]

## Resources
- [Links to papers]
- [Tutorial references]
```

---

### Test Case 3.4: Question Bank - Broad Topic
**Input Query:**
```
Prepare interview questions for Generative AI role covering LLMs, prompt engineering, and RAG systems
```

**Expected Output:**
- Questions categorized by topic
- Mix of theoretical and practical
- Coding questions included
- System design questions

---

### Test Case 3.5: Behavioral Interview Prep
**Input Query:**
```
Give me behavioral interview questions for AI Team Lead position
```

**Expected Questions:**
- Leadership scenarios
- Conflict resolution
- Project management
- Team collaboration
- Stakeholder communication

---

## 🔍 Category 4: Job Search Agent

### Test Case 4.1: Location-Based Search
**Input Query:**
```
Find Machine Learning Engineer jobs in San Francisco
```

**Expected Behavior:**
- Categorized as: Job Search (4)
- Agent: Job Search Agent
- Web search: Yes
- Output: `Job_search_[timestamp].md`

**Expected Output Structure:**
```markdown
# Machine Learning Engineer Jobs - San Francisco

## Job Listing 1
**Company**: [Company Name]
**Position**: Machine Learning Engineer
**Location**: San Francisco, CA
**Type**: Full-time
**Requirements**:
- [Key requirements]
**Description**:
[Job description]
**Link**: [Application URL]

## Job Listing 2
[Similar structure]

[... continues with multiple listings ...]

## Summary
- Total jobs found: X
- Average experience required: Y years
- Common skills: [List]
```

---

### Test Case 4.2: Role-Specific Search
**Input Query:**
```
Search for Generative AI Engineer positions, remote work, focusing on LLM development
```

**Expected Results:**
- Remote positions highlighted
- LLM-focused roles
- Startup and enterprise mix
- Required skills listed

---

### Test Case 4.3: Entry-Level Job Search
**Input Query:**
```
Find entry-level AI jobs in New York for fresh graduates
```

**Expected Results:**
- Junior/Associate level positions
- Internship conversions
- Trainee programs
- Requirements suitable for graduates

---

### Test Case 4.4: Specific Company Type
**Input Query:**
```
AI Engineer jobs at startups in California, early stage, working on healthcare AI
```

**Expected Results:**
- Startup-specific listings
- Healthcare AI focus
- California locations
- Growth opportunities highlighted

---

## 🧪 Category 5: Edge Cases & Error Handling

### Test Case 5.1: Ambiguous Query
**Input Query:**
```
Tell me about AI
```

**Expected Behavior:**
- System should categorize as Learning (1)
- Default to Query Bot
- Provide general AI overview
- Ask for clarification in response

---

### Test Case 5.2: Multi-Intent Query
**Input Query:**
```
I need a resume and also want to prepare for interviews
```

**Expected Behavior:**
- System picks primary intent (Resume - 2)
- Processes resume request
- User can make separate query for interview prep

---

### Test Case 5.3: Very Short Query
**Input Query:**
```
Jobs
```

**Expected Behavior:**
- Categorized as: Job Search (4)
- May prompt for more details
- Provides generic job search info

---

### Test Case 5.4: Mixed Language/Format
**Input Query:**
```
Create resume for ML role with Python, TensorFlow & 2 yrs exp
```

**Expected Behavior:**
- Handles abbreviations
- Expands "yrs" to "years"
- Understands "&" as "and"
- Creates proper resume

---

## 🎯 Comprehensive Test Suite

### Quick Test Suite (15 minutes)
Run these 5 tests to validate basic functionality:

```
1. "Create a tutorial on LangChain"
2. "Build my resume: ML Engineer, 2 years Python/PyTorch"
3. "Give me 10 interview questions on transformers"
4. "Find AI jobs in California"
5. "What is prompt engineering?"
```

---

### Complete Test Suite (45 minutes)
Run all test cases from each category:

**Learning (5 tests)**
1. Basic tutorial
2. Advanced tutorial
3. Simple Q&A
4. Technical Q&A
5. Documentation request

**Resume (4 tests)**
6. Entry-level resume
7. Mid-level resume
8. Senior resume
9. Career transition resume

**Interview (5 tests)**
10. Entry-level mock interview
11. Senior mock interview
12. Topic-specific questions
13. Broad topic questions
14. Behavioral questions

**Job Search (4 tests)**
15. Location-based search
16. Role-specific search
17. Entry-level search
18. Company-type search

**Edge Cases (4 tests)**
19. Ambiguous query
20. Multi-intent query
21. Short query
22. Mixed format query

---

## 📊 Expected Performance Metrics

### Response Times
- Tutorial Generation: 20-40 seconds
- Resume Creation: 15-30 seconds
- Interview Questions: 10-25 seconds
- Mock Interview: 5-15 seconds
- Job Search: 15-30 seconds
- Q&A: 5-15 seconds

### Output Quality Checks
✅ Proper markdown formatting
✅ Code examples (when applicable)
✅ Reference links
✅ Structured sections
✅ Professional language
✅ Actionable content

---

## 🔍 Validation Checklist

For each test, verify:

### File Creation
- [ ] Output file created in `Agent_output/`
- [ ] Filename includes timestamp
- [ ] Correct file type (Tutorial, Resume, etc.)

### Content Quality
- [ ] Proper markdown formatting
- [ ] Clear section headers
- [ ] Relevant information
- [ ] Professional tone
- [ ] No placeholder text

### Agent Routing
- [ ] Correct category identified
- [ ] Appropriate agent selected
- [ ] Expected output type

### Functionality
- [ ] Web search used (when needed)
- [ ] Code examples included (when relevant)
- [ ] References provided
- [ ] Complete and useful output

---

## 🚀 Running the Tests

### Setup
```bash
# 1. Ensure app is running
streamlit run main_final.py

# 2. Navigate to AI Career Assistant tab
# 3. Enter test query
# 4. Click "Process Query"
# 5. Wait for completion
# 6. Check Agent_output/ folder
```

### Test Execution Template
```
Test: [Test Name]
Query: [Your query]
Expected Category: [1/2/3/4]
Expected Agent: [Agent name]
Timestamp: [When tested]

Result:
✅/❌ File created
✅/❌ Correct category
✅/❌ Appropriate content
✅/❌ Proper formatting

Output File: [filename]
Notes: [Any observations]
```

---

## 📝 Sample Test Report Template

```markdown
# Test Execution Report

## Test Session Details
- Date: [Date]
- Time: [Time]
- Version: main_final.py

## Tests Executed

### Test 1: Tutorial Generation
- Query: "Create a tutorial on LangChain"
- Expected: Learning → Tutorial
- Result: ✅ PASS
- Output: Tutorial_20241011120000.md
- Quality: Excellent - includes code, examples, references
- Time: 25 seconds

### Test 2: Resume Creation
- Query: "Build my resume: ML Engineer, 2 years"
- Expected: Resume Making
- Result: ✅ PASS
- Output: Resume_20241011120030.md
- Quality: Good - ATS-friendly, well-structured
- Time: 18 seconds

[Continue for all tests...]

## Summary
- Total Tests: 22
- Passed: 21
- Failed: 1
- Success Rate: 95.5%

## Issues Found
1. [Description of any issues]

## Recommendations
1. [Any improvements needed]
```

---

## 💡 Advanced Test Scenarios

### Scenario 1: Complete Job Application Workflow
```
1. "Find AI Engineer jobs in Seattle"
   → Get job listings
   
2. "Create resume for AI Engineer with 3 years experience, Python, TensorFlow"
   → Generate tailored resume
   
3. "Give me interview questions for AI Engineer role at tech companies"
   → Prepare for interviews
   
4. "Mock interview for AI Engineer position"
   → Practice interviewing
```

### Scenario 2: Learning Path
```
1. "What is LangChain?"
   → Get overview
   
2. "Create a tutorial on LangChain basics"
   → Deep dive learning
   
3. "Give me interview questions on LangChain"
   → Test knowledge
```

### Scenario 3: Career Transition
```
1. "Create resume for transitioning from backend to ML engineer"
   → Get resume
   
2. "What topics should I learn for ML engineer interviews?"
   → Get learning path
   
3. "Give me beginner-level ML interview questions"
   → Start preparation
```

---

## 🎨 Expected Output Examples

### Example 1: Tutorial Output Preview
```markdown
# LangChain Tutorial for Beginners

## Introduction
LangChain is a framework for developing applications powered by language models...

## Installation
```python
pip install langchain
pip install openai  # for OpenAI integration
```

## Basic Example
```python
from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate

# Initialize LLM
llm = OpenAI(temperature=0.7)

# Create prompt
prompt = PromptTemplate(
    input_variables=["topic"],
    template="Write a short poem about {topic}"
)

# Chain execution
chain = prompt | llm
result = chain.invoke({"topic": "AI"})
print(result)
```

## Resources
- Official Docs: https://python.langchain.com/
- GitHub: https://github.com/langchain-ai/langchain
```

### Example 2: Resume Output Preview
```markdown
# JOHN DOE
Machine Learning Engineer | AI Specialist

Email: john.doe@email.com | Phone: (555) 123-4567
LinkedIn: linkedin.com/in/johndoe | GitHub: github.com/johndoe

## PROFESSIONAL SUMMARY
Results-driven Machine Learning Engineer with 2 years of experience...

## TECHNICAL SKILLS
**Languages**: Python, SQL, R
**ML Frameworks**: TensorFlow, PyTorch, scikit-learn
**Tools**: Git, Docker, Kubernetes, AWS SageMaker
**Specializations**: NLP, Computer Vision, Deep Learning

## PROFESSIONAL EXPERIENCE

### Machine Learning Engineer | TechCorp Inc.
*Jan 2023 - Present*
- Developed NLP model reducing processing time by 40%
- Implemented RAG system serving 100K+ users
- Led team of 3 engineers on computer vision project

[... continues ...]
```

---

## ✅ Success Criteria

A test is considered **PASSED** if:
1. ✅ Correct agent is selected
2. ✅ Output file is created
3. ✅ Content is relevant and useful
4. ✅ Formatting is correct
5. ✅ No errors during processing
6. ✅ Response time is reasonable (<60s)

---

## 🐛 Common Issues & Solutions

### Issue 1: Agent not responding
**Solution**: Check internet connection, verify API key

### Issue 2: Wrong agent selected
**Solution**: Be more specific in query, use keywords

### Issue 3: Incomplete output
**Solution**: Query may be too complex, break into smaller parts

### Issue 4: No file created
**Solution**: Check Agent_output/ permissions

---

## 🎯 Quick Copy-Paste Test Queries

```
# Learning - Tutorial
Create a tutorial on implementing RAG with LangChain

# Learning - Q&A
What is the difference between fine-tuning and prompt engineering?

# Resume - Entry Level
Create resume for fresh graduate ML engineer, Python TensorFlow PyTorch, 2 projects

# Resume - Mid Level
Build resume: ML Engineer 3 years, LLM expert, Python LangChain AWS

# Interview - Mock
Conduct mock interview for Senior AI Engineer at Google

# Interview - Questions
Give me 15 interview questions on transformers and GPT architecture

# Job Search - Location
Find Machine Learning Engineer jobs in San Francisco Bay Area

# Job Search - Remote
Search for remote Generative AI Engineer positions working on LLMs
```

---

**Start testing and explore the AI Career Assistant! 🚀**

Run these tests to see the power of the multi-agent system in action!
