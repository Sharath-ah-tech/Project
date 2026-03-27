import os
from flask import Flask, render_template, request, redirect, url_for
from PyPDF2 import PdfReader
import docx
import spacy
from nltk.corpus import stopwords
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk

nltk.download('stopwords')
nlp = spacy.load("en_core_web_sm")

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


def extract_text(file_path):
    if file_path.endswith('.pdf'):
        reader = PdfReader(file_path)
        return " ".join([page.extract_text() for page in reader.pages])
    elif file_path.endswith('.docx'):
        doc = docx.Document(file_path)
        return " ".join([para.text for para in doc.paragraphs])
    else:
        raise ValueError("Unsupported file format")


def preprocess(text):
    text = re.sub(r'[^\w\s]', '', text.lower())
    stop_words = set(stopwords.words('english'))
    return " ".join([word for word in text.split() if word not in stop_words])


def calculate_ats_score(resume_text, jd_text):
    resume_processed = preprocess(resume_text)
    jd_processed = preprocess(jd_text)

    vectorizer = TfidfVectorizer()
    tfidf = vectorizer.fit_transform([resume_processed, jd_processed])
    return round(cosine_similarity(tfidf[0], tfidf[1])[0][0] * 100, 2)


@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        if 'resume' not in request.files or 'jd' not in request.files:
            return redirect(request.url)

        resume = request.files['resume']
        jd = request.files['jd']

        if resume.filename == '' or jd.filename == '':
            return redirect(request.url)

        resume_path = os.path.join(app.config['UPLOAD_FOLDER'], resume.filename)
        jd_path = os.path.join(app.config['UPLOAD_FOLDER'], jd.filename)
        resume.save(resume_path)
        jd.save(jd_path)

        resume_text = extract_text(resume_path)
        jd_text = extract_text(jd_path)

        ats_score = calculate_ats_score(resume_text, jd_text)

        return render_template('results.html',
                               ats_score=ats_score,
                               resume_text=resume_text[:500] + "...",
                               jd_text=jd_text[:500] + "...")

    return render_template('upload.html')


if __name__ == '__main__':
    app.run(debug=True)