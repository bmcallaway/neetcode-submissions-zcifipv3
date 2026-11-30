class TrieNode:
    def __init__(self):
        self.children = {}
        self.completed = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        i = 0
        node = self.root
        while i < len(word) and word[i] in node.children:
            node = node.children[word[i]]
            i += 1
        while i < len(word):
            node.children[word[i]] = TrieNode()
            node = node.children[word[i]]
            i += 1
        node.completed = True

    def search(self, word: str) -> bool:
        i = 0
        node = self.root
        while i < len(word) and word[i] in node.children:
            node = node.children[word[i]]
            i += 1
        if i == len(word) and node.completed == True:
            return True
        return False
        

    def startsWith(self, prefix: str) -> bool:
        i = 0
        node = self.root
        while i < len(prefix) and prefix[i] in node.children:
            node = node.children[prefix[i]]
            i += 1
        if i == len(prefix):
            return True
        return False

        
        