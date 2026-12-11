class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
            dic={}
            for word in strs:
                temp= ''.join(sorted(word))
                if temp in dic:
                    dic[temp].append(word)
                else:
                    dic[temp]=[word]
            
            return list(dic.values())
        