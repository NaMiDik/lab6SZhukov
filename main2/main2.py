from trie import Trie


class Homework(Trie):

    def has_prefix(self, prefix) -> bool:
        # Перевірка коректності
        if not isinstance(prefix, str):
            raise TypeError("Prefix must be a string")

        current = self.root

        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]

        return True

    def count_words_with_suffix(self, pattern) -> int:
        # Перевірка коректності
        if not isinstance(pattern, str):
            raise TypeError("Pattern must be a string")

        count = 0
        all_words = self.keys()

        for word in all_words:
            if word.endswith(pattern):
                count += 1

        return count

    def count_words_with_len(self, n) -> int:
        # Перевірка коректності
        if not isinstance(n, int):
            raise TypeError("Length must be an integer")
        if n < 0:
            raise ValueError("Length must be non-negative")

        count = 0
        all_words = self.keys()

        for word in all_words:
            if len(word) == n:
                count += 1

        return count

    def reverse_lookup(self, suffix):
        # Перевірка коректності
        if not isinstance(suffix, str):
            raise TypeError("Suffix must be a string")

        result = []
        all_words = self.keys()

        for word in all_words:
            if word.endswith(suffix):
                result.append(word)

        return result


if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]

    for i, word in enumerate(words):
        trie.put(word, i)

    # --- Тести суфіксів ---
    assert trie.count_words_with_suffix("e") == 1      # apple
    assert trie.count_words_with_suffix("ion") == 1    # application
    assert trie.count_words_with_suffix("a") == 1      # banana
    assert trie.count_words_with_suffix("at") == 1     # cat
    assert trie.count_words_with_suffix("xyz") == 0

    # --- Тести префіксів ---
    assert trie.has_prefix("app") is True
    assert trie.has_prefix("bat") is False
    assert trie.has_prefix("ban") is True
    assert trie.has_prefix("ca") is True

    # --- Тести довжини ---
    assert trie.count_words_with_len(5) == 1   # apple
    assert trie.count_words_with_len(3) == 1   # cat
    assert trie.count_words_with_len(11) == 1  # application
    assert trie.count_words_with_len(1) == 0

    # --- Тести reverse lookup ---
    assert sorted(trie.reverse_lookup("e")) == ["apple"]
    assert sorted(trie.reverse_lookup("ion")) == ["application"]
    assert sorted(trie.reverse_lookup("a")) == ["banana"]
    assert sorted(trie.reverse_lookup("t")) == ["cat"]
    assert trie.reverse_lookup("xyz") == []

    print("Усі тести пройдено успішно ✅")
