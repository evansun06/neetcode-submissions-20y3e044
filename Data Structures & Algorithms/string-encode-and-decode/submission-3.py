class Solution:
    """
    delimeted 20& means decode the next [n, n+19]
    """

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)) + "&" + s)

        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        print(s)
        i = 0
        while i < len(s):
            j = i
            while j < len(s) and s[j] != "&":
                j+=1

            size = int(s[i:j])
            res.append(s[j+1:j+1+size])
            i = j + 1 + size

        return res