import pandas as pd
import json

from document_loader import read_docx
from prompt_loader import build_prompt
from llm_service import call_llm
from parser import parse_json
from utils import DATA_PATH, JOBS_PATH, PROMPTS_PATH, OUTPUTS_PATH, create_output_folder
from pathlib import Path

rootPath = Path(r"C:/Users/mathu/OneDrive/Documents/AI_Projects/AI-Career-Agent/")
results = []

def main():
    resume_path = DATA_PATH / "resume.docx"
    # description_path = rootPath / "Job_description.docx"
    # jobs_path = rootPath / "jobs"
    prompt_file = PROMPTS_PATH / "resume_match_prompt.txt"
    resume_text = read_docx(resume_path)

    for job_file in JOBS_PATH.glob("*.docx"):
        print("Processing job {}".format(job_file.name))


        description_text = read_docx(job_file)
        prompt = build_prompt(prompt_file=prompt_file,
            resume_text=resume_text,
            description_text=description_text)
        response = call_llm(prompt)
        result = parse_json(response)
        if result is not None:
            print(json.dumps(result, indent=4))
            result["File_Name"] = job_file.name
            results.append(result)
        else:
            print("No valid JSON result to display.")
    df = pd.DataFrame(results)

    output_path = OUTPUTS_PATH / "resume_match_results.xlsx"
    # output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_excel(output_path, index=False)
    print("Excel file is created")

if __name__ == "__main__":
    main()