import requests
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

request_headers = {
    "Content-Type": "application/json",
    "Authorization": "Bearer " + api_key
}

request_data = {
    "model": "gpt-4o-mini",
    "input": f"Write python script to {args.prompt}. Provide only code, no text"
}

response = requests.post(api_endpoint, headers=request_headers, json=request_data)
if response.status_code == 200:
    result = response.json()
    response_text = clean_code_block(result["output"][0]["content"][0]["text"])
    # Save the generated python code in .py file
    with open(args.file_name, "w") as file:
        file.write(response_text)
    #print(response_text) - not needed now, as we are saving it in a file
else:
    print(f"Request failed with status code {response.status_code}:")
    print(response.json())