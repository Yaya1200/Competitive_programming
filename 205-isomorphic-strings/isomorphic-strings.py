class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        hash_map = {}
        hash_map1 = {}

        for i in range(len(s)):
            if s[i] in hash_map and hash_map[s[i]] != t[i]:
                return False

            if t[i] in hash_map1 and hash_map1[t[i]] != s[i]:
                return False

            hash_map[s[i]] = t[i]
            hash_map1[t[i]] = s[i]

        return True