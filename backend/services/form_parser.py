import requests
import re
import json


# ---------- QUESTION TYPE MAPPING ----------
def map_question_type(type_id):
    mapping = {
        0: "short_text",
        1: "paragraph",
        2: "multiple_choice",
        3: "dropdown",
        4: "checkbox",
        5: "linear_scale",
        7: "date",
        9: "time",
    }
    return mapping.get(type_id, "unknown")


# ---------- MAIN PARSER ----------
def parse_google_form(url: str):

    # download form HTML
    html = requests.get(url).text

    # extract hidden JSON
    match = re.search(r"FB_PUBLIC_LOAD_DATA_ = (.*?);", html)

    if not match:
        return {"error": "Could not extract form data"}

    data = json.loads(match.group(1))

    # questions usually live here
    questions_raw = data[1][1]

    parsed_questions = []

    for q in questions_raw:

        try:
            question_text = q[1]
            question_type_id = q[3]
            question_type = map_question_type(question_type_id)

            # entry id (VERY IMPORTANT)
            entry_id = q[4][0][0]

            question_obj = {
                "question": question_text,
                "type": question_type,
                "entry": f"entry.{entry_id}",
            }

            # options for MCQ / dropdown / checkbox
            if question_type_id in [2, 3, 4]:
                options = [opt[0] for opt in q[4][0][1]]
                question_obj["options"] = options

            parsed_questions.append(question_obj)

        except Exception:
            # skip malformed questions safely
            continue

    return {
        "total_questions": len(parsed_questions),
        "questions": parsed_questions,
    }