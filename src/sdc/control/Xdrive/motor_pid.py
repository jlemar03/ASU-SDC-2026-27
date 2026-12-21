class PID:
    def __init__(self, kp, ki, kd):
        self.kp = kp
        self.kd = kd
        self.ki = ki

        self.integral = 0.0
        self.prev_measurement = None

    def update(self, target, measurement,dt):

        if dt <= 0:
            raise ValueError("dt must be positive")

        # Error
        error = target - measurement
        # Proportional term
        P = self.kp * error

        # Derivative on measurement
        if self.prev_measurement is None:
            derivative = 0.0
        else:
            derivative = -(measurement - self.prev_measurement) / dt

        D = self.kd * derivative

        # Candidate integral
        candidate_integral = self.integral + error * dt

        # Candidate PID output
        candidate_output = P + self.ki * candidate_integral + D

        # Integral anti-windup
        if not (
            (candidate_output > 1.0 and error > 0)
            or
            (candidate_output < -1.0 and error < 0)
        ):
            self.integral = candidate_integral

        # Integral term
        I = self.ki * self.integral

        # PID output
        output = P + I + D

        # PWM saturation
        output = max(-1.0, min(1.0, output))

        # Store measurement for next iteration
        self.prev_measurement = measurement

        return output