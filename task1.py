class TrieNode:
    """A node in the Trie structure."""
    def __init__(self):
        # Dictionary to store children nodes, key is the character
        self.children = {}
        # Value stored at the end of a complete word (or None if not a word end)
        self.value = None

class Trie:
    """A standard Prefix Tree (Trie) implementation."""
    def __init__(self):
        self.root = TrieNode()
        self.size = 0

    def put(self, key, value=None):
        """Inserts a key-value pair into the trie."""
        if not isinstance(key, str) or not key:
            raise TypeError(f"Illegal argument for put: key = {key} must be a non-empty string")

        current = self.root
        for char in key:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]

        # Only increment size if this key is being added for the first time
        if current.value is None:
            self.size += 1
        
        current.value = value

    def _collect(self, node, path, result):
        """Helper function for DFS traversal to collect all words starting from a node."""
        # If the current node marks the end of a word, append the constructed path (word)
        if node.value is not None:
            result.append(''.join(path))

        # Recursively call for all children
        for char, next_node in node.children.items():
            path.append(char)
            self._collect(next_node, path, result)
            # Backtrack
            path.pop()


class SuffixTrie(Trie):
    """
    Extends the Trie class to support both prefix searching and suffix counting.
    It uses a second, separate trie to store all words in reverse order for suffix checks.
    """
    def __init__(self):
        super().__init__()
        # Since the count_words_with_suffix method needs to treat suffixes as prefixes, 
        # we build a second trie for reversed words.
        self.reverse_root = TrieNode() 

    def put(self, key, value=None):
        """Inserts the key into both the regular Trie (for prefix) and the reverse Trie (for suffix)."""
        
        # 1. Add to the "normal" Trie (handles prefix lookup)
        super().put(key, value)

        # 2. Add to the "reverse" Trie (handles suffix lookup)
        current = self.reverse_root
        for char in reversed(key):
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
            
        # Store the value at the end of the reversed word
        current.value = value

    def count_words_with_suffix(self, pattern) -> int:
        """Counts the number of words that end with the given suffix pattern."""
        current = self.reverse_root
        
        # Traverse the reverse trie using the reversed suffix pattern as a prefix
        for char in reversed(pattern):
            if char not in current.children:
                # Suffix not found
                return 0
            current = current.children[char]

        # The DFS traversal collects all full words below the node found by the reversed suffix
        result = []
        # The path starts with the reversed suffix found so far
        self._collect(current, list(reversed(pattern)), result)
        
        return len(result)

    def has_prefix(self, prefix) -> bool:
        """Checks if any word in the trie starts with the given prefix."""
        current = self.root
        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]
        
        return True


if __name__ == "__main__":
    trie = SuffixTrie()
    words = ["apple", "application", "banana", "cat"]
    
    # Populate the trie
    for i, word in enumerate(words):
        trie.put(word, i)

    # --- Suffix Checks ---
    print("--- Suffix Count Checks ---")
    # Checking the count of words ending with the given suffix
    assert trie.count_words_with_suffix("e") == 1     # apple
    print(f"Words ending with 'e': {trie.count_words_with_suffix('e')}")
    
    assert trie.count_words_with_suffix("ion") == 1  # application
    print(f"Words ending with 'ion': {trie.count_words_with_suffix('ion')}")
    
    assert trie.count_words_with_suffix("a") == 1    # banana
    print(f"Words ending with 'a': {trie.count_words_with_suffix('a')}")

    assert trie.count_words_with_suffix("at") == 1   # cat
    print(f"Words ending with 'at': {trie.count_words_with_suffix('at')}")
    
    assert trie.count_words_with_suffix("x") == 0    # none
    print(f"Words ending with 'x': {trie.count_words_with_suffix('x')}")

    # --- Prefix Checks ---
    print("\n--- Prefix Existence Checks ---")
    # Checking for prefix existence
    assert trie.has_prefix("app") == True    # apple, application
    print(f"Has prefix 'app': {trie.has_prefix('app')}")
    
    assert trie.has_prefix("bat") == False
    print(f"Has prefix 'bat': {trie.has_prefix('bat')}")

    assert trie.has_prefix("ban") == True    # banana
    print(f"Has prefix 'ban': {trie.has_prefix('ban')}")
    
    assert trie.has_prefix("ca") == True     # cat
    print(f"Has prefix 'ca': {trie.has_prefix('ca')}")
    
    print("\nAll assertions passed!")
