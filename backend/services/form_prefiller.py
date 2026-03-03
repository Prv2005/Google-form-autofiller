from urllib.parse import urlencode


def build_prefill_url(form_url: str, answers: dict):

    if "viewform" not in form_url:
        raise ValueError("Invalid Google Form URL")

    # Prepare parameters
    params = {}

    for entry, value in answers.items():

        # Checkbox = multiple values allowed
        if isinstance(value, list):
            params[entry] = value
        else:
            params[entry] = value

    query_string = urlencode(params, doseq=True)

    prefill_url = f"{form_url}?{query_string}"

    return prefill_url