from fastapi import APIRouter
from models.schemas import FormRequest
from services.form_parser import parse_google_form
from services.ai_service import generate_answers
from services.form_prefiller import build_prefill_url

router = APIRouter()


@router.post("/generate-prefill")
def generate_prefill(request: FormRequest):

    parsed = parse_google_form(request.form_url)

    questions = parsed["questions"]

    ai_answers = generate_answers(questions)

    prefill_url = build_prefill_url(request.form_url, ai_answers)

    return {
        "answers": ai_answers,
        "prefill_url": prefill_url
    }