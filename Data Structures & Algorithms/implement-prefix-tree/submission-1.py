class Node:
    def __init__(self):
        self.node = [None] * 26
        self.end = False
    

class PrefixTree:

    def __init__(self):
        self.root = Node()

    def insert(self, word: str) -> None:
        curr = self.root
        for c in word:
            i = ord(c) - ord('a')
            if curr.node[i] is None:
                curr.node[i] = Node()
            curr = curr.node[i]
        
        curr.end = True

    def search(self, word: str) -> bool:
        curr = self.root

        for c in word:
            i = ord(c) - ord('a')
            if curr.node[i] is None:
                return False
            curr = curr.node[i]
        
        return curr.end
        

    def startsWith(self, prefix: str) -> bool:
        curr = self.root

        for c in prefix:
            i = ord(c) - ord('a')
            if curr.node[i] is None:
                return False
            curr = curr.node[i]
        
        return True
        
        