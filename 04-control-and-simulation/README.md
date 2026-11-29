# 04: Control and simulation

Make things move correctly, and test them in simulation before building hardware.

## Projects in this stage

| Project | What it is | Status |
|---|---|---|
| [self-balancing-robot](self-balancing-robot) | A two-wheeled robot balanced three ways: PID, LQR, and a PPO policy trained in MuJoCo | Simulation in progress (currently covering RL); hardware planned for omega semester |
| [drone-build](drone-build) | IMU data from a handheld drone prototype streamed into a PyBullet simulation | Finished Omega 25/26 |
| [safe-cracker](rl-walkthrough/01-safe-cracker/) | A hands-on interactive intro to optimization algorithms (this one uses hill climbing) | -- |
| [cartpole](self-balancing-robot/cartpole/) | An intro to using PPO to train an RL Model | Deployed and trained with results in [submissions](../cohorts/2026-27/submissions/) |

## Planned

These topics will get their own folders as the material is written:

- PID control: tuning, anti-windup, a worked example
- State-space models and LQR (inverted pendulum)
- PyBullet and MuJoCo basics
- Sim-to-hardware: serial data formats, latency, sensor fusion

## Prerequisites

Stage 3 (embedded systems) and comfortable Python.

## How each folder here is laid out

Every project or tutorial has a README with: what it is, how to run it, what you should see, a "tested on" line, and known issues.