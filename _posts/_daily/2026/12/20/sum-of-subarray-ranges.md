---
layout: post
title: "Sum of Subarray Ranges"
date: 2026-12-20 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["Array", "Stack", "Monotonic Stack"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/sum-of-subarray-ranges/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    long long subArrayRanges(vector<int>& nums)\
        \ {\n        int n = nums.size();\n        return getSum(nums, true) - getSum(nums,\
        \ false);\n    }\n\nprivate:\n    long long getSum(vector<int>& nums, bool getMax)\
        \ {\n        int n = nums.size();\n        vector<int> left(n, -1), right(n,\
        \ n);\n        stack<int> s;\n\n        for (int i = 0; i < n; ++i) {\n    \
        \        while (!s.empty() && (getMax ? nums[s.top()] <= nums[i] : nums[s.top()]\
        \ >= nums[i])) {\n                s.pop();\n            }\n            if (!s.empty())\
        \ left[i] = s.top();\n            s.push(i);\n        }\n\n        while (!s.empty())\
        \ s.pop();\n\n        for (int i = n - 1; i >= 0; --i) {\n            while\
        \ (!s.empty() && (getMax ? nums[s.top()] < nums[i] : nums[s.top()] > nums[i]))\
        \ {\n                s.pop();\n            }\n            if (!s.empty()) right[i]\
        \ = s.top();\n            s.push(i);\n        }\n\n        long long totalSum\
        \ = 0;\n        for (int i = 0; i < n; ++i) {\n            totalSum += (long\
        \ long)nums[i] * (i - left[i]) * (right[i] - i);\n        }\n        return\
        \ totalSum;\n    }\n};"
      java: "import java.util.*;\n\nclass Solution {\n    public long subArrayRanges(int[]\
        \ nums) {\n        return getContribution(nums, true) - getContribution(nums,\
        \ false);\n    }\n\n    private long getContribution(int[] nums, boolean isMax)\
        \ {\n        int n = nums.length;\n        int[] left = new int[n];\n      \
        \  int[] right = new int[n];\n        Arrays.fill(left, -1);\n        Arrays.fill(right,\
        \ n);\n\n        Deque<Integer> stack = new ArrayDeque<>();\n        for (int\
        \ i = 0; i < n; i++) {\n            while (!stack.isEmpty() && (isMax ? nums[stack.peek()]\
        \ <= nums[i] : nums[stack.peek()] >= nums[i])) {\n                stack.pop();\n\
        \            }\n            if (!stack.isEmpty()) left[i] = stack.peek();\n\
        \            stack.push(i);\n        }\n\n        stack.clear();\n        for\
        \ (int i = n - 1; i >= 0; i--) {\n            while (!stack.isEmpty() && (isMax\
        \ ? nums[stack.peek()] < nums[i] : nums[stack.peek()] > nums[i])) {\n      \
        \          stack.pop();\n            }\n            if (!stack.isEmpty()) right[i]\
        \ = stack.peek();\n            stack.push(i);\n        }\n\n        long sum\
        \ = 0;\n        for (int i = 0; i < n; i++) {\n            sum += (long) nums[i]\
        \ * (i - left[i]) * (right[i] - i);\n        }\n        return sum;\n    }\n\
        }"
      python: "class Solution(object):\n    def subArrayRanges(self, nums):\n      \
        \  \"\"\"\n        :type nums: List[int]\n        :rtype: int\n        \"\"\"\
        \n        n = len(nums)\n\n        def get_sum(is_max):\n            left =\
        \ [-1] * n\n            right = [n] * n\n            stack = []\n          \
        \  for i in range(n):\n                while stack and (nums[stack[-1]] <= nums[i]\
        \ if is_max else nums[stack[-1]] >= nums[i]):\n                    stack.pop()\n\
        \                if stack:\n                    left[i] = stack[-1]\n      \
        \          stack.append(i)\n\n            stack = []\n            for i in range(n\
        \ - 1, -1, -1):\n                while stack and (nums[stack[-1]] < nums[i]\
        \ if is_max else nums[stack[-1]] > nums[i]):\n                    stack.pop()\n\
        \                if stack:\n                    right[i] = stack[-1]\n     \
        \           stack.append(i)\n\n            res = 0\n            for i in range(n):\n\
        \                res += nums[i] * (i - left[i]) * (right[i] - i)\n         \
        \   return res\n\n        return get_sum(True) - get_sum(False)"
      python3: "class Solution:\n    def subArrayRanges(self, nums: list[int]) -> int:\n\
        \        n = len(nums)\n\n        def get_sum(is_max: bool) -> int:\n      \
        \      left = [-1] * n\n            right = [n] * n\n            stack = []\n\
        \n            for i in range(n):\n                while stack and (nums[stack[-1]]\
        \ <= nums[i] if is_max else nums[stack[-1]] >= nums[i]):\n                 \
        \   stack.pop()\n                if stack:\n                    left[i] = stack[-1]\n\
        \                stack.append(i)\n\n            stack = []\n            for\
        \ i in range(n - 1, -1, -1):\n                while stack and (nums[stack[-1]]\
        \ < nums[i] if is_max else nums[stack[-1]] > nums[i]):\n                   \
        \ stack.pop()\n                if stack:\n                    right[i] = stack[-1]\n\
        \                stack.append(i)\n\n            total = 0\n            for i\
        \ in range(n):\n                total += nums[i] * (i - left[i]) * (right[i]\
        \ - i)\n            return total\n\n        return get_sum(True) - get_sum(False)"
      c: "#include <stdlib.h>\n\nlong long subArrayRanges(int* nums, int numsSize) {\n\
        \    int n = numsSize;\n    int* left = (int*)malloc(sizeof(int) * n);\n   \
        \ int* right = (int*)malloc(sizeof(int) * n);\n    int* stack = (int*)malloc(sizeof(int)\
        \ * n);\n    int top;\n    long long sumMax = 0, sumMin = 0;\n\n    top = -1;\n\
        \    for (int i = 0; i < n; i++) {\n        while (top >= 0 && nums[stack[top]]\
        \ <= nums[i]) top--;\n        left[i] = (top == -1) ? -1 : stack[top];\n   \
        \     stack[++top] = i;\n    }\n    top = -1;\n    for (int i = n - 1; i >=\
        \ 0; i--) {\n        while (top >= 0 && nums[stack[top]] < nums[i]) top--;\n\
        \        right[i] = (top == -1) ? n : stack[top];\n        stack[++top] = i;\n\
        \    }\n    for (int i = 0; i < n; i++) {\n        sumMax += (long long)nums[i]\
        \ * (i - left[i]) * (right[i] - i);\n    }\n\n    top = -1;\n    for (int i\
        \ = 0; i < n; i++) {\n        while (top >= 0 && nums[stack[top]] >= nums[i])\
        \ top--;\n        left[i] = (top == -1) ? -1 : stack[top];\n        stack[++top]\
        \ = i;\n    }\n    top = -1;\n    for (int i = n - 1; i >= 0; i--) {\n     \
        \   while (top >= 0 && nums[stack[top]] > nums[i]) top--;\n        right[i]\
        \ = (top == -1) ? n : stack[top];\n        stack[++top] = i;\n    }\n    for\
        \ (int i = 0; i < n; i++) {\n        sumMin += (long long)nums[i] * (i - left[i])\
        \ * (right[i] - i);\n    }\n\n    free(left);\n    free(right);\n    free(stack);\n\
        \n    return sumMax - sumMin;\n}"
      csharp: "using System;\nusing System.Collections.Generic;\n\npublic class Solution\
        \ {\n    public long SubArrayRanges(int[] nums) {\n        return GetSum(nums,\
        \ true) - GetSum(nums, false);\n    }\n\n    private long GetSum(int[] nums,\
        \ bool isMax) {\n        int n = nums.Length;\n        int[] left = new int[n];\n\
        \        int[] right = new int[n];\n        for (int i = 0; i < n; i++) {\n\
        \            left[i] = -1;\n            right[i] = n;\n        }\n\n       \
        \ Stack<int> stack = new Stack<int>();\n        for (int i = 0; i < n; i++)\
        \ {\n            while (stack.Count > 0 && (isMax ? nums[stack.Peek()] <= nums[i]\
        \ : nums[stack.Peek()] >= nums[i])) {\n                stack.Pop();\n      \
        \      }\n            if (stack.Count > 0) {\n                left[i] = stack.Peek();\n\
        \            }\n            stack.Push(i);\n        }\n\n        stack.Clear();\n\
        \        for (int i = n - 1; i >= 0; i--) {\n            while (stack.Count\
        \ > 0 && (isMax ? nums[stack.Peek()] < nums[i] : nums[stack.Peek()] > nums[i]))\
        \ {\n                stack.Pop();\n            }\n            if (stack.Count\
        \ > 0) {\n                right[i] = stack.Peek();\n            }\n        \
        \    stack.Push(i);\n        }\n\n        long total = 0;\n        for (int\
        \ i = 0; i < n; i++) {\n            total += (long)nums[i] * (i - left[i]) *\
        \ (right[i] - i);\n        }\n        return total;\n    }\n}"
      javascript: "/**\n * @param {number[]} nums\n * @return {number}\n */\nvar subArrayRanges\
        \ = function(nums) {\n    function getSum(isMax) {\n        const n = nums.length;\n\
        \        const left = new Array(n).fill(-1);\n        const right = new Array(n).fill(n);\n\
        \        let stack = [];\n\n        for (let i = 0; i < n; i++) {\n        \
        \    while (stack.length > 0 && (isMax ? nums[stack[stack.length - 1]] <= nums[i]\
        \ : nums[stack[stack.length - 1]] >= nums[i])) {\n                stack.pop();\n\
        \            }\n            if (stack.length > 0) {\n                left[i]\
        \ = stack[stack.length - 1];\n            }\n            stack.push(i);\n  \
        \      }\n\n        stack = [];\n        for (let i = n - 1; i >= 0; i--) {\n\
        \            while (stack.length > 0 && (isMax ? nums[stack[stack.length - 1]]\
        \ < nums[i] : nums[stack[stack.length - 1]] > nums[i])) {\n                stack.pop();\n\
        \            }\n            if (stack.length > 0) {\n                right[i]\
        \ = stack[stack.length - 1];\n            }\n            stack.push(i);\n  \
        \      }\n\n        let total = 0;\n        for (let i = 0; i < n; i++) {\n\
        \            total += nums[i] * (i - left[i]) * (right[i] - i);\n        }\n\
        \        return total;\n    }\n\n    return getSum(true) - getSum(false);\n\
        };"
      typescript: "function subArrayRanges(nums: number[]): number {\n    function getSum(isMax:\
        \ boolean): number {\n        const n = nums.length;\n        const left: number[]\
        \ = new Array(n).fill(-1);\n        const right: number[] = new Array(n).fill(n);\n\
        \        let stack: number[] = [];\n\n        for (let i = 0; i < n; i++) {\n\
        \            while (stack.length > 0 && (isMax ? nums[stack[stack.length - 1]]\
        \ <= nums[i] : nums[stack[stack.length - 1]] >= nums[i])) {\n              \
        \  stack.pop();\n            }\n            if (stack.length > 0) {\n      \
        \          left[i] = stack[stack.length - 1];\n            }\n            stack.push(i);\n\
        \        }\n\n        stack = [];\n        for (let i = n - 1; i >= 0; i--)\
        \ {\n            while (stack.length > 0 && (isMax ? nums[stack[stack.length\
        \ - 1]] < nums[i] : nums[stack[stack.length - 1]] > nums[i])) {\n          \
        \      stack.pop();\n            }\n            if (stack.length > 0) {\n  \
        \              right[i] = stack[stack.length - 1];\n            }\n        \
        \    stack.push(i);\n        }\n\n        let total: number = 0;\n        for\
        \ (let i = 0; i < n; i++) {\n            total += nums[i] * (i - left[i]) *\
        \ (right[i] - i);\n        }\n        return total;\n    }\n\n    return getSum(true)\
        \ - getSum(false);\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer[] $nums\n     * @return\
        \ Integer\n     */\n    function subArrayRanges($nums) {\n        return $this->getSum($nums,\
        \ true) - $this->getSum($nums, false);\n    }\n\n    private function getSum($nums,\
        \ $isMax) {\n        $n = count($nums);\n        $left = array_fill(0, $n, -1);\n\
        \        $right = array_fill(0, $n, $n);\n        $stack = [];\n\n        for\
        \ ($i = 0; $i < $n; $i++) {\n            while (!empty($stack) && ($isMax ?\
        \ $nums[$stack[count($stack) - 1]] <= $nums[$i] : $nums[$stack[count($stack)\
        \ - 1]] >= $nums[$i])) {\n                array_pop($stack);\n            }\n\
        \            if (!empty($stack)) {\n                $left[$i] = $stack[count($stack)\
        \ - 1];\n            }\n            $stack[] = $i;\n        }\n\n        $stack\
        \ = [];\n        for ($i = $n - 1; $i >= 0; $i--) {\n            while (!empty($stack)\
        \ && ($isMax ? $nums[$stack[count($stack) - 1]] < $nums[$i] : $nums[$stack[count($stack)\
        \ - 1]] > $nums[$i])) {\n                array_pop($stack);\n            }\n\
        \            if (!empty($stack)) {\n                $right[$i] = $stack[count($stack)\
        \ - 1];\n            }\n            $stack[] = $i;\n        }\n\n        $total\
        \ = 0;\n        for ($i = 0; $i < $n; $i++) {\n            $total += $nums[$i]\
        \ * ($i - $left[$i]) * ($right[$i] - $i);\n        }\n        return $total;\n\
        \    }\n}"
      swift: "class Solution {\n    func subArrayRanges(_ nums: [Int]) -> Int {\n  \
        \      return getSum(nums, true) - getSum(nums, false)\n    }\n\n    private\
        \ func getSum(_ nums: [Int], _ isMax: Bool) -> Int {\n        let n = nums.count\n\
        \        var left = Array(repeating: -1, count: n)\n        var right = Array(repeating:\
        \ n, count: n)\n        var stack = [Int]()\n\n        for i in 0..<n {\n  \
        \          while !stack.isEmpty && (isMax ? nums[stack.last!] <= nums[i] : nums[stack.last!]\
        \ >= nums[i]) {\n                stack.removeLast()\n            }\n       \
        \     if let last = stack.last {\n                left[i] = last\n         \
        \   }\n            stack.append(i)\n        }\n\n        stack.removeAll()\n\
        \        for i in stride(from: n - 1, through: 0, by: -1) {\n            while\
        \ !stack.isEmpty && (isMax ? nums[stack.last!] < nums[i] : nums[stack.last!]\
        \ > nums[i]) {\n                stack.removeLast()\n            }\n        \
        \    if let last = stack.last {\n                right[i] = last\n         \
        \   }\n            stack.append(i)\n        }\n\n        var total = 0\n   \
        \     for i in 0..<n {\n            total += nums[i] * (i - left[i]) * (right[i]\
        \ - i)\n        }\n        return total\n    }\n}"
      kotlin: "class Solution {\n    fun subArrayRanges(nums: IntArray): Long {\n  \
        \      val n = nums.size\n\n        fun getSum(isMax: Boolean): Long {\n   \
        \         val left = IntArray(n) { -1 }\n            val right = IntArray(n)\
        \ { n }\n            val stack = java.util.ArrayDeque<Int>()\n\n           \
        \ for (i in 0 until n) {\n                while (stack.isNotEmpty() && if (isMax)\
        \ nums[stack.peek()] <= nums[i] else nums[stack.peek()] >= nums[i]) {\n    \
        \                stack.pop()\n                }\n                if (stack.isNotEmpty())\
        \ left[i] = stack.peek()\n                stack.push(i)\n            }\n\n \
        \           stack.clear()\n            for (i in n - 1 downTo 0) {\n       \
        \         while (stack.isNotEmpty() && if (isMax) nums[stack.peek()] < nums[i]\
        \ else nums[stack.peek()] > nums[i]) {\n                    stack.pop()\n  \
        \              }\n                if (stack.isNotEmpty()) right[i] = stack.peek()\n\
        \                stack.push(i)\n            }\n\n            var total: Long\
        \ = 0\n            for (i in 0 until n) {\n                total += nums[i].toLong()\
        \ * (i - left[i]).toLong() * (right[i] - i).toLong()\n            }\n      \
        \      return total\n        }\n\n        return getSum(true) - getSum(false)\n\
        \    }\n}"
      dart: "class Solution {\n  int subArrayRanges(List<int> nums) {\n    int n = nums.length;\n\
        \n    int getSum(bool isMax) {\n      List<int> left = List.filled(n, -1);\n\
        \      List<int> right = List.filled(n, n);\n      List<int> stack = [];\n\n\
        \      for (int i = 0; i < n; i++) {\n        while (stack.isNotEmpty && (isMax\
        \ ? nums[stack.last] <= nums[i] : nums[stack.last] >= nums[i])) {\n        \
        \  stack.removeLast();\n        }\n        if (stack.isNotEmpty) {\n       \
        \   left[i] = stack.last;\n        }\n        stack.add(i);\n      }\n\n   \
        \   stack.clear();\n      for (int i = n - 1; i >= 0; i--) {\n        while\
        \ (stack.isNotEmpty && (isMax ? nums[stack.last] < nums[i] : nums[stack.last]\
        \ > nums[i])) {\n          stack.removeLast();\n        }\n        if (stack.isNotEmpty)\
        \ {\n          right[i] = stack.last;\n        }\n        stack.add(i);\n  \
        \    }\n\n      int total = 0;\n      for (int i = 0; i < n; i++) {\n      \
        \  total += nums[i] * (i - left[i]) * (right[i] - i);\n      }\n      return\
        \ total;\n    }\n\n    return getSum(true) - getSum(false);\n  }\n}"
      go: "func subArrayRanges(nums []int) int64 {\n    n := len(nums)\n    getSum :=\
        \ func(isMax bool) int64 {\n        left := make([]int, n)\n        right :=\
        \ make([]int, n)\n        for i := range left {\n            left[i] = -1\n\
        \            right[i] = n\n        }\n        stack := []int{}\n\n        for\
        \ i := 0; i < n; i++ {\n            for len(stack) > 0 {\n                last\
        \ := stack[len(stack)-1]\n                if (isMax && nums[last] <= nums[i])\
        \ || (!isMax && nums[last] >= nums[i]) {\n                    stack = stack[:len(stack)-1]\n\
        \                } else {\n                    break\n                }\n  \
        \          }\n            if len(stack) > 0 {\n                left[i] = stack[len(stack)-1]\n\
        \            }\n            stack = append(stack, i)\n        }\n\n        stack\
        \ = []int{}\n        for i := n - 1; i >= 0; i-- {\n            for len(stack)\
        \ > 0 {\n                last := stack[len(stack)-1]\n                if (isMax\
        \ && nums[last] < nums[i]) || (!isMax && nums[last] > nums[i]) {\n         \
        \           stack = stack[:len(stack)-1]\n                } else {\n       \
        \             break\n                }\n            }\n            if len(stack)\
        \ > 0 {\n                right[i] = stack[len(stack)-1]\n            }\n   \
        \         stack = append(stack, i)\n        }\n\n        var total int64 = 0\n\
        \        for i := 0; i < n; i++ {\n            total += int64(nums[i]) * int64(i-left[i])\
        \ * int64(right[i]-i)\n        }\n        return total\n    }\n\n    return\
        \ getSum(true) - getSum(false)\n}"
      ruby: "# @param {Integer[]} nums\n# @return {Integer}\ndef sub_array_ranges(nums)\n\
        \  n = nums.length\n\n  get_sum = lambda do |is_max|\n    left = Array.new(n,\
        \ -1)\n    right = Array.new(n, n)\n    stack = []\n\n    (0...n).each do |i|\n\
        \      while !stack.empty? && (is_max ? nums[stack.last] <= nums[i] : nums[stack.last]\
        \ >= nums[i])\n        stack.pop\n      end\n      left[i] = stack.last if !stack.empty?\n\
        \      stack.push(i)\n    end\n\n    stack = []\n    (n - 1).downto(0).each\
        \ do |i|\n      while !stack.empty? && (is_max ? nums[stack.last] < nums[i]\
        \ : nums[stack.last] > nums[i])\n        stack.pop\n      end\n      right[i]\
        \ = stack.last if !stack.empty?\n      stack.push(i)\n    end\n\n    total =\
        \ 0\n    (0...n).each do |i|\n      total += nums[i] * (i - left[i]) * (right[i]\
        \ - i)\n    end\n    total\n  end\n\n  get_sum.call(true) - get_sum.call(false)\n\
        end"
      scala: "object Solution {\n    def subArrayRanges(nums: Array[Int]): Long = {\n\
        \        val n = nums.length\n\n        def getSum(isMax: Boolean): Long = {\n\
        \            val left = Array.fill(n)(-1)\n            val right = Array.fill(n)(n)\n\
        \            var stack = List[Int]()\n\n            for (i <- 0 until n) {\n\
        \                while (stack.nonEmpty && (if (isMax) nums(stack.head) <= nums(i)\
        \ else nums(stack.head) >= nums(i))) {\n                    stack = stack.tail\n\
        \                }\n                if (stack.nonEmpty) left(i) = stack.head\n\
        \                stack = i :: stack\n            }\n\n            stack = List[Int]()\n\
        \            for (i <- n - 1 to 0 by -1) {\n                while (stack.nonEmpty\
        \ && (if (isMax) nums(stack.head) < nums(i) else nums(stack.head) > nums(i)))\
        \ {\n                    stack = stack.tail\n                }\n           \
        \     if (stack.nonEmpty) right(i) = stack.head\n                stack = i ::\
        \ stack\n            }\n\n            var total: Long = 0\n            for (i\
        \ <- 0 until n) {\n                total += nums(i).toLong * (i - left(i)).toLong\
        \ * (right(i) - i).toLong\n            }\n            total\n        }\n\n \
        \       getSum(true) - getSum(false)\n    }\n}"
      rust: "impl Solution {\n    pub fn sub_array_ranges(nums: Vec<i32>) -> i64 {\n\
        \        let n = nums.len();\n\n        fn get_sum(nums: &Vec<i32>, is_max:\
        \ bool) -> i64 {\n            let n = nums.len();\n            let mut left\
        \ = vec![-1i32; n];\n            let mut right = vec![n as i32; n];\n      \
        \      let mut stack: Vec<usize> = Vec::new();\n\n            for i in 0..n\
        \ {\n                while let Some(&last) = stack.last() {\n              \
        \      let condition = if is_max {\n                        nums[last] <= nums[i]\n\
        \                    } else {\n                        nums[last] >= nums[i]\n\
        \                    };\n                    if condition {\n              \
        \          stack.pop();\n                    } else {\n                    \
        \    break;\n                    }\n                }\n                if let\
        \ Some(&last) = stack.last() {\n                    left[i] = last as i32;\n\
        \                }\n                stack.push(i);\n            }\n\n      \
        \      stack.clear();\n            for i in (0..n).rev() {\n               \
        \ while let Some(&last) = stack.last() {\n                    let condition\
        \ = if is_max {\n                        nums[last] < nums[i]\n            \
        \        } else {\n                        nums[last] > nums[i]\n          \
        \          };\n                    if condition {\n                        stack.pop();\n\
        \                    } else {\n                        break;\n            \
        \        }\n                }\n                if let Some(&last) = stack.last()\
        \ {\n                    right[i] = last as i32;\n                }\n      \
        \          stack.push(i);\n            }\n\n            let mut total: i64 =\
        \ 0;\n            for i in 0..n {\n                total += nums[i] as i64 *\
        \ (i as i64 - left[i] as i64) * (right[i] as i64 - i as i64);\n            }\n\
        \            total\n        }\n\n        get_sum(&nums, true) - get_sum(&nums,\
        \ false)\n    }\n}"
      racket: "(define/contract (sub-array-ranges nums)\n  (-> (listof exact-integer?)\
        \ exact-integer?)\n  (let* ([arr (list->vector nums)]\n         [n (vector-length\
        \ arr)])\n    (define (get-sum is-max)\n      (let ([left (make-vector n -1)]\n\
        \            [right (make-vector n n)]\n            [stack '()])\n        (for\
        \ ([i (in-range n)])\n          (let loop ()\n            (when (and (not (null?\
        \ stack))\n                       (let ([top-val (vector-ref arr (car stack))]\n\
        \                             [curr-val (vector-ref arr i)])\n             \
        \            (if is-max (<= top-val curr-val) (>= top-val curr-val))))\n   \
        \           (set! stack (cdr stack))\n              (loop)))\n          (when\
        \ (not (null? stack))\n            (vector-set! left i (car stack)))\n     \
        \     (set! stack (cons i stack)))\n        (set! stack '())\n        (for ([i\
        \ (in-range (- n 1) -1 -1)])\n          (let loop ()\n            (when (and\
        \ (not (null? stack))\n                       (let ([top-val (vector-ref arr\
        \ (car stack))]\n                             [curr-val (vector-ref arr i)])\n\
        \                         (if is-max (< top-val curr-val) (> top-val curr-val))))\n\
        \              (set! stack (cdr stack))\n              (loop)))\n          (when\
        \ (not (null? stack))\n            (vector-set! right i (car stack)))\n    \
        \      (set! stack (cons i stack)))\n        (let ([total 0])\n          (for\
        \ ([i (in-range n)])\n            (set! total (+ total (* (vector-ref arr i)\
        \ \n                                    (- i (vector-ref left i)) \n       \
        \                             (- (vector-ref right i) i)))))\n          total)))\n\
        \    (- (get-sum #t) (get-sum #f))))"
      erlang: "-spec sub_array_ranges(Nums :: [integer()]) -> integer().\nsub_array_ranges(Nums)\
        \ ->\n    Arr = list_to_tuple(Nums),\n    N = tuple_size(Arr),\n    get_sum(Arr,\
        \ N, true) - get_sum(Arr, N, false).\n\nget_sum(Arr, N, IsMax) ->\n    Left\
        \ = get_left(Arr, N, IsMax),\n    Right = get_right(Arr, N, IsMax),\n    calculate_total(Arr,\
        \ Left, Right, N, 1, 0).\n\nget_left(Arr, N, IsMax) ->\n    get_left_loop(Arr,\
        \ N, 1, [], #{}, IsMax).\n\nget_left_loop(_Arr, N, I, _Stack, Map, _IsMax) when\
        \ I > N -> Map;\nget_left_loop(Arr, N, I, Stack, Map, IsMax) ->\n    CurrVal\
        \ = element(I, Arr),\n    NewStack = pop_stack_left(Arr, Stack, CurrVal, IsMax),\n\
        \    LeftVal = case NewStack of\n        [] -> 0;\n        [H | _] -> H\n  \
        \  end,\n    get_left_loop(Arr, N, I + 1, [I | NewStack], Map#{I => LeftVal},\
        \ IsMax).\n\npop_stack_left(Arr, [H | T], CurrVal, IsMax) ->\n    TopVal = element(H,\
        \ Arr),\n    Condition = if IsMax -> TopVal =< CurrVal; true -> TopVal >= CurrVal\
        \ end,\n    if Condition -> pop_stack_left(Arr, T, CurrVal, IsMax); true ->\
        \ [H | T] end;\npop_stack_left(_Arr, [], _CurrVal, _IsMax) -> [].\n\nget_right(Arr,\
        \ N, IsMax) ->\n    get_right_loop(Arr, N, N, [], #{}, IsMax).\n\nget_right_loop(_Arr,\
        \ _N, I, _Stack, Map, _IsMax) when I < 1 -> Map;\nget_right_loop(Arr, N, I,\
        \ Stack, Map, IsMax) ->\n    CurrVal = element(I, Arr),\n    NewStack = pop_stack_right(Arr,\
        \ Stack, CurrVal, IsMax),\n    RightVal = case NewStack of\n        [] -> N\
        \ + 1;\n        [H | _] -> H\n    end,\n    get_right_loop(Arr, N, I - 1, [I\
        \ | NewStack], Map#{I => RightVal}, IsMax).\n\npop_stack_right(Arr, [H | T],\
        \ CurrVal, IsMax) ->\n    TopVal = element(H, Arr),\n    Condition = if IsMax\
        \ -> TopVal < CurrVal; true -> TopVal > CurrVal end,\n    if Condition -> pop_stack_right(Arr,\
        \ T, CurrVal, IsMax); true -> [H | T] end;\npop_stack_right(_Arr, [], _CurrVal,\
        \ _IsMax) -> [].\n\ncalculate_total(Arr, Left, Right, N, I, Acc) when I > N\
        \ -> Acc;\ncalculate_total(Arr, Left, Right, N, I, Acc) ->\n    Val = element(I,\
        \ Arr),\n    L = maps:get(I, Left),\n    R = maps:get(I, Right),\n    calculate_total(Arr,\
        \ Left, Right, N, I + 1, Acc + Val * (I - L) * (R - I))."
      elixir: "defmodule Solution do\n  @spec sub_array_ranges(nums :: [integer]) ::\
        \ integer\n  def sub_array_ranges(nums) do\n    arr = List.to_tuple(nums)\n\
        \    n = tuple_size(arr)\n    get_sum(arr, n, true) - get_sum(arr, n, false)\n\
        \  end\n\n  defp get_sum(arr, n, is_max) do\n    left = get_left(arr, n, is_max)\n\
        \    right = get_right(arr, n, is_max)\n\n    Enum.reduce(0..(n - 1), 0, fn\
        \ i, acc ->\n      val = elem(arr, i)\n      l = Map.get(left, i)\n      r =\
        \ Map.get(right, i)\n      acc + val * (i - l) * (r - i)\n    end)\n  end\n\n\
        \  defp get_left(arr, n, is_max) do\n    {_stack, map} = Enum.reduce(0..(n -\
        \ 1), {[], %{}}, fn i, {stack, map} ->\n      curr_val = elem(arr, i)\n    \
        \  new_stack = pop_stack(arr, stack, curr_val, is_max, true)\n      left_idx\
        \ = if new_stack == [], do: -1, else: hd(new_stack)\n      {[i | new_stack],\
        \ Map.put(map, i, left_idx)}\n    end)\n    map\n  end\n\n  defp get_right(arr,\
        \ n, is_max) do\n    {_stack, map} = Enum.reduce((n - 1)..0, {[], %{}}, fn i,\
        \ {stack, map} ->\n      curr_val = elem(arr, i)\n      new_stack = pop_stack(arr,\
        \ stack, curr_val, is_max, false)\n      right_idx = if new_stack == [], do:\
        \ n, else: hd(new_stack)\n      {[i | new_stack], Map.put(map, i, right_idx)}\n\
        \    end)\n    map\n  end\n\n  defp pop_stack(arr, [h | t], curr_val, is_max,\
        \ is_left) do\n    top_val = elem(arr, h)\n    condition = if is_left do\n \
        \     if is_max, do: top_val <= curr_val, else: top_val >= curr_val\n    else\n\
        \      if is_max, do: top_val < curr_val, else: top_val > curr_val\n    end\n\
        \n    if condition do\n      pop_stack(arr, t, curr_val, is_max, is_left)\n\
        \    else\n      [h | t]\n    end\n  end\n  defp pop_stack(_arr, [], _curr_val,\
        \ _is_max, _is_left), do: []\nend"
    approach: The sum of subarray ranges can be calculated as the difference between
      the sum of all subarray maximums and the sum of all subarray minimums. For each
      element in the array, we can determine how many subarrays it acts as the maximum
      or minimum by finding the nearest larger or smaller elements to its left and right.
      This 'contribution' method uses the property that an element `nums[i]` is the
      maximum in all subarrays starting between the nearest larger element on the left
      and index `i`, and ending between `i` and the nearest larger (or equal) element
      on the right.
    time_complexity: O(n) because we perform four linear scans of the array using a
      monotonic stack to find the left and right boundaries for each element. Each element
      is pushed and popped from the stack at most once per scan, resulting in linear
      time complexity.
    space_complexity: O(n) because we maintain auxiliary arrays for the left and right
      boundaries and a stack to store indices during the computation, all of which are
      proportional to the size of the input array.
    elapsed_time: 337.1784951686859
    model: gemini-3-flash-preview
    generated_at: 2026-12-20 03:07:39 UTC
---

## Problem #2104: Sum of Subarray Ranges

**Difficulty:** Medium

**Topics:** Array, Stack, Monotonic Stack

## Problem Description

<p>You are given an integer array <code>nums</code>. The <strong>range</strong> of a subarray of <code>nums</code> is the difference between the largest and smallest element in the subarray.</p>

<p>Return <em>the <strong>sum of all</strong> subarray ranges of </em><code>nums</code><em>.</em></p>

<p>A subarray is a contiguous <strong>non-empty</strong> sequence of elements within an array.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> nums = [1,2,3]
<strong>Output:</strong> 4
<strong>Explanation:</strong> The 6 subarrays of nums are the following:
[1], range = largest - smallest = 1 - 1 = 0 
[2], range = 2 - 2 = 0
[3], range = 3 - 3 = 0
[1,2], range = 2 - 1 = 1
[2,3], range = 3 - 2 = 1
[1,2,3], range = 3 - 1 = 2
So the sum of all ranges is 0 + 0 + 0 + 1 + 1 + 2 = 4.</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> nums = [1,3,3]
<strong>Output:</strong> 4
<strong>Explanation:</strong> The 6 subarrays of nums are the following:
[1], range = largest - smallest = 1 - 1 = 0
[3], range = 3 - 3 = 0
[3], range = 3 - 3 = 0
[1,3], range = 3 - 1 = 2
[3,3], range = 3 - 3 = 0
[1,3,3], range = 3 - 1 = 2
So the sum of all ranges is 0 + 0 + 0 + 2 + 0 + 2 = 4.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> nums = [4,-2,-3,4,1]
<strong>Output:</strong> 59
<strong>Explanation:</strong> The sum of all subarray ranges of nums is 59.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 1000</code></li>
	<li><code>-10<sup>9</sup> &lt;= nums[i] &lt;= 10<sup>9</sup></code></li>
</ul>

<p>&nbsp;</p>
<p><strong>Follow-up:</strong> Could you find a solution with <code>O(n)</code> time complexity?</p>


## Hints

1. Can you get the max/min of a certain subarray by using the max/min of a smaller subarray within it?

2. Notice that the max of the subarray from index i to j is equal to max of (max of the subarray from index i to j-1) and nums[j].

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The sum of subarray ranges can be calculated as the difference between the sum of all subarray maximums and the sum of all subarray minimums. For each element in the array, we can determine how many subarrays it acts as the maximum or minimum by finding the nearest larger or smaller elements to its left and right. This 'contribution' method uses the property that an element `nums[i]` is the maximum in all subarrays starting between the nearest larger element on the left and index `i`, and ending between `i` and the nearest larger (or equal) element on the right.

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
class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {
        int n = nums.size();
        return getSum(nums, true) - getSum(nums, false);
    }

private:
    long long getSum(vector<int>& nums, bool getMax) {
        int n = nums.size();
        vector<int> left(n, -1), right(n, n);
        stack<int> s;

        for (int i = 0; i < n; ++i) {
            while (!s.empty() && (getMax ? nums[s.top()] <= nums[i] : nums[s.top()] >= nums[i])) {
                s.pop();
            }
            if (!s.empty()) left[i] = s.top();
            s.push(i);
        }

        while (!s.empty()) s.pop();

        for (int i = n - 1; i >= 0; --i) {
            while (!s.empty() && (getMax ? nums[s.top()] < nums[i] : nums[s.top()] > nums[i])) {
                s.pop();
            }
            if (!s.empty()) right[i] = s.top();
            s.push(i);
        }

        long long totalSum = 0;
        for (int i = 0; i < n; ++i) {
            totalSum += (long long)nums[i] * (i - left[i]) * (right[i] - i);
        }
        return totalSum;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
import java.util.*;

class Solution {
    public long subArrayRanges(int[] nums) {
        return getContribution(nums, true) - getContribution(nums, false);
    }

    private long getContribution(int[] nums, boolean isMax) {
        int n = nums.length;
        int[] left = new int[n];
        int[] right = new int[n];
        Arrays.fill(left, -1);
        Arrays.fill(right, n);

        Deque<Integer> stack = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            while (!stack.isEmpty() && (isMax ? nums[stack.peek()] <= nums[i] : nums[stack.peek()] >= nums[i])) {
                stack.pop();
            }
            if (!stack.isEmpty()) left[i] = stack.peek();
            stack.push(i);
        }

        stack.clear();
        for (int i = n - 1; i >= 0; i--) {
            while (!stack.isEmpty() && (isMax ? nums[stack.peek()] < nums[i] : nums[stack.peek()] > nums[i])) {
                stack.pop();
            }
            if (!stack.isEmpty()) right[i] = stack.peek();
            stack.push(i);
        }

        long sum = 0;
        for (int i = 0; i < n; i++) {
            sum += (long) nums[i] * (i - left[i]) * (right[i] - i);
        }
        return sum;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)

        def get_sum(is_max):
            left = [-1] * n
            right = [n] * n
            stack = []
            for i in range(n):
                while stack and (nums[stack[-1]] <= nums[i] if is_max else nums[stack[-1]] >= nums[i]):
                    stack.pop()
                if stack:
                    left[i] = stack[-1]
                stack.append(i)

            stack = []
            for i in range(n - 1, -1, -1):
                while stack and (nums[stack[-1]] < nums[i] if is_max else nums[stack[-1]] > nums[i]):
                    stack.pop()
                if stack:
                    right[i] = stack[-1]
                stack.append(i)

            res = 0
            for i in range(n):
                res += nums[i] * (i - left[i]) * (right[i] - i)
            return res

        return get_sum(True) - get_sum(False)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def get_sum(is_max: bool) -> int:
            left = [-1] * n
            right = [n] * n
            stack = []

            for i in range(n):
                while stack and (nums[stack[-1]] <= nums[i] if is_max else nums[stack[-1]] >= nums[i]):
                    stack.pop()
                if stack:
                    left[i] = stack[-1]
                stack.append(i)

            stack = []
            for i in range(n - 1, -1, -1):
                while stack and (nums[stack[-1]] < nums[i] if is_max else nums[stack[-1]] > nums[i]):
                    stack.pop()
                if stack:
                    right[i] = stack[-1]
                stack.append(i)

            total = 0
            for i in range(n):
                total += nums[i] * (i - left[i]) * (right[i] - i)
            return total

        return get_sum(True) - get_sum(False)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
#include <stdlib.h>

long long subArrayRanges(int* nums, int numsSize) {
    int n = numsSize;
    int* left = (int*)malloc(sizeof(int) * n);
    int* right = (int*)malloc(sizeof(int) * n);
    int* stack = (int*)malloc(sizeof(int) * n);
    int top;
    long long sumMax = 0, sumMin = 0;

    top = -1;
    for (int i = 0; i < n; i++) {
        while (top >= 0 && nums[stack[top]] <= nums[i]) top--;
        left[i] = (top == -1) ? -1 : stack[top];
        stack[++top] = i;
    }
    top = -1;
    for (int i = n - 1; i >= 0; i--) {
        while (top >= 0 && nums[stack[top]] < nums[i]) top--;
        right[i] = (top == -1) ? n : stack[top];
        stack[++top] = i;
    }
    for (int i = 0; i < n; i++) {
        sumMax += (long long)nums[i] * (i - left[i]) * (right[i] - i);
    }

    top = -1;
    for (int i = 0; i < n; i++) {
        while (top >= 0 && nums[stack[top]] >= nums[i]) top--;
        left[i] = (top == -1) ? -1 : stack[top];
        stack[++top] = i;
    }
    top = -1;
    for (int i = n - 1; i >= 0; i--) {
        while (top >= 0 && nums[stack[top]] > nums[i]) top--;
        right[i] = (top == -1) ? n : stack[top];
        stack[++top] = i;
    }
    for (int i = 0; i < n; i++) {
        sumMin += (long long)nums[i] * (i - left[i]) * (right[i] - i);
    }

    free(left);
    free(right);
    free(stack);

    return sumMax - sumMin;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
using System;
using System.Collections.Generic;

public class Solution {
    public long SubArrayRanges(int[] nums) {
        return GetSum(nums, true) - GetSum(nums, false);
    }

    private long GetSum(int[] nums, bool isMax) {
        int n = nums.Length;
        int[] left = new int[n];
        int[] right = new int[n];
        for (int i = 0; i < n; i++) {
            left[i] = -1;
            right[i] = n;
        }

        Stack<int> stack = new Stack<int>();
        for (int i = 0; i < n; i++) {
            while (stack.Count > 0 && (isMax ? nums[stack.Peek()] <= nums[i] : nums[stack.Peek()] >= nums[i])) {
                stack.Pop();
            }
            if (stack.Count > 0) {
                left[i] = stack.Peek();
            }
            stack.Push(i);
        }

        stack.Clear();
        for (int i = n - 1; i >= 0; i--) {
            while (stack.Count > 0 && (isMax ? nums[stack.Peek()] < nums[i] : nums[stack.Peek()] > nums[i])) {
                stack.Pop();
            }
            if (stack.Count > 0) {
                right[i] = stack.Peek();
            }
            stack.Push(i);
        }

        long total = 0;
        for (int i = 0; i < n; i++) {
            total += (long)nums[i] * (i - left[i]) * (right[i] - i);
        }
        return total;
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
var subArrayRanges = function(nums) {
    function getSum(isMax) {
        const n = nums.length;
        const left = new Array(n).fill(-1);
        const right = new Array(n).fill(n);
        let stack = [];

        for (let i = 0; i < n; i++) {
            while (stack.length > 0 && (isMax ? nums[stack[stack.length - 1]] <= nums[i] : nums[stack[stack.length - 1]] >= nums[i])) {
                stack.pop();
            }
            if (stack.length > 0) {
                left[i] = stack[stack.length - 1];
            }
            stack.push(i);
        }

        stack = [];
        for (let i = n - 1; i >= 0; i--) {
            while (stack.length > 0 && (isMax ? nums[stack[stack.length - 1]] < nums[i] : nums[stack[stack.length - 1]] > nums[i])) {
                stack.pop();
            }
            if (stack.length > 0) {
                right[i] = stack[stack.length - 1];
            }
            stack.push(i);
        }

        let total = 0;
        for (let i = 0; i < n; i++) {
            total += nums[i] * (i - left[i]) * (right[i] - i);
        }
        return total;
    }

    return getSum(true) - getSum(false);
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function subArrayRanges(nums: number[]): number {
    function getSum(isMax: boolean): number {
        const n = nums.length;
        const left: number[] = new Array(n).fill(-1);
        const right: number[] = new Array(n).fill(n);
        let stack: number[] = [];

        for (let i = 0; i < n; i++) {
            while (stack.length > 0 && (isMax ? nums[stack[stack.length - 1]] <= nums[i] : nums[stack[stack.length - 1]] >= nums[i])) {
                stack.pop();
            }
            if (stack.length > 0) {
                left[i] = stack[stack.length - 1];
            }
            stack.push(i);
        }

        stack = [];
        for (let i = n - 1; i >= 0; i--) {
            while (stack.length > 0 && (isMax ? nums[stack[stack.length - 1]] < nums[i] : nums[stack[stack.length - 1]] > nums[i])) {
                stack.pop();
            }
            if (stack.length > 0) {
                right[i] = stack[stack.length - 1];
            }
            stack.push(i);
        }

        let total: number = 0;
        for (let i = 0; i < n; i++) {
            total += nums[i] * (i - left[i]) * (right[i] - i);
        }
        return total;
    }

    return getSum(true) - getSum(false);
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
    function subArrayRanges($nums) {
        return $this->getSum($nums, true) - $this->getSum($nums, false);
    }

    private function getSum($nums, $isMax) {
        $n = count($nums);
        $left = array_fill(0, $n, -1);
        $right = array_fill(0, $n, $n);
        $stack = [];

        for ($i = 0; $i < $n; $i++) {
            while (!empty($stack) && ($isMax ? $nums[$stack[count($stack) - 1]] <= $nums[$i] : $nums[$stack[count($stack) - 1]] >= $nums[$i])) {
                array_pop($stack);
            }
            if (!empty($stack)) {
                $left[$i] = $stack[count($stack) - 1];
            }
            $stack[] = $i;
        }

        $stack = [];
        for ($i = $n - 1; $i >= 0; $i--) {
            while (!empty($stack) && ($isMax ? $nums[$stack[count($stack) - 1]] < $nums[$i] : $nums[$stack[count($stack) - 1]] > $nums[$i])) {
                array_pop($stack);
            }
            if (!empty($stack)) {
                $right[$i] = $stack[count($stack) - 1];
            }
            $stack[] = $i;
        }

        $total = 0;
        for ($i = 0; $i < $n; $i++) {
            $total += $nums[$i] * ($i - $left[$i]) * ($right[$i] - $i);
        }
        return $total;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func subArrayRanges(_ nums: [Int]) -> Int {
        return getSum(nums, true) - getSum(nums, false)
    }

    private func getSum(_ nums: [Int], _ isMax: Bool) -> Int {
        let n = nums.count
        var left = Array(repeating: -1, count: n)
        var right = Array(repeating: n, count: n)
        var stack = [Int]()

        for i in 0..<n {
            while !stack.isEmpty && (isMax ? nums[stack.last!] <= nums[i] : nums[stack.last!] >= nums[i]) {
                stack.removeLast()
            }
            if let last = stack.last {
                left[i] = last
            }
            stack.append(i)
        }

        stack.removeAll()
        for i in stride(from: n - 1, through: 0, by: -1) {
            while !stack.isEmpty && (isMax ? nums[stack.last!] < nums[i] : nums[stack.last!] > nums[i]) {
                stack.removeLast()
            }
            if let last = stack.last {
                right[i] = last
            }
            stack.append(i)
        }

        var total = 0
        for i in 0..<n {
            total += nums[i] * (i - left[i]) * (right[i] - i)
        }
        return total
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun subArrayRanges(nums: IntArray): Long {
        val n = nums.size

        fun getSum(isMax: Boolean): Long {
            val left = IntArray(n) { -1 }
            val right = IntArray(n) { n }
            val stack = java.util.ArrayDeque<Int>()

            for (i in 0 until n) {
                while (stack.isNotEmpty() && if (isMax) nums[stack.peek()] <= nums[i] else nums[stack.peek()] >= nums[i]) {
                    stack.pop()
                }
                if (stack.isNotEmpty()) left[i] = stack.peek()
                stack.push(i)
            }

            stack.clear()
            for (i in n - 1 downTo 0) {
                while (stack.isNotEmpty() && if (isMax) nums[stack.peek()] < nums[i] else nums[stack.peek()] > nums[i]) {
                    stack.pop()
                }
                if (stack.isNotEmpty()) right[i] = stack.peek()
                stack.push(i)
            }

            var total: Long = 0
            for (i in 0 until n) {
                total += nums[i].toLong() * (i - left[i]).toLong() * (right[i] - i).toLong()
            }
            return total
        }

        return getSum(true) - getSum(false)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  int subArrayRanges(List<int> nums) {
    int n = nums.length;

    int getSum(bool isMax) {
      List<int> left = List.filled(n, -1);
      List<int> right = List.filled(n, n);
      List<int> stack = [];

      for (int i = 0; i < n; i++) {
        while (stack.isNotEmpty && (isMax ? nums[stack.last] <= nums[i] : nums[stack.last] >= nums[i])) {
          stack.removeLast();
        }
        if (stack.isNotEmpty) {
          left[i] = stack.last;
        }
        stack.add(i);
      }

      stack.clear();
      for (int i = n - 1; i >= 0; i--) {
        while (stack.isNotEmpty && (isMax ? nums[stack.last] < nums[i] : nums[stack.last] > nums[i])) {
          stack.removeLast();
        }
        if (stack.isNotEmpty) {
          right[i] = stack.last;
        }
        stack.add(i);
      }

      int total = 0;
      for (int i = 0; i < n; i++) {
        total += nums[i] * (i - left[i]) * (right[i] - i);
      }
      return total;
    }

    return getSum(true) - getSum(false);
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func subArrayRanges(nums []int) int64 {
    n := len(nums)
    getSum := func(isMax bool) int64 {
        left := make([]int, n)
        right := make([]int, n)
        for i := range left {
            left[i] = -1
            right[i] = n
        }
        stack := []int{}

        for i := 0; i < n; i++ {
            for len(stack) > 0 {
                last := stack[len(stack)-1]
                if (isMax && nums[last] <= nums[i]) || (!isMax && nums[last] >= nums[i]) {
                    stack = stack[:len(stack)-1]
                } else {
                    break
                }
            }
            if len(stack) > 0 {
                left[i] = stack[len(stack)-1]
            }
            stack = append(stack, i)
        }

        stack = []int{}
        for i := n - 1; i >= 0; i-- {
            for len(stack) > 0 {
                last := stack[len(stack)-1]
                if (isMax && nums[last] < nums[i]) || (!isMax && nums[last] > nums[i]) {
                    stack = stack[:len(stack)-1]
                } else {
                    break
                }
            }
            if len(stack) > 0 {
                right[i] = stack[len(stack)-1]
            }
            stack = append(stack, i)
        }

        var total int64 = 0
        for i := 0; i < n; i++ {
            total += int64(nums[i]) * int64(i-left[i]) * int64(right[i]-i)
        }
        return total
    }

    return getSum(true) - getSum(false)
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer[]} nums
# @return {Integer}
def sub_array_ranges(nums)
  n = nums.length

  get_sum = lambda do |is_max|
    left = Array.new(n, -1)
    right = Array.new(n, n)
    stack = []

    (0...n).each do |i|
      while !stack.empty? && (is_max ? nums[stack.last] <= nums[i] : nums[stack.last] >= nums[i])
        stack.pop
      end
      left[i] = stack.last if !stack.empty?
      stack.push(i)
    end

    stack = []
    (n - 1).downto(0).each do |i|
      while !stack.empty? && (is_max ? nums[stack.last] < nums[i] : nums[stack.last] > nums[i])
        stack.pop
      end
      right[i] = stack.last if !stack.empty?
      stack.push(i)
    end

    total = 0
    (0...n).each do |i|
      total += nums[i] * (i - left[i]) * (right[i] - i)
    end
    total
  end

  get_sum.call(true) - get_sum.call(false)
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def subArrayRanges(nums: Array[Int]): Long = {
        val n = nums.length

        def getSum(isMax: Boolean): Long = {
            val left = Array.fill(n)(-1)
            val right = Array.fill(n)(n)
            var stack = List[Int]()

            for (i <- 0 until n) {
                while (stack.nonEmpty && (if (isMax) nums(stack.head) <= nums(i) else nums(stack.head) >= nums(i))) {
                    stack = stack.tail
                }
                if (stack.nonEmpty) left(i) = stack.head
                stack = i :: stack
            }

            stack = List[Int]()
            for (i <- n - 1 to 0 by -1) {
                while (stack.nonEmpty && (if (isMax) nums(stack.head) < nums(i) else nums(stack.head) > nums(i))) {
                    stack = stack.tail
                }
                if (stack.nonEmpty) right(i) = stack.head
                stack = i :: stack
            }

            var total: Long = 0
            for (i <- 0 until n) {
                total += nums(i).toLong * (i - left(i)).toLong * (right(i) - i).toLong
            }
            total
        }

        getSum(true) - getSum(false)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn sub_array_ranges(nums: Vec<i32>) -> i64 {
        let n = nums.len();

        fn get_sum(nums: &Vec<i32>, is_max: bool) -> i64 {
            let n = nums.len();
            let mut left = vec![-1i32; n];
            let mut right = vec![n as i32; n];
            let mut stack: Vec<usize> = Vec::new();

            for i in 0..n {
                while let Some(&last) = stack.last() {
                    let condition = if is_max {
                        nums[last] <= nums[i]
                    } else {
                        nums[last] >= nums[i]
                    };
                    if condition {
                        stack.pop();
                    } else {
                        break;
                    }
                }
                if let Some(&last) = stack.last() {
                    left[i] = last as i32;
                }
                stack.push(i);
            }

            stack.clear();
            for i in (0..n).rev() {
                while let Some(&last) = stack.last() {
                    let condition = if is_max {
                        nums[last] < nums[i]
                    } else {
                        nums[last] > nums[i]
                    };
                    if condition {
                        stack.pop();
                    } else {
                        break;
                    }
                }
                if let Some(&last) = stack.last() {
                    right[i] = last as i32;
                }
                stack.push(i);
            }

            let mut total: i64 = 0;
            for i in 0..n {
                total += nums[i] as i64 * (i as i64 - left[i] as i64) * (right[i] as i64 - i as i64);
            }
            total
        }

        get_sum(&nums, true) - get_sum(&nums, false)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (sub-array-ranges nums)
  (-> (listof exact-integer?) exact-integer?)
  (let* ([arr (list->vector nums)]
         [n (vector-length arr)])
    (define (get-sum is-max)
      (let ([left (make-vector n -1)]
            [right (make-vector n n)]
            [stack '()])
        (for ([i (in-range n)])
          (let loop ()
            (when (and (not (null? stack))
                       (let ([top-val (vector-ref arr (car stack))]
                             [curr-val (vector-ref arr i)])
                         (if is-max (<= top-val curr-val) (>= top-val curr-val))))
              (set! stack (cdr stack))
              (loop)))
          (when (not (null? stack))
            (vector-set! left i (car stack)))
          (set! stack (cons i stack)))
        (set! stack '())
        (for ([i (in-range (- n 1) -1 -1)])
          (let loop ()
            (when (and (not (null? stack))
                       (let ([top-val (vector-ref arr (car stack))]
                             [curr-val (vector-ref arr i)])
                         (if is-max (< top-val curr-val) (> top-val curr-val))))
              (set! stack (cdr stack))
              (loop)))
          (when (not (null? stack))
            (vector-set! right i (car stack)))
          (set! stack (cons i stack)))
        (let ([total 0])
          (for ([i (in-range n)])
            (set! total (+ total (* (vector-ref arr i) 
                                    (- i (vector-ref left i)) 
                                    (- (vector-ref right i) i)))))
          total)))
    (- (get-sum #t) (get-sum #f))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec sub_array_ranges(Nums :: [integer()]) -> integer().
sub_array_ranges(Nums) ->
    Arr = list_to_tuple(Nums),
    N = tuple_size(Arr),
    get_sum(Arr, N, true) - get_sum(Arr, N, false).

get_sum(Arr, N, IsMax) ->
    Left = get_left(Arr, N, IsMax),
    Right = get_right(Arr, N, IsMax),
    calculate_total(Arr, Left, Right, N, 1, 0).

get_left(Arr, N, IsMax) ->
    get_left_loop(Arr, N, 1, [], #{}, IsMax).

get_left_loop(_Arr, N, I, _Stack, Map, _IsMax) when I > N -> Map;
get_left_loop(Arr, N, I, Stack, Map, IsMax) ->
    CurrVal = element(I, Arr),
    NewStack = pop_stack_left(Arr, Stack, CurrVal, IsMax),
    LeftVal = case NewStack of
        [] -> 0;
        [H | _] -> H
    end,
    get_left_loop(Arr, N, I + 1, [I | NewStack], Map#{I => LeftVal}, IsMax).

pop_stack_left(Arr, [H | T], CurrVal, IsMax) ->
    TopVal = element(H, Arr),
    Condition = if IsMax -> TopVal =< CurrVal; true -> TopVal >= CurrVal end,
    if Condition -> pop_stack_left(Arr, T, CurrVal, IsMax); true -> [H | T] end;
pop_stack_left(_Arr, [], _CurrVal, _IsMax) -> [].

get_right(Arr, N, IsMax) ->
    get_right_loop(Arr, N, N, [], #{}, IsMax).

get_right_loop(_Arr, _N, I, _Stack, Map, _IsMax) when I < 1 -> Map;
get_right_loop(Arr, N, I, Stack, Map, IsMax) ->
    CurrVal = element(I, Arr),
    NewStack = pop_stack_right(Arr, Stack, CurrVal, IsMax),
    RightVal = case NewStack of
        [] -> N + 1;
        [H | _] -> H
    end,
    get_right_loop(Arr, N, I - 1, [I | NewStack], Map#{I => RightVal}, IsMax).

pop_stack_right(Arr, [H | T], CurrVal, IsMax) ->
    TopVal = element(H, Arr),
    Condition = if IsMax -> TopVal < CurrVal; true -> TopVal > CurrVal end,
    if Condition -> pop_stack_right(Arr, T, CurrVal, IsMax); true -> [H | T] end;
pop_stack_right(_Arr, [], _CurrVal, _IsMax) -> [].

calculate_total(Arr, Left, Right, N, I, Acc) when I > N -> Acc;
calculate_total(Arr, Left, Right, N, I, Acc) ->
    Val = element(I, Arr),
    L = maps:get(I, Left),
    R = maps:get(I, Right),
    calculate_total(Arr, Left, Right, N, I + 1, Acc + Val * (I - L) * (R - I)).
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec sub_array_ranges(nums :: [integer]) :: integer
  def sub_array_ranges(nums) do
    arr = List.to_tuple(nums)
    n = tuple_size(arr)
    get_sum(arr, n, true) - get_sum(arr, n, false)
  end

  defp get_sum(arr, n, is_max) do
    left = get_left(arr, n, is_max)
    right = get_right(arr, n, is_max)

    Enum.reduce(0..(n - 1), 0, fn i, acc ->
      val = elem(arr, i)
      l = Map.get(left, i)
      r = Map.get(right, i)
      acc + val * (i - l) * (r - i)
    end)
  end

  defp get_left(arr, n, is_max) do
    {_stack, map} = Enum.reduce(0..(n - 1), {[], %{}}, fn i, {stack, map} ->
      curr_val = elem(arr, i)
      new_stack = pop_stack(arr, stack, curr_val, is_max, true)
      left_idx = if new_stack == [], do: -1, else: hd(new_stack)
      {[i | new_stack], Map.put(map, i, left_idx)}
    end)
    map
  end

  defp get_right(arr, n, is_max) do
    {_stack, map} = Enum.reduce((n - 1)..0, {[], %{}}, fn i, {stack, map} ->
      curr_val = elem(arr, i)
      new_stack = pop_stack(arr, stack, curr_val, is_max, false)
      right_idx = if new_stack == [], do: n, else: hd(new_stack)
      {[i | new_stack], Map.put(map, i, right_idx)}
    end)
    map
  end

  defp pop_stack(arr, [h | t], curr_val, is_max, is_left) do
    top_val = elem(arr, h)
    condition = if is_left do
      if is_max, do: top_val <= curr_val, else: top_val >= curr_val
    else
      if is_max, do: top_val < curr_val, else: top_val > curr_val
    end

    if condition do
      pop_stack(arr, t, curr_val, is_max, is_left)
    else
      [h | t]
    end
  end
  defp pop_stack(_arr, [], _curr_val, _is_max, _is_left), do: []
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(n) because we perform four linear scans of the array using a monotonic stack to find the left and right boundaries for each element. Each element is pushed and popped from the stack at most once per scan, resulting in linear time complexity.
- **Space Complexity:** O(n) because we maintain auxiliary arrays for the left and right boundaries and a stack to store indices during the computation, all of which are proportional to the size of the input array.
