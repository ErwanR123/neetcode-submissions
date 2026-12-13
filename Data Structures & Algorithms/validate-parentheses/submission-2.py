class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        match=[["(",")"],["{","}"],["[","]"]]

        for ele in s:
            if stack !=[]:
                last=stack.pop()
                if [last,ele] not in match:
                    stack.append(last)
                    stack.append(ele)
            else:
                stack.append(ele)
        
        if stack ==[]:
            return True
        else:
            return False