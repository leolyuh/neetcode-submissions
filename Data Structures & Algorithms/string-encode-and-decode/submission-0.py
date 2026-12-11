class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res
    def decode(self, s: str) -> List[str]:
        res, i = [], 0
        #same as res = []
        #i = 0
        #Creating a pointer for a list

        #once the pointer has found an integer and there is a # afterwards, put the following string of letters of the integers length into res[]
        while i < len(s):
            j=i
            while s[j] != "#":
                j += 1
            length = int(s[i:j]) #getting everything inbetween i and j, which is why we have 2 pointers
            res.append(s[j+1:j+length+1])
            i = j + length +1
        
        return res
