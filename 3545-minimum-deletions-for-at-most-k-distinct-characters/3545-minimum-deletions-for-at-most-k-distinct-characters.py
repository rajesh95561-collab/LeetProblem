class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        my_map = {}
        for ch in s:
            my_map[ch] = my_map.get(ch, 0) + 1
        n = len(my_map)
        if n <= k: return 0
        freqs = sorted(my_map.values())
        deletion = 0
        for i in range(n - k):
            deletion += freqs[i]
            
        return deletion