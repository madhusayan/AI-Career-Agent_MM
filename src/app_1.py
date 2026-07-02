from docx import Document
import ollama
import json
from pathlib import Path



rootPath = Path(r"C:/Users/mathu/OneDrive/Documents/AI_Projects/llm-job-agent/main_ai_agent/")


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


def build_prompt(text):
    """
        Build a prompt to get the job description details from the file and return as valid Json.
        """

    # version 2
    prompt = f"""
                You are an expert recruiter.

                Below is a job description.

                {text}

                Return ONLY valid JSON.

                Format:
                {{
                  "Description":"",

                }}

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


file_path = rootPath /"Job_description.docx"

doc_text = read_docx(file_path)
prompt = build_prompt(doc_text)
response = call_llm(prompt)
result = parse_json(response)
if result is not None:
    print(json.dumps(result, indent=4))
else:
    print("No valid JSON result to display.")


