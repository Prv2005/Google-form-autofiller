from pydantic import BaseModel

class FormRequest(BaseModel):
    form_url: str