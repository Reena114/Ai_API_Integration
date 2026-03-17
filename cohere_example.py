import cohere

# paste your API key here
co = cohere.Client("YOUR-API-KEY")

def query_cohere(prompt):
    try:
        response = co.chat(
            model="command-a-03-2025",
            message=prompt
        )

        return response.text

    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    user_prompt = input("Enter your prompt: ")
    result = query_cohere(user_prompt)

    print("\nResponse:")
    print(result)