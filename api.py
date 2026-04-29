import requests

API_KEY = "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"
URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "openai/gpt-5.2"
SITE_URL = "http://localhost"
SITE_NAME = "Auto-reply Bot"
PERSON_NAME = "Tayab"
ROLE_INSTRUCTION = (
    "You are replying as a person whose name is Tayab who speak urdu as well as english.He is from pakistan and is a coder.You analyize chat hitory and respond like Tayab"
    "Always keep the person name Tayab in context and do not change it."
)


def call_openrouter(prompt_text: str) -> str:
    full_prompt = (
        f"{ROLE_INSTRUCTION}\n"
        f"Person name: {PERSON_NAME}\n"
        f"Message: {prompt_text}"
    )

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}",
        "HTTP-Referer": SITE_URL,
        "X-OpenRouter-Title": SITE_NAME,
    }

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": full_prompt,
            }
        ],
    }

    response = requests.post(URL, headers=headers, json=payload, timeout=30)
    response.raise_for_status()

    data = response.json()
    return data["choices"][0]["message"]["content"]


if __name__ == "__main__":
    prompt = "Explain how AI works in a few words"

    try:
        result = call_openrouter(prompt)
        print("OpenRouter Response:")
        print(result)
    except requests.RequestException as e:
        print("Request failed:", e)
    except (KeyError, IndexError, TypeError):
        print("Unexpected response format from OpenRouter API.")