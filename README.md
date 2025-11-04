 Resume Ranker 📊

A smart resume ranking tool that helps recruiters quickly identify the best candidates by analyzing resume similarity to job descriptions and detecting must-have skills.

 🚀 Features

 Core Functionality
- Smart Resume Ranking - Uses cosine similarity algorithm to match resumes with job descriptions
- Must-Have Skills Detection - Bonus scoring for resumes containing critical skills
- Automatic Resume Parsing - Extracts Education, Experience, Skills, and Projects sections
- PDF Support - Handles PDF resume uploads seamlessly

 User Experience
- Professional Dark Theme - Clean, modern interface suitable for corporate environments
- Full-Page Design - Maximizes screen real estate for efficient workflow
- Responsive Layout - Works perfectly on desktop, tablet, and mobile devices
- Real-Time Processing - Instant results with progress feedback

 Advanced Features
- Section-Based Analysis - View parsed resume sections (Education, Experience, Skills, Projects)
- Expandable Results - Click to view detailed resume breakdowns
- Batch Processing - Upload and rank multiple resumes simultaneously
- Percentage Scoring - Clear 0-100% similarity scores for easy comparison

 🛠️ Technologies Used

 Backend
- Python 3.x - Core application logic
- Flask - Web framework for API and routing
- PyPDF2 - PDF text extraction library

 Frontend
- HTML5 - Modern semantic markup
- CSS3 - Professional styling with flexbox layout
- JavaScript (ES6+) - Interactive functionality and AJAX requests

 Algorithms & Libraries
- Cosine Similarity - Mathematical similarity calculation
- TF-IDF Concept - Term frequency analysis (custom implementation)
- Regular Expressions - Text parsing and section detection
- Collections.Counter - Word frequency analysis

 📋 Installation & Setup

```bash
 Clone or download the project
cd ResumeRanker

 Install dependencies
pip install -r requirements.txt

 Run the application
python app.py
```

Open your browser and navigate to `http://localhost:5000`

 💡 How It Works

1. Text Extraction - Extracts text from uploaded PDF resumes
2. Content Analysis - Parses resumes into structured sections
3. Similarity Calculation - Compares job description with resume content using mathematical algorithms
4. Skill Matching - Detects must-have skills and applies bonus scoring
5. Intelligent Ranking - Combines similarity score + skill bonus (capped at 100%)

 🎯 What Makes This Project Unique

 Smart Scoring System
- Dual-factor ranking combining content similarity and skill matching
- Weighted scoring where must-have skills can boost rankings by up to 30%
- Intelligent capping ensures scores never exceed 100%

 Professional Design
- Corporate-ready interface with dark theme for reduced eye strain
- Full-screen optimization maximizing productivity
- Intuitive workflow from upload to results in seconds

 Technical Innovation
- Custom similarity algorithm built without heavy ML dependencies
- Lightweight architecture - runs on any system without complex setup
- Real-time processing with immediate visual feedback

 Practical Benefits
- Time-saving - Rank dozens of resumes in seconds instead of hours
- Objective analysis - Removes human bias from initial screening
- Skill-focused - Prioritizes candidates with critical technical skills
- Scalable solution - Handle any number of resumes efficiently

 📊 Use Cases

- HR Departments - Streamline initial resume screening
- Recruitment Agencies - Quickly identify top candidates for clients
- Hiring Managers - Objective candidate comparison tool
- Startups - Efficient hiring process with limite

Built with ❤️ for efficient recruitment processes