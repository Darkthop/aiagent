import os
from dotenv import load_dotenv

from google import genai
from google.genai import types
from google.genai.types import GenerateContentResponse
import argparse
from prompts import system_prompt
from call_function import available_functions,call_function

def print_response_metadata(response : GenerateContentResponse):
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("API Key not found!")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str,help="User prompt")
parser.add_argument("--verbose",action="store_true", help="Enable verbose output")
args = parser.parse_args()

client = genai.Client(api_key=api_key)

messages = [
    types.Content(
        role="user",
        parts=[types.Part(text=args.user_prompt)],
    )
]

MAX_ITERATIONS = 5
try:
    for _ in range(MAX_ITERATIONS):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
            ),
        )

        # Always append model responses to conversation
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        # If no function calls, we are DONE
        if not response.function_calls:
            if response.text:
                print("Final response:")
                print(response.text)
            break

        # Handle function calls
        function_responses = []

        for function_call in response.function_calls:
            function_call_result = call_function(
                function_call, verbose=args.verbose
            )

            if not function_call_result.parts:
                raise RuntimeError("Function call returned no parts")

            function_response = function_call_result.parts[0].function_response
            if function_response is None:
                raise RuntimeError("Missing function response")

            if function_response.response is None:
                raise RuntimeError("Empty function response")

            function_responses.append(function_call_result.parts[0])

            if args.verbose:
                print(f"-> {function_response.response}")

        # Feed tool results back to the model
        messages.append(
            types.Content(
                role="user",
                parts=function_responses,
            )
        )

    else:
        print("Error: maximum iterations reached without a final response.")
        exit(1)
except Exception as e:
    print(f"get_files_info\nget_file_content\n{e}")


