"""
@file 3884.py
@brief LeetCode 3884. 双端字符匹配（First Matching Character From Both Ends）

@题目描述
    给你一个长度为 n 的字符串 s，其中只包含小写英文字母。
    返回最小的下标 i，使得 s[i] == s[n - i - 1]。
    如果不存在这样的下标，返回 -1。

    数据范围：
    1 <= n == s.length <= 100
    s 仅包含小写英文字母

@示例
    示例 1：
    输入：s = "abcacbd"
    输出：1
    解释：在下标 i = 1 处，s[1] 和 s[5] 的值均为 'b'，没有更小的下标满足条件。

    示例 2：
    输入：s = "abc"
    输出：1
    解释：在下标 i = 1 处，左右对应位置重合，比较的是同一个字符 'b'。

    示例 3：
    输入：s = "abcdab"
    输出：-1
    解释：对于每个下标 i，位置 i 和 n - i - 1 的字符均不相同。

@解题思路
    1. i 与 n-i-1 到两端的距离相同，是一对对称位置。让 i 从 0 增大到 n//2，
       逐个比较左起第 i 个字符与右起第 i 个字符，第一次相等时的 i 就是最小答案。
    2. 只需检查 i <= n//2：下标更大的 i 对应的位置对，在更小的下标 n-i-1 处已经比较过。
    3. n 为奇数时，i == n//2 是正中间的字符，自己和自己比较必然相等，所以一定有解；
       n 为偶数时可能所有对称位置都不相等，循环结束后返回 -1。

    时间复杂度 O(n)，空间复杂度 O(1)

来源：LeetCode
链接：https://leetcode.cn/problems/first-matching-character-from-both-ends/description/
"""


class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        half = n // 2
        for i in range(half + 1):
            if s[i] == s[n-i-1]:
                return i
        return -1


if __name__ == "__main__":
    s = Solution()
    ret = s.firstMatchingIndex(s="abcacbd")
    print(ret)


def test_solution() -> None:
    solution = Solution()
    # 官方示例
    assert solution.firstMatchingIndex("abcacbd") == 1  # 示例 1：s[1] 和 s[5] 都是 'b'
    assert solution.firstMatchingIndex("abc") == 1  # 示例 2：下标 1 是正中间，自己和自己比较
    assert solution.firstMatchingIndex("abcdab") == -1  # 示例 3：每对对称位置的字符都不相同
    # 边界：最短长度、两端相同、偶数长度无解
    assert solution.firstMatchingIndex("a") == 0  # 长度为 1，下标 0 就是正中间
    assert solution.firstMatchingIndex("zz") == 0  # 两个端点相同
    assert solution.firstMatchingIndex("ab") == -1  # 偶数长度没有正中间的字符，可能无解
    assert solution.firstMatchingIndex("abab") == -1
    assert solution.firstMatchingIndex("abba") == 0
    # 第一个相等的对称位置不在端点
    assert solution.firstMatchingIndex("xyzyz") == 1  # 奇数长度，正中间之前就命中
    assert solution.firstMatchingIndex("abcde") == 2  # 奇数长度，前面都不相等，必然停在正中间
    assert solution.firstMatchingIndex("xyzzab") == 2  # 偶数长度，最靠内的一对命中
    assert solution.firstMatchingIndex("abcdeb") == -1  # 偶数长度，最后一轮是重复检查，不会误判
    # 长度上限：循环 26 个字母得到的字符串，s[i] 与 s[99-i] 模 26 同余需 2i ≡ 99 (mod 26)，无解
    s = "".join(chr(ord("a") + i % 26) for i in range(100))
    assert solution.firstMatchingIndex(s) == -1
    assert solution.firstMatchingIndex(s[:99]) == 10  # 奇数长度 99：2i ≡ 98 (mod 26)，最小解是 10
    # 穷举字母表 {a, b, c} 上长度 1~8 的全部字符串，与按定义逐个下标查找的结果对比
    words = [""]
    for _ in range(8):
        words = [word + ch for word in words for ch in "abc"]
        for word in words:
            expected = next((i for i in range(len(word)) if word[i] == word[len(word) - i - 1]), -1)
            assert solution.firstMatchingIndex(word) == expected, word
