from collections import defaultdict

class Solution:
    
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        prefixSum = [0]
        numSums = 0
        earlierSums = defaultdict(int)
        earlierSums[0] = 1

        for i in range(len(nums)):
            currSum = prefixSum[i] + nums[i]

            prefixSum.append(currSum)

            compliment = currSum - k
            if compliment in earlierSums:
                numSums += earlierSums[compliment]

            earlierSums[currSum] += 1

        return numSums
