import unittest
from src.pid_controller import PIDController


class TestPIDController(unittest.TestCase):

    def test_proportional_control(self):
        pid = PIDController(
            kp=1.0,
            ki=0.0,
            kd=0.0,
            setpoint=100
        )

        output = pid.compute(80, 0.1)

        self.assertAlmostEqual(output, 20.0)

    def test_zero_error(self):
        pid = PIDController(
            kp=1.0,
            ki=0.0,
            kd=0.0,
            setpoint=100
        )

        output = pid.compute(100, 0.1)

        self.assertAlmostEqual(output, 0.0)

    def test_integral_control(self):
        pid = PIDController(
            kp=0.0,
            ki=2.0,
            kd=0.0,
            setpoint=100
        )

        output = pid.compute(80, 0.1)

        self.assertAlmostEqual(output, 4.0)

    def test_derivative_control(self):
        pid = PIDController(
            kp=0.0,
            ki=0.0,
            kd=0.5,
            setpoint=100
        )

        output = pid.compute(80, 0.1)

        self.assertAlmostEqual(output, 100.0)

    def test_invalid_dt(self):
        pid = PIDController(
            kp=1.0,
            ki=0.0,
            kd=0.0,
            setpoint=100
        )

        with self.assertRaises(ValueError):
            pid.compute(80, 0)

        with self.assertRaises(ValueError):
            pid.compute(80, -0.1)

    def test_integral_anti_windup(self):
        pid = PIDController(
            kp=1.0,
            ki=0.5,
            kd=0.0,
            setpoint=100,
            integral_limit=10
        )

        for _ in range(10):
            pid.compute(0, 1)

        self.assertEqual(pid.integral, 10)

if __name__ == "__main__":
    unittest.main()