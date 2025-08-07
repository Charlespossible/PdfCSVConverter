import pdfplumber
import re
from typing import List, Dict

def parse_pdf(pdf_path: str) -> List[Dict]:
    questions = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text() or ''
            # basic regex Q&A splitter
            items = re.split(r"(?m)^\s*(\d{1,3})[\).]\s+", text)
            # items: ['', '1', 'Question text', '2', 'Next Q', ...]
            for idx in range(1, len(items), 2):
                q_no = items[idx]
                q_text = items[idx+1].strip()
                answers = []
                # detect MCQ options
                opts = re.findall(r"(?m)^([A-D])[\).]\s+(.*)$", q_text)
                if opts:
                    answers = [{'option': opt, 'text': ans} for opt, ans in opts]
                questions.append({
                    'number': int(q_no),
                    'text': q_text,
                    'answers': answers
                })
    return questions