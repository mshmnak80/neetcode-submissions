class Solution:
    def countBits(self, n: int) -> List[int]:
        l = []
        for num in range(n+1):
            count = 0
            
            while num > 0:
                bit = num & 1
                if bit == 1:
                    count +=1
                num = num >> 1

            l.append(count)
        return l 