import requests

def query_ollama(prompt):
    try:
        url = "http://localhost:11434/api/generate"

        payload = {
            "model": "phi",
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(url, json=payload)

        result = response.json()

        # Ollama returns the generated text here
        return result.get("response", "No response received")

    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    user_prompt = input("Enter your prompt: ")
    result = query_ollama(user_prompt)

    print("\nResponse:")
    print(result)