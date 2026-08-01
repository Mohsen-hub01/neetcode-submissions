class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = []
        occ = {}  

        for num in nums:
            if num not in seen:
                seen.append(num)  
                occ[num] = 0

            occ[num] += 1  

        seen.sort(key=lambda num: occ[num], reverse=True)
        return seen[:k]