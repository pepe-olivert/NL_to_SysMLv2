from openai import OpenAI
from utils.config import *

def initialize_client(key):

  client = OpenAI(
    api_key = key
  )

  return client

def generate_description(model, client):

  completion = client.chat.completions.create(
    model="gpt-4o-mini",
    store=True,
    messages=[
      {"role": "developer", "content": DEVELOPER_PROMPT},
      {"role" : "user", "content": USER_PROMPT + model}
    ]
  )

  return completion.choices[0].message


def generate_sysml_code(client, user_prompt, nearest_models):
  
 
  messages=[
      {"role": "developer", "content": SYSML_GENERATION_DEVELOPER_PROMPT},
      {"role" : "user", "content": user_prompt + SYSML_GENERATION_USER_PROMP + nearest_models + "Please, all the names of the entities should be between simple ''. For instance package 'Hello World'."}
    ]

  
  completion = client.chat.completions.create(
    model="gpt-4o-mini",
    store=True,
    
    messages = messages
  )

  return completion.choices[0].message




def fix_sysml_code(client, sysml_code, errors):
  completion = client.chat.completions.create(
    model="gpt-4o-mini",
    store=True,
    messages=[
      {"role": "developer", "content": SYSML_CORRECTION_DEVELOPER_PROMPT},
      {"role" : "user", "content": sysml_code + SYSML_CORRECTION_USER_PROMP + errors}
    ]
  )

  return completion.choices[0].message

  