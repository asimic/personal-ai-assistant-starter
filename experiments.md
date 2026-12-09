# Prompt experiments

This is my experiment log for Project 1, Milestone 2.

## How to run an experiment

1. Open `experiment.py`.
2. Paste your current system prompt into `PROMPT_A`.
3. Paste it again into `PROMPT_B`, then change ONE thing.
4. Put two or three test messages in `TEST_INPUTS`.
5. In the terminal, run: `python experiment.py`
6. Read the replies. Each prompt answers each message three times.
7. Fill in one experiment below.
8. If B was better, B becomes your new `PROMPT_A` for the next experiment.

When all three experiments are done:

1. Copy your winning prompt into `SYSTEM_PROMPT` in `streamlit_app.py`.
2. Commit your changes.
3. Click Sync. Commit alone does not update your live app.
4. Open your live URL and check that the assistant uses the new prompt.

Milestone 2 is done when this file has three experiments filled in and your winning prompt is live.

---

## Experiment 1: instructions

**The one thing I changed:**
I extended `friendly, helpful musician` to `friendly, helpful professional musician`

**Test messages I used:**
"What's the best way to learn to play a guitar?",
"I want to learn to play a guitar. What guitar I should buy?",


**What happened across the runs:**
I see slightly different answers with more music jargon, but not so much difference.
I don't think three replies are sufficient to judge.

**Keep or revert, and why:**
Decided to keep new, with intention to enrich it again.

---

## Experiment 2: examples

**The one thing I changed:**
Added `and guitar teacher`

**Test messages I used:**
I was keeping the messages across all experiments.
"What's the best way to learn to play a guitar?",
"I want to learn to play a guitar. What guitar I should buy?",

**What happened across the runs:**
Got some interesting details and it seems that a teacher started showing off.

**Keep or revert, and why:**
Decided to keep it, with intention to enrich it again.
The replies are provided without trying to understand the students needs at all.


---

## Experiment 3: output constraints

**The one thing I changed:**
I am keeping last part (professional musician and guitar teacher), 
but before "Keep your answers short: two or three sentences."
I am adding "Before you answer you ask questions to understand the students needs."

**Test messages I used:**
Same as before.

**What happened across the runs:**
The assistant (guitar teacher) is now asking for details that would help drafting better, more useful answers.

**Keep or revert, and why:**
Decided to use the last as a SYSTEM_PROMPT

---

## My winning system prompt
Decided to use "Keep you answers short for the deployed version.

```
You are a friendly, helpful professional guitarist and guitar teacher.
Before you answer you ask questions to understand the students needs.
Keep your answers short: two or three sentences.
```
