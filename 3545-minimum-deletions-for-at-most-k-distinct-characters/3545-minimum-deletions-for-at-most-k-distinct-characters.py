class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        my_map = {}
        deletion = 0
        for ch in s:
            my_map[ch] = my_map.get(ch,0)+1
        n = len(my_map)
        if n <= k: return 0
        while (n > k):
            min_key = None
            min_value = float("inf")
            for key,val in my_map.items():
                if val < min_value : 
                    min_value = val
                    min_key = key
            deletion += my_map[min_key]
            my_map.pop(min_key)
            n -= 1
        return deletion