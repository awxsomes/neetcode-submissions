from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        table = defaultdict(int)

        for i in nums:
            table[i] += 1
        return sorted(table,key=table.get, reverse=True)[:k]

        