from array import array 

class UnSortedArray:
    def __init__(self, max_size, type):
        self.Array = array(type, max_size)
        self.max_size = max_size
        self.current_size = 0