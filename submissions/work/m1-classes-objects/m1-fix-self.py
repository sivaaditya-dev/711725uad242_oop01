class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):  # <-- Add self here
        self.count += 1


c = Counter()
c.increment()
c.increment()
print(c.count)  # Output: 2
