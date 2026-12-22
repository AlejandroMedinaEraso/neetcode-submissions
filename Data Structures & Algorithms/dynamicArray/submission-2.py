class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.array = [0] * self.capacity

    def get(self, i: int) -> int:
        # i is only for values that already exist
        # ex, array[]
        return self.array[i]

    def set(self, i: int, n: int) -> None:
        self.array[i] = n

    def pushback(self, n: int) -> None:
        # THIS SOLUTION (THE QUESTION ITESELF) HAS PROBLEMS
        # ex [1 0 9 0 0] size would still be 1 since the 
        # set method doesnt increase size which should lead 
        # to errors

        # we need to check if the size == capacity
        # when we have an array, ex [9, 0, 0, 0, 0], the size of that
        # array is just 1 (only 1 value inserted), the rest are zeroed out
        # in this example anyway, thats the idea, that size represents 
        # values inserted.
        # the capacity would be 5 (a capacity of 5 elements)
        # the reason we dont increment in the insert method is because
        # in that case we are overriding an existing value 
        # (overriding the 9 or one of the 0's) 
        if self.size == self.capacity:
            self.resize()
        self.array[self.size] = n;
        self.size += 1;

    def popback(self) -> int:
        if self.size > 0:
            self.size -= 1
        
        return self.array[self.size]

    def resize(self) -> None:
        self.capacity *= 2
        new_arr = [0] * self.capacity

        for i in range(self.size):
            new_arr[i] = self.array[i]
        
        self.array = new_arr

    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        return self.capacity