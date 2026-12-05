"""Prompt experiment: compare two system prompts on the same inputs.

Run it from the terminal:
    python experiment.py

How to use it:
    1. Paste your current system prompt into SYSTEM_PROMPT_A.
    2. Paste it again into SYSTEM_PROMPT_B, then change ONE thing.
    3. Run the file and read the replies.
    4. Write down what happened in experiments.md.
"""

import os
import time

import openai
from dotenv import load_dotenv

MODEL = "llama3.2:3b"
MAX_REPLY_TOKENS = 300  # same limit as your app
RUNS = 3  # how many times to ask each question, because replies vary

# ---------- Part 1: the two system prompts ----------
# A is what you have now. B is A with ONE change.

# Experiment 1
# SYSTEM_PROMPT_A = """You are a friendly, helpful musician.
# Keep your answers short: two or three sentences."""

# SYSTEM_PROMPT_B = """You are a friendly, helpful professional musician.
# Keep your answers short: two or three sentences."""


# Experiment 2
# SYSTEM_PROMPT_A = """You are a friendly, helpful professional musician.
# Keep your answers short: two or three sentences."""

# SYSTEM_PROMPT_B = """You are a friendly, helpful professional guitarist and guitar teacher.
# Keep your answers short: two or three sentences."""


# Experiment 3
SYSTEM_PROMPT_A = """You are a friendly, helpful professional guitarist and guitar teacher.
Keep your answers short: two or three sentences."""

SYSTEM_PROMPT_B = """You are a friendly, helpful professional guitarist and guitar teacher.
Before you answer you ask questions to understand the students needs.
Keep your answers short: two or three sentences."""


# ---------- Part 2: the test inputs ----------
# The messages a visitor might send. Both prompts get the same ones.
TEST_INPUTS = [
    "What's the best way to learn to play a guitar?",
    "I want to learn to play a guitar. What guitar I should buy?",
]

# Read your key from the .env file, the same way your app does.
load_dotenv()
client = openai.OpenAI(
    base_url='http://localhost:11434/v1/',
    api_key='ollama',  # required but ignored
)


def get_reply(system_prompt, user_text):
    """Send one message to the model and return its reply."""
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_text},
            ],
            max_tokens=MAX_REPLY_TOKENS,
        )
    except openai.APIError as error:
        return f"(No reply. The model returned an error: {error})"
    time.sleep(1)  # a short pause so we don't send requests too fast
    return response.choices[0].message.content or "(The model sent back an empty reply.)"


# ---------- Part 3: run the experiment ----------
for user_text in TEST_INPUTS:
    print("=" * 70)
    print(f"INPUT: {user_text}")
    print("=" * 70)

    for name, system_prompt in [("SYSTEM PROMPT A", SYSTEM_PROMPT_A), ("SYSTEM PROMPT B", SYSTEM_PROMPT_B)]:
        print(f"\n--- {name} ---")
        for run in range(1, RUNS + 1):
            reply = get_reply(system_prompt, user_text)
            print(f"\n[{name} · run {run} of {RUNS}]")
            print(reply.strip())

    print()

print("Done. Now write down what happened in experiments.md.")
