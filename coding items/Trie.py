# 1. Implement Trie (Prefix Tree)
# A trie (pronounced as "try") or prefix tree is a tree data structure used to efficiently store and retrieve keys in a dataset of strings. There are various applications of this data structure, such as autocomplete and spellchecker.
# Implement the Trie class:
# Trie() Initializes the trie object.
# void insert(String word) Inserts the string word into the trie.
# boolean search(String word) Returns true if the string word is in the trie (i.e., was inserted before), and false otherwise.
# boolean startsWith(String prefix) Returns true if there is a previously inserted string word that has the prefix prefix, and false otherwise.
# Example 1:
# Input
# ["Trie", "insert", "search", "search", "startsWith", "insert", "search"]
# [[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]
# Output [null, null, true, false, true, null, true]
# Explanation
# Trie trie = new Trie();
# trie.insert("apple");
# trie.search("apple");   // return True
# trie.search("app");     // return False
# trie.startsWith("app"); // return True
# trie.insert("app");
# trie.search("app");     // return True


class Trie:

    def __init__(self):
        self.root = {}
        

    def insert(self, word: str) -> None:
        cur = self.root

        for s in word:
            if s not in cur:
                cur[s] = {}
            cur = cur[s]
        
        cur['*'] = ''
        


    
    def search(self, word: str) -> bool:
        cur = self.root

        for s in word:
            if s not in cur:
                return False
            cur = cur[s]

        return '*' in cur
        

    def startsWith(self, prefix: str) -> bool:
        cur = self.root

        for s in prefix:
            if s not in cur:
                return False
            cur = cur[s]
        
        return True
        


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)



# 2. Design Add and Search Words Data Structure
# Design a data structure that supports adding new words and finding if a string matches any previously added string.
# Implement the WordDictionary class:
# WordDictionary() Initializes the object.
# void addWord(word) Adds word to the data structure, it can be matched later.
# bool search(word) Returns true if there is any string in the data structure that matches word or false otherwise. word may contain dots '.' where dots can be matched with any letter.
# Example:
# Input
# ["WordDictionary","addWord","addWord","addWord","search","search","search","search"]
# [[],["bad"],["dad"],["mad"],["pad"],["bad"],[".ad"],["b.."]]
# Output [null,null,null,null,false,true,true,true]
# Explanation
# WordDictionary wordDictionary = new WordDictionary();
# wordDictionary.addWord("bad");
# wordDictionary.addWord("dad");
# wordDictionary.addWord("mad");
# wordDictionary.search("pad"); // return False
# wordDictionary.search("bad"); // return True
# wordDictionary.search(".ad"); // return True
# wordDictionary.search("b.."); // return True


class WordDictionary:

    def __init__(self):
        # self.words = defaultdict(list) # 字典写法遇到添加很多相同长度的单词超时报错
        self.root = {}
        

    def addWord(self, word: str) -> None:
        # if word not in self.words:
        #     self.words[len(word)].append(word) 
        cur = self.root
        for ch in word:
            if ch not in cur:
                cur[ch] = {}
            cur = cur[ch]
        cur['*'] = True # 标记完整单词结尾


    def search(self, word: str) -> bool:
        # if '.' in word:
        #     for w in self.words[len(word)]: # 这个方法遇到添加很多相同长度的单词会超时
        #         if all(word[i] in (w[i], '.') for i in range(len(word))):
        #             return True
        #     return False
        # return word in self.words[len(word)]        


        def dfs(index: int, node: dict) -> bool:
            if index == len(word): # 已经匹配完word的所有字符
                return '*' in node
            
            ch = word[index]
            if ch == '.': # 遇到'.'，尝试当前节点下所有可能的子字符（跳过结束标记'*'）
                for key, child in node.items():
                    if key != '*' and dfs(index + 1, child):
                        return True
                return False
            else:
                if ch not in node:
                    return False
                return dfs(index + 1, node[ch])

        return dfs(0, self.root)
                


        


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)


