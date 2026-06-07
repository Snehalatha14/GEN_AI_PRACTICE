import os
import PyPDF2
import json
import traceback

def read_files(file_path: str) -> str:
    """
    Reads the content of a file.
    Supports .txt and .pdf formats.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    if file_path.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    elif file_path.endswith(".pdf"):
        text = ""
        try:
            with open(file_path, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    text += page.extract_text() or ""
            return text
        except Exception as e:
            raise Exception(f"Error reading PDF file: {e}")

    else:
        raise ValueError("Unsupported file format. Use .txt or .pdf")


def get_table_data(quiz_str: str) -> list:
    """
    Converts quiz JSON string into a list of dicts for tabular representation.
    
    Args:
        quiz_str (str): Quiz in JSON string format.
    
    Returns:
        list: List of dicts with MCQ, Choices, and Correct keys.
    """
    try:
        quiz_dict = json.loads(quiz_str)
        quiz_table_data = []

        for key, value in quiz_dict.items():
            mcq = value["mcq"]
            options = " || ".join(
                [f"{option} -> {option_value}" for option, option_value in value["options"].items()]
            )
            correct = value["correct"]
            quiz_table_data.append({"MCQ": mcq, "Choices": options, "Correct": correct})

        return quiz_table_data

    except Exception as e:
        traceback.print_exception(type(e), e, e.__traceback__)
        return []
