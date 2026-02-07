class PrefixTrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class PrefixTrie:
    def __init__(self):
        self.root = PrefixTrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = PrefixTrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word

    def starts_with(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True

# Example usage:
if __name__ == '__main__':
    trie = PrefixTrie()
    trie.insert("hello")
    print(trie.search("hello"))  # True
    print(trie.starts_with("hell"))  # True
    print(trie.search("helloo"))  # False
