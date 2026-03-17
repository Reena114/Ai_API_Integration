from google import genai

# create client with API key
client = genai.Client(api_key="YOUR-API-KEY")

def query_gemini(prompt):
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    user_prompt = input("Enter your prompt: ")
    result = query_gemini(user_prompt)

    print("\nResponse:")
    print(result)