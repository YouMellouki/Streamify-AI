from openai import OpenAI, APIError, APIStatusError, RateLimitError
from config import OPENAI_API_KEY

def generate(prompt):
    if not OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY is missing. Set it in your .env file.")

    client = OpenAI(api_key=OPENAI_API_KEY)
    try:
        r = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role":"user","content":prompt}],
            temperature=0.4
        )
        return r.choices[0].message.content
    except RateLimitError as e:
        raise RuntimeError(
            "OpenAI quota/rate limit reached. Check your plan and billing, then retry."
        ) from e
    except APIStatusError as e:
        raise RuntimeError(f"OpenAI API returned status {e.status_code}. Please retry.") from e
    except APIError as e:
        raise RuntimeError("OpenAI API error. Please retry in a moment.") from e
