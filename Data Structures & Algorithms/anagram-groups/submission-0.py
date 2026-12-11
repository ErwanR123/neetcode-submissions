class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if strs==[]:
            return []
        
        else: 
            dic={}
            for word in strs:
                temp= ''.join(sorted(word))
                if temp in dic:
                    dic[temp].append(word)
                else:
                    dic[temp]=[word]
            
            output=[]
            for ele in dic:
                output.append(dic[ele])
            
            return output
        