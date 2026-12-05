class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        opens = ["(", "{", "["]
        closes = [")", "}", "]"]

        for c in s:
            if (c == ")" or c == "}" or c == "]") and not stack: return False
            if c == "(" or c == "{" or c == "[":
                stack.append(c)
            if c == ")":
                if stack[-1] == "(":
                    stack.pop()
                else: return False
            if c == "}":
                if stack[-1] == "{":
                    stack.pop()
                else: return False
            if c == "]":
                if stack[-1] == "[":
                    stack.pop()
                else: return False

        if not stack:
            return True
        return False