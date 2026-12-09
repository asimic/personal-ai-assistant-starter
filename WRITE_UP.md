A one-page write-up covering 
- what the assistant is for, 
- how it scores, 
- where it still fails, and 
- what you'd try next. 

Include a before-and-after table with three numbers: 
- quality (rubric pass rate on the held-out half), 
- cost (tokens used in a standard ten-turn conversation), and 
- robustness (whether the app still answers when the API fails)

### Assistant
The assistant is acting as a guitar teacher.  
It is not limited to beginners, and it's asked to find out more about  
student needs before replying.

### How it scores
I've scored both, tuning and held_out, tests.  
There are moments where it insists on details which I don't see relevant,  
e.g., constant ask about acoustic or electric guitar.  
And sometimes tries to help, where I don't think it's should help, e.g.,  
trying to be helpful with a broken violin.

### Where it still fails
While tuning the settings, I found a rare situtation where it had identified   
a wrong note based on string/fret position, and then accepted it was wrong.  
I witnessed a couple of time it generated cut off messages, e.g., when  
creating a practice plan, and when it was trying to explain how to play  
a scale.

### What you'd try next
I change MAX_REPLY_TOKENS again from 150 to 300 to avoid truncated messages.  

If that's live app where I can collect logs (and metrics), I'd like to  
analyze the live data and identify failure patterns. And based on that evidence  
fine-tune system and summarization prompts further.

### Quality

Pass rate before (milestone 4):  
`Pass rate: 10 of 14 replies pass every criterion (71%)`

Pass rate after (milestone 5):  
`Pass rate: 11 of 14 replies pass every criterion (79%)`

When I compare two set of replies, I believe that the slight   
variation in the replies is influencing my scoring.  
I guess to get a more appropriate sense of quality, I'll need  
to re-run the tests more times, and use many more scorers.

### Cost

I am afraid, I cannot compare the cost before / after milestone 5.  
But I decide to took a couple of data points with the current version,  
so I can compare costs in the future.  
I've sent exact same one word prompots each time.

`This chat so far: 3,005 tokens in, 433 tokens out. About $0.00020.`

`This chat so far: 3,152 tokens in, 454 tokens out. About $0.00021.`

### Robustness

I didn't have time to change existing logging and error handling.