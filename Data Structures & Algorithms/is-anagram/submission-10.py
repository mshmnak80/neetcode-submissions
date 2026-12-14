class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_hm= defaultdict(int)
        t_hm = defaultdict(int)

        for s1 in s:
            s_hm[s1]+=1
        for t1 in t:
            t_hm[t1]+=1
        
        if s_hm == t_hm:
            return True
        
        return False
        