# class Solution:
#     def hasDuplicate(self, nums: List[int]) -> bool:
        

'''
input: array (int)
output: bool: return true if any val appread more than once in array; else false

constraints:
0 <= nums.length <= 10^5
-10^9 <= nums[i] <= 10^9


approach:
create a set from the input list and compare against origial list
if list sizes match then there are no duplicates (False) because a set would remove any duplicates (True)


time: O(n)
space: O(n)
'''



class Solution:
        def hasDuplicate(self, nums: List[int]) -> bool:
            return len(set(nums)) != len(nums)