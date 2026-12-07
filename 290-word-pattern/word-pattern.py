class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        hash_map={}
        hash_map1 = {}
        s = s.split()
        if len(s) != len(pattern):
            return False
        for i in range(len(pattern)): 
            if pattern[i] in hash_map and hash_map[pattern[i]] != s[i]:
                return False
            if s[i] in hash_map1 and hash_map1[s[i]] != pattern[i]:
                return False
            hash_map[pattern[i]] = s[i]
            hash_map1[s[i]] = pattern[i]
        return True
        