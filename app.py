from flask import Flask, render_template, request, jsonify
import os
import PyPDF2
import re
import math
from collections import Counter
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

os.makedirs('uploads', exist_ok=True)

def extract_pdf_text(pdf_path):
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            return ''.join(page.extract_text() for page in reader.pages)
    except:
        return ""

def clean_text(text):
    text = re.sub(r'[^\w\s]', ' ', text.lower())
    return re.sub(r'\s+', ' ', text).strip()

def cosine_similarity(freq1, freq2):
    all_words = set(freq1.keys()) | set(freq2.keys())
    vec1 = [freq1.get(word, 0) for word in all_words]
    vec2 = [freq2.get(word, 0) for word in all_words]
    
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    mag1 = math.sqrt(sum(a * a for a in vec1))
    mag2 = math.sqrt(sum(b * b for b in vec2))
    
    return dot_product / (mag1 * mag2) if mag1 and mag2 else 0

def parse_resume_sections(text):
    sections = {'education': '', 'experience': '', 'skills': '', 'projects': '', 'other': ''}
    
    # Common section headers
    patterns = {
        'education': r'(education|academic|degree|university|college|school)',
        'experience': r'(experience|employment|work|career|professional|job)',
        'skills': r'(skills|technical|technologies|competencies|proficiencies)',
        'projects': r'(projects|portfolio|work samples|achievements)'
    }
    
    lines = text.split('\n')
    current_section = 'other'
    
    for line in lines:
        line_lower = line.lower().strip()
        
        # Check if line is a section header
        for section, pattern in patterns.items():
            if re.search(pattern, line_lower) and len(line_lower) < 50:
                current_section = section
                break
        
        sections[current_section] += line + '\n'
    
    return sections

def calculate_skill_bonus(resume_text, must_have_skills):
    resume_lower = resume_text.lower()
    found_skills = sum(1 for skill in must_have_skills if skill.lower() in resume_lower)
    return (found_skills / len(must_have_skills)) * 30 if must_have_skills else 0

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/rank', methods=['POST'])
def rank_resumes():
    job_description = request.form.get('job_description', '')
    must_have_skills = request.form.get('must_have_skills', '')
    files = request.files.getlist('resumes')
    
    if not job_description or not files:
        return jsonify({'error': 'Please provide job description and resume files'})
    
    skills_list = [s.strip() for s in must_have_skills.split(',') if s.strip()] if must_have_skills else []
    job_freq = Counter(clean_text(job_description).split())
    results = []
    
    for file in files:
        if file.filename and file.filename.lower().endswith('.pdf'):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            text = extract_pdf_text(filepath)
            sections = parse_resume_sections(text)
            resume_freq = Counter(clean_text(text).split())
            base_similarity = cosine_similarity(job_freq, resume_freq)
            skill_bonus = calculate_skill_bonus(text, skills_list)
            
            final_score = min(100, (base_similarity * 100) + skill_bonus)
            
            results.append({
                'filename': filename,
                'score': round(final_score, 2),
                'sections': sections
            })
            
            os.remove(filepath)  # Clean up
    
    results.sort(key=lambda x: x['score'], reverse=True)
    return jsonify({'results': results})

if __name__ == '__main__':
    app.run(debug=True)