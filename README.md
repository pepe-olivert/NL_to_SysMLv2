# SysML v2 Agent

This project provides a Streamlit interface to generate and validate SysML v2 code using an LLM-based agent.

## Setup

Install dependencies with either command:

```bash
pip install -r requirements.txt
```

or

```bash
pip3 install -r requirements.txt
```

## OpenAI API Key

Before running the app, add your OpenAI API key in:

`utils/config.py`

Set:

```python
OPENAI_API_KEY = "your_api_key_here"
```

## Run

Start the Streamlit interface with:

```bash
streamlit run agent_interface.py
```

## Paper / Publication

[![SysML v2 Agent](SysMLv2_Agent.png)](https://www.sciencedirect.com/science/article/pii/S0166361525001150)

Paper link:  
https://www.sciencedirect.com/science/article/pii/S0166361525001150
