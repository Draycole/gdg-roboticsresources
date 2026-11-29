# RL walkthrough: the safe-cracker
 
A small game that teaches the core idea behind reinforcement learning: **try something, get a score, keep what works.** No neural networks and no libraries to install, so you can see every step of what is happening.
 
We played this in the GDG Robotics Track before moving on to training PPO on the cart-pole.
 
## The game
 
A safe has four dials. The code is hidden. You can set the dials and the game gives back a score telling you how close you are. 
 
Your job is to open the safe in as few tries as possible, using only the score.  

Your entry is a string of four numbers from 0 to 10 separated by a space bar. Once you enter you receive a score telling you how close your selection was to the true answer. 

With every new game, the machine picks a set of four numbers (0-10 inclusive). The machine computes your error summing the absolute error (difference, manhattan distance) of each digit from the correct answer. So if the correct code is `2 4 4 6`, and your entry is `0 8 4 10`, the deviation becomes 2 + 4 + 0 + 4 = 10 and the error score is calculated from the formula: 
``` score = 100 - 2.5*(error)```  

Meaning that for this example, the error is 10 and the score is 75.   

By tweaking your answer and watching the changes to the rewards, you can optimize your solution till the code is solved.

## Try it by hand first
 
Before you read on, play a few rounds yourself. After each guess, ask:
 
- What did the score tell me?
- How did I decide what to change next?
 
Most people end up doing the same thing: change **one dial**, check the score, keep the change if the score improved, and undo it if it got worse. That strategy is called **hill climbing**.
 
## Run it
 
> Tested on: [Windows 11 Pro, Python 3.12.1, 22 Nov '26]
 
```bash
cd 04-control-and-simulation/rl-walkthrough
python safe-cracker.py 
```
 
## The RL vocabulary, in a safe
 
| RL term | In the safe-cracker |
|---|---|
| **Environment** | The safe |
| **Action** | Changing one dial up or down |
| **Reward** | The score the safe gives back |
| **Policy** | Your strategy for choosing the next change |
| **Episode** | One attempt at opening the safe, from a fresh start |
| **Learning** | Using the rewards from your attempts to choose better changes |
 
When you read about RL later, translate each word back into this table.
 
## Why hill climbing works, and when it doesn't
 
It works here because the score gives a **direction**: a better score means you are closer. That is why a good reward matters so much. The same safe is easy with a helpful score and close to impossible if the game only says "open" or "not open", because then there is nothing to climb.
 
It can also get stuck. If a change that would help first needs a change that makes the score worse, hill climbing never finds it. And if the score is noisy, a good move can look bad.
 
## Exercises
 
1. Run it 20 times and note how many guesses it takes on average.
2. Make the score less helpful (only tell the player "open" or "not open") and see what happens to your strategy.
3. Add a fifth dial. How much harder does the safe get?
4. Add some noise to the score. Does hill climbing still work?
 
<!-- [TODO: adjust these to what the code lets people change.]-->
 
## Where this leads
 
PPO, the algorithm in [self-balancing-robot/cartpole](../self-balancing-robot/cartpole), follows the same loop: act, get a reward, improve. The difference is how it improves. It estimates which way to change the policy, where hill climbing guesses. Spinning Up's introduction to RL is a good next read. It is in [curated-links](../../curated-links/control-and-simulation.md).
 
## Files
 
| File | What it is |
|---|---|
| [safe-cracker.py] | The game |
<!-- | [TODO] | Anything else in this folder **add a rules/explanation doc readme for a more indepth guide on the modes and how the game is played |-->
 