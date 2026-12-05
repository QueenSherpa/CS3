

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
    
    