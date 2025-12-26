import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("api key not found")
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    client = genai.Client(api_key = api_key)
    
    try:
    
    
        for i in range(20):
    
            response = client.models.generate_content(
                model = "gemini-2.5-flash",
                contents = messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=system_prompt),
            )
            if not response.usage_metadata:
                raise RuntimeError("Data from api failed to load")
            
            for candidate in response.candidates:
                messages.append(candidate.content)
    
            if args.verbose:
                print(f"User prompt: {args.user_prompt}\n")
                print("Prompt tokens:", response.usage_metadata.prompt_token_count)
                print("Response tokens:", response.usage_metadata.candidates_token_count)
                
            if not response.function_calls and response.text:
                print("Final response:")
                print(response.text)
                break

            function_responses = []
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, args.verbose)
        
                if not function_call_result.parts:
                    raise RuntimeError("Function call returned no parts")

                part = function_call_result.parts[0]
                if not part.function_response:
                    raise RuntimeError("Function call missing function_response")

                if not part.function_response.response:
                    raise RuntimeError("Function call missing response data")

                function_responses.append(part)

                if args.verbose:
                    print(f"-> {part.function_response.response}")
                    
            tool_message = types.Content(
                role="user",
                parts=function_responses,
            )
            messages.append(tool_message)
            

    # now validate function_call_result
    # and collect the first part

    except Exception as e:
        print(f"Error during generation: {e}")

if __name__ == "__main__":
    main()
