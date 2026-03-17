import requests

API_URL = "https://router.huggingface.co/hf-inference/models/google/flan-t5-base"
API_TOKEN = "YOUR-API-KEY"

headers = {
    "Authorization": f"Bearer {API_TOKEN}"
}

def query_huggingface(prompt):
    try:
        payload = {"inputs": prompt}
        response = requests.post(API_URL, headers=headers, json=payload)

        if response.status_code != 200:
            return f"API Error: {response.status_code}"

        result = response.json()

        if isinstance(result, list):
            return result[0]["generated_text"]

        return result

    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    user_prompt = input("Enter your prompt: ")
    result = query_huggingface(user_prompt)

    print("\nResponse:")
    print(result)