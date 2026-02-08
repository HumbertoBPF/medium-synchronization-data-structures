import threading


class Semaphore:
    def __init__(self, value: int = 1):
        self.value: int = value
        self.condition_variable: threading.Condition = threading.Condition()

    def acquire(self):
        # Wrap the method implementation around a lock to ensure atomicity
        self.condition_variable.acquire()

        # Decrement the underlying counter
        self.value -= 1

        # Sets thread to sleep if the counter goes negative
        if self.value < 0:
            self.condition_variable.wait()

        self.condition_variable.release()

    def release(self):
        # Wrap the method implementation around a lock to ensure atomicity
        self.condition_variable.acquire()

        # Increment the underlying counter
        self.value += 1

        # Wakes up a sleeping thread
        self.condition_variable.notify()

        self.condition_variable.release()

