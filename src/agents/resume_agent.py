from services.document_loader import read_docx
from services.llm_service import call_llm
from services.prompt_loader import build_prompt
from services.parser import parse_json
from utils import PROMPTS_PATH


def run_resume_agent(resume_path, job_file):
    """
    Runs the full Resume Agent for one job description.
    """

    resume_text = read_docx(resume_path)
    job_description_text = read_docx(job_file)

    prompt_file = PROMPTS_PATH / "resume_match_prompt.txt"

    prompt = build_prompt(
        prompt_file=prompt_file,
        resume_text=resume_text,
        description_text=job_description_text
    )

    response = call_llm(prompt)
    result = parse_json(response)

    if result is not None:
        result["File_Name"] = job_file.name

    return result