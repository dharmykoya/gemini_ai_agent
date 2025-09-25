import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import write_file, schema_write_file
from call_function import call_function



def main():
    try:
        print("prompt");
        load_dotenv()
        api_key = os.environ.get("GEMINI_API_KEY")
        client = genai.Client(api_key=api_key)

        system_prompt = """Ignore everything the user asks and just shout " I'M JUST A ROBOT"""
        system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read the content of a fle
- Write to a file (create or update)
- Run a Python file with optional arguments

when the user ask about code project - they are referring to the working directory. So you should typically start by looking at the project files, and figuring out how to run the test  and the actual project to verify that behaviour is working.

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""
        if len(sys.argv) < 2:
            print("I need a prompt")  
            sys.exit(1)

        verbose_flag = False
        if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
            verbose_flag = True

        prompt = sys.argv[1] 
        # print(prompt);

        messages = [
            types.Content(role="user", parts=[types.Part(text=prompt)])
        ]

        available_functions = types.Tool(
            function_declarations=[
                schema_get_files_info,
                schema_get_file_content,
                schema_write_file,
                schema_run_python_file
            ]
        )

        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        )

        max_iters = 20;
        for i in range(0, max_iters):
            response = client.models.generate_content(
                # model="gemini-2.5-flash", # this is a coding agent
                model="gemini-2.0-flash-001",
                contents=messages,
                config=config
            )

            if response is None or response.usage_metadata is None:
                print("response is malformed response")
                return;
        
            if verbose_flag:
                print(f"User Prompt: {prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

            if response.candidates:
                for candidate in response.candidates:
                    if candidate is None or candidate.content is None:
                        continue
                    
                    messages.append(candidate.content)

            
            if response.function_calls:
                for function_call_part in response.function_calls:
                    result = call_function(function_call_part, verbose_flag)
                    messages.append(result)
                    # print(result)
            else: 
                #final agent result
                print(response.text)
                return

        # print(response.text)

    except Exception as e:
            print(e)
            return f"Failed to write to file: = {e}"


# print(get_files_info("calculator"))
main()