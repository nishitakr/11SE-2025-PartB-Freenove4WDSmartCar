import time
from motor import Ordinary_Car
from infrared import Infrared
from ultrasonic import Ultrasonic
from buzzer import Buzzer

class HybridTracker:
    def __init__(self):
        self.car = Ordinary_Car()
        self.infrared = Infrared()
        self.ultrasonic = Ultrasonic()
        self.buzzer = Buzzer()
        self.obstacle_threshold = 20
        self.line_speed = 1000

    def track_line(self):
        try:
            while True:
                distance = self.ultrasonic.get_distance()
                if distance is not None and distance < self.obstacle_threshold:
                    self.car.set_motor_model(0, 0, 0, 0)
                    self.buzzer.set_state(True)
                    time.sleep(1)
                    self.buzzer.set_state(False)
                    print(f"Obstacle at {distance}cm! Stopping.")
                    continue

                left = self.infrared.read_one_infrared(1)
                middle = self.infrared.read_one_infrared(2)
                right = self.infrared.read_one_infrared(3)

                if middle == 1:
                    self.car.set_motor_model(self.line_speed, self.line_speed, self.line_speed, self.line_speed)
                elif left == 1:
                    self.car.set_motor_model(-self.line_speed, -self.line_speed, self.line_speed * 2, self.line_speed * 2)
                elif right == 1:
                    self.car.set_motor_model(self.line_speed * 2, self.line_speed * 2, -self.line_speed, -self.line_speed)
                else:
                    self.car.set_motor_model(self.line_speed, self.line_speed, -self.line_speed, -self.line_speed)
                    time.sleep(0.5)
                    self.car.set_motor_model(0, 0, 0, 0)

                time.sleep(0.1)

        except Exception as e:
            print(f"Error: {e}")
        finally:
            self.car.set_motor_model(0, 0, 0, 0)
            self.buzzer.set_state(False)
            self.ultrasonic.close()
            self.infrared.close()
            print("Resources cleaned up.")

if __name__ == "__main__":
    tracker = HybridTracker()
    tracker.track_line()