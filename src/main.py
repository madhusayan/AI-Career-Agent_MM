import pandas as pd
import json

from agents.resume_agent import run_resume_agent
from agents.cover_letter_agent import generate_cover_letter
from utils import DATA_PATH, JOBS_PATH, OUTPUTS_PATH,create_output_folder
from pathlib import Path

rootPath = Path(r"C:/Users/mathu/OneDrive/Documents/AI_Projects/AI-Career-Agent/")


def main():
    results = []
    resume_path = DATA_PATH / "resume.docx"
    # These two are already available in the individual files and they are imported on the top
    # prompt_file = PROMPTS_PATH / "resume_match_prompt.txt"
    # resume_text = run_resume_agent(resume_path)

    for job_file in JOBS_PATH.glob("*.docx"):
        print("Processing job {}".format(job_file.name))
        result = run_resume_agent(resume_path, job_file)

        if result is not None:
            cover_letter_path = generate_cover_letter(resume_path, job_file)
            result["Cover_Letter_File"] = cover_letter_path

            results.append(result)
            print(json.dumps(result, indent=4))
        else:
            print("No valid JSON result to display.")

        create_output_folder()

        df = pd.DataFrame(results)
        output_path = OUTPUTS_PATH / "resume_match_results.xlsx"
        df.to_excel(output_path, index=False)

        print("Excel file created:", output_path)


    #     description_text = run_resume_agent(job_file)
    #     prompt = build_prompt(prompt_file=prompt_file,
    #         resume_text=resume_text,
    #         description_text=description_text)
    #     response = call_llm(prompt)
    #     result = parse_json(response)
    #     if result is not None:
    #         print(json.dumps(result, indent=4))
    #         result["File_Name"] = job_file.name
    #         results.append(result)
    #     else:
    #         print("No valid JSON result to display.")
    # df = pd.DataFrame(results)
    #
    # output_path = OUTPUTS_PATH / "resume_match_results.xlsx"
    # # output_path.parent.mkdir(parents=True, exist_ok=True)
    # df.to_excel(output_path, index=False)
    # print("Excel file is created")

if __name__ == "__main__":
    main()