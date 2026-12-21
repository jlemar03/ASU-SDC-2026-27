from gpiozero import DigitalInputDevice
from time import perf_counter


class PWMReceiver:
    def __init__(self, gpio_pin):
        self.pin = DigitalInputDevice(gpio_pin, pull_up=False)

        self.np = 1500
        self.exm = 500

        self.start_time = None
        self.value = None

        # Register callbacks
        self.pin.when_activated = self.rising_edge
        self.pin.when_deactivated = self.falling_edge

    def rising_edge(self):
        self.start_time = perf_counter()

    def falling_edge(self):
        if self.start_time is not None:

            end_time = perf_counter()

            width_time = end_time - self.start_time
            PW = width_time * 1e6

            self.value = (PW - self.np) / self.exm

            self.start_time = None

    def get_value(self):
        return self.value