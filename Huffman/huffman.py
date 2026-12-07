

import heapq
import itertools 


class Node:
    def __init__(self,char, freq, left=None, right=None):
        self.char = char
        self.freq = freq 
        self.left = left 
        self.right = right 

    def is_leaf(self):


def count_frequencies(text):
    """Step 2 -> find the frequency of each character"""

    return

def build_tree(freq):
    """Step 3 -> build the huffman tree by priority queue (minHeap)"""

    return 

def build_codes( node, path="", codes=None):
    """Step 4 -> make the Huffman code for each character"""

    return codes

def encode(text, codes):
    """Step 5 -> encode the input text into a binary string"""

def decode(bits, root):
    """Step 6 -> decode to oritional text"""

    return

def get_input():
    """Step 1 -> load a file or enter a string"""


def main():



if __name__ == "__main__":
    main()