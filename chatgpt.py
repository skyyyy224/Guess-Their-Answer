"""
This program demonstrates how to connect to an Azure OpenAI ChatGPT model.
You need to create a hidden text file, name it as .env, and put it under the
current directory holding this script. Use a text editor to edit the .env file
to add a line AZURE_API_KEY=... where ... is your primary or secondary API key
that you can see in your Profile on the API portal.

Install the required packages in your virtual environment:
pip install dotenv openai
"""
from dotenv import load_dotenv
from openai import AzureOpenAI
import os
def genans():
    load_dotenv()
    AZURE_API_KEY = os.getenv("AZURE_API_KEY")

    # Initialize the client
    client = AzureOpenAI(
        azure_endpoint="https://cuhk-apip.azure-api.net",
        api_version="2024-02-01",  # Use appropriate version for your model
        api_key="3b9620dcc6bd498fac27fab9857b12c0"
    )

    # Chat with gpt-4o-mini or gpt-4o
    response = client.chat.completions.create(
        model="gpt-4o",  # or "gpt-4o"
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": (
                "Create 3 questions, "
                "each with 6 most popular answers, "
                "for playing the 'Guess Their Answer' game."
                "give each answer a score"
                "The score shows how the answer revelant to the question"
                "total mark for the question is 100 points"
                "The score distribution for each question can be varied"
                "just generate questions and answers and scores"
                "no greetings and goodbye"
                "with a number before each question"
                "in the format like question 1."
                "each question must must must end with a question mark"
                "ecah answer must have no more than 2 words"
                "in the answer part must use 1: instead of 1."
                "must use '-' symbol before scores"
                "no endline symbol between '-' and scores"
            )}
        ],
        temperature=0.7,  # Control response creativity (0-1)
    )
    result = response.choices[0].message.content
    return result

