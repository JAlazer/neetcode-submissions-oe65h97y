class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        '''
        Understand:
            - lengthOfLongestSubstring: [string] -> [int]
            - given a string, find the length of the longest substring w/o duplicate characters
            - exs:
                - "" -> 0
                - "a" -> 1
                - "ab" -> 2 = right - left + 1
                - "aba" -> 2; 
                    - is 'a' in set? no -> expand right
                    - is 'b' in set> no -> expand right
                    - is 'a' in set? yes -> while s[left] != s[right]: remove s[left] from set, increment left
                    - 
            - solved in 27 min
        '''

        windowSet = set()

        if len(s) == 0: 
            return 0
        if len(s) == 1:
            return 1
        
        left, right = 0, 0

        maxLen = 0

        while right < len(s):
            if s[right] not in windowSet:
                windowSet.add(s[right])
                right += 1
                maxLen = max(maxLen, len(windowSet))
            else:
                while s[left] != s[right]:
                    windowSet.remove(s[left])
                    left += 1
                
                # know that s[left] = s[right]
                windowSet.remove(s[left])
                left += 1

        return maxLen
            