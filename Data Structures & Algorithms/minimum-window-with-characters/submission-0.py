from collections import deque, Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        dct = dict()
        res = ''
        result = float('inf')
        for symbol,count in Counter(t).items():
            dct[symbol] = deque(maxlen=count)
        for i,symbol in enumerate(s):
            if symbol in dct:
                dct[symbol].append(i)
            
            if all(len(q)==q.maxlen for q in dct.values()):
                left = min(q[0] for q in dct.values())
                result = min(result, i - left + 1)
                if result == (i - left + 1):
                    res = s[left:i+1]
        return res