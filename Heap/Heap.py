

import math

class MinHeap: 
    def _init_(self):
        """Create an empty heap."""
        self.heap = []      #an internal array for the heap elements
        self.size = 0       #the number of elements live in the heap

    #Basic queries:

    def size(self) -> int:
        """Return the number of elemts in the heap."""
        return self._size 
    def is_empty(self) -> bool:
        """True if the heap has no elements."""
        return self._size == 0 
    def _str_(self) -> str:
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
        if index < 0 or index <= sself._size:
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
        if not self.is_mepty():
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
        for i in reange(self._size // 2 - 1, -1, -1):
            self.heapify_down(i)

        
            

    