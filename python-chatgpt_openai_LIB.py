from openai import OpenAI
import argparse
import os

def clean_code_block(text: str) -> str:
    text = text.strip()

    if text.startswith("```python"):
        return text.removeprefix("```python").removesuffix("```").strip()
    elif text.startswith("```"):
        return text.removeprefix("```").removesuffix("```").strip()
    return text

parser = argparse.ArgumentParser()
parser.add_argument("prompt", help="Prompt to send to OpenAI API")
parser.add_argument("file_name", help="Name of the file to save Python script")
args = parser.parse_args()

api_endpoint = "https://api.openai.com/v1/responses"
api_key = str(os.getenv("OPENAI_API_KEY"))

client = OpenAI(
  api_key=api_key
)

response = client.responses.create(
  model="gpt-4o-mini",
  input= f"Write python script to {args.prompt}. Provide only code, no text",
  store=True,
)

if response.error == None:
    response_text = clean_code_block(response.output_text)
    # Save the generated python code in .py file
    with open(args.file_name, "w") as file:
        file.write(response_text)
    #print(response_text) - not needed now, as we are saving it in a file
else:
    print(f"Request failed with status code {response.status_code}:")
