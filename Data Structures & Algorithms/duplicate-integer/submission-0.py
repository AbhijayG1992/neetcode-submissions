class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        result= dict(Counter(nums))

        for key,val in result.items():
            if val>1:
                return True
        return False