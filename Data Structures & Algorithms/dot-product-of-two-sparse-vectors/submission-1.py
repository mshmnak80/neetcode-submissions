class SparseVector:
    def __init__(self, nums: List[int]):
        # remove 0's from vector since they wont affect result
        self.hash_map = {}
        for k,v in enumerate(nums):
            if v is not 0:
                self.hash_map[k] = v

    # Return the dotProduct of two sparse vectors
    def dotProduct(self, vec: 'SparseVector') -> int:
        res = 0
        for i,n in vec.hash_map.items(): #hash_map for v2
            if i in self.hash_map: #hashmap for v1
                res = res + n*self.hash_map[i]
        return res

# Your SparseVector object will be instantiated and called as such:
# v1 = SparseVector(nums1)
# v2 = SparseVector(nums2)
# ans = v1.dotProduct(v2)
