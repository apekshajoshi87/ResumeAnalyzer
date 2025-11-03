# LLM-Powered Resume Analyzer (CLI)

Compare your resume against a job description and get:
- Match score (0-100)
- Missing skills or experiences
- Improvement suggestions

**Built With:** Python, OpenAI API, python-dotenv

## Setup

1 Clone repository:
```bash
git clone <repo_url>
cd ResumeAnalyzer

2 Create virtual environment:
python -m venv venv
venv\Scripts\activate  # Windows
# or source venv/bin/activate  # Mac/Linux

3 Install dependencies
pip install openai

4 Add your OpenAPI key in .env
OPENAI_API_KEY=sk-...

5 Run
python analyzer.py --resume resume.txt --jd jd.txt

