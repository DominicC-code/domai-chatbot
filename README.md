# DomAI Chatbot

A terminal chatbot named DomAI, built in Python with the OpenAI API.

## What it does
- Asks for your message, sends it to the OpenAI API, and prints the reply
- Keeps running in a loop until you type "bye" or "quit"
- Uses an `instructions` prompt so the bot calls itself DomAI and says it was developed by Dom Development

## What it doesn't do (yet)
- It has no memory. Each message is sent on its own, so it can't refer back to earlier messages.
- It has no GUI. It runs in the terminal.

## How to run it
1. Install Python and the OpenAI library: `pip install openai`
2. Create your own OpenAI API key
3. Make a file called `api_key.txt` in the same folder as `main.py` and paste only your key in it
4. Run `python main.py`

Do not upload `api_key.txt` to GitHub.

## What I learned
- How to call an API from Python and use the response
- How to use the `instructions` parameter to give the bot a name
- I noticed the greeting was repeating after every reply, which would feel wrong in a serious conversation, so I moved it above the loop so it prints once

## Planned upgrades
- Add conversation memory
- Build a PyQt6 GUI
