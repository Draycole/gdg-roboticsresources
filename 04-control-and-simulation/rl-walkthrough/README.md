# RL walkthrough
 
A short series of small, hands-on lessons that build up the core idea of reinforcement learning from the ground up. Each lesson teaches one idea with code small enough to read in a sitting. The only thing you need to run them is Python. No deep-learning libraries and no GPU.
 
The aim is that when you open a real RL training script, you recognise what it is doing and why.
 
## The one idea
 
Every lesson here is a version of the same loop:
 
```
observe  ->  act  ->  get a reward  ->  improve  ->  repeat
```
 
An agent tries something, gets a score for it, and uses the score to do better next time. The lessons start with a game you can play by hand and work towards the training code used in the cart-pole project.
 
## Lessons
 
| # | Lesson | The idea | Status |
|---|---|---|---|
| 01 | [safe-cracker](01-safe-cracker) | Guess a hidden four-dial code using only a score, and keep what works (hill climbing) | Available |
| 02 | From the game to the cart-pole | Running the same loop on a real simulated environment | Planned |
 
Do the lessons in order. **Play first, then read.** Each lesson asks you to try things by hand before explaining them, and the explanation sticks better afterwards.
 
## Before you start
 
- Comfortable with basic Python (functions, loops, running a script)
- No machine-learning background needed
- Python installed. See [00-start-here](../../00-start-here) for setup. 
## Where this leads
 
The [self-balancing-robot](../self-balancing-robot) project trains a PPO policy on an inverted pendulum. It follows the same loop as these lessons, with a smarter way of improving. If you want to go further than that, the [curated links](../../curated-links/control-and-simulation.md) list a good introduction to RL.
 
<!-- ## Adding a lesson
 
A new lesson belongs here if it teaches **one idea** and runs with plain Python. Create a numbered folder (`02-your-lesson`) with a README that has:
 
1. The idea, in a few sentences
2. How to run it, with a "tested on" line
3. Something to try by hand before reading the explanation
4. A few exercises
5. A "where this leads" pointer to the next lesson
See [CONTRIBUTING.md](../../CONTRIBUTING.md) for how to open a pull request.
 
-->
## Background
 
These lessons were first used in the GDG Robotics Track's 2026-27 session. See the [cohort page](../../cohorts/2026-27) for how they fit into the semester.
 