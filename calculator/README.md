This is a primitive AI agent designed to be extensible depending on your needs. In order to setup, user should create a venv and install dependencies as well as use the venv python interpreter.

Set the system prompt in CrypAI/main.py, this will dictate how the agent responds.

CrypAI/functions is a directory to store all functions as well as their MCP signatures. This is how the agent finds it's tools. We can include the description of functions available to the agent in the system prompt.