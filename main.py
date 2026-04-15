import os
import argparse
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import prompts
from call_function import available_functions, call_function


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key == None:
        raise RuntimeError("api key not found")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="type user prompt message here")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    client = genai.Client(api_key=api_key)
    for _ in range(20):
    
        response = client.models.generate_content(
        model='gemini-2.5-flash', contents= messages, config=types.GenerateContentConfig(tools= [available_functions], 
        system_instruction= prompts.system_prompt, temperature=0),)
        if response.candidates:
            for x in response.candidates:
                messages.append(x)

       
        if response.usage_metadata == None:
            raise RuntimeError("Gemini API response appears to be malformed")
        
        if not response.function_calls:
            print("Final response:")
            print(response.text)
            return
    
        if response.function_calls != None:
            function_results = [] 
            for object in response.function_calls:
                function_call_result = call_function(object, args.verbose)
                if not function_call_result.parts:
                    raise Exception("parts property of function call not found")
                if function_call_result.parts[0].function_response == None:
                    raise Exception("function object not found")
                if function_call_result.parts[0].function_response.response == None:
                    raise Exception("response property of function call not found")
                
                function_results.append(function_call_result.parts[0])
                messages.append(types.Content(role="user", parts=function_results))
        if args.verbose == True:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            print(f"-> {function_call_result.parts[0].function_response.response}")
            
    sys.exit("maximum iteration of calls reached before final response")     
        
    


if __name__ == "__main__":
    main()
