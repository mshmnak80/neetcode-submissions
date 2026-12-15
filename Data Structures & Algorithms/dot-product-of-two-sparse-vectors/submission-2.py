class SparseVector:
    def __init__(self, nums: List[int]):
        self.non_zeros_h_m = {}
        for k,v in enumerate(nums):
            if v != 0:
                self.non_zeros_h_m[k] = v

    # Return the dotProduct of two sparse vectors
    def dotProduct(self, vec: 'SparseVector') -> int:
        
        res = 0 

        for k,v in vec.non_zeros_h_m.items():
            if k in self.non_zeros_h_m:
                res += v*self.non_zeros_h_m[k]
        
        return res

# Your SparseVector object will be instantiated and called as such:
# v1 = SparseVector(nums1)
# v2 = SparseVector(nums2)
# ans = v1.dotProduct(v2)
