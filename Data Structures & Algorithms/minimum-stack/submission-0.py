class MinStack:

    def __init__(self):
        self.stack = []
        self.above = 0
        self.minimum = 0
    def push(self, val: int) -> None:
        if not self.stack:
            self.minimum = val
        if val < self.minimum:
            self.minimum = val
        self.stack.append(val)
        self.above = val

    def pop(self) -> None:
        if len(self.stack) >= 2:
            self.above = self.stack[-2]
            self.stack.pop()
            self.minimum = min(self.stack)
        else:
            self.stack.pop()
    def top(self) -> int:
        return self.above

    def getMin(self) -> int:
        return self.minimum
