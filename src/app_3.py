import pandas as pd
from docx import Document
import ollama
import json
from pathlib import Path

from make_ai_agent.app_4 import output_path

rootPath = Path(r"C:/Users/mathu/OneDrive/Documents/AI_Projects/llm-job-agent/make_ai_agent/")



results = []

def read_docx(file):
    """
        Reads a Word document and returns its contents as text.
        """
    doc_text = ""
    document = Document(file)
    # print(document.paragraphs)
    for p in document.paragraphs:
        # print(p.text)
        docp = p.text
        doc_text += docp + "\n"
    return doc_text


def build_prompt(resume_info, job_description):
    """
        Build a prompt to get the job description details from the file and return as valid Json.
        """

    # version 2
    prompt = f"""
                You are an expert recruiter.

                Below is a job description.

                resume: {resume_info}

                job_description: {job_description}

                Return ONLY valid JSON.

                Format:
                {{
                  "Job_title": "",
                  "Match_Score": 0,
                  "Matching_Skills": [],
                  "Missing_Skills": [],
                  "Resume_Improvements":[],
                  "Recommendations":""
                }}
                Rules:
                - Match_Score should be from 0 to 100.
                - Matching_Skills should include skills found in both resume and job description.
                - Missing_Skills should include important skills from the job description that are missing in the resume.
                - Resume_Improvements should be practical changes the candidate can make.
                - Recommendation should be one of: "Apply", "Apply after improvements", or "Do not apply".

                """
    return prompt


def call_llm(prompt):
    """
        Calls Ollama LLM and returns the response.
        """
    response = ollama.chat(
        model="llama3.2",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response


def parse_json(response):
    """
        Parses through the json document and returns results. If the file isnt a json then it returns an error..
        """
    print(response["message"]["content"])

    result = response["message"]["content"]

    try:
        result = json.loads(result)
        return result
    except json.decoder.JSONDecodeError:
        print("Invalid Json")
        return None


resume_path = rootPath / "resume.docx"
# description_path = rootPath / "Job_description.docx"
jobs_path = rootPath / "jobs"
resume_text = read_docx(resume_path)
for job_file in jobs_path.glob("*.docx"):
    print("Processing job {}".format(job_file.name))


    description_text = read_docx(job_file)
    prompt = build_prompt(resume_text, description_text)
    response = call_llm(prompt)
    result = parse_json(response)
    if result is not None:
        print(json.dumps(result, indent=4))
        result["File_Name"] = job_file.name
        results.append(result)
    else:
        print("No valid JSON result to display.")
df = pd.DataFrame(results)
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path = rootPath / "outputs" / "resume_match_results.xlsx"
df.to_excel(output_path,index=False)
print("Excel file is created")






