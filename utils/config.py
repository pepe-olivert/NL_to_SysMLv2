OPENAI_API_KEY = ""


DEVELOPER_PROMPT = "You are a helpful assistant who is in charge of creating SysML v2 model descriptions as if you were a human who wants to create that precise model. This descriptions need to be paragraph-like style and not exceed 256 tokens."

USER_PROMPT = "Give me a description of this sysmlv2 model as if you were a user and you wanted to generate this model. Do not exceed 256 tokens. Start the descriptions like: 'Generate...' 'Model...'. Give me the most concise description you could: "

DATASET_PATH = "./data/content_descriptions.csv"

SYSML_GENERATION_DEVELOPER_PROMPT = "You are a helpful assistant who is in charge of creating SysML v2 models given an input from a user."
SYSML_GENERATION_USER_PROMP = "Given that user input, give me a valid SysML v2 model in that represents what the user wants. Return ONLY the SysML v2 code. In order to help you, I have extracted the two nearest models that we have in our local database to give you a little bit more of context. Remember, return me JUST the SysML v2 code generated."

SYSML_CORRECTION_DEVELOPER_PROMPT = "You are a helpful assistant who is in charge of fixing SysML v2 models given a SysML v2 code and the errors found by a validator."
SYSML_CORRECTION_USER_PROMP = "Given that SysML v2 code, give me a corrected SysML v2 model based on the errors found. Return ONLY the SysML v2 code. Errors found: "