import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.available_functions import available_functions
from functions.call_function import call_function

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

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
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            tools=[available_functions]
        )
    )

    # check for additional flags
    verbose=False
    if len(sys.argv) > 2:
        flags = sys.argv[2:]
        for flag in flags:
            if flag == "--verbose":
                verbose=True
                print("User prompt:", user_prompt)
                print("Prompt tokens:", resp.usage_metadata.prompt_token_count)
                print("Response tokens:", resp.usage_metadata.candidates_token_count)
    
    # check if the agent made a function call
    if resp.function_calls:
        for call in resp.function_calls:
            func_resp = call_function(call, verbose)
            if not func_resp.parts[0].function_response.response:
                raise ValueError("Function response is empty")
            if verbose:
                print(f"-> {func_resp.parts[0].function_response.response}")
    else:
        # print response
        print(resp.text)


if __name__ == "__main__":
    main()
