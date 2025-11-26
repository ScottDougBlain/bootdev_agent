import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import call_function, available_functions
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
verbose = "--verbose" in sys.argv

client = genai.Client(api_key=api_key)

def main():

    if len(sys.argv) == 1:
        print("Error: Please provide a prompt.")
        sys.exit(1)
    
    messages = [
        types.Content(role="user", parts=[types.Part(text=sys.argv[1])]),
    ]

    i = 0
    final_response = None

    while i < 20 and not final_response:
        i += 1
        try:
            final_response = generate_content(client, messages, verbose)
        except Exception as e:
            print(e)
            break

    if final_response:
        print(final_response.text)

    if verbose:
        print(f'Prompt tokens: {final_response.usage_metadata.prompt_token_count}')
        print(f'Response tokens: {final_response.usage_metadata.candidates_token_count}')

def generate_content(client, messages, verbose):

    function_responses = []

    response = client.models.generate_content(
        model='gemini-2.0-flash-001',
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            tools=[available_functions],
        ),
    )

    if verbose:
        print(f"User prompt: {sys.argv[0]}")

    for candidate in response.candidates:
        messages.append(candidate.content)

    if response.function_calls:
        for function_call_part in response.function_calls:
            function_call_result = call_function(function_call_part,verbose)
            if function_call_result.parts[0].function_response.response:
                function_responses.append(function_call_result.parts[0])
            else:
                raise Exception('No Response')
            if "--verbose" in sys.argv:
                print(f"-> {function_call_result.parts[0].function_response.response}")

    if function_responses:
        messages.append(types.Content(role="user", parts=function_responses))

    if not response.function_calls and response.text:
        return response
    else:
        return None

if __name__ == "__main__":
    main()
