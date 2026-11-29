# 2026-27 Academic Session

Our flagship long-term project for this session is a **two-wheeled self-balancing robot**, that we'll build in two parts:

- **Alpha Semester** running and perfecting the robot in simulation, then reinforcement learning that we'll compare against standard algorithms (PID and LQR).
- **Omega Semester** build the hardware and deploy the best controller on it.

The reusable code and the write-up are in [self-balancing-robot](../../04-control-and-simulation/self-balancing-robot).

## Sessions

| Date | What we did | Material |
|---|---|---|
| 25 Oct | Intro meeting | |
| 08 Nov | RL starter pack session. Everyone trained a PPO policy on their own computers. Used the inverted pendulum environment (cartpole) to train the model to balance a stick on its own. Also plotted the performance graph over time and watched our baby improve. | [Cartpole Code](../../04-control-and-simulation/self-balancing-robot/cartpole/) or [Cartpole .zip](https://github.com/Draycole/gdg-roboticsresources/releases/tag/rl-starter-v1)|
| 22 Nov | Intro and overview of mathematical optimization techniques (search algorithms). We used Gradient Search (steepest-ascent hill-climbing) to guess the right code to crack a virtual safe | [Safe-Cracker.py](../../04-control-and-simulation/rl-walkthrough/01-safe-cracker/safe-cracker.py) |
| -- | -- | -- |


## Starter pack

The RL starter pack is available as a download on the [Releases page](https://github.com/Draycole/gdg-roboticsresources/releases).  
You can get the zip file with the project code for the cartpole project on [Cartpole PPO RL Starter Pack](https://github.com/Draycole/gdg-roboticsresources/releases#release-rl-starter-v1)  
You've got to scroll down and download the first asset; `cartpole-ppo-starter.zip` then unzip and run the code.  
The exact order and explanation on how to get it running is in [Cartpole Guide](https://github.com/Draycole/gdg-roboticsresources/tree/main/04-control-and-simulation/self-balancing-robot/cartpole)

<!--## Checkpoints

[TODO: member checkpoint screenshots or results, only with each member's permission.]

## Plan

 [TODO: link the semester plan once it is added as `semester-plan.md` in this folder.] -->