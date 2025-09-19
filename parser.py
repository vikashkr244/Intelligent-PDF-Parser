import pdfplumber
import re
import json
import spacy

# Load spaCy model for NLP tasks
nlp = spacy.load("en_core_web_sm")

def extract_text_from_pdf(pdf_path):
    """
    Extracts all text from the provided PDF file.
    """
    full_text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            full_text += page.extract_text() + "\n"
    return full_text

def parse_mcqs(text):
    """
    Parses extracted text into a list of MCQs in JSON format.
    """
    questions = []
    # Split the text into blocks of questions using regex
    question_blocks = re.split(r'\n(?=\d{1,3}\. )', text)  # Splits at lines like "1. ", "2. ", etc.

    for block in question_blocks:
        lines = block.strip().split("\n")
        if len(lines) < 2:
            continue

        q_match = re.match(r'^(\d{1,3})\.\s*(.+)', lines[0])
        if not q_match:
            continue

        question_text = q_match.group(2).strip()
        options = {"A": "", "B": "", "C": "", "D": ""}
        explanation = ""
        correct_answer = ""

        for line in lines[1:]:
            opt_match = re.match(r'^[ABCD]\.\s*(.+)', line)
            ans_match = re.match(r'(?i)^Answer\s*[:\-]?\s*([ABCD])', line)
            expl_match = re.match(r'(?i)^Explanation\s*[:\-]?\s*(.+)', line)

            if opt_match:
                opt_key = line[0]
                options[opt_key] = opt_match.group(1).strip()
            elif ans_match:
                correct_answer = ans_match.group(1).upper()
            elif expl_match:
                explanation = expl_match.group(1).strip()

        questions.append({
            "question": question_text,
            "options": options,
            "correct_answer": correct_answer,
            "explanation": explanation
        })

    return questions

def save_as_json(mcqs, output_path="output.json"):
    """
    Saves the parsed MCQs as a JSON file.
    """
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(mcqs, f, indent=4, ensure_ascii=False)

# For direct script testing
if __name__ == "__main__":
    text = extract_text_from_pdf("sample.pdf")
    parsed = parse_mcqs(text)
    save_as_json(parsed)
