class Solution:
    def maxNumberOfApples(self, weight: List[int]) -> int:
        lst = sorted(weight)
        curr = 0
        for ind, item in enumerate(lst):
            curr +=item
            print(curr)
            if curr>5000:
                return ind

        return len(lst)
        