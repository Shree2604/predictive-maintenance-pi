import json
import statistics


def averages(values, window):
    return [sum(values[i:i + window]) / window for i in range(len(values) - window + 1)]


def learn_limit(values, window):
    avg = averages(values, window)
    return max(avg) + max(2 * statistics.pstdev(avg), 1)


def save(path, limit):
    with open(path, "w") as f:
        json.dump({"limit": limit}, f)


def load(path):
    with open(path) as f:
        return json.load(f)["limit"]


class Detector:
    """Changes state only after `confirm` readings in a row."""

    def __init__(self, limit, confirm):
        self.limit, self.confirm = limit, confirm
        self.high = self.low = 0
        self.sick = False

    def update(self, value):
        """Return True only at the moment the motor becomes unhealthy."""
        if value > self.limit:
            self.high, self.low = self.high + 1, 0
        else:
            self.high, self.low = 0, self.low + 1
        if not self.sick and self.high >= self.confirm:
            self.sick = True
            return True
        if self.low >= self.confirm:
            self.sick = False
        return False
