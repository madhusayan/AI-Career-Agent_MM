from pathlib import Path


ROOT_PATH = Path(__file__).resolve().parent.parent

DATA_PATH = ROOT_PATH / "data"
JOBS_PATH = DATA_PATH / "jobs"
PROMPTS_PATH = ROOT_PATH / "prompts"
OUTPUTS_PATH = ROOT_PATH / "outputs"


def create_output_folder():
    """
    Creates output folder if it does not exist.
    """
    OUTPUTS_PATH.mkdir(parents=True, exist_ok=True)