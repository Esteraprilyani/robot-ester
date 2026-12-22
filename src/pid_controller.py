
class PIDController:
    def __init__(self, kp, ki, kd, setpoint, integral_limit=100):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.setpoint = setpoint
        self.integral_limit = integral_limit

        self.integral = 0.0
        self.previous_error = 0.0

    def compute(self, measured_value, dt):
        if dt <= 0:
            raise ValueError("dt must be greater than zero")

        error = self.setpoint - measured_value

        # Integral Anti-Windup
        self.integral += error * dt
        self.integral = max(
            -self.integral_limit,
            min(self.integral, self.integral_limit)
        )

        derivative = (error - self.previous_error) / dt

        output = (
            self.kp * error
            + self.ki * self.integral
            + self.kd * derivative
        )

        self.previous_error = error
        return output


if __name__ == "__main__":
    pid = PIDController(
        kp=0.8,
        ki=0.2,
        kd=0.05,
        setpoint=100,
        integral_limit=100
    )

    actual_speed = 80
    dt = 0.1

    output = pid.compute(actual_speed, dt)

    print("=== PID MOTOR CONTROLLER ===")
    print(f"Setpoint       : {pid.setpoint} RPM")
    print(f"Actual Speed   : {actual_speed} RPM")
    print(f"Error          : {pid.setpoint - actual_speed} RPM")
    print(f"Integral       : {pid.integral:.2f}")
    print(f"Control Output : {output:.2f}")
