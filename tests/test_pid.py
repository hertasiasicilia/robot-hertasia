
import unittest
from pid_controller import PIDController


class TestPIDController(unittest.TestCase):

    def test_proportional_output(self):
        pid = PIDController(kp=1.0, ki=0.0, kd=0.0)

        output = pid.compute(100, 80, 1.0)

        self.assertAlmostEqual(output, 20.0)

    def test_integral_output(self):
        pid = PIDController(kp=0.0, ki=0.1, kd=0.0)

        output = pid.compute(100, 80, 1.0)

        self.assertAlmostEqual(output, 2.0)

    def test_derivative_output(self):
        pid = PIDController(kp=0.0, ki=0.0, kd=0.05)

        output = pid.compute(100, 80, 1.0)

        self.assertAlmostEqual(output, 1.0)


if __name__ == "__main__":
    unittest.main()
