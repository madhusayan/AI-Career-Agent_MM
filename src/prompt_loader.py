import json
from pathlib import Path

rootPath = Path(r"C:/Users/mathu/OneDrive/Documents/AI_Projects/AI-Career-Agent/")


def load_prompt_file(prompt_file):
    """
        Build a prompt to get the job description details from the file and return as valid Json.
        """
    with open(prompt_file, "r", encoding="utf-8") as f:
        return f.read()

def build_prompt(prompt_file, resume_text, description_text):
    """
        Builds the resume matching prompt using resume and job description text.
        """
    prompt_temp = load_prompt_file(prompt_file)

    prompt = prompt_temp.format(
        resume_text=resume_text,
        description_text=description_text
    )


    return prompt