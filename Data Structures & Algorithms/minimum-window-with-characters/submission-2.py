class Solution:
    def minWindow(self, s: str, t: str) -> str:
        h1 = defaultdict(int)
        h2 = defaultdict(int)

        for c in t:
            h1[c] += 1
        
        left,right = 0,0
        res = ""
        have, need = 0, len(h1)

        while right < len(s):
            h2[s[right]] += 1

            if s[right] in h1 and h1[s[right]] == h2[s[right]]:
                have += 1

            while have == need:
                cur = s[left:right+1]
                if not res or len(cur) < len(res):
                    res = cur
                
                h2[s[left]] -= 1
                if s[left] in h1 and h2[s[left]] < h1[s[left]]:
                    have -= 1
                left += 1
            right += 1

                
        return res
            
