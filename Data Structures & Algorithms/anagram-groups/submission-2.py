class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)

        for word in strs:
            cFreq = [0] * 26

            for char in word:
                cFreq[ord(char) - ord("a")] += 1
            
            result[tuple(cFreq)].append(word)

    
        return list(result.values())

        