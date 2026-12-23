class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #a, 97 in ascii

        seen = defaultdict(list)

        for word in strs:
            cFreq = [0] * 26

            for char in word:
                cFreq[ord(char) - 97] += 1
            
            seen[tuple(cFreq)].append(word)

        result = []
        
        for anagrams in seen.values():
            result.append(anagrams)

        return result

        