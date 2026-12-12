"""
@file 3732.py
@brief LeetCode 3732. 一次替换后的三元素最大乘积（Maximum Product of Three Elements After One Replacement）

@题目描述
    给你一个整数数组 nums。你必须将数组中的恰好一个元素替换为范围 [-10^5, 10^5]（包含边界）内的任意整数。
    在进行这一替换操作后，请确定从修改后的数组中选择任意三个互不相同的下标对应的元素所能得到的最大乘积。
    返回一个整数，表示可以达到的最大乘积。

    数据范围：
    3 <= nums.length <= 10^5
    -10^5 <= nums[i] <= 10^5

@示例
    示例 1：
    输入：nums = [-5, 7, 0]
    输出：3500000
    解释：用 -10^5 替换 0，可得 [-5, 7, -10^5]，乘积为 (-5) * 7 * (-10^5) = 3500000。

    示例 2：
    输入：nums = [-4, -2, -1, -3]
    输出：1200000
    解释：将 -2 或 -1 替换为 10^5，可得 (-4) * (-3) * 10^5 = 1200000。

    示例 3：
    输入：nums = [0, 10, 0]
    输出：0
    解释：无论替换哪个元素，数组始终包含 0，三个元素的乘积必为 0。

@解题思路
    1. 题目允许把任意一个位置替换为 [-10^5, 10^5] 内的任意整数，因此总可以保留原数组中
       绝对值最大的两个数 a、b，并把第三个不同位置的元素替换为 +10^5 或 -10^5 来配平正负号，
       得到乘积 |a| * |b| * 10^5。
    2. 由于修改后数组中所有元素的绝对值都不超过 10^5，任意三元组的乘积上界正是 |a| * |b| * 10^5。
    3. 对数组取绝对值并升序排序，返回 10**5 * abs_nums[-1] * abs_nums[-2] 即可。

    时间复杂度 O(n log n)，空间复杂度 O(n)

来源：LeetCode
链接：https://leetcode.cn/problems/maximum-product-of-three-elements-after-one-replacement/description/
"""


class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        abs_nums = [abs(i) for i in nums]
        abs_nums = sorted(abs_nums)
        return 10**5 * abs_nums[-1] * abs_nums[-2]


if __name__ == "__main__":
    s = Solution()
    ret = s.maxProduct(nums=[-5, 7, 0])
    print(ret)


def test_solution() -> None:
    solution = Solution()
    # 官方示例
    assert solution.maxProduct([-5, 7, 0]) == 3500000
    assert solution.maxProduct([-4, -2, -1, -3]) == 1200000
    assert solution.maxProduct([0, 10, 0]) == 0
    # 边界：全零、仅两非零、全正、极值
    assert solution.maxProduct([0, 0, 0]) == 0
    assert solution.maxProduct([0, -8, 0, 9]) == 7200000
    assert solution.maxProduct([1, 2, 3, 4]) == 1200000
    assert solution.maxProduct([-100000, 100000, 0]) == 10**15
    assert solution.maxProduct([-100000, -100000, -100000]) == 10**15
    # 小数组对照暴力枚举（替换任意一位为 -10^5 / 0 / 10^5，再选任意三下标）
    from itertools import combinations, product

    for nums in product((-3, -1, 0, 2, 4), repeat=4):
        expected = max(
            a * b * c
            for idx in range(len(nums))
            for repl in (-100000, 0, 100000)
            for a, b, c in combinations(nums[:idx] + (repl,) + nums[idx + 1 :], 3)
        )
        assert solution.maxProduct(list(nums)) == expected, nums
