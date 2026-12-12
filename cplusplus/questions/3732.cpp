// @file 3732.cpp
// @brief LeetCode 3732. 一次替换后的三元素最大乘积（Maximum Product of Three Elements After One Replacement）
//
// @题目描述
// 给你一个整数数组 nums。你必须将数组中的恰好一个元素替换为范围 [-10^5, 10^5] 内的任意整数。
// 完成这次替换后，请返回从修改后的数组中任选三个互不相同下标的元素所能得到的最大乘积。
//
// 数据范围：
// 3 <= nums.length <= 10^5
// -10^5 <= nums[i] <= 10^5
//
// @示例
// 示例 1：nums = [-5, 7, 0] -> 3500000（将 0 替换为 -10^5，(-5) * 7 * (-10^5) = 3500000）
// 示例 2：nums = [-4, -2, -1, -3] -> 1200000（将 -1 或 -2 替换为 10^5，(-4) * (-3) * 10^5 = 1200000）
// 示例 3：nums = [0, 10, 0] -> 0（无论替换哪个元素，数组仍含 0，三元素乘积必为 0）
//
// @解题思路
// 1. 替换后的元素可以任选 +10^5 或 -10^5：只要保留原数组中绝对值最大的两个数，
//    再把其余某个位置替换为与二者乘积同号的 10^5 或 -10^5，就能得到乘积 |a| * |b| * 10^5。
// 2. 数组内所有数的绝对值均不超过 10^5，因此任意三个数的乘积绝对值都不超过 |a| * |b| * 10^5。
// 3. 将元素转为 int64_t 并取绝对值后升序排序，取最后两个元素与 100000 相乘即可，避免 32 位整型溢出。
//
// 时间复杂度 O(n log n)，空间复杂度 O(n)

#include <gtest/gtest.h>

#include <algorithm>
#include <cstdint>
#include <vector>

using namespace std;

namespace {
class Solution {
   public:
    long long maxProduct(vector<int>& nums) {
        vector<int64_t> container(nums.begin(), nums.end());
        for (auto i = 0; i < container.size(); i++) {
            if (container[i] < 0) {
                container[i] = 0 - container[i];
            }
        }
        sort(container.begin(), container.end());

        return 100000 * container[container.size() - 1] * container[container.size() - 2];
    }
};
}  // namespace

TEST(Daily, 3732) {
    Solution solution;

    // 官方示例
    vector<int> nums1 = {-5, 7, 0};
    EXPECT_EQ(solution.maxProduct(nums1), 3500000LL);

    vector<int> nums2 = {-4, -2, -1, -3};
    EXPECT_EQ(solution.maxProduct(nums2), 1200000LL);

    vector<int> nums3 = {0, 10, 0};
    EXPECT_EQ(solution.maxProduct(nums3), 0LL);

    // 边界用例：全零、仅两个非零、全正、极值防溢出
    vector<int> all_zero = {0, 0, 0};
    EXPECT_EQ(solution.maxProduct(all_zero), 0LL);

    vector<int> two_nonzero = {0, -8, 0, 9};
    EXPECT_EQ(solution.maxProduct(two_nonzero), 7200000LL);

    vector<int> all_pos = {1, 2, 3, 4};
    EXPECT_EQ(solution.maxProduct(all_pos), 1200000LL);

    vector<int> extremes = {-100000, 100000, 0};
    EXPECT_EQ(solution.maxProduct(extremes), 1000000000000000LL);

    vector<int> neg_extremes = {-100000, -100000, -100000};
    EXPECT_EQ(solution.maxProduct(neg_extremes), 1000000000000000LL);
}
