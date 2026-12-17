class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        count1 = {}
        for c in s1:
            count1[c] = count1.get(c, 0) + 1
        
        target = len(count1)
        for i in range(len(s2)):
            count2, current = {}, 0
            for j in range(i, len(s2)):
                count2[s2[j]] = count2.get(s2[j], 0) + 1
                if count2[s2[j]] > count1.get(s2[j], 0):
                    break
                if count2[s2[j]] == count1.get(s2[j], 0):
                    current += 1
                if current == target:
                    return True
        
        return False
