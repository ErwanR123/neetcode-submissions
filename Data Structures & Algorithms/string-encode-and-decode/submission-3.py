class Solution:

    def encode(self, strs: List[str]) -> str:
        out=""
        for word in strs:
            l= len(word)
            out+=(str(l)+"#"+word)
        return out

    def decode(self, s: str) -> List[str]:
        out=[]
        i=0
        while i<len(s):
            j=i
            while s[j]!="#":
                j+=1
            l=s[i:j]
            i+=len(l)+1
            out.append(s[i:i+int(l)])
            i+=int(l)
        return out