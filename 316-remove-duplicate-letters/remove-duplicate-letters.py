class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        stack = []
        output = ""
        holder = {char: i for i, char in enumerate(s)}       
        for i in range(len(s)):
            if s[i] in stack:
                continue
            while stack and stack[-1] > s[i] and holder[stack[-1]] > i:
                stack.pop()
            stack.append(s[i])
            
        output = "".join(stack)
        return output