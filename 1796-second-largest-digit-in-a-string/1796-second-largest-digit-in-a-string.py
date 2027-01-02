class Solution:
    def secondHighest(self, s: str) -> int:
        l = -1
        sl = -1
        for ch in s:
            if '0' <= ch <= '9':
                num = int(ch)
                if num > l:
                    sl = l      # old largest becomes second largest
                    l = num     # update largest
                elif sl < num < l:
                    sl = num    # new digit fits strictly between sl and l
        return sl