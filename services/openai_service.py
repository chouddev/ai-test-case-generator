from openai import OpenAI
from dotenv import load_dotenv
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

print("API key loaded:", api_key is not None)

def generate_response(prompt):

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text

if __name__ == "__main__":

    jira_story = """
    As a registered user,
    I want to log in using my email and password,
    so that I can securely access my account.
    """

    prompt = f"""
    You are an experienced Senior QA Engineer.

    Analyse this Jira user story and generate
    functional test scenarios.

    Include:
    - Scenario ID
    - Scenario title
    - Scenario description
    - Expected outcome

    Jira Story:
    {jira_story}
    """

    result = generate_response(prompt)

    print(result)    