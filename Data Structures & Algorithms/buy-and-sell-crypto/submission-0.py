class Solution:
    def maxProfit(self, p: List[int]) -> int:
        
    
        mint=101
        ans=0
        for  i in p:
            if(mint<i):
                ans= max(i- mint,ans)
            if mint>i:mint =i
        
        maxt =p[-1] 
        ans=0
        for  i in p[::-1]:
            if(i<maxt):
                ans= max(maxt- i,ans)
            if maxt<i:maxt= i
        return ans