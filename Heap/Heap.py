

import math

class MinHeap: 
    def __init__(self):
        """Create an empty heap."""
        self.heap = []      #an internal array for the heap elements
        self._size = 0       #the number of elements live in the heap

    #Basic queries:

    def size(self) -> int:
        """Return the number of elemts in the heap."""
        return self._size 
    def is_empty(self) -> bool:
        """True if the heap has no elements."""
        return self._size == 0 
    def __str__(self) -> str:
        """Return the heap's internal array as a string."""
        return "heap: [" + ", ".join(str(x) for x in self.heap) + "]"
#indexes

    @staticmethod 
    def _parent(index):
        return (index -1) // 2
    @staticmethod 
    def _left(index):
        return 2 * index + 1
    @staticmethod 
    def _right(index):
        return 2 * index + 2

    def _swap(self,i,j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def _check_index(self, index):
        if index < 0 or index >= self._size:
            raise IndexError(f"Index {index} is out of range for the with sized {self._size}")
#insert

    def insert(self, key):
        """Add a key to the end of the array, and then bubble. O(logn)"""
        self.heap.append(key)
        self._size += 1
        self.heapify_up(self._size - 1)

    def heapify_up(self, index):
        """Move the element at index up while it is smaller than it's parent"""
        while index > 0:
            parent = self._parent(index)
            if self.heap[index] < self.heap[parent]:
                self._swap(index, parent)
                index = parent
            else:
                break 

#peekaboo!

    def peek(self):
        """Return the minimum element without removing it. O(1)"""
        if self.is_empty():
            raise IndexError("Sneek a peek from an empty heap")
        return self.heap[0]

    def extract_min(self):
        """Remove and return the minimum element  O(logn)"""
        if self.is_empty():
            raise IndexError("extract_min from an empty root ")
        minimum = self.heap[0]          #save the root
        self.heap[0] = self.heap[-1]    #move the last element to the root position
        self.heap.pop()                 #remove the last element
        self._size -= 1
        if not self.is_empty():
            self.heapify_down(0)        #restore the heap to its full glory
        return minimum 

    def heapify_down(self, index):
        """Move the element at index down while a child is smaller than it."""
        while True:
            left = self._left(index)
            right = self._right(index)
            smallest = index 

            #find any smaller children should they exist
            if left < self._size and self.heap[left] < self.heap[smallest]:
                smallest = left 
            if right < self._size and self.heap[right] < self.heap[smallest]:
                smallest = right 

            if smallest == index:       #correct position or a leaf
                break 
            self._swap(index, smallest)
            index = smallest 


    def build_heap(self, array):
        """Turn an arbitrary array into a heap in place  O(n)"""
        self.heap = list(array)
        self._size = len(self.heap)
        for i in range(self._size // 2 - 1, -1, -1):
            self.heapify_down(i)

        
    def decrease_key(self,index,new_key):
        """Lower the element at index  O(logn)"""
        self._check_index(index)
        if new_key > self.heap[index]:
            raise ValueError(f"New Key {new_key} is largerthan current key {self.heap[index]}")
        self.heap[index] = new_key
        self.heapify_up(index)

    #seperated this from the function it was perviously in ^
    def delete(self, index):
        """Remove the element at index  O(logn)"""
        self._check_index(index)
        self.decrease_key(index, -math.inf)
        self.extract_min()

#heap sort
    
def heap_sort(array) -> list:
    """REturn a new sorted list using a min-heap  O(nlogn)"""
    h = MinHeap()
    h.build_heap(array)
    result = []
    while not h.is_empty():
        result.append(h.extract_min())
    return result 

#test

def is_valid_heap(h: MinHeap) -> bool:
    """Check that every parent is smaller than or equal to its children"""
    for i in range(h.size()):
        left,right = 2 * i + 1,2 * i + 2
        if left < h.size() and h.heap[i] > h.heap[left]:
            return False 
        if right < h.size() and h.heap[i] > h.heap[right]:
            return False 
    return True 



# main

def main():
# Test 1 insert and peek
    print("=" * 50)
    print("Test 1 - Insert & Peek")
    print("=" * 50)
    heap = MinHeap()
    for value in [15, 10, 20, 8, 25, 3]:
        heap.insert(value)
        print(f"Insert {value:>2} -> {heap}  | peek = {heap.peek()}"
              f"| size = {heap.size()} | valid heap: {is_valid_heap(heap)}")

#test 2 Extract-Min

    print()
    print("=" * 50)
    print("Test 2 - Extract Min")
    print("=" * 50)
    for _ in range(3):
        value = heap.extract_min()
        print(f"Extracted {value:>2} -> {heap} | valid heap: {is_valid_heap(heap)}")

#test 3 build heap

    print()
    print("=" * 50)
    print("Test 3 build heap")
    print("=" * 50)
    heap3 = MinHeap()
    data = [42,18,7,35,12,50,3,27]
    print(f"Input array: {data}")
    heap3.build_heap(data)
    print(f"build_heap -> {heap3} | valid heap: {is_valid_heap(heap3)}")

#test 4 

    print()
    print("=" * 50)
    print("Test 4 - Decrease Key & Delete")
    print("=" * 50)
    print(f"Starting    -> {heap3}")
    heap3.decrease_key(5, 1)
    print(f"decrease_key(5, 1) -> {heap3}  | valid heap: {is_valid_heap(heap3)}")
    heap3.delete(2)
    print(f"delete(2)          -> {heap3}  | valid heap: {is_valid_heap(heap3)}")

#test 5
    print()
    print("=" * 50)
    print("Test 5 - Heap Sort")
    print("=" * 50)
    unsorted = [64, 34, 25, 12, 22, 11, 90]
    expected = [11, 12, 22, 25, 34, 64, 90]
    result = heap_sort(unsorted)
    print(f"Input:    {unsorted}")
    print(f"Output:   {result}")
    print(f"Expected: {expected}")
    print(f"Correct:  {result == expected}")

#edges cases
    print()
    print("=" * 50)
    print("Edge cases")
    print("=" * 50)
    empty = MinHeap()
    print(f"Empty heap: {empty} | is_empty = {empty.is_empty()} | size = {empty.size()}")
    try:
        empty.peek()
    except IndexError as e:
        print(f"peek on empty heap raised IndexError: {e}")
    try:
        empty.extract_min()
    except IndexError as e:
        print(f"extract_min on empty heap raised IndexError: {e}")
    try:
        heap3.decrease_key(0, 100)
    except ValueError as e:
        print(f"decrease_key to a larger value raised ValueError: {e}")


if __name__ == "__main__":
    main()

