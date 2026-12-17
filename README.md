# TalentHire – AI-Powered Talent Acquisition & Recommendation System

**Team Execute**

TalentHire is an AI-powered recruitment platform designed to streamline the hiring process by transforming resumes and job descriptions into structured, actionable recruitment data.

It combines hybrid resume parsing, AI-assisted job description creation, job description parsing, semantic matching and candidate evaluation to help recruiters identify relevant candidates more efficiently.

The platform aims to move beyond traditional keyword-based recruitment by understanding candidate skills, experience, qualifications and project relevance, while providing explainable recommendations.

> **Current Status:** Resume Parser, AI JD Creator and JD Parser completed. Resume-to-JD matching is the next major development milestone.

---

## Key Features

### 1. Hybrid Resume Parser – Completed

Extracts structured candidate information from unstructured resumes using a combination of rule-based processing and LLM-based extraction.

**Processing pipeline:**

1. Document ingestion – Supports PDF, DOCX and TXT.
2. Text cleaning – Normalizes formatting, whitespace and encoding.
3. Rule-based extraction – Identifies contact information, URLs and resume sections.
4. Data redaction – Masks personal identifiers before external LLM processing.
5. LLM extraction – Extracts contextual information using Groq.
6. Schema validation – Validates extracted data using Pydantic.
7. Grounding and verification – Checks extracted information against the original resume content sent to the LLM.
8. Data merging – Combines rule-based and LLM-generated results into a structured candidate profile.

**Extracted information:**
- Personal and contact information
- Technical and non-technical skills
- Education
- Work experience
- Projects
- Certifications
- Achievements

The output is a structured candidate profile that can be stored and used by downstream recruitment modules.

### 2. AI Job Description Creator – Completed

Allows recruiters to create structured and professional job descriptions using AI.

The recruiter provides essential job information through a form, and the system generates a complete, readable job description.

**Input fields include:**
- Job title
- Department
- Required skills
- Preferred skills
- Educational qualifications
- Experience requirements
- Additional job-specific requirements

**Workflow:**

Recruiter Input → Form Validation → Structured JD Creation → AI-Generated Description → Recruiter Review → Approval

The generated description can be reviewed and edited before publication.

### 3. Job Description Parser – Completed

Allows recruiters to convert existing job descriptions into structured job requirements.

Instead of manually filling out every field, recruiters can paste an existing job description.

**Workflow:**

Paste Existing JD → AI Parsing → Structured Field Extraction → Recruiter Review → Edit → Approval

The parser identifies information such as:
- Job title
- Department
- Required skills
- Preferred skills
- Educational qualifications
- Experience requirements
- Responsibilities
- Additional requirements

Both the JD Creator and JD Parser produce a common structured job description format, ensuring consistency across the platform.

### 4. Resume-to-JD Matching Engine – Upcoming

This module will compare structured candidate profiles against approved job descriptions.

Planned capabilities:

- Skill normalization and alias matching.
- Required versus preferred skill comparison.
- Experience and qualification matching.
- Project relevance analysis.
- Semantic similarity using embeddings.
- Explainable matching scores.
- Identification of missing or partially matched requirements.

The goal is to identify relevant candidates based on actual qualifications and evidence rather than exact keyword overlap.

### 5. Multi-Agent Candidate Evaluation – Planned

A staged evaluation framework is planned to enable deeper candidate assessment.

**Stage 1 – Initial Screening**

Every parsed resume undergoes:
- Rule-based requirement matching.
- One AI screening agent.
- Initial candidate compatibility scoring.

Candidates scoring above the configurable 60% threshold proceed to the next evaluation stage.

**Stage 2 – Three-Agent Evaluation**

Candidates passing the initial screening undergo deeper evaluation.

| Agent | Responsibility |
|---|---|
| Candidate Advocate | Identifies strengths and supporting evidence |
| Critical Reviewer | Identifies skill gaps and missing evidence |
| Judge | Reviews both arguments and produces a structured evaluation |

The final evaluation will include:
- Candidate score
- Relevant skills and experience
- Strengths
- Missing requirements
- Supporting evidence
- Review recommendations

AI-generated scores are intended to support recruiter decisions, not independently determine hiring or rejection.

### 6. Recruitment Automation – Planned

Future development will extend TalentHire into an end-to-end recruitment workflow platform.

Planned capabilities:

- Candidate application tracking.
- Recruiter review and approval.
- Interview scheduling.
- Google Calendar integration.
- Google Meet interview creation.
- Gmail notifications.
- Interview reminders and status updates.
- Candidate and recruiter dashboards.

---

## System Architecture

```text
             CANDIDATE / RECRUITER
                      |
                      v
              FastAPI Backend
                      |
          +-----------+-----------+
          |                       |
          v                       v
    RESUME PROCESSING        JOB DESCRIPTION
          |                       |
          v                       v
     Document Loader          JD Creator
          |                       |
          v                       |
     Text Cleaning                 |
          |                       |
          v                       v
    Rule-Based Extraction    JD Parser
          |                       |
          v                       v
      Data Redaction       Structured JD
          |                       |
          v                       |
      Groq LLM Extraction          |
          |                       |
          v                       |
    Pydantic Validation           |
          |                       |
          v                       |
       Grounding                  |
          |                       |
          v                       |
    Structured Resume            |
          |                       |
          +-----------+-----------+
                      |
                      v
             APPROVED JOB DATA
                      |
                      v
             RESUME-JD MATCHING
                 (Upcoming)
                      |
                      v
             INITIAL SCREENING
                 (Planned)
                      |
               Score > 60%
                      |
                      v
            THREE-AGENT EVALUATION
                 (Planned)
                      |
                      v
               HR REVIEW
                      |
                      v
           INTERVIEW AUTOMATION
                 (Planned)
                      |
                      v
          GMAIL / GOOGLE CALENDAR
```

### Architectural Approach

TalentHire follows a modular architecture:

- **Data Processing Layer:** Resume ingestion, cleaning, extraction and structured data generation.
- **JD Management Layer:** AI-assisted job description creation and parsing.
- **Intelligence Layer:** Candidate matching, semantic search and multi-agent evaluation.
- **Application Layer:** APIs, authentication, job management and application workflows.
- **Presentation Layer:** Candidate and recruiter dashboards.
- **Integration Layer:** Email, calendar and interview automation.

---

## Tech Stack

| Area | Technologies |
|---|---|
| Programming Languages | Python, JavaScript |
| Data Processing | Pandas, SQL, PySpark |
| Resume Processing | PyMuPDF, python-docx, Regex |
| LLM Integration | Groq API |
| Data Validation | Pydantic |
| Backend | FastAPI |
| Database | MongoDB |
| Authentication | JWT |
| ML / NLP | Scikit-learn, Sentence Transformers, FAISS |
| Frontend | React.js, HTML, CSS |
| Visualization | Recharts |
| Cloud & Deployment | AWS, Docker |
| Testing | Pytest |

*Technologies marked for upcoming modules are part of the planned stack and may not yet be integrated.*

---

## Project Structure

```text
talenthire/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── auth/
│   │   ├── routes/
│   │   ├── models/
│   │   └── core/
│   │
│   └── requirements.txt
│
├── resume_parser/
│   ├── loader.py
│   ├── cleaner.py
│   ├── rules.py
│   ├── redact.py
│   ├── llm_extractor.py
│   ├── schemas.py
│   ├── validate.py
│   └── parse_resume.py
│
├── jd_management/
│
├── matching/                  
│   ├── skill_normalizer.py
│   ├── matcher.py
│   └── scoring.py
│
├── agents/                   
│   ├── screening_agent.py
│   ├── advocate.py
│   ├── critic.py
│   ├── judge.py
│   └── orchestrator.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── skills/
│
├── frontend/                  
│
├── tests/
│
├── README.md
└── requirements.txt
```


---


### Installation

```bash
# Clone the repository
git clone https://github.com/saklaniabhimanyu/talent-hire

cd talenthire

# Create a virtual environment
python -m venv venv

# Activate environment (Windows)
venv\Scripts\activate

# Activate environment (Linux/macOS)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```


```


### Run the Backend

```bash
uvicorn app.main:app --reload
```

API endpoint:

```text
http://localhost:8000
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

*Adjust the import path according to the actual backend package structure.*

---

## Development Roadmap

| Phase | Scope | Status |
|---|---|---|
| Phase 1 | Requirement analysis, planning and architecture | Completed |
| Phase 2 | Data collection, cleaning and backend foundation | In progress |
| Phase 3 | Hybrid resume parser | Completed |
| Phase 4 | AI JD Creator and JD Parser | Completed |
| Phase 5 | Resume-to-JD matching and candidate ranking | Upcoming |
| Phase 6 | AI screening and three-agent evaluation | Planned |
| Phase 7 | React dashboards and recruitment workflows | Planned |
| Phase 8 | Interview automation and email integration | Planned |
| Phase 9 | AWS deployment, testing and scaling | Planned |

---

## Team Execute

| Member | Role | Responsibilities |
|---|---|---|
| Abhimanyu Saklani | AI/ML Engineer | Resume parsing, candidate classification, compatibility prediction and ranking |
| Abhinav Sharadchandra Paste | Backend Developer | Authentication, JWT, roles, job APIs, application tracking and recruiter APIs |
| Neelanshu Ranjan | Data Engineer | Resume extraction, data cleaning, skill standardization and ETL |
| Nikhil Sah | AI/ML Engineer | Semantic search, job recommendations, skill-gap analysis and explainable scoring |
| Monish | Cloud & Integration Engineer | Docker, AWS deployment, S3, API integration, testing and monitoring |
| Samim Kausar | Frontend Developer | Candidate and recruiter dashboards, job portal, resume upload and analytics |

---

## Project Vision

TalentHire aims to build a recruitment ecosystem that connects candidates and opportunities through intelligent data processing and explainable AI.

By combining hybrid resume parsing, AI-assisted job description management, semantic matching and multi-agent evaluation, the platform aims to make recruitment more efficient, consistent and evidence-driven.

**Team Execute – Building smarter recruitment through AI.**