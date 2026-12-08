---
layout: post
title: "Minimum Average Difference"
date: 2026-12-08 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["Array", "Prefix Sum"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/minimum-average-difference/
ai_solutions:
  - solutions:
      cpp: "#include <vector>\n#include <climits>\n\nusing namespace std;\n\nclass Solution\
        \ {\npublic:\n    int minimumAverageDifference(vector<int>& nums) {\n      \
        \  int n = nums.size();\n        long long totalSum = 0;\n        for (int x\
        \ : nums) {\n            totalSum += x;\n        }\n\n        long long minDiff\
        \ = LLONG_MAX;\n        int bestIndex = 0;\n        long long currentPrefixSum\
        \ = 0;\n\n        for (int i = 0; i < n; i++) {\n            currentPrefixSum\
        \ += nums[i];\n            long long avg1 = currentPrefixSum / (i + 1);\n  \
        \          long long avg2 = (i == n - 1) ? 0 : (totalSum - currentPrefixSum)\
        \ / (n - i - 1);\n\n            long long diff = avg1 - avg2;\n            if\
        \ (diff < 0) {\n                diff = -diff;\n            }\n\n           \
        \ if (diff < minDiff) {\n                minDiff = diff;\n                bestIndex\
        \ = i;\n            }\n        }\n\n        return bestIndex;\n    }\n};"
      java: "class Solution {\n    public int minimumAverageDifference(int[] nums) {\n\
        \        int n = nums.length;\n        long totalSum = 0;\n        for (int\
        \ x : nums) {\n            totalSum += (long) x;\n        }\n\n        long\
        \ minDiff = Long.MAX_VALUE;\n        int bestIndex = 0;\n        long currentPrefixSum\
        \ = 0;\n\n        for (int i = 0; i < n; i++) {\n            currentPrefixSum\
        \ += nums[i];\n            long avg1 = currentPrefixSum / (i + 1);\n       \
        \     long avg2 = (i == n - 1) ? 0 : (totalSum - currentPrefixSum) / (n - i\
        \ - 1);\n\n            long diff = Math.abs(avg1 - avg2);\n\n            if\
        \ (diff < minDiff) {\n                minDiff = diff;\n                bestIndex\
        \ = i;\n            }\n        }\n\n        return bestIndex;\n    }\n}"
      python: "class Solution(object):\n    def minimumAverageDifference(self, nums):\n\
        \        \"\"\"\n        :type nums: List[int]\n        :rtype: int\n      \
        \  \"\"\"\n        n = len(nums)\n        total_sum = sum(nums)\n        current_prefix_sum\
        \ = 0\n        min_diff = float('inf')\n        best_index = 0\n\n        for\
        \ i in range(n):\n            current_prefix_sum += nums[i]\n            avg1\
        \ = current_prefix_sum // (i + 1)\n            avg2 = 0\n            if i <\
        \ n - 1:\n                avg2 = (total_sum - current_prefix_sum) // (n - i\
        \ - 1)\n\n            diff = abs(avg1 - avg2)\n            if diff < min_diff:\n\
        \                min_diff = diff\n                best_index = i\n\n       \
        \ return best_index"
      python3: "class Solution:\n    def minimumAverageDifference(self, nums: list[int])\
        \ -> int:\n        n = len(nums)\n        total_sum = sum(nums)\n        current_prefix_sum\
        \ = 0\n        min_diff = float('inf')\n        best_index = 0\n\n        for\
        \ i in range(n):\n            current_prefix_sum += nums[i]\n            avg1\
        \ = current_prefix_sum // (i + 1)\n            avg2 = 0\n            if i <\
        \ n - 1:\n                avg2 = (total_sum - current_prefix_sum) // (n - i\
        \ - 1)\n\n            diff = abs(avg1 - avg2)\n            if diff < min_diff:\n\
        \                min_diff = diff\n                best_index = i\n\n       \
        \ return best_index"
      c: "#include <limits.h>\n\nint minimumAverageDifference(int* nums, int numsSize)\
        \ {\n    long long totalSum = 0;\n    for (int i = 0; i < numsSize; i++) {\n\
        \        totalSum += (long long)nums[i];\n    }\n\n    long long minDiff = LLONG_MAX;\n\
        \    int bestIndex = 0;\n    long long currentPrefixSum = 0;\n\n    for (int\
        \ i = 0; i < numsSize; i++) {\n        currentPrefixSum += (long long)nums[i];\n\
        \        long long avg1 = currentPrefixSum / (i + 1);\n        long long avg2\
        \ = (i == numsSize - 1) ? 0 : (totalSum - currentPrefixSum) / (numsSize - i\
        \ - 1);\n\n        long long diff = avg1 - avg2;\n        if (diff < 0) {\n\
        \            diff = -diff;\n        }\n\n        if (diff < minDiff) {\n   \
        \         minDiff = diff;\n            bestIndex = i;\n        }\n    }\n\n\
        \    return bestIndex;\n}"
      csharp: "public class Solution {\n    public int MinimumAverageDifference(int[]\
        \ nums) {\n        int n = nums.Length;\n        long totalSum = 0;\n      \
        \  foreach (int num in nums) {\n            totalSum += (long)num;\n       \
        \ }\n\n        long currentPrefixSum = 0;\n        long minDiff = long.MaxValue;\n\
        \        int bestIndex = 0;\n\n        for (int i = 0; i < n; i++) {\n     \
        \       currentPrefixSum += nums[i];\n            long avg1 = currentPrefixSum\
        \ / (i + 1);\n            long avg2 = 0;\n            if (i < n - 1) {\n   \
        \             avg2 = (totalSum - currentPrefixSum) / (n - i - 1);\n        \
        \    }\n\n            long diff = Math.Abs(avg1 - avg2);\n            if (diff\
        \ < minDiff) {\n                minDiff = diff;\n                bestIndex =\
        \ i;\n            }\n        }\n\n        return bestIndex;\n    }\n}"
      javascript: "/**\n * @param {number[]} nums\n * @return {number}\n */\nvar minimumAverageDifference\
        \ = function(nums) {\n    const n = nums.length;\n    let totalSum = 0;\n  \
        \  for (let i = 0; i < n; i++) {\n        totalSum += nums[i];\n    }\n\n  \
        \  let currentPrefixSum = 0;\n    let minDiff = Infinity;\n    let bestIndex\
        \ = 0;\n\n    for (let i = 0; i < n; i++) {\n        currentPrefixSum += nums[i];\n\
        \        const avg1 = Math.floor(currentPrefixSum / (i + 1));\n        let avg2\
        \ = 0;\n        if (i < n - 1) {\n            avg2 = Math.floor((totalSum -\
        \ currentPrefixSum) / (n - i - 1));\n        }\n\n        const diff = Math.abs(avg1\
        \ - avg2);\n        if (diff < minDiff) {\n            minDiff = diff;\n   \
        \         bestIndex = i;\n        }\n    }\n\n    return bestIndex;\n};"
      typescript: "function minimumAverageDifference(nums: number[]): number {\n   \
        \ const n = nums.length;\n    let totalSum = 0;\n    for (let i = 0; i < n;\
        \ i++) {\n        totalSum += nums[i];\n    }\n\n    let currentPrefixSum =\
        \ 0;\n    let minDiff = Infinity;\n    let bestIndex = 0;\n\n    for (let i\
        \ = 0; i < n; i++) {\n        currentPrefixSum += nums[i];\n        const avg1\
        \ = Math.floor(currentPrefixSum / (i + 1));\n        let avg2 = 0;\n       \
        \ if (i < n - 1) {\n            avg2 = Math.floor((totalSum - currentPrefixSum)\
        \ / (n - i - 1));\n        }\n\n        const diff = Math.abs(avg1 - avg2);\n\
        \        if (diff < minDiff) {\n            minDiff = diff;\n            bestIndex\
        \ = i;\n        }\n    }\n\n    return bestIndex;\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer[] $nums\n     * @return\
        \ Integer\n     */\n    function minimumAverageDifference($nums) {\n       \
        \ $n = count($nums);\n        $totalSum = 0;\n        for ($i = 0; $i < $n;\
        \ $i++) {\n            $totalSum += $nums[$i];\n        }\n\n        $currentPrefixSum\
        \ = 0;\n        $minDiff = PHP_INT_MAX;\n        $bestIndex = 0;\n\n       \
        \ for ($i = 0; $i < $n; $i++) {\n            $currentPrefixSum += $nums[$i];\n\
        \            $avg1 = (int)($currentPrefixSum / ($i + 1));\n\n            $avg2\
        \ = 0;\n            if ($i < $n - 1) {\n                $avg2 = (int)(($totalSum\
        \ - $currentPrefixSum) / ($n - $i - 1));\n            }\n\n            $diff\
        \ = abs($avg1 - $avg2);\n            if ($diff < $minDiff) {\n             \
        \   $minDiff = $diff;\n                $bestIndex = $i;\n            }\n   \
        \     }\n\n        return $bestIndex;\n    }\n}"
      swift: "class Solution {\n    func minimumAverageDifference(_ nums: [Int]) ->\
        \ Int {\n        let n = nums.count\n        var totalSum: Int64 = 0\n     \
        \   for num in nums {\n            totalSum += Int64(num)\n        }\n\n   \
        \     var currentPrefixSum: Int64 = 0\n        var minDiff: Int64 = Int64.max\n\
        \        var bestIndex = 0\n\n        for i in 0..<n {\n            currentPrefixSum\
        \ += Int64(nums[i])\n            let avg1 = currentPrefixSum / Int64(i + 1)\n\
        \            var avg2: Int64 = 0\n            if i < n - 1 {\n             \
        \   avg2 = (totalSum - currentPrefixSum) / Int64(n - i - 1)\n            }\n\
        \n            let diff = abs(avg1 - avg2)\n            if diff < minDiff {\n\
        \                minDiff = diff\n                bestIndex = i\n           \
        \ }\n        }\n\n        return bestIndex\n    }\n}"
      kotlin: "class Solution {\n    fun minimumAverageDifference(nums: IntArray): Int\
        \ {\n        val n = nums.size\n        var totalSum: Long = 0\n        for\
        \ (num in nums) {\n            totalSum += num.toLong()\n        }\n\n     \
        \   var currentPrefixSum: Long = 0\n        var minDiff = Long.MAX_VALUE\n \
        \       var bestIndex = 0\n\n        for (i in 0 until n) {\n            currentPrefixSum\
        \ += nums[i].toLong()\n            val avg1 = currentPrefixSum / (i + 1)\n \
        \           var avg2: Long = 0\n            if (i < n - 1) {\n             \
        \   avg2 = (totalSum - currentPrefixSum) / (n - i - 1)\n            }\n\n  \
        \          val diff = Math.abs(avg1 - avg2)\n            if (diff < minDiff)\
        \ {\n                minDiff = diff\n                bestIndex = i\n       \
        \     }\n        }\n\n        return bestIndex\n    }\n}"
      dart: "class Solution {\n  int minimumAverageDifference(List<int> nums) {\n  \
        \  int n = nums.length;\n    int totalSum = 0;\n    for (int num in nums) {\n\
        \      totalSum += num;\n    }\n\n    int currentPrefixSum = 0;\n    int minDiff\
        \ = 9223372036854775807;\n    int bestIndex = 0;\n\n    for (int i = 0; i <\
        \ n; i++) {\n      currentPrefixSum += nums[i];\n      int avg1 = currentPrefixSum\
        \ ~/ (i + 1);\n      int avg2 = 0;\n      if (i < n - 1) {\n        avg2 = (totalSum\
        \ - currentPrefixSum) ~/ (n - i - 1);\n      }\n\n      int diff = (avg1 - avg2).abs();\n\
        \      if (diff < minDiff) {\n        minDiff = diff;\n        bestIndex = i;\n\
        \      }\n    }\n\n    return bestIndex;\n  }\n}"
      go: "func minimumAverageDifference(nums []int) int {\n    n := len(nums)\n   \
        \ var totalSum int64 = 0\n    for _, num := range nums {\n        totalSum +=\
        \ int64(num)\n    }\n\n    var currentPrefixSum int64 = 0\n    var minDiff int64\
        \ = 9223372036854775807\n    bestIndex := 0\n\n    for i := 0; i < n; i++ {\n\
        \        currentPrefixSum += int64(nums[i])\n        avg1 := currentPrefixSum\
        \ / int64(i+1)\n        var avg2 int64 = 0\n        if i < n-1 {\n         \
        \   avg2 = (totalSum - currentPrefixSum) / int64(n-i-1)\n        }\n\n     \
        \   diff := avg1 - avg2\n        if diff < 0 {\n            diff = -diff\n \
        \       }\n\n        if diff < minDiff {\n            minDiff = diff\n     \
        \       bestIndex = i\n        }\n    }\n\n    return bestIndex\n}"
      ruby: "# @param {Integer[]} nums\n# @return {Integer}\ndef minimum_average_difference(nums)\n\
        \  n = nums.length\n  total_sum = nums.sum\n  current_prefix_sum = 0\n  min_diff\
        \ = Float::INFINITY\n  best_index = 0\n\n  nums.each_with_index do |num, i|\n\
        \    current_prefix_sum += num\n    avg1 = current_prefix_sum / (i + 1)\n  \
        \  avg2 = 0\n    if i < n - 1\n      avg2 = (total_sum - current_prefix_sum)\
        \ / (n - i - 1)\n    end\n\n    diff = (avg1 - avg2).abs\n    if diff < min_diff\n\
        \      min_diff = diff\n      best_index = i\n    end\n  end\n\n  best_index\n\
        end"
      scala: "object Solution {\n    def minimumAverageDifference(nums: Array[Int]):\
        \ Int = {\n        val n = nums.length\n        var totalSum: Long = 0\n   \
        \     for (num <- nums) {\n            totalSum += num.toLong\n        }\n\n\
        \        var currentPrefixSum: Long = 0\n        var minDiff = Long.MaxValue\n\
        \        var bestIndex = 0\n\n        for (i <- 0 until n) {\n            currentPrefixSum\
        \ += nums(i).toLong\n            val avg1 = currentPrefixSum / (i + 1)\n   \
        \         var avg2: Long = 0\n            if (i < n - 1) {\n               \
        \ avg2 = (totalSum - currentPrefixSum) / (n - i - 1)\n            }\n\n    \
        \        val diff = Math.abs(avg1 - avg2)\n            if (diff < minDiff) {\n\
        \                minDiff = diff\n                bestIndex = i\n           \
        \ }\n        }\n\n        bestIndex\n    }\n}"
      rust: "impl Solution {\n    pub fn minimum_average_difference(nums: Vec<i32>)\
        \ -> i32 {\n        let n = nums.len();\n        let mut total_sum: i64 = 0;\n\
        \        for &num in nums.iter() {\n            total_sum += num as i64;\n \
        \       }\n\n        let mut current_prefix_sum: i64 = 0;\n        let mut min_diff\
        \ = i64::MAX;\n        let mut best_index = 0;\n\n        for (i, &num) in nums.iter().enumerate()\
        \ {\n            current_prefix_sum += num as i64;\n            let i_i64 =\
        \ i as i64;\n            let n_i64 = n as i64;\n\n            let avg1 = current_prefix_sum\
        \ / (i_i64 + 1);\n\n            let avg2 = if i_i64 < n_i64 - 1 {\n        \
        \        (total_sum - current_prefix_sum) / (n_i64 - i_i64 - 1)\n          \
        \  } else {\n                0\n            };\n\n            let diff = (avg1\
        \ - avg2).abs();\n\n            if diff < min_diff {\n                min_diff\
        \ = diff;\n                best_index = i as i32;\n            }\n        }\n\
        \n        best_index\n    }\n}"
      racket: "(define/contract (minimum-average-difference nums)\n  (-> (listof exact-integer?)\
        \ exact-integer?)\n  (let* ([n (length nums)]\n         [total-sum (foldl +\
        \ 0 nums)])\n    (let loop ([lst nums]\n               [i 0]\n             \
        \  [prefix-sum 0]\n               [min-diff +inf.0]\n               [best-index\
        \ 0])\n      (if (null? lst)\n          best-index\n          (let* ([h (car\
        \ lst)]\n                 [new-prefix-sum (+ prefix-sum h)]\n              \
        \   [avg1 (quotient new-prefix-sum (+ i 1))]\n                 [avg2 (if (<\
        \ i (- n 1))\n                           (quotient (- total-sum new-prefix-sum)\
        \ (- n i 1))\n                           0)]\n                 [diff (abs (-\
        \ avg1 avg2))])\n            (if (< diff min-diff)\n                (loop (cdr\
        \ lst) (+ i 1) new-prefix-sum diff i)\n                (loop (cdr lst) (+ i\
        \ 1) new-prefix-sum min-diff best-index)))))))"
      erlang: "-spec minimum_average_difference(Nums :: [integer()]) -> integer().\n\
        minimum_average_difference(Nums) ->\n    TotalSum = lists:sum(Nums),\n    N\
        \ = length(Nums),\n    find_min_diff(Nums, 0, 0, TotalSum, N, infinity, 0).\n\
        \nfind_min_diff([], _I, _PrefixSum, _TotalSum, _N, _MinDiff, BestIndex) ->\n\
        \    BestIndex;\nfind_min_diff([H | T], I, PrefixSum, TotalSum, N, MinDiff,\
        \ BestIndex) ->\n    NewPrefixSum = PrefixSum + H,\n    Avg1 = NewPrefixSum\
        \ div (I + 1),\n    Avg2 = if\n        I < N - 1 -> (TotalSum - NewPrefixSum)\
        \ div (N - I - 1);\n        true -> 0\n    end,\n    Diff = abs(Avg1 - Avg2),\n\
        \    if\n        MinDiff == infinity ->\n            find_min_diff(T, I + 1,\
        \ NewPrefixSum, TotalSum, N, Diff, I);\n        Diff < MinDiff ->\n        \
        \    find_min_diff(T, I + 1, NewPrefixSum, TotalSum, N, Diff, I);\n        true\
        \ ->\n            find_min_diff(T, I + 1, NewPrefixSum, TotalSum, N, MinDiff,\
        \ BestIndex)\n    end."
      elixir: "defmodule Solution do\n  @spec minimum_average_difference(nums :: [integer])\
        \ :: integer\n  def minimum_average_difference(nums) do\n    n = length(nums)\n\
        \    total_sum = Enum.sum(nums)\n\n    {_prefix_sum, _min_diff, best_index,\
        \ _i} = \n      Enum.reduce(nums, {0, :infinity, 0, 0}, fn num, {prefix_sum,\
        \ min_diff, best_idx, i} ->\n        new_prefix_sum = prefix_sum + num\n   \
        \     avg1 = div(new_prefix_sum, i + 1)\n        avg2 = if i < n - 1, do: div(total_sum\
        \ - new_prefix_sum, n - i - 1), else: 0\n        diff = abs(avg1 - avg2)\n\n\
        \        if min_diff == :infinity or diff < min_diff do\n          {new_prefix_sum,\
        \ diff, i, i + 1}\n        else\n          {new_prefix_sum, min_diff, best_idx,\
        \ i + 1}\n        end\n      end)\n\n    best_index\n  end\nend"
    approach: 'The algorithm utilizes a prefix sum strategy to calculate the averages
      of the first i+1 elements and the remaining n-i-1 elements in constant time. We
      first compute the total sum of all elements in the array using a 64-bit integer
      to prevent overflow during intermediate calculations. Then, we iterate through
      the array once, maintaining a running prefix sum while deriving the suffix sum
      by subtracting the prefix sum from the total sum.


      For each index i, we calculate the absolute difference between the prefix average
      and the suffix average, treating the suffix average as zero for the last index.
      Integer division is used throughout as specified to perform the required floor
      rounding. By tracking the minimum difference encountered and returning the first
      index that achieves it, we satisfy the requirement for the smallest index in case
      of ties.'
    time_complexity: O(n) where n is the length of the input array. We traverse the
      array once to compute the total sum and then a second time to calculate the average
      differences at each index, resulting in a linear time complexity.
    space_complexity: O(1) extra space. We only use a constant amount of auxiliary space
      to store variables like the total sum, the current prefix sum, the minimum difference,
      and the result index.
    elapsed_time: 198.09869575500488
    model: gemini-3-flash-preview
    generated_at: '2026-12-08 09:17:39 '
---

## Problem #2256: Minimum Average Difference

**Difficulty:** Medium

**Topics:** Array, Prefix Sum

## Problem Description

<p>You are given a <strong>0-indexed</strong> integer array <code>nums</code> of length <code>n</code>.</p>

<p>The <strong>average difference</strong> of the index <code>i</code> is the <strong>absolute</strong> <strong>difference</strong> between the average of the <strong>first</strong> <code>i + 1</code> elements of <code>nums</code> and the average of the <strong>last</strong> <code>n - i - 1</code> elements. Both averages should be <strong>rounded down</strong> to the nearest integer.</p>

<p>Return<em> the index with the <strong>minimum average difference</strong></em>. If there are multiple such indices, return the <strong>smallest</strong> one.</p>

<p><strong>Note:</strong></p>

<ul>
	<li>The <strong>absolute difference</strong> of two numbers is the absolute value of their difference.</li>
	<li>The <strong>average</strong> of <code>n</code> elements is the <strong>sum</strong> of the <code>n</code> elements divided (<strong>integer division</strong>) by <code>n</code>.</li>
	<li>The average of <code>0</code> elements is considered to be <code>0</code>.</li>
</ul>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> nums = [2,5,3,9,5,3]
<strong>Output:</strong> 3
<strong>Explanation:</strong>
- The average difference of index 0 is: |2 / 1 - (5 + 3 + 9 + 5 + 3) / 5| = |2 / 1 - 25 / 5| = |2 - 5| = 3.
- The average difference of index 1 is: |(2 + 5) / 2 - (3 + 9 + 5 + 3) / 4| = |7 / 2 - 20 / 4| = |3 - 5| = 2.
- The average difference of index 2 is: |(2 + 5 + 3) / 3 - (9 + 5 + 3) / 3| = |10 / 3 - 17 / 3| = |3 - 5| = 2.
- The average difference of index 3 is: |(2 + 5 + 3 + 9) / 4 - (5 + 3) / 2| = |19 / 4 - 8 / 2| = |4 - 4| = 0.
- The average difference of index 4 is: |(2 + 5 + 3 + 9 + 5) / 5 - 3 / 1| = |24 / 5 - 3 / 1| = |4 - 3| = 1.
- The average difference of index 5 is: |(2 + 5 + 3 + 9 + 5 + 3) / 6 - 0| = |27 / 6 - 0| = |4 - 0| = 4.
The average difference of index 3 is the minimum average difference so return 3.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> nums = [0]
<strong>Output:</strong> 0
<strong>Explanation:</strong>
The only index is 0 so return 0.
The average difference of index 0 is: |0 / 1 - 0| = |0 - 0| = 0.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 10<sup>5</sup></code></li>
	<li><code>0 &lt;= nums[i] &lt;= 10<sup>5</sup></code></li>
</ul>


## Hints

1. How can we use precalculation to efficiently calculate the average difference at an index?

2. Create a prefix and/or suffix sum array.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The algorithm utilizes a prefix sum strategy to calculate the averages of the first i+1 elements and the remaining n-i-1 elements in constant time. We first compute the total sum of all elements in the array using a 64-bit integer to prevent overflow during intermediate calculations. Then, we iterate through the array once, maintaining a running prefix sum while deriving the suffix sum by subtracting the prefix sum from the total sum.

For each index i, we calculate the absolute difference between the prefix average and the suffix average, treating the suffix average as zero for the last index. Integer division is used throughout as specified to perform the required floor rounding. By tracking the minimum difference encountered and returning the first index that achieves it, we satisfy the requirement for the smallest index in case of ties.

### Code

<div class="code-tabs" markdown="0">
  <input type="radio" name="code-lang" id="lang-cpp" checked>
  <input type="radio" name="code-lang" id="lang-java">
  <input type="radio" name="code-lang" id="lang-python">
  <input type="radio" name="code-lang" id="lang-python3">
  <input type="radio" name="code-lang" id="lang-c">
  <input type="radio" name="code-lang" id="lang-csharp">
  <input type="radio" name="code-lang" id="lang-javascript">
  <input type="radio" name="code-lang" id="lang-typescript">
  <input type="radio" name="code-lang" id="lang-php">
  <input type="radio" name="code-lang" id="lang-swift">
  <input type="radio" name="code-lang" id="lang-kotlin">
  <input type="radio" name="code-lang" id="lang-dart">
  <input type="radio" name="code-lang" id="lang-go">
  <input type="radio" name="code-lang" id="lang-ruby">
  <input type="radio" name="code-lang" id="lang-scala">
  <input type="radio" name="code-lang" id="lang-rust">
  <input type="radio" name="code-lang" id="lang-racket">
  <input type="radio" name="code-lang" id="lang-erlang">
  <input type="radio" name="code-lang" id="lang-elixir">
  <div class="tab-labels">
    <label for="lang-cpp">C++</label>
    <label for="lang-java">Java</label>
    <label for="lang-python">Python</label>
    <label for="lang-python3">Python3</label>
    <label for="lang-c">C</label>
    <label for="lang-csharp">C#</label>
    <label for="lang-javascript">JavaScript</label>
    <label for="lang-typescript">TypeScript</label>
    <label for="lang-php">PHP</label>
    <label for="lang-swift">Swift</label>
    <label for="lang-kotlin">Kotlin</label>
    <label for="lang-dart">Dart</label>
    <label for="lang-go">Go</label>
    <label for="lang-ruby">Ruby</label>
    <label for="lang-scala">Scala</label>
    <label for="lang-rust">Rust</label>
    <label for="lang-racket">Racket</label>
    <label for="lang-erlang">Erlang</label>
    <label for="lang-elixir">Elixir</label>
  </div>

  <div class="tab-panel" data-lang="cpp">

{% highlight cpp %}
{% raw %}
#include <vector>
#include <climits>

using namespace std;

class Solution {
public:
    int minimumAverageDifference(vector<int>& nums) {
        int n = nums.size();
        long long totalSum = 0;
        for (int x : nums) {
            totalSum += x;
        }

        long long minDiff = LLONG_MAX;
        int bestIndex = 0;
        long long currentPrefixSum = 0;

        for (int i = 0; i < n; i++) {
            currentPrefixSum += nums[i];
            long long avg1 = currentPrefixSum / (i + 1);
            long long avg2 = (i == n - 1) ? 0 : (totalSum - currentPrefixSum) / (n - i - 1);

            long long diff = avg1 - avg2;
            if (diff < 0) {
                diff = -diff;
            }

            if (diff < minDiff) {
                minDiff = diff;
                bestIndex = i;
            }
        }

        return bestIndex;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public int minimumAverageDifference(int[] nums) {
        int n = nums.length;
        long totalSum = 0;
        for (int x : nums) {
            totalSum += (long) x;
        }

        long minDiff = Long.MAX_VALUE;
        int bestIndex = 0;
        long currentPrefixSum = 0;

        for (int i = 0; i < n; i++) {
            currentPrefixSum += nums[i];
            long avg1 = currentPrefixSum / (i + 1);
            long avg2 = (i == n - 1) ? 0 : (totalSum - currentPrefixSum) / (n - i - 1);

            long diff = Math.abs(avg1 - avg2);

            if (diff < minDiff) {
                minDiff = diff;
                bestIndex = i;
            }
        }

        return bestIndex;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        total_sum = sum(nums)
        current_prefix_sum = 0
        min_diff = float('inf')
        best_index = 0

        for i in range(n):
            current_prefix_sum += nums[i]
            avg1 = current_prefix_sum // (i + 1)
            avg2 = 0
            if i < n - 1:
                avg2 = (total_sum - current_prefix_sum) // (n - i - 1)

            diff = abs(avg1 - avg2)
            if diff < min_diff:
                min_diff = diff
                best_index = i

        return best_index
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        current_prefix_sum = 0
        min_diff = float('inf')
        best_index = 0

        for i in range(n):
            current_prefix_sum += nums[i]
            avg1 = current_prefix_sum // (i + 1)
            avg2 = 0
            if i < n - 1:
                avg2 = (total_sum - current_prefix_sum) // (n - i - 1)

            diff = abs(avg1 - avg2)
            if diff < min_diff:
                min_diff = diff
                best_index = i

        return best_index
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
#include <limits.h>

int minimumAverageDifference(int* nums, int numsSize) {
    long long totalSum = 0;
    for (int i = 0; i < numsSize; i++) {
        totalSum += (long long)nums[i];
    }

    long long minDiff = LLONG_MAX;
    int bestIndex = 0;
    long long currentPrefixSum = 0;

    for (int i = 0; i < numsSize; i++) {
        currentPrefixSum += (long long)nums[i];
        long long avg1 = currentPrefixSum / (i + 1);
        long long avg2 = (i == numsSize - 1) ? 0 : (totalSum - currentPrefixSum) / (numsSize - i - 1);

        long long diff = avg1 - avg2;
        if (diff < 0) {
            diff = -diff;
        }

        if (diff < minDiff) {
            minDiff = diff;
            bestIndex = i;
        }
    }

    return bestIndex;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public int MinimumAverageDifference(int[] nums) {
        int n = nums.Length;
        long totalSum = 0;
        foreach (int num in nums) {
            totalSum += (long)num;
        }

        long currentPrefixSum = 0;
        long minDiff = long.MaxValue;
        int bestIndex = 0;

        for (int i = 0; i < n; i++) {
            currentPrefixSum += nums[i];
            long avg1 = currentPrefixSum / (i + 1);
            long avg2 = 0;
            if (i < n - 1) {
                avg2 = (totalSum - currentPrefixSum) / (n - i - 1);
            }

            long diff = Math.Abs(avg1 - avg2);
            if (diff < minDiff) {
                minDiff = diff;
                bestIndex = i;
            }
        }

        return bestIndex;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
/**
 * @param {number[]} nums
 * @return {number}
 */
var minimumAverageDifference = function(nums) {
    const n = nums.length;
    let totalSum = 0;
    for (let i = 0; i < n; i++) {
        totalSum += nums[i];
    }

    let currentPrefixSum = 0;
    let minDiff = Infinity;
    let bestIndex = 0;

    for (let i = 0; i < n; i++) {
        currentPrefixSum += nums[i];
        const avg1 = Math.floor(currentPrefixSum / (i + 1));
        let avg2 = 0;
        if (i < n - 1) {
            avg2 = Math.floor((totalSum - currentPrefixSum) / (n - i - 1));
        }

        const diff = Math.abs(avg1 - avg2);
        if (diff < minDiff) {
            minDiff = diff;
            bestIndex = i;
        }
    }

    return bestIndex;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function minimumAverageDifference(nums: number[]): number {
    const n = nums.length;
    let totalSum = 0;
    for (let i = 0; i < n; i++) {
        totalSum += nums[i];
    }

    let currentPrefixSum = 0;
    let minDiff = Infinity;
    let bestIndex = 0;

    for (let i = 0; i < n; i++) {
        currentPrefixSum += nums[i];
        const avg1 = Math.floor(currentPrefixSum / (i + 1));
        let avg2 = 0;
        if (i < n - 1) {
            avg2 = Math.floor((totalSum - currentPrefixSum) / (n - i - 1));
        }

        const diff = Math.abs(avg1 - avg2);
        if (diff < minDiff) {
            minDiff = diff;
            bestIndex = i;
        }
    }

    return bestIndex;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
class Solution {

    /**
     * @param Integer[] $nums
     * @return Integer
     */
    function minimumAverageDifference($nums) {
        $n = count($nums);
        $totalSum = 0;
        for ($i = 0; $i < $n; $i++) {
            $totalSum += $nums[$i];
        }

        $currentPrefixSum = 0;
        $minDiff = PHP_INT_MAX;
        $bestIndex = 0;

        for ($i = 0; $i < $n; $i++) {
            $currentPrefixSum += $nums[$i];
            $avg1 = (int)($currentPrefixSum / ($i + 1));

            $avg2 = 0;
            if ($i < $n - 1) {
                $avg2 = (int)(($totalSum - $currentPrefixSum) / ($n - $i - 1));
            }

            $diff = abs($avg1 - $avg2);
            if ($diff < $minDiff) {
                $minDiff = $diff;
                $bestIndex = $i;
            }
        }

        return $bestIndex;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func minimumAverageDifference(_ nums: [Int]) -> Int {
        let n = nums.count
        var totalSum: Int64 = 0
        for num in nums {
            totalSum += Int64(num)
        }

        var currentPrefixSum: Int64 = 0
        var minDiff: Int64 = Int64.max
        var bestIndex = 0

        for i in 0..<n {
            currentPrefixSum += Int64(nums[i])
            let avg1 = currentPrefixSum / Int64(i + 1)
            var avg2: Int64 = 0
            if i < n - 1 {
                avg2 = (totalSum - currentPrefixSum) / Int64(n - i - 1)
            }

            let diff = abs(avg1 - avg2)
            if diff < minDiff {
                minDiff = diff
                bestIndex = i
            }
        }

        return bestIndex
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun minimumAverageDifference(nums: IntArray): Int {
        val n = nums.size
        var totalSum: Long = 0
        for (num in nums) {
            totalSum += num.toLong()
        }

        var currentPrefixSum: Long = 0
        var minDiff = Long.MAX_VALUE
        var bestIndex = 0

        for (i in 0 until n) {
            currentPrefixSum += nums[i].toLong()
            val avg1 = currentPrefixSum / (i + 1)
            var avg2: Long = 0
            if (i < n - 1) {
                avg2 = (totalSum - currentPrefixSum) / (n - i - 1)
            }

            val diff = Math.abs(avg1 - avg2)
            if (diff < minDiff) {
                minDiff = diff
                bestIndex = i
            }
        }

        return bestIndex
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  int minimumAverageDifference(List<int> nums) {
    int n = nums.length;
    int totalSum = 0;
    for (int num in nums) {
      totalSum += num;
    }

    int currentPrefixSum = 0;
    int minDiff = 9223372036854775807;
    int bestIndex = 0;

    for (int i = 0; i < n; i++) {
      currentPrefixSum += nums[i];
      int avg1 = currentPrefixSum ~/ (i + 1);
      int avg2 = 0;
      if (i < n - 1) {
        avg2 = (totalSum - currentPrefixSum) ~/ (n - i - 1);
      }

      int diff = (avg1 - avg2).abs();
      if (diff < minDiff) {
        minDiff = diff;
        bestIndex = i;
      }
    }

    return bestIndex;
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func minimumAverageDifference(nums []int) int {
    n := len(nums)
    var totalSum int64 = 0
    for _, num := range nums {
        totalSum += int64(num)
    }

    var currentPrefixSum int64 = 0
    var minDiff int64 = 9223372036854775807
    bestIndex := 0

    for i := 0; i < n; i++ {
        currentPrefixSum += int64(nums[i])
        avg1 := currentPrefixSum / int64(i+1)
        var avg2 int64 = 0
        if i < n-1 {
            avg2 = (totalSum - currentPrefixSum) / int64(n-i-1)
        }

        diff := avg1 - avg2
        if diff < 0 {
            diff = -diff
        }

        if diff < minDiff {
            minDiff = diff
            bestIndex = i
        }
    }

    return bestIndex
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer[]} nums
# @return {Integer}
def minimum_average_difference(nums)
  n = nums.length
  total_sum = nums.sum
  current_prefix_sum = 0
  min_diff = Float::INFINITY
  best_index = 0

  nums.each_with_index do |num, i|
    current_prefix_sum += num
    avg1 = current_prefix_sum / (i + 1)
    avg2 = 0
    if i < n - 1
      avg2 = (total_sum - current_prefix_sum) / (n - i - 1)
    end

    diff = (avg1 - avg2).abs
    if diff < min_diff
      min_diff = diff
      best_index = i
    end
  end

  best_index
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def minimumAverageDifference(nums: Array[Int]): Int = {
        val n = nums.length
        var totalSum: Long = 0
        for (num <- nums) {
            totalSum += num.toLong
        }

        var currentPrefixSum: Long = 0
        var minDiff = Long.MaxValue
        var bestIndex = 0

        for (i <- 0 until n) {
            currentPrefixSum += nums(i).toLong
            val avg1 = currentPrefixSum / (i + 1)
            var avg2: Long = 0
            if (i < n - 1) {
                avg2 = (totalSum - currentPrefixSum) / (n - i - 1)
            }

            val diff = Math.abs(avg1 - avg2)
            if (diff < minDiff) {
                minDiff = diff
                bestIndex = i
            }
        }

        bestIndex
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn minimum_average_difference(nums: Vec<i32>) -> i32 {
        let n = nums.len();
        let mut total_sum: i64 = 0;
        for &num in nums.iter() {
            total_sum += num as i64;
        }

        let mut current_prefix_sum: i64 = 0;
        let mut min_diff = i64::MAX;
        let mut best_index = 0;

        for (i, &num) in nums.iter().enumerate() {
            current_prefix_sum += num as i64;
            let i_i64 = i as i64;
            let n_i64 = n as i64;

            let avg1 = current_prefix_sum / (i_i64 + 1);

            let avg2 = if i_i64 < n_i64 - 1 {
                (total_sum - current_prefix_sum) / (n_i64 - i_i64 - 1)
            } else {
                0
            };

            let diff = (avg1 - avg2).abs();

            if diff < min_diff {
                min_diff = diff;
                best_index = i as i32;
            }
        }

        best_index
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (minimum-average-difference nums)
  (-> (listof exact-integer?) exact-integer?)
  (let* ([n (length nums)]
         [total-sum (foldl + 0 nums)])
    (let loop ([lst nums]
               [i 0]
               [prefix-sum 0]
               [min-diff +inf.0]
               [best-index 0])
      (if (null? lst)
          best-index
          (let* ([h (car lst)]
                 [new-prefix-sum (+ prefix-sum h)]
                 [avg1 (quotient new-prefix-sum (+ i 1))]
                 [avg2 (if (< i (- n 1))
                           (quotient (- total-sum new-prefix-sum) (- n i 1))
                           0)]
                 [diff (abs (- avg1 avg2))])
            (if (< diff min-diff)
                (loop (cdr lst) (+ i 1) new-prefix-sum diff i)
                (loop (cdr lst) (+ i 1) new-prefix-sum min-diff best-index)))))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec minimum_average_difference(Nums :: [integer()]) -> integer().
minimum_average_difference(Nums) ->
    TotalSum = lists:sum(Nums),
    N = length(Nums),
    find_min_diff(Nums, 0, 0, TotalSum, N, infinity, 0).

find_min_diff([], _I, _PrefixSum, _TotalSum, _N, _MinDiff, BestIndex) ->
    BestIndex;
find_min_diff([H | T], I, PrefixSum, TotalSum, N, MinDiff, BestIndex) ->
    NewPrefixSum = PrefixSum + H,
    Avg1 = NewPrefixSum div (I + 1),
    Avg2 = if
        I < N - 1 -> (TotalSum - NewPrefixSum) div (N - I - 1);
        true -> 0
    end,
    Diff = abs(Avg1 - Avg2),
    if
        MinDiff == infinity ->
            find_min_diff(T, I + 1, NewPrefixSum, TotalSum, N, Diff, I);
        Diff < MinDiff ->
            find_min_diff(T, I + 1, NewPrefixSum, TotalSum, N, Diff, I);
        true ->
            find_min_diff(T, I + 1, NewPrefixSum, TotalSum, N, MinDiff, BestIndex)
    end.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec minimum_average_difference(nums :: [integer]) :: integer
  def minimum_average_difference(nums) do
    n = length(nums)
    total_sum = Enum.sum(nums)

    {_prefix_sum, _min_diff, best_index, _i} = 
      Enum.reduce(nums, {0, :infinity, 0, 0}, fn num, {prefix_sum, min_diff, best_idx, i} ->
        new_prefix_sum = prefix_sum + num
        avg1 = div(new_prefix_sum, i + 1)
        avg2 = if i < n - 1, do: div(total_sum - new_prefix_sum, n - i - 1), else: 0
        diff = abs(avg1 - avg2)

        if min_diff == :infinity or diff < min_diff do
          {new_prefix_sum, diff, i, i + 1}
        else
          {new_prefix_sum, min_diff, best_idx, i + 1}
        end
      end)

    best_index
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(n) where n is the length of the input array. We traverse the array once to compute the total sum and then a second time to calculate the average differences at each index, resulting in a linear time complexity.
- **Space Complexity:** O(1) extra space. We only use a constant amount of auxiliary space to store variables like the total sum, the current prefix sum, the minimum difference, and the result index.
