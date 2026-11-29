class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in s:
            if i == "(" or i == "[" or i == "{":
                stack.append(i)
            else:
                if not stack:
                    return False
                curr = stack.pop()
                if i == ")" and curr != "(" or i == "]" and curr != "[" or i == "}" and curr != "{":
                    return False
        return not stack