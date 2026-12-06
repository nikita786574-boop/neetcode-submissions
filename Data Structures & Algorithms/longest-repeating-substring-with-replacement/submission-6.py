class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        right = 0
        n = len(s)
        symbols = [0 for i in range(26)]
        idx_max = -1
        char_to_idx = {chr(ord('A') + i): i for i in range(26)}
        res = 0
        m = 0
        while right < n:
            right += 1
            idx = char_to_idx[s[right - 1]]
            symbols[idx] += 1
            m = max(m, symbols[idx])
            
            while right-left - m > k:
                symbols[char_to_idx[s[left]]] -= 1
                left += 1
                m = max(m, symbols[idx])
                    
            res = max(res, right - left)
        return res

            
