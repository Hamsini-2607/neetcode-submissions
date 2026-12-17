class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        result=[]
        def solve(start,remaining,curr):
            if remaining==0:
                    result.append(curr.copy())
                    return
            for i in range(start,len(candidates)):
                if remaining==0:
                    result.append(curr)
                    return
                if i>start and candidates[i]==candidates[i-1]:
                    continue
                if candidates[i]>remaining:
                    break
                curr.append(candidates[i])
                solve(i+1,remaining-candidates[i],curr)
                curr.pop()
        solve(0,target,[])
        return result
        