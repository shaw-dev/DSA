class TrieNode:
    def __init__(self):
        self.children={}
        self.isword=False

class WordDictionary:

    def __init__(self):
        self.head = TrieNode()
        

    def addWord(self, word: str) -> None:
        curr = self.head

        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr=curr.children[ch]
        curr.isword= True
        

    def search(self, word: str) -> bool:
        
        def dfs(i,node):

            curr = node
            
            for j in range(i,len(word)):
                if word[j] == '.':
                    for allchildren in curr.children.values():
                        if dfs(j+1, allchildren):
                            return True
                    return False
                else:
                    if word[j] not in curr.children:
                        return False
                    curr = curr.children[word[j]]
                        
            return curr.isword
        return dfs(0, self.head)
        
