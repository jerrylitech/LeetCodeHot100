class MinStack:
    """Stack that supports push, pop, top, and retrieving minimum element in O(1)."""

    def __init__(self) -> None:
        # raise NotImplementedError("TODO: implement __init__")
        self.stack = []
        self.minstack = [] # an auxiliary synchronized stack to keep track of the minimum value at each level of the main stack

    def push(self, val: int) -> None:
        # raise NotImplementedError("TODO: implement push")
        self.stack.append(val)
        if not self.minstack or val <= self.minstack[-1]:
            self.minstack.append(val)
        else:
            self.minstack.append(self.minstack[-1])

    def pop(self) -> None:
        # raise NotImplementedError("TODO: implement pop")
        self.stack.pop()
        self.minstack.pop()

    def top(self) -> int:
        # raise NotImplementedError("TODO: implement top")
        return self.stack[-1]

    def getMin(self) -> int:
        # raise NotImplementedError("TODO: implement getMin")
        return self.minstack[-1]
