class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            # n >> i will get the bit 
            # & 1 will get the value
            # n >> i n is the value to shift i is how many pos to shift
            # bit <<(31-i) bit is the value to shift (31-i ) is how many pos to shif
            #  x << i x >> i value is always on the left of << >> and position is on the right
            bit = (n >> i) & 1
            res = res + (bit <<(31-i))
        return res
