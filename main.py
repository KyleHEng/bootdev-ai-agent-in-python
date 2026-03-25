import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function
import sys
def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("GEMINI_API_KEY not found in environment")
    
    parser = argparse.ArgumentParser(description="GenAI code assistant:")
    parser.add_argument("user_prompt", type=str, help="Takes a string as an argument which will be the prompt for the AI")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    user_prompt = args.user_prompt
    verbose = args.verbose
    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]
    client = genai.Client(api_key=api_key)

    for _ in range(20):
        text = generate_content(client, messages, user_prompt, verbose)
        if text:
                print("Response:")
                print(text)
                return
    # only reached if all 20 iterations ran without a final response
    print("Max iterations reached")
    sys.exit(1)


def generate_content(client, messages, user_prompt, verbose):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], 
            system_instruction=system_prompt,
            temperature=0),)
    
    if response.usage_metadata is None:
        raise RuntimeError("API request likely failed")

    model_responses = response.candidates
    prompt_token_count = response.usage_metadata.prompt_token_count
    candidates_token_count = response.usage_metadata.candidates_token_count

    if len(model_responses):
        for model_response in model_responses:
            messages.append(model_response)

    if verbose:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {prompt_token_count}")
        print(f"Response tokens: {candidates_token_count}")

    function_call_results = []
    if response.function_calls:
        for function_call in response.function_calls:
            function_call_result = call_function(function_call=function_call, verbose=verbose)
            parts_blah = function_call_result.parts
            if len(parts_blah) == 0:
                raise Exception
            if parts_blah[0].function_response is None:
                raise Exception
            if parts_blah[0].function_response.response is None:
                raise Exception
            function_call_results.append(parts_blah[0])

            if verbose:
                print(f"-> {parts_blah[0].function_response.response}")
            else:
                print(f"Calling function: {function_call.name}({function_call.args})")
            messages.append(types.Content(role="user", parts=function_call_results))
    else:
        return response.text



if __name__ == "__main__":
    main()