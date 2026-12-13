class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators=['+', '-', '*', '/']
        res=[]
        for tok in tokens:
            if tok in operators:
                res2=res.pop()
                res1=res.pop()
                if tok =="+": 
                    res.append(int(res1) + int(res2) )
                elif tok =="-":
                    res.append(int(res1) - int(res2) )

                elif tok =="*":
                    res.append(int(res1) * int(res2) )
                
                elif tok =="/":
                    res.append(int(res1) / int(res2) )
            else:
                res.append(tok)
        return int(res[0])