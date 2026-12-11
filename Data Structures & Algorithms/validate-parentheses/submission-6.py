from collections import deque
class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)==1:
            return False
        stack=deque([])
        for i in s:
            if i=='}':
                if len(stack)==0:
                    return False
                elif stack.pop()!='{':
                    return False
                else:
                    continue
            if i==')':
                if len(stack)==0:
                    return False
                elif stack.pop()!='(':
                    return False
                else: 
                    continue
            if i==']':
                if len(stack)==0:
                    return False
                elif stack.pop()!='[':
                    return False
                else: 
                    continue
            stack.append(i)
        
        return True if len(stack)==0 else False
