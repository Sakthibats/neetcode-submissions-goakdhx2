class Solution:
    def toHexspeak(self, num: str) -> str:
        #convert to Hex
        fin = format(int(num), 'X').replace("0", "O").replace("1", "I")
        print(fin)
        for char in fin:
            if char not in ("A", "B", "C", "D", "E", "F", "I", "O"):
                return "ERROR"
        return fin