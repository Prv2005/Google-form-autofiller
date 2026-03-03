from langchain_ollama import ChatOllama

# Use lightweight model for low RAM systems
llm = ChatOllama(model="phi3")


# ---------- PROMPT BUILDER ----------
def build_prompt(question_obj):

    question = question_obj["question"]
    qtype = question_obj["type"]
    options = question_obj.get("options", [])

    prompt = f"""
You are filling a Google Form.

Answer STRICTLY and CONCISELY.
Do NOT explain.
Do NOT add extra text.
Return ONLY the final answer.

Question: {question}
Type: {qtype}
"""

    if qtype in ["multiple_choice", "dropdown"]:
        prompt += f"\nOptions: {', '.join(options)}"
        prompt += "\nSelect EXACTLY ONE option from the list."

    elif qtype == "checkbox":
        prompt += f"\nOptions: {', '.join(options)}"
        prompt += """
    Select ALL correct options.
    If more than one option is correct, return all of them separated by commas.
    Do not omit any correct option.
    """

    return prompt


# ---------- OUTPUT SANITIZER ----------
def sanitize_answer(answer: str):

    # Remove everything after first newline
    answer = answer.split("\n")[0].strip()

    # Remove markdown separators if present
    if "---" in answer:
        answer = answer.split("---")[0].strip()

    return answer


# ---------- MAIN ANSWER GENERATOR ----------
def generate_answers(questions):

    answers = {}

    for q in questions:

        try:
            prompt = build_prompt(q)

            response = llm.invoke(prompt)
            raw_answer = response.content.strip()

            answer = sanitize_answer(raw_answer)

            # ---------- MULTIPLE CHOICE / DROPDOWN ----------
            if q["type"] in ["multiple_choice", "dropdown"]:

                if answer not in q.get("options", []):
                    answer = q["options"][0]  # safe fallback

                answers[q["entry"]] = answer

            # ---------- CHECKBOX ----------
            elif q["type"] == "checkbox":

                selected = [a.strip() for a in answer.split(",")]

                valid_selected = [
                    a for a in selected if a in q.get("options", [])
                ]

                if not valid_selected:
                    valid_selected = [q["options"][0]]

                answers[q["entry"]] = valid_selected

            # ---------- SHORT TEXT / PARAGRAPH ----------
            else:

                # limit length to prevent hallucinated essays
                answer = answer[:100]

                answers[q["entry"]] = answer

        except Exception as e:
            print("AI ERROR:", e)
            answers[q["entry"]] = "N/A"

    return answers