import os
import PyPDF2
import re
import math
from collections import Counter

def extract_pdf_text(pdf_path):
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            return ''.join(page.extract_text() for page in reader.pages)
    except:
        return ""

def extract_txt_text(txt_path):
    try:
        with open(txt_path, 'r', encoding='utf-8') as file:
            return file.read()
    except:
        return ""

def clean_text(text):
    text = re.sub(r'[^\w\s]', ' ', text.lower())
    return re.sub(r'\s+', ' ', text).strip()

def get_word_freq(text):
    return Counter(text.split())

def cosine_similarity(freq1, freq2):
    all_words = set(freq1.keys()) | set(freq2.keys())
    vec1 = [freq1.get(word, 0) for word in all_words]
    vec2 = [freq2.get(word, 0) for word in all_words]
    
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    mag1 = math.sqrt(sum(a * a for a in vec1))
    mag2 = math.sqrt(sum(b * b for b in vec2))
    
    return dot_product / (mag1 * mag2) if mag1 and mag2 else 0

def rank_resumes(job_description, resume_path):
    job_freq = get_word_freq(clean_text(job_description))
    results = []
    
    # Handle single file
    if os.path.isfile(resume_path):
        filename = os.path.basename(resume_path)
        if filename.lower().endswith('.pdf'):
            text = extract_pdf_text(resume_path)
        elif filename.lower().endswith('.txt'):
            text = extract_txt_text(resume_path)
        else:
            return []
        
        resume_freq = get_word_freq(clean_text(text))
        similarity = cosine_similarity(job_freq, resume_freq)
        return [{'filename': filename, 'score': round(similarity * 100, 2)}]
    
    # Handle folder
    for filename in os.listdir(resume_path):
        filepath = os.path.join(resume_path, filename)
        
        if filename.lower().endswith('.pdf'):
            text = extract_pdf_text(filepath)
        elif filename.lower().endswith('.txt'):
            text = extract_txt_text(filepath)
        else:
            continue
        
        resume_freq = get_word_freq(clean_text(text))
        similarity = cosine_similarity(job_freq, resume_freq)
        results.append({'filename': filename, 'score': round(similarity * 100, 2)})
    
    return sorted(results, key=lambda x: x['score'], reverse=True)

def main():
    job_desc = input("Enter job description: ")
    resume_path = input("Enter resume file/folder path: ")
    
    rankings = rank_resumes(job_desc, resume_path)
    
    print("\n=== RESUME RANKINGS ===")
    for i, result in enumerate(rankings, 1):
        print(f"{i}. {result['filename']} - Score: {result['score']}%")

if __name__ == "__main__":
    main()