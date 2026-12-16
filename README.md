# Progree Task 2: PID Line Following Robot

Closed-loop control of an e-puck robot in Webots R2025a, written in Python.

## How it works
Ground sensors measure the line position, the PID controller calculates a correction, and the wheel speeds change to follow the line.

## Tuning results
| KP | KI | KD | Result |
|----|----|----|--------|
| 4.0 | 0 | 0 | Followed the line, average error 0.084 |
| 4.0 | 0.1 | 0.1 | Shivered |
| 4.0 | 0.1 | 0.02 | Smooth, slight shiver on curves, average error 0.085 |

## Files
- controllers/pid_line_follower: controller, data logs, plot script and graph
- worlds: simulation world
- pid_demo.mp4: demo video
