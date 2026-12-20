class Solution(object):
    def lengthOfLongestSubstring(self,s):
        left = 0
        maxcount = 0

        for right in range(len(s)):

            # Check if the current character is already in the window
            if s[right] in s[left:right]:
            
                # Move left just after the previous occurrence
                left = max(left,(s.index(s[right],left)) + 1)
        
            # Update the maximum window length    
            maxcount = max(maxcount,right - left + 1)
        return maxcount