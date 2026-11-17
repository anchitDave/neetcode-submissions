class Node:

    def __init__(self):
        self.children = {}
        self.end = False
        
class WordDictionary:

    def __init__(self):
        self.root = Node()
        

    def addWord(self, word: str) -> None:
        curr = self.root

        for c in word:
            if c not in curr.children:
                curr.children[c] = Node()
            curr = curr.children[c]
        
        curr.end = True
              

    def search(self, word: str) -> bool:
        def dfs(head, l):
            if l == len(word):
                return head.end
            
            c = word[l]

            if c == '.':
                for child in head.children.values():
                    if dfs(child, l+1):
                        return True
            else:
                if c in head.children:
                    head = head.children[c]
                    return dfs(head, l+1)
            
            return False
        
        return dfs(self.root, 0)

        
