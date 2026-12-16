from controller import Robot
import csv

robot = Robot()
dt_ms = int(robot.getBasicTimeStep())
dt = dt_ms / 1000                      # seconds per loop

# Three sensors looking at the floor: left, center, right
sensors = [robot.getDevice(n) for n in ("gs0", "gs1", "gs2")]
for s in sensors:
    s.enable(dt_ms)

# Wheel motors, set to speed control
left_motor = robot.getDevice("left wheel motor")
right_motor = robot.getDevice("right wheel motor")
for m in (left_motor, right_motor):
    m.setPosition(float("inf"))
    m.setVelocity(0)

# Tuning values
KP, KI, KD = 4.0, 0.1, 0.02
BASE_SPEED = 2.0
MAX_SPEED = 6.28

integral = 0.0
previous_error = 0.0
last_side = 0.0

log = open("pid_log.csv", "w", newline="")
writer = csv.writer(log)
writer.writerow(["time", "left", "center", "right", "error", "correction"])

while robot.step(dt_ms) != -1:
    left, center, right = [s.getValue() for s in sensors]

    # 1. Error: black reads low, white reads high
    error = (left - right) / 1000

    # 2. PID
    integral = max(-1, min(1, integral + error * dt))   # limit build-up
    derivative = (error - previous_error) / dt
    correction = KP * error + KI * integral + KD * derivative
    previous_error = error

    if abs(error) > 0.05:
        last_side = error

    # 3. Steer
    left_speed = BASE_SPEED + correction
    right_speed = BASE_SPEED - correction

    # Failsafe: all sensors see white, so turn back toward the line
    if min(left, center, right) > 500 and last_side != 0:
        left_speed = -1.0 if last_side < 0 else 1.0
        right_speed = -left_speed

    left_motor.setVelocity(max(-MAX_SPEED, min(MAX_SPEED, left_speed)))
    right_motor.setVelocity(max(-MAX_SPEED, min(MAX_SPEED, right_speed)))

    writer.writerow([robot.getTime(), left, center, right, error, correction])
    log.flush()