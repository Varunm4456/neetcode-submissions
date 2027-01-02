class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpen = {"}": "{", "]": "[", ")": "("}
        stack = []

        for ch in s:
            if ch in closeToOpen:
                if not stack or stack[-1] != closeToOpen[ch]:
                    return False          # wrong or missing partner
                stack.pop()               # matched
            else:
                stack.append(ch)

        return not stack                  # nothing left open