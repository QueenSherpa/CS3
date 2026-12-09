

import heapq
import itertools 


class Node:
    def __init__(self,char, freq, left=None, right=None):
        self.char = char                                 #the character this leaf stands for
        self.freq = freq                                 #the weight  --> how often the character appears of the sum of the children
        self.left = left                                 #left child obvi
        self.right = right                               #right child obvi

    def is_leaf(self):
                                                         # a node with no children is a leaf and it holds and actual character
        return self.left is None and self.right is None
    


def count_frequencies(text):
    """Step 2 -> find the frequency of each character"""
    freq = {}                                            #empty
    for ch in text:                                      #observe every character in the input 
        freq[ch] = freq.get(ch, 0) + 1                   #add 1 to the count, returns 0 if not been seen yet
    return freq                             



def build_tree(freq):
    """Step 3 -> build the huffman tree by priority queue (minHeap)"""
    counter = itertools.count()                          #tiebreakerso the heap never comapred nodes
    pq = []                                              #empty
    for ch, f in freq.items():                           #for every character and its count make a leaf node and push it into the queue
                                                         #the queue sorts by the first item in the tuple, then by the counter
        heapq.heappush(pq, (f, next(counter), Node(ch,f)))
    
    while len(pq) > 1:                                   #keep merging until only one node is left
        f1, _, left = heapq.heappop(pq)                  #remove the node with the smallest weight
        f2, _, right = heapq.heappop(pq)                 #remove the next smallest node
        parent = Node(Node, f1 + f2, left, right)        #new inner node: weighted is the sum, children are the two previously removed
        heapq.heappush(pq, (parent.freq, next(counter), parent)) #put the merged node back into the queue
    
    return pq[0][2]                                      #the last item left is the root;  [2] picks the Node out of the tuple

def build_codes( node, path="", codes=None):
    """Step 4 -> make the Huffman code for each character"""
    if codes is None:                                   #on the first call, create the dictionary tht will hold codes
        codes = {}                                      #character -> code string
    if node.is_leaf():                                  #reached a character, so the path taken to get here is its code
        codes[node.char] = path if path else "0"        #single unique character has an empty path
        return codes                                    #stop
    build_codes(node.left, path + "0", codes)           #go left adding a "0" to the path
    build_codes(node.right, path + "1", codes)          #go right adding a 1 to the path
    return codes

def encode(text, codes):
    """Step 5 -> encode the input text into a binary string"""
    #swap each character for its code, then glue all the codes together into one string of bits
    return "".join(codes[ch] for ch in text)


def decode(bits, root):
    """Step 6 -> decode to oritional text"""
    if root.is_leaf():                                  #special case of the tree beig a single leaf (only one distinct character)
        return root.char * len(bits)                    #every bit stands for that same character
    result = []                                         #collects the decoded characters
    node = root                                         #start at the top of the tree
    for b in bits:                                      #read the bits one at a time
        node = node.left if b == "0" else node.right    #0 means go left, 1 means gor right
        if node.is_leaf():                              #landed on a character
            result.append(node.char)                    #copy the character
            node = root                                 #go back to the top to start reading the next character
    return "".join(result)


def get_input():
    """Step 1 -> load a file or enter a string"""
    while True:
        choice = input("Enter 1 to load a text file. Enter 2 to enter a string.").strip()           #strip() removes extra spaces
        if choice == "1":                                           
            path = input("Enter the file path: ").strip()                                           
            try:
                with open(path, "r", encoding="utf-8") as f:                                        #open the file to be read
                    return f.read()                                                                 #return the file as one string
            except OSError as e:
                print(f"Cannot read the file {e}")
        elif choice == "2":
            return input("Enter a string: ")
        else:
            print("That is not an option, try following the instructions. They're very direct")

            
def main():
    text = get_input()                                  #get input
    if not text:                                        
        print("Input is empty. Nothing to encode.")
        return 

    freq = count_frequencies(text)                      #count each character
    root = build_tree(freq)                             # build the huffman tree
    codes = build_codes(root)                           #get the code for each character
    bits = encode(text, codes)                          #turn the text into bits
    decoded = decode(bits, root)                        #turn the bits back into text

    print("\nInput String: ")                           
    print(text)

    print("\nHuffman Codes: ")                          
    for ch, code in codes.items():                      #print each character with its code
        print(f"{ch}: {code}")

    print("\nEncoded String: ")
    print(bits)

    print("\nDecoded String: ")
    print(decoded)
    print("(Decoding verfied, it matches origional)" if decoded == text     #check that the decoded is same as input 
        else "(ERROR OCCURED, decoded does not match input)")

    original_bits = len(text)*8                         #normally each character takes 1 byte
    compressed_bits = len(bits)                         #with huffman, its just the length of the bit string
    print("\nCompression Ratio: ")
    print(f"Origional size: {original_bits} bits")
    print(f"Compressed size: {compressed_bits} bits")
    print(f"Compression ratio: {original_bits / compressed_bits:.2f}")  #rounds to two decimal places





if __name__ == "_   _main__":
    main()