# 🎯 Quick Test Reference Card

## Copy-Paste Test Queries for AI Career Assistant

---

## 📖 Learning Resource Agent Tests

### Test 1: Simple Tutorial
```
Create a tutorial on LangChain basics for beginners
```
**Expected**: Tutorial with installation, code examples, resources
**Time**: ~25 seconds
**Output**: `Tutorial_[timestamp].md`

---

### Test 2: Advanced Tutorial
```
Write a comprehensive tutorial on implementing RAG (Retrieval Augmented Generation) with LangChain and ChromaDB, including complete code examples
```
**Expected**: Detailed tutorial with architecture, code, best practices
**Time**: ~35 seconds
**Output**: `Tutorial_[timestamp].md`

---

### Test 3: Q&A - Concept
```
What is prompt engineering and why is it important in working with LLMs?
```
**Expected**: Detailed explanation with examples
**Time**: ~10 seconds
**Output**: `Q&A_Session_[timestamp].md`

---

### Test 4: Q&A - Comparison
```
Explain the difference between LangChain and LlamaIndex, and when should I use each framework?
```
**Expected**: Comparison with use cases
**Time**: ~12 seconds
**Output**: `Q&A_Session_[timestamp].md`

---

### Test 5: Documentation
```
Provide documentation for using Google Gemini API with Python, including setup and code examples
```
**Expected**: Complete guide with code
**Time**: ~30 seconds
**Output**: `Tutorial_[timestamp].md`

---

## 📄 Resume Maker Agent Tests

### Test 6: Fresh Graduate Resume
```
Create a resume for a fresh graduate applying for Machine Learning Engineer position. Skills: Python, TensorFlow, PyTorch, scikit-learn. Has 2 internship projects in computer vision and NLP
```
**Expected**: Entry-level resume with projects highlighted
**Time**: ~20 seconds
**Output**: `Resume_[timestamp].md`

---

### Test 7: Mid-Level Resume
```
Build my resume: ML Engineer with 3 years experience at tech companies. Expertise in LLMs, fine-tuning, RAG systems. Led 2 projects. Skills: Python, LangChain, OpenAI API, AWS SageMaker, Docker
```
**Expected**: Professional resume with leadership
**Time**: ~25 seconds
**Output**: `Resume_[timestamp].md`

---

### Test 8: Senior Resume
```
Create resume for Senior Generative AI Engineer position. 5+ years experience. Led teams of 5+ engineers, deployed production LLM systems serving 1M users, published 3 research papers. Expert in transformer architectures, prompt engineering, MLOps
```
**Expected**: Executive-level resume
**Time**: ~28 seconds
**Output**: `Resume_[timestamp].md`

---

### Test 9: Career Transition
```
Resume for transitioning from Software Engineer to AI/ML Engineer. 4 years backend development with Python, completed AI bootcamp, built 3 ML projects including sentiment analysis and image classifier
```
**Expected**: Resume emphasizing transferable skills
**Time**: ~22 seconds
**Output**: `Resume_[timestamp].md`

---

## 💼 Interview Agent Tests

### Test 10: Mock Interview - Junior
```
Conduct a mock interview for Junior Machine Learning Engineer position at a tech startup
```
**Expected**: Interview questions with first question
**Time**: ~15 seconds
**Output**: `Mock_Interview_[timestamp].md`

---

### Test 11: Mock Interview - Senior
```
Mock interview for Senior Generative AI Engineer role at a FAANG company, focusing on system design and LLM deployment
```
**Expected**: Advanced interview scenario
**Time**: ~15 seconds
**Output**: `Mock_Interview_[timestamp].md`

---

### Test 12: Questions - Specific Topic
```
Give me 20 interview questions on transformers and attention mechanisms with detailed answers
```
**Expected**: 20 questions with answers
**Time**: ~25 seconds
**Output**: `Interview_questions_[timestamp].md`

---

### Test 13: Questions - Broad Coverage
```
Prepare comprehensive interview questions for Generative AI Engineer role covering LLMs, prompt engineering, RAG systems, and fine-tuning
```
**Expected**: Categorized questions across topics
**Time**: ~30 seconds
**Output**: `Interview_questions_[timestamp].md`

---

### Test 14: Behavioral Questions
```
Give me behavioral interview questions for AI Team Lead position with answers using STAR method
```
**Expected**: Leadership-focused questions
**Time**: ~20 seconds
**Output**: `Interview_questions_[timestamp].md`

---

## 🔍 Job Search Agent Tests

### Test 15: Location-Based
```
Find Machine Learning Engineer jobs in San Francisco Bay Area
```
**Expected**: Location-specific job listings
**Time**: ~25 seconds
**Output**: `Job_search_[timestamp].md`

---

### Test 16: Remote Positions
```
Search for remote Generative AI Engineer positions focusing on LLM development and deployment
```
**Expected**: Remote job listings for GenAI
**Time**: ~28 seconds
**Output**: `Job_search_[timestamp].md`

---

### Test 17: Entry-Level
```
Find entry-level AI jobs in New York for fresh graduates with Python and machine learning skills
```
**Expected**: Junior/entry positions
**Time**: ~22 seconds
**Output**: `Job_search_[timestamp].md`

---

### Test 18: Specific Focus
```
AI Engineer jobs at healthcare AI startups in California, early to mid stage companies
```
**Expected**: Healthcare AI startup listings
**Time**: ~30 seconds
**Output**: `Job_search_[timestamp].md`

---

## 🎨 Advanced Scenarios

### Test 19: Complete Workflow
**Step 1:**
```
Find AI Engineer jobs in Seattle
```

**Step 2:**
```
Create resume for AI Engineer with 3 years experience, Python, TensorFlow, deployed ML models in production
```

**Step 3:**
```
Give me interview questions for AI Engineer role at tech companies
```

**Step 4:**
```
Conduct mock interview for AI Engineer position
```

---

### Test 20: Learning Journey
**Step 1:**
```
What is LangChain and what are its main components?
```

**Step 2:**
```
Create a tutorial on building a chatbot with LangChain
```

**Step 3:**
```
Give me interview questions on LangChain framework
```

---

## 📊 Quick Test Matrix

| Test # | Agent Type | Query Topic | Expected Time | Output File |
|--------|-----------|-------------|---------------|-------------|
| 1 | Learning | Basic Tutorial | ~25s | Tutorial_*.md |
| 2 | Learning | Advanced Tutorial | ~35s | Tutorial_*.md |
| 3 | Learning | Q&A Concept | ~10s | Q&A_*.md |
| 6 | Resume | Fresh Grad | ~20s | Resume_*.md |
| 7 | Resume | Mid-Level | ~25s | Resume_*.md |
| 10 | Interview | Mock Junior | ~15s | Mock_Interview_*.md |
| 12 | Interview | Questions | ~25s | Interview_questions_*.md |
| 15 | Job Search | Location | ~25s | Job_search_*.md |

---

## ✅ Validation Checklist

After each test, verify:

- [ ] File created in `Agent_output/` folder
- [ ] Filename has correct prefix (Tutorial_, Resume_, etc.)
- [ ] Markdown formatting is proper
- [ ] Content is relevant to query
- [ ] Includes expected sections
- [ ] Professional language used
- [ ] No errors in UI
- [ ] Completed within expected time

---

## 🚀 5-Minute Quick Test

Run these 5 queries in sequence:

```
1. "Create a tutorial on prompt engineering"
2. "Build my resume: ML Engineer, 2 years, Python PyTorch"
3. "Give me 10 interview questions on deep learning"
4. "Find AI jobs in California"
5. "What is RAG in generative AI?"
```

**Expected Results**: 5 different output files, all properly formatted

---

## 💡 Tips for Best Results

### For Tutorials
✅ Be specific about the topic
✅ Mention if you want code examples
✅ Specify skill level (beginner/advanced)

### For Resumes
✅ Include years of experience
✅ List specific skills/technologies
✅ Mention specific achievements
✅ Specify target role

### For Interviews
✅ Mention role level (junior/senior)
✅ Specify company type (startup/FAANG)
✅ Include focus areas if needed

### For Job Search
✅ Always mention location or "remote"
✅ Specify role and level
✅ Include preferred technologies

---

## 🐛 Troubleshooting Tests

### If no file appears:
1. Check `Agent_output/` folder
2. Verify internet connection
3. Check console for errors
4. Try simpler query

### If wrong agent activates:
1. Use category keywords (tutorial, resume, interview, job)
2. Be more specific
3. Try rewording query

### If output is incomplete:
1. Check if query was too complex
2. Break into smaller queries
3. Verify API key is valid

---

## 📈 Expected Success Rate

- **Tutorial Generation**: 95%+ success
- **Resume Creation**: 98%+ success
- **Interview Questions**: 97%+ success
- **Job Search**: 90%+ success (depends on availability)
- **Q&A**: 99%+ success

---

## 🎯 Pro Testing Tips

1. **Start Simple**: Test basic queries first
2. **Check Outputs**: Review generated files for quality
3. **Vary Complexity**: Try both simple and complex queries
4. **Test Edge Cases**: Try ambiguous or unusual queries
5. **Time It**: Note response times for different query types
6. **Compare**: Run same query type multiple times

---

## 📝 Test Recording Template

```
Date: [Date]
Query: [Your query]
Expected Agent: [Agent name]
Actual Agent: [What activated]
Output File: [Filename]
Time Taken: [Seconds]
Quality: [1-5 stars]
Notes: [Observations]
Pass/Fail: [✅/❌]
```

---

## 🌟 Recommended Test Order

**Day 1 - Basic Tests (30 min)**
- Tests 1, 3, 6, 10, 15

**Day 2 - Advanced Tests (45 min)**
- Tests 2, 7, 12, 16, 19

**Day 3 - Complete Suite (60 min)**
- All 20 tests

---

**Ready to test? Start with Test #1 and work your way through! 🚀**

Copy any query above, paste into the AI Career Assistant tab, and see the magic happen!
