from PWMtool import PWMReceiver
from motor_pid import PID
from RPM_calculator_logic import motor_rpm_targets
from time import perf_counter, sleep

pid_FL = PID(0.004, 0.001, 0.0)
pid_FR = PID(0.004, 0.001, 0.0)
pid_RL = PID(0.004, 0.001, 0.0)
pid_RR = PID(0.004, 0.001, 0.0)
r = 0.05
gear_ratio = 1
receiver_X = PWMReceiver(5)
receiver_Y = PWMReceiver(6)
prev_time = perf_counter()
max_speed = 1.0  # m/s


while True:
    current_time = perf_counter()
    dt = current_time - prev_time
    prev_time = current_time
    vx = receiver_X.get_value()
    vy = receiver_Y.get_value()
    if vx is None or vy is None:
        sleep(0.01)
        continue
    vx *= max_speed
    vy *= max_speed
    targets = motor_rpm_targets(vx, vy, r, gear_ratio)

    target_FL = targets["FL"]
    target_FR = targets["FR"]
    target_RL = targets["RL"]
    target_RR = targets["RR"]

    measurements = [1,1,1,1]
    measurement_FL = measurements[0]
    measurement_FR = measurements[1]
    measurement_RL = measurements[2]
    measurement_RR = measurements[3]

    pwm_FL = pid_FL.update(target_FL,measurement_FL,dt)
    pwm_FR = pid_FR.update(target_FR,measurement_FR,dt)
    pwm_RL = pid_RL.update(target_RL,measurement_RL,dt)
    pwm_RR = pid_RR.update(target_RR,measurement_RR,dt)
    sleep(max(0, 0.01 - (perf_counter() - current_time)))