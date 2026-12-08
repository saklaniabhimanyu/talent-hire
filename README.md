# TalentHire: AI-Powered Talent Acquisition & Recommendation System

TalentHire is a recruitment platform that matches candidates and jobs on meaning rather than keywords. It uses NLP, semantic search and hybrid recommendation to screen resumes, rank candidates, suggest jobs and point out skill gaps, with an explanation behind every match score.

**Team Execute**

> **Status:** Phase 2 (data pipeline + backend foundation). Model training, dashboards and cloud deployment come in Phases 3 to 5 and are listed in the roadmap below.



## Problem

Recruiters get hundreds of resumes per opening and usually screen them by hand or with keyword filters. Keyword filters miss good candidates who word a skill differently ("ML" vs "Machine Learning") and reward resumes stuffed with the right terms. Candidates, on the other hand, scroll through job boards without knowing which roles fit them or what to learn next.

TalentHire aims to understand resumes and job descriptions semantically and to explain its rankings.

## What is covered up to Phase 2

**Phase 1: Planning**
- Requirement analysis and scope definition
- Dataset collection (public resume and job posting data)
- System architecture and module split across the team

**Phase 2: Data and backend foundation**
- Resume extraction pipeline (PDF/DOCX to structured records)
- Data cleaning and deduplication
- Skill standardization (mapping variants to one canonical skill name)
- Dataset processing and ETL
- Backend setup: FastAPI app, MongoDB connection, JWT authentication, user roles (candidate / recruiter), job APIs, application tracking and recruiter APIs

## Architecture

```
Resumes / Job Postings
        |
        v
 Extraction + Cleaning + Skill Standardization   (Data layer)
        |
        v
 MongoDB  <----->  FastAPI backend (JWT, roles)  (Application layer)
        |
        v
 [Phase 3+] Embeddings, FAISS, ML models         (Intelligence layer)
        |
        v
 [Phase 4+] React dashboards                     (Presentation layer)
```

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python, JavaScript |
| Data processing | Pandas, SQL, PySpark |
| Backend | FastAPI, MongoDB, JWT |
| ML / NLP (upcoming) | Scikit-learn, Sentence Transformers, FAISS, NumPy |
| Frontend (upcoming) | React.js, HTML, CSS, Recharts |
| Cloud / DevOps (upcoming) | Docker, AWS (EC2, S3, Lambda, IAM, CloudWatch), Pytest |

## Project Structure

Suggested layout. Adjust folder names to match the repository.

```
talenthire/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── auth/            # JWT, password hashing, roles
│   │   ├── routes/          # jobs, applications, recruiters
│   │   ├── models/          # MongoDB schemas
│   │   └── core/            # config, database connection
│   └── requirements.txt
├── data/
│   ├── raw/                 # original resumes and job postings
│   ├── processed/           # cleaned, standardized data
│   └── skills/              # canonical skill vocabulary
├── pipeline/
│   ├── extract.py           # resume parsing
│   ├── clean.py             # cleaning and deduplication
│   ├── standardize_skills.py
│   └── etl.py
├── ml/                      # Phase 3: models, embeddings, search
├── frontend/                # Phase 4: React app
├── tests/
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or newer
- MongoDB (local install or a hosted cluster)
- Git

### Setup

```bash
# 1. Clone the repository
git clone <repository-url>
cd talenthire

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install backend dependencies
pip install -r backend/requirements.txt
```

### Environment variables

Create a `.env` file inside `backend/`:

```
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=talenthire
JWT_SECRET_KEY=change-this-to-a-long-random-string
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

Never commit the `.env` file.

### Run the backend

```bash
cd backend
uvicorn app.main:app --reload
```

The API runs at `http://localhost:8000`. Interactive docs are at `http://localhost:8000/docs`.

## Data Pipeline

1. **Extract.** Read resumes (PDF/DOCX) and pull out text, then split into sections such as skills, education and experience.
2. **Clean.** Remove duplicates, fix encoding issues, normalize whitespace and handle missing fields.
3. **Standardize skills.** Map spelling and naming variants to a canonical skill (for example "ML", "machine-learning" and "Machine Learning" all become `machine learning`).
4. **Process and load.** Run ETL with Pandas, SQL and PySpark (for larger volumes) and store the structured output for the backend and the ML modules.

Run the pipeline:

```bash
python pipeline/etl.py --input data/raw --output data/processed
```

## Backend API

Authentication uses JWT. Users have one of two roles: **candidate** or **recruiter**, and endpoints are protected by role.

| Area | What it does |
|---|---|
| Auth | Register, log in, issue and verify JWT tokens |
| Jobs | Recruiters create, update and close job postings. Anyone logged in can browse them |
| Applications | Candidates apply to jobs and track status. Recruiters review applicants |
| Recruiter | Recruiter profile and posted-job management |

## Team

| Member | Role | Module |
|---|---|---|
| Abhimanyu Saklani | AI/ML Engineer | Candidate classification, job compatibility prediction, candidate ranking |
| Abhinav Sharadchandra Paste | Backend Developer | Authentication, JWT, roles, job APIs, application tracking, recruiter APIs |
| Neelanshu Ranjan | Data Engineer | Resume extraction pipeline, data cleaning, skill standardization, ETL |
| Nikhil Sah | AI/ML Engineer | Semantic search, job recommendations, skill-gap analysis, explainable scores |
| Monish | Cloud & Integration Engineer | Docker, AWS deployment, S3, API integration, testing, monitoring |
| Samim Kausar | Frontend Developer | Candidate and recruiter dashboards, job portal, resume upload, analytics |
