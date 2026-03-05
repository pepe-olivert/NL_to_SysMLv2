import os

os.environ.setdefault("STREAMLIT_SERVER_FILE_WATCHER_TYPE", "none")

import streamlit as st
from agentSysMLv2 import SysMLAgent




st.title("SysML v2 Generator")

# Prompt input section with a single-line input box
st.subheader("Enter your SysML v2 requirements:")
user_prompt = st.text_input("User Input", "")

# Generate SysML code button
if st.button("Generate SysML Code"):
    if user_prompt.strip():
        st.info("Initializating SysML v2 agent...")
        try:
            sysml_agent = SysMLAgent()
        except ValueError as error:
            st.error(str(error))
            st.stop()

        st.info("Generating SysML v2 code...")
        result = sysml_agent.execute(user_prompt)
        # Display generated SysML code
        st.subheader("Generated SysML v2 Code:")
        st.code(result["output"], language="text")
        
        
        st.success("The SysML code is valid!")
    else:
        st.warning("Please enter a valid prompt.")
