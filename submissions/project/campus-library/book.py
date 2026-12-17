from item import Item


class Book(Item):
    def __init__(self, title, author, copies=1):
        super().__init__(title, author)
        if copies < 0:
            raise ValueError("copies cannot be negative")
        self._copies = copies

    @classmethod
    def from_line(cls, line):
        for sep in ("|", ";", "\t", ",", " - "):
            if sep in line:
                parts = [p.strip() for p in line.split(sep)]
                break
        else:
            raise ValueError(f"Could not parse line: {line!r}")

        title, author = parts[0], parts[1]
        copies = int(parts[2]) if len(parts) > 2 else 1
        return cls(title, author, copies)

    @property
    def available(self):
        return self._copies

    def borrow(self):
        if self._copies > 0:
            self._copies -= 1
            return True
        return False

    def give_back(self):
        self._copies += 1

    def loan_days(self):
        return 14

    def describe(self):
        return f"{self.title} by {self.author} ({self._copies} available)"
