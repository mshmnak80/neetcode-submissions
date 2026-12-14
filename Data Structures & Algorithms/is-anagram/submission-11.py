class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_hash_map = {}
        t_hash_map = {}
        for s1 in s:
            if not s1 in s_hash_map:
                s_hash_map[s1] =1
            else:
                s_hash_map[s1] +=1
        for t1 in t:
            if not t1 in t_hash_map:
                t_hash_map[t1] =1
            else:
                t_hash_map[t1] +=1
        if s_hash_map == t_hash_map:
            return True
        else:
            return False
        return False

#another way with defaultdict
class Solution1:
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
        
    