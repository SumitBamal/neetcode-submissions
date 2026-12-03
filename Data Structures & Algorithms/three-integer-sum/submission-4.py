class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        n= sorted(nums)



        k =len(n)
        ans =[]
        # print(n)
        for i in range(0,k-1):
            if (i > 0 and n[i] == n[i - 1]):
                continue
            l =i+1
            r= k-1
            while l<r:
                if l>=r or r<=l:
                    break
                
                c =  n[l]+n[r] + n[i]
                if c==0:
                    ans.append([n[l],n[r] , n[i]])

                if c<=0:
                    l+=1
                    while l<r and n[l-1]==n[l]:
                        l+=1
                if c>=0:
                    r-=1
                    while r>0 and n[r+1]==n[r]:
                        r-=1
                # print(i,l,r, [n[i],n[l],n[r]] )


        return ans



        