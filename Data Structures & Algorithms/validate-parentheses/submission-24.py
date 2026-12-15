class Solution:
    def isValid(self, s: str) -> bool:
        h_m = {
            ')':'(',
            '}':'{' ,
            ']':'['
        }
        stack1 = []
        for c in s:
            if c in h_m:
                if stack1:
                    if stack1[-1] == h_m[c]:
                        stack1.pop()
                    else:
                        return False
                else:
                    return False
            else:
                stack1.append(c)
        return not stack1
            