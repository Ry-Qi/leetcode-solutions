
class Solution:
    def intToRoman(self, num: int) -> str:
        numStr = str(num)
        res = ''
        dic = {
            4: 'IV',
            40: 'XL',
            400: 'CD',
            9: 'IX',
            90:'XC',
            900: 'CM'
        }
        Roman = {
            1:'I', 5:'V', 10:'X',50:'L', 100:'C', 500:'D', 1000:'M'
        }
        while num and numStr:
            weight = 10 ** (len(numStr)-1)
            real = int(numStr[0])*weight
            if numStr[0]=='4' or numStr[0]=='9':
                res += dic[real]
            else:
                for n in (1000,500,100,50,10,5,1):
                    cnt = real//n
                    if cnt:
                        for _ in range(cnt):
                            res += Roman[n]
                            real -= n
            numStr = numStr[1:]
            if numStr:
                num = int(numStr)
            else:
                num = 0
        return res
