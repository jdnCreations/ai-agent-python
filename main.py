import os
import sys
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
verbose = False

if sys.argv.__len__() == 1:
    print("you must pass an argument")
    exit(1)

if sys.argv.__len__() == 3:
    if sys.argv[2] == "--verbose":
        verbose = True

user_prompt = sys.argv[1]

messages = [
    genai.types.Content(role="user", parts=[
                        genai.types.Part(text=user_prompt)]),
]

contents = client.models.generate_content(
    model="gemini-2.0-flash-001", contents=messages)


if verbose:
    print("User prompt: " + user_prompt)
    print("Prompt tokens: " + str(contents.usage_metadata.prompt_token_count))
    print("Response tokens: " + str(contents.usage_metadata.candidates_token_count))

print(contents.text)
