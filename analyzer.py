import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI

# load .env from project root
load_dotenv()  # reads .env and sets environment variables

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("OPENAI_API_KEY not found. Add it to .env in project root.")

client = OpenAI(api_key=api_key)

# Argument parser
parser = argparse.ArgumentParser(description="Analyze a resume against a job description using LLM")
parser.add_argument("--resume", required=True, help="Path to the resume test file")
parser.add_argument("--jd", required=True, help="Path to the job description text file")
args = parser.parse_args()

def read_file(filename):
    if not os.path.exists(filename):
        raise FileNotFoundError(f"{filename} not found.")
    with open(filename, encoding="utf-8") as f:
        return f.read()

resume = read_file(args.resume)
jd = read_file(args.jd)

prompt = f"""Compare resume and JD and give a score...
Resume: {resume}

Job_Description: {jd}

Provide match score, missing skills, and suggestions.
"""

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}],
)
print(response.choices[0].message.content)