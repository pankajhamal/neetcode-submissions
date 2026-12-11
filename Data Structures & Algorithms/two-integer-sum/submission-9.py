class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # hashMap = {}

        # for i in range(len(nums)):
        #     hashMap[nums[i]] = i
        
        # for j in range(len(nums)):
        #     needed = target - nums[j]

        #     if needed in hashMap:
        #         if j != hashMap[needed]:
        #             return [j, hashMap[needed]]

        indices = {}

        for i, num in enumerate(nums):
            indices[num] = i
        
        for i, num in enumerate(nums):
            diff = target - num
            if diff in indices and indices[diff] != i:
                return [i, indices[diff]]
        
        return []

            