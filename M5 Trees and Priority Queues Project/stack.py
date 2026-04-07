class Stack:
   

    def __init__(self):
        self._data = []

    # Core ADT Operations
    def push(self, item):
        self._data.append(item)

    def pop(self):
   
        if self.is_empty():
            raise Exception("Stack Underflow: Cannot pop from empty stack")
        return self._data.pop()

    def top(self):
        
        if self.is_empty():
            raise Exception("Stack is empty")
        return self._data[-1]

    # Utility Operations
    def is_empty(self):
       
        return len(self._data) == 0

    def size(self):
        
        return len(self._data)

    def clear(self):
        
        self._data.clear()

    # String Representation
    def __str__(self):
        
        return "Stack: " + str(self._data)
