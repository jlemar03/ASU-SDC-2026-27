from motor_pid import PID
from RPM_calculator_logic import motor_rpm_targets

pid_FL = PID(0.004, 0.001, 0.0)
pid_FR = PID(0.004, 0.001, 0.0)
pid_RL = PID(0.004, 0.001, 0.0)
pid_RR = PID(0.004, 0.001, 0.0)
signal = [1,1]
vx = signal[0]
vy = signal[1]
r = 0.05
gear_ratio = 1
print(vx)
targets = motor_rpm_targets(vx, vy, r, gear_ratio)

target_FL = targets["FL"]
target_FR = targets["FR"]
target_RL = targets["RL"]
target_RR = targets["RR"]