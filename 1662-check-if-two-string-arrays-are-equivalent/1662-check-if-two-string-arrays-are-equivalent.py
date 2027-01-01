class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        w1r = "".join(word1)
        w2r = "".join(word2)
        return w1r == w2r