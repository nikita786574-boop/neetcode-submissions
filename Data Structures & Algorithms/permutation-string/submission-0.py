class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # string
        #  |  |+
        #  -|  |
        # set and s1 set
        # словари
        # считать только other
        # нет, нужно чтобы другие символы были в точно количестве.
        ptr1 = 0
        ptr2 = len(s1) - 1
        d1 = {}
        d2 = {}
        for i in range(0, ord('z') - ord('a') + 1):
            d1[i] = s1.count(chr(i + ord('a')))
            d2[i] = s2[ptr1:ptr2 + 1].count(chr(i + ord('a')))

        
        if d1 == d2:
            return True
        while ptr2 < len(s2) - 1:
            if d1 == d2:
                return True
            ptr1 += 1
            ptr2 += 1
            d2[ord(s2[ptr1 - 1]) - ord('a')] -= 1
            d2[ord(s2[ptr2]) - ord('a')] += 1
        if d1 == d2:
            return True
        return False