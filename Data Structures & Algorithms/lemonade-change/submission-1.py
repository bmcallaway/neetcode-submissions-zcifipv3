class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        fives = 0 # 1
        tens = 0 # 0
        twenties = 0 # 1

        for bill in bills:
            if bill == 5:
                fives += 1
            elif bill == 10:
                tens += 1
                if fives < 1:
                    return False
                else:
                    fives -= 1
            elif bill == 20:
                twenties += 1
                if tens == 0:
                    if fives < 3:
                        return False
                    else:
                        fives -= 3
                else:
                    tens -= 1
                    if fives > 0:
                        fives -= 1
                    else: return False
        print(fives, tens, twenties)
        return True