import os
os.system('cls')
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
def code_explainer(prompt):
    try:
        response = client.responses.create(
          model="gpt-4.1",
          max_output_tokens=1000,
          input=f"""
          You are a professional code explainer.
          Explain the following code in simple language.
          Also provide documentation.
          Code: {prompt}
          """)
        return response.output_text
    except Exception as e:
        model = "gpt-4.1"
        error_message = str(e)
        if "Unauthorized" in error_message:
            return "Authentication error: Your API key may be invalid."
        elif "Incorrect API" in error_message:
            return "API key is incorrect. Please use authenticated API key."
        elif "Rate limit" in error_message:
            return "Rate limit exceeded: You are making too many requests. Please wait and try again"
        elif "Insufficient_quota" in error_message:
            return "Quota exceeded: you have used up your API quota or credits."
        elif "does not exist" in error_message:
            return f"The requested model {model} does not exist. Please use another model"
        else:
            return f"Error: {error_message}"
code = """
x = [12, 45, 36]
x.remove(12)
print(x)
"""
print(code_explainer(code))