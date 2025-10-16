import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.call_function import call_function, available_functions

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Exectue Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
There is a calculator program available in the pkg directory that may be referenced by the user.
"""

def main():
    # load environment variables
    load_dotenv()

    # determine if verbose
    verbose = "--verbose" in sys.argv
    
    # create a list of args that were passed 
    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    # if there are no args prompt the user with correct usage info
    if not args:
        print("\nUsage: python main.py '<your prompt here>'\n")
        print("Example: python main.py 'Create a Python script that adds two numbers and prints the result.'\n")
        sys.exit(1)
    
    # set api_key from environment variable
    api_key = os.environ.get("GEMINI_API_KEY")

    # create the client with the api_key
    client = genai.Client(api_key=api_key)

    # construct the prompt from the args
    user_prompt = " ".join(args)
    
    # check if verbose
    if verbose:
        print(f"User prompt: {user_prompt}\n")

    # create the message list
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)])
    ]


    i = 0
    ### MAIN LOOP STARTS

    while True:
        i += 1
        if i > 20:
            print(f"Max iterations reached.")
            sys.exit(1)
        try:
            final_response = generate_content(client, messages, verbose)
            if final_response:
                print("Final response:\n")
                print(final_response)
                break
        except Exception as e:
            print(f"Error in generate_content: {e}")

def generate_content(client, messages, verbose):
    # feed the model the messages list and get a response
    
    # print("DEBUG: begin generate_content call") # DEBUG

    # print("DEBUG: calling client.models.generate_content method") # DEBUG
    resp = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )

    # print("DEBUG: checking if verbose") # DEBUG
    # if verbose print token usage
    if verbose:
        print("Prompt tokens:", resp.usage_metadata.prompt_token_count)
        print("Response tokens:", resp.usage_metadata.candidates_token_count)

    # print("DEBUG: appending candidates to messages") # DEBUG
    # if there are candidates in the response, append them to the messages list
    if resp.candidates:
        for candidate in resp.candidates:
            function_call_content = candidate.content
            messages.append(function_call_content)

    # print("DEBUG: checking for function calls") # DEBUG    
    # if there are no function calls, return the text response
    if not resp.function_calls:
        return resp.text
    
    # print("DEBUG: processing function calls") # DEBUG
    # if there are function calls, call each function and collect the responses
    function_responses = []
    for function_call_part in resp.function_calls:
        function_call_result = call_function(function_call_part, verbose)
        if (
            not function_call_result.parts
            or not function_call_result.parts[0].function_response.response
        ):
            raise ValueError("Function response is empty")
        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")
        function_responses.append(function_call_result.parts[0])

    # print("DEBUG: if no function responses were generated, raise exception") # DEBUG
    # if no function responses were generated, raise an exception
    if not function_responses:
        raise Exception("No function responses generated")

    # print("DEBUG: appending function responses to messages list") # DEBUG    
    # append all function response to the message list with the user role    
    messages.append(types.Content(role="user", parts=function_responses))

if __name__ == "__main__":
    main()
