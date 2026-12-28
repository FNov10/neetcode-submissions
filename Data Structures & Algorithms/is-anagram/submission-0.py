class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return self.create_hash(s) == self.create_hash(t)

    def create_hash(self, word: str):
        final = {}
        for letter in word:
            final[letter] = final.get(letter, 0) + 1
        return final

        