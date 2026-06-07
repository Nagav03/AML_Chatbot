import os
from openai import OpenAI
from dotenv import load_dotenv
from Sys_prompts import CONFIG
# Import api key
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
#USER_PROMPT = "can you write poem for 2 lines"

def ask_llm(USER_PROMPT):
    client = OpenAI()
    stream = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {   "role": "system", 
                "content": CONFIG["SYSTEM_PROMPT"]
            },
            {
                "role": "user",
                "content": USER_PROMPT
            },
        ], temperature = 0.1,
        stream=True
    )
    return stream
    
""" response = ask_llm(USER_PROMPT)
print(f'{'=':.^20}')
print(response.choices[0].message.content)     """