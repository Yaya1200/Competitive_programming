
class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for i in s:
            if i == ']':
                value = ""
                while stack and stack[-1] != '[':
                    value = stack.pop() + value
                stack.pop()
                number = ""
                while stack and stack[-1].isdigit():
                    number = stack.pop() + number
                stack.append(int(number) * value)
            else:
                stack.append(i)

        return ''.join(stack)

            

