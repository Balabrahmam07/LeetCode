class Solution:
    def minimumRounds(self, tasks: list[int]) -> int:
        d = dict()
        for i in tasks:
            if i in d:
                d[i]+=1
            else:
                d[i] = 1
        min_rounds = 0

        for num, val in d.items():
            if val == 1:
                return -1

            while val>0:
                if val%3==0:
                    val-=3
                    min_rounds += 1
                else:
                    val-=2
                    min_rounds += 1
                
        return min_rounds

        

        