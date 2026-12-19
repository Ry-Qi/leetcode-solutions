208. 实现 Trie
# Trie（发音类似 "try"）或者说 前缀树 是一种树形数据结构，用于高效地存储和检索字符串数据集中的键。
# 这一数据结构有相当多的应用情景，例如自动补全和拼写检查。

# 请你实现 Trie 类：

# Trie() 初始化前缀树对象。
# void insert(String word) 向前缀树中插入字符串 word。
# boolean search(String word) 如果字符串 word 在前缀树中，返回 true（即，在检索之前已经插入）；否则，返回 false。
# boolean startsWith(String prefix) 如果之前已经插入的字符串 word 的前缀之一为 prefix，返回 true；否则，返回 false。



class Trie:
    class Node:
        def __init__(self, c=''):
            self.c = c
            self.nodes = []
            self.is_end = False

    def __init__(self):
        self.root = self.Node()

    def insert(self, word: str) -> None:
        cur = self.root
        i = 0
        while cur and i < len(word):
            exist = False
            for node in cur.nodes:
                if node.c == word[i]:
                    cur = node
                    i += 1
                    exist = True
                    break
            if not exist:
                for j in range(i, len(word)):
                    cur.nodes.append(self.Node(word[j]))
                    cur = cur.nodes[-1]
                cur.is_end = True
                break
        if i==len(word):
            cur.is_end = True

    def search(self, word: str) -> bool:
        cur = self.root
        i = 0
        while cur and i < len(word):
            exist = False
            for node in cur.nodes:
                if node.c == word[i]:
                    cur = node
                    i += 1
                    exist = True
                    break
            if not exist:
                return False

        return i == len(word) and cur.is_end

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        i = 0
        while cur and i < len(prefix):
            exist = False
            for node in cur.nodes:
                if node.c == prefix[i]:
                    cur = node
                    i += 1
                    exist = True
                    break
            if not exist:
                return False
        return i==len(prefix)



# hashnode version
class Trie:
    class Node:
        def __init__(self, c=''):
            self.c = c
            self.nodes = {}
            self.is_end = False

    def __init__(self):
        self.root = self.Node()

    def insert(self, word: str) -> None:
        cur = self.root
        i = 0
        while cur and i < len(word):
            if word[i] in cur.nodes:
                cur = cur.nodes[word[i]]
                i += 1
            else:
                for j in range(i, len(word)):
                    cur.nodes[word[j]] = self.Node(word[j])
                    cur = cur.nodes[word[j]]
                cur.is_end = True
                break
        if i==len(word):
            cur.is_end = True

    def search(self, word: str) -> bool:
        cur = self.root
        i = 0
        while cur and i < len(word):
            c = word[i]
            if c in cur.nodes:
                cur = cur.nodes[c]
                i += 1
            else:
                return False

        return i == len(word) and cur.is_end

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        i = 0
        while cur and i < len(prefix):
            c = prefix[i]
            if c in cur.nodes:
                cur = cur.nodes[c]
                i += 1
            else:
                return False

        return i == len(prefix)


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)

# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)
