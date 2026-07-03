from services.document_loader import read_docx
from services.prompt_loader import load_prompt_file
from services.llm_service import call_llm
from services.utils import PROMPTS_PATH, OUTPUTS_PATH


def build_cover_letter_prompt(resume_text, description_text):
    """
    Builds a cover letter prompt.
    """
    prompt_file = PROMPTS_PATH / "cover_letter_prompt.txt"
    template = load_prompt_file(prompt_file)

    return template.format(
        resume_text=resume_text,
        description_text=description_text
    )


def generate_cover_letter(resume_path, job_file):
    """
    Generates a tailored cover letter for one job.
    """
    resume_text = read_docx(resume_path)
    description_text = read_docx(job_file)

    prompt = build_cover_letter_prompt(resume_text, description_text)
    response = call_llm(prompt)

    cover_letter = response["message"]["content"]

    cover_letter_folder = OUTPUTS_PATH / "cover_letters"
    cover_letter_folder.mkdir(parents=True, exist_ok=True)

    output_file = cover_letter_folder / f"{job_file.stem}_cover_letter.txt"

    with open(output_file, "w", encoding="utf-8") as file:
        file.write(cover_letter)

    return str(output_file)