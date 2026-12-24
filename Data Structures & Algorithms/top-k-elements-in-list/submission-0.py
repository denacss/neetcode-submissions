class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = defaultdict(list)

        for num in nums:
            if num in res:
                res[num] += 1
            else:
                res[num] = 1
        sortR = sorted(res.items(), key=lambda kv: kv[1], reverse=True)
        
        result = []
        for key, value in sortR[:k]:
            result.append(key)
    
        return result
        