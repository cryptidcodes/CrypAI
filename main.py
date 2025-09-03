import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    # load environment variables
    load_dotenv()
    # set api_key from environment variable
    api_key = os.environ.get("GEMINI_API_KEY")

    # print(f"API key loaded: {api_key is not None}")  # Debug line

    # create the client with the api_key
    client = genai.Client(api_key=api_key)

    # read args from command line, if there are not at least 2, e.g. "main.py" and "<prompt>", exit with code 1
    if len(sys.argv) < 2:
        print("Usage: python main.py '<your prompt here>'")
        exit(1)
    
    # get user prompt
    user_prompt = sys.argv[1]

    # create the first message
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)])
    ]
    resp = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages
    )

    # check for additional flags
    if len(sys.argv) > 2:
        flags = sys.argv[2:]
        for flag in flags:
            if flag == "--verbose":
                print("User prompt:", user_prompt)
                print("Prompt tokens:", resp.usage_metadata.prompt_token_count)
                print("Response tokens:", resp.usage_metadata.candidates_token_count)
    
    # print response
    print(resp.text)


if __name__ == "__main__":
    main()
