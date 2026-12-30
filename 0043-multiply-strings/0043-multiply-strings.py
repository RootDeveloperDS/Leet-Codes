class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        res = [0] * (len(num1) + len(num2))

        for i in range(len(num1) - 1, -1, -1):
            for j in range(len(num2) - 1, -1, -1):
                total = int(num1[i]) * int(num2[j]) + res[i +j +1]
                res[i +j +1] = total % 10
                res[i + j] += total // 10
                # print(res)
        
        # Convert ints to str and drop leading zeros, keeping "0" if empty.
        digits = "".join(str(d) for d in res).lstrip("0")
        return digits or "0"