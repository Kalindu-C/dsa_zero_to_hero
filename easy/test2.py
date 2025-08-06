from typing import List


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        char_list = []
        string = ""
        try:
            for i in range(len(strs[0])):
                first_char = strs[0][i]
                status = True
                for j in range(len(strs) - 1):
                    second_char = strs[j + 1][i]
                    if first_char != second_char:
                        status = False
                        break
                if status:
                    char_list.append(first_char)
                else:
                    return "".join(char_list)

        except IndexError:
            return "".join(char_list)
        return "".join(char_list)
    


if __name__ == '__main__':
    obj = Solution()
    result = obj.longestCommonPrefix([""])
    print(result)

        
