# AI Resume Screener

An AI-powered application that automatically screens resumes against a job description and ranks candidates based on their skills, experience, and relevance.

## 🚀 Features
- **Resume Parsing** – Extracts text from PDF resumes.
- **Keyword Matching** – Matches candidate skills with job description keywords.
- **Cosine Similarity** – Calculates similarity scores between resume and job description.
- **Ranking** – Sorts candidates from most to least relevant.
- **User-friendly** – Simple interface for uploading resumes and job description.

## 🛠️ Tech Stack
- **Python 3**
- **Natural Language Processing (NLP)** (NLTK, spaCy)
- **Scikit-learn** (TF-IDF Vectorization, Cosine Similarity)
- **Flask / Streamlit** (for UI)
- **PyPDF2** (for PDF text extraction)

## 📂 Project Structure
AI-Resume-Screener/
│-- app.py # Main application file
│-- parser.py # Extracts text from resumes
│-- matcher.py # Matches resumes with job description
│-- utils.py # Helper functions
│-- job_description.txt # Sample job description
│-- requirements.txt # Python dependencies


## ⚙️ Installation & Usage

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/AI-Resume-Screener.git
   cd AI-Resume-Screener
Install dependencies
pip install -r requirements.txt
Run the application

If Flask:
python app.py

If Streamlit:
streamlit run app.py

Open in browser
http://localhost:8501/  # Streamlit

📊 How it Works
Upload the Job Description file.
Upload multiple candidate Resumes in PDF format.
The system extracts and cleans text using NLP.
Uses TF-IDF vectorization + Cosine Similarity to calculate match scores.
Displays a ranked list of candidates.

🖼️ Example Output
Candidate Name	Match Score
John Doe	92%
Jane Smith	88%
Mark Wilson	74%
