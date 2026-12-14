class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = defaultdict(int)

        def dfs(amount):
            if amount == 0:
                return 0
            if amount in memo:
                return memo[amount]
            cur = 1e10
            for i in range(len(coins)):
                if coins[i] <= amount:
                    ne = dfs(amount-coins[i])
                    cur = min(cur,ne+1)
                        
            memo[amount] = cur
            return cur
        
        m = dfs(amount)
        return -1 if m >= 1e10 else m
                
                    


                