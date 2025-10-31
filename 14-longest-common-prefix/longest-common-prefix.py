class Solution:
    def find_common(self, src: str, target: str) -> str:
        common = ""
        for i in range(len(target)):
            try:
                if src[i] == target[i]:
                    common += src[i]
                else:
                    break
            except:
                print(src, target)
                return ""
        return common


    def longestCommonPrefix(self, strs: List[str]) -> str:
        src = strs[0]
        prefix : str = ""
        for i in strs[0:]:
            if len(src) > len(i):
                src = self.find_common(src, i[:len(src)])
            else:
                src = self.find_common(src, i[:len(src)])
        if src != "":
            return src
        else:
            return ""



