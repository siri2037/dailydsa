class Solution(object):
    def subtractProductAndSum(self, n):
        sum = 0
        product = 1
        temp = n
        while(temp>0):
            rem = temp%10
            sum = sum+rem
            product = product*rem
            temp = temp//10
            result = product - sum
        return result
        