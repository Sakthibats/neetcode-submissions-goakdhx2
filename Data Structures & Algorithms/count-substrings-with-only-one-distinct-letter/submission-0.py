class Solution:
    def countLetters(self, s: str) -> int:
        s+="#"
        prev= s[0]
        count=1
        summer = 0
        for ind, item in enumerate(s[1:]):
            # print(item, count)
            if item==prev:
                count+=1
            else:
                prev= item
                summer+=self.subseq(count)
                count=1
                # print(summer)
        return summer
                


    def subseq(self, num):
        summ = 0
        for i in range(1,num+1):
            summ+=i
        return summ

        