---
layout: post
title: "Longest Arithmetic Sequence After Changing At Most One Element"
date: 2026-12-17 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["Array", "Enumeration"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    int longestArithmetic(vector<int>& nums)\
        \ {\n        int n = nums.size();\n        if (n <= 2) return n;\n\n       \
        \ vector<int> L(n), R(n);\n        L[0] = 1;\n        L[1] = 2;\n        for\
        \ (int i = 2; i < n; ++i) {\n            if (nums[i] - nums[i - 1] == nums[i\
        \ - 1] - nums[i - 2])\n                L[i] = L[i - 1] + 1;\n            else\n\
        \                L[i] = 2;\n        }\n\n        R[n - 1] = 1;\n        R[n\
        \ - 2] = 2;\n        for (int i = n - 3; i >= 0; --i) {\n            if (nums[i\
        \ + 1] - nums[i] == nums[i + 2] - nums[i + 1])\n                R[i] = R[i +\
        \ 1] + 1;\n            else\n                R[i] = 2;\n        }\n\n      \
        \  int ans = 0;\n        for (int i = 0; i < n; ++i) ans = max(ans, L[i]);\n\
        \n        for (int i = 0; i < n; ++i) {\n            if (i > 0) ans = max(ans,\
        \ L[i - 1] + 1);\n            if (i < n - 1) ans = max(ans, R[i + 1] + 1);\n\
        \            if (i >= 1 && i <= n - 2) {\n                if ((nums[i + 1] -\
        \ nums[i - 1]) % 2 == 0) {\n                    int d = (nums[i + 1] - nums[i\
        \ - 1]) / 2;\n                    int curr = 1;\n                    if (i >=\
        \ 2 && nums[i - 1] - nums[i - 2] == d) curr += L[i - 1];\n                 \
        \   else curr += 1;\n                    if (i <= n - 3 && nums[i + 2] - nums[i\
        \ + 1] == d) curr += R[i + 1];\n                    else curr += 1;\n      \
        \              ans = max(ans, curr);\n                }\n            }\n   \
        \     }\n\n        return ans;\n    }\n};"
      java: "class Solution {\n    public int longestArithmetic(int[] nums) {\n    \
        \    int n = nums.length;\n        if (n <= 2) return n;\n\n        int[] L\
        \ = new int[n];\n        int[] R = new int[n];\n\n        L[0] = 1;\n      \
        \  L[1] = 2;\n        for (int i = 2; i < n; i++) {\n            if (nums[i]\
        \ - nums[i - 1] == nums[i - 1] - nums[i - 2]) {\n                L[i] = L[i\
        \ - 1] + 1;\n            } else {\n                L[i] = 2;\n            }\n\
        \        }\n\n        R[n - 1] = 1;\n        R[n - 2] = 2;\n        for (int\
        \ i = n - 3; i >= 0; i--) {\n            if (nums[i + 1] - nums[i] == nums[i\
        \ + 2] - nums[i + 1]) {\n                R[i] = R[i + 1] + 1;\n            }\
        \ else {\n                R[i] = 2;\n            }\n        }\n\n        int\
        \ ans = 0;\n        for (int i = 0; i < n; i++) ans = Math.max(ans, L[i]);\n\
        \n        for (int i = 0; i < n; i++) {\n            if (i > 0) ans = Math.max(ans,\
        \ L[i - 1] + 1);\n            if (i < n - 1) ans = Math.max(ans, R[i + 1] +\
        \ 1);\n            if (i >= 1 && i <= n - 2) {\n                if ((nums[i\
        \ + 1] - nums[i - 1]) % 2 == 0) {\n                    int d = (nums[i + 1]\
        \ - nums[i - 1]) / 2;\n                    int curr = 1;\n                 \
        \   if (i >= 2 && nums[i - 1] - nums[i - 2] == d) {\n                      \
        \  curr += L[i - 1];\n                    } else {\n                       \
        \ curr += 1;\n                    }\n                    if (i <= n - 3 && nums[i\
        \ + 2] - nums[i + 1] == d) {\n                        curr += R[i + 1];\n  \
        \                  } else {\n                        curr += 1;\n          \
        \          }\n                    ans = Math.max(ans, curr);\n             \
        \   }\n            }\n        }\n\n        return ans;\n    }\n}"
      python: "class Solution(object):\n    def longestArithmetic(self, nums):\n   \
        \     \"\"\"\n        :type nums: List[int]\n        :rtype: int\n        \"\
        \"\"\n        n = len(nums)\n        if n <= 2:\n            return n\n\n  \
        \      L = [0] * n\n        R = [0] * n\n\n        L[0], L[1] = 1, 2\n     \
        \   for i in range(2, n):\n            if nums[i] - nums[i-1] == nums[i-1] -\
        \ nums[i-2]:\n                L[i] = L[i-1] + 1\n            else:\n       \
        \         L[i] = 2\n\n        R[n-1], R[n-2] = 1, 2\n        for i in range(n-3,\
        \ -1, -1):\n            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:\n \
        \               R[i] = R[i+1] + 1\n            else:\n                R[i] =\
        \ 2\n\n        ans = max(L)\n        for i in range(n):\n            if i >\
        \ 0:\n                ans = max(ans, L[i-1] + 1)\n            if i < n - 1:\n\
        \                ans = max(ans, R[i+1] + 1)\n            if 1 <= i <= n - 2:\n\
        \                if (nums[i+1] - nums[i-1]) % 2 == 0:\n                    d\
        \ = (nums[i+1] - nums[i-1]) // 2\n                    curr = 1\n           \
        \         if i >= 2 and nums[i-1] - nums[i-2] == d:\n                      \
        \  curr += L[i-1]\n                    else:\n                        curr +=\
        \ 1\n                    if i <= n - 3 and nums[i+2] - nums[i+1] == d:\n   \
        \                     curr += R[i+1]\n                    else:\n          \
        \              curr += 1\n                    ans = max(ans, curr)\n       \
        \ return ans"
      python3: "class Solution:\n    def longestArithmetic(self, nums: List[int]) ->\
        \ int:\n        n = len(nums)\n        if n <= 2:\n            return n\n\n\
        \        L = [0] * n\n        R = [0] * n\n\n        L[0], L[1] = 1, 2\n   \
        \     for i in range(2, n):\n            if nums[i] - nums[i-1] == nums[i-1]\
        \ - nums[i-2]:\n                L[i] = L[i-1] + 1\n            else:\n     \
        \           L[i] = 2\n\n        R[n-1], R[n-2] = 1, 2\n        for i in range(n-3,\
        \ -1, -1):\n            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:\n \
        \               R[i] = R[i+1] + 1\n            else:\n                R[i] =\
        \ 2\n\n        ans = max(L)\n        for i in range(n):\n            if i >\
        \ 0:\n                ans = max(ans, L[i-1] + 1)\n            if i < n - 1:\n\
        \                ans = max(ans, R[i+1] + 1)\n            if 1 <= i <= n - 2:\n\
        \                diff = nums[i+1] - nums[i-1]\n                if diff % 2 ==\
        \ 0:\n                    d = diff // 2\n                    curr = 1\n    \
        \                if i >= 2 and nums[i-1] - nums[i-2] == d:\n               \
        \         curr += L[i-1]\n                    else:\n                      \
        \  curr += 1\n                    if i <= n - 3 and nums[i+2] - nums[i+1] ==\
        \ d:\n                        curr += R[i+1]\n                    else:\n  \
        \                      curr += 1\n                    ans = max(ans, curr)\n\
        \        return ans"
      c: "int longestArithmetic(int* nums, int numsSize) {\n    if (numsSize <= 2) return\
        \ numsSize;\n\n    int* L = (int*)malloc(numsSize * sizeof(int));\n    int*\
        \ R = (int*)malloc(numsSize * sizeof(int));\n\n    L[0] = 1;\n    L[1] = 2;\n\
        \    for (int i = 2; i < numsSize; i++) {\n        if (nums[i] - nums[i - 1]\
        \ == nums[i - 1] - nums[i - 2])\n            L[i] = L[i - 1] + 1;\n        else\n\
        \            L[i] = 2;\n    }\n\n    R[numsSize - 1] = 1;\n    R[numsSize -\
        \ 2] = 2;\n    for (int i = numsSize - 3; i >= 0; i--) {\n        if (nums[i\
        \ + 1] - nums[i] == nums[i + 2] - nums[i + 1])\n            R[i] = R[i + 1]\
        \ + 1;\n        else\n            R[i] = 2;\n    }\n\n    int ans = 0;\n   \
        \ for (int i = 0; i < numsSize; i++) if (L[i] > ans) ans = L[i];\n\n    for\
        \ (int i = 0; i < numsSize; i++) {\n        if (i > 0) if (L[i - 1] + 1 > ans)\
        \ ans = L[i - 1] + 1;\n        if (i < numsSize - 1) if (R[i + 1] + 1 > ans)\
        \ ans = R[i + 1] + 1;\n        if (i >= 1 && i <= numsSize - 2) {\n        \
        \    if ((nums[i + 1] - nums[i - 1]) % 2 == 0) {\n                int d = (nums[i\
        \ + 1] - nums[i - 1]) / 2;\n                int curr = 1;\n                if\
        \ (i >= 2 && nums[i - 1] - nums[i - 2] == d) curr += L[i - 1];\n           \
        \     else curr += 1;\n                if (i <= numsSize - 3 && nums[i + 2]\
        \ - nums[i + 1] == d) curr += R[i + 1];\n                else curr += 1;\n \
        \               if (curr > ans) ans = curr;\n            }\n        }\n    }\n\
        \n    free(L);\n    free(R);\n    return ans;\n}"
      csharp: "public class Solution {\n    public int LongestArithmetic(int[] nums)\
        \ {\n        int n = nums.Length;\n        if (n <= 2) return n;\n\n       \
        \ int[] L = new int[n];\n        int[] R = new int[n];\n\n        L[0] = 1;\n\
        \        L[1] = 2;\n        for (int i = 2; i < n; i++) {\n            if ((long)nums[i]\
        \ - nums[i - 1] == (long)nums[i - 1] - nums[i - 2]) {\n                L[i]\
        \ = L[i - 1] + 1;\n            } else {\n                L[i] = 2;\n       \
        \     }\n        }\n\n        R[n - 1] = 1;\n        R[n - 2] = 2;\n       \
        \ for (int i = n - 3; i >= 0; i--) {\n            if ((long)nums[i + 1] - nums[i]\
        \ == (long)nums[i + 2] - nums[i + 1]) {\n                R[i] = R[i + 1] + 1;\n\
        \            } else {\n                R[i] = 2;\n            }\n        }\n\
        \n        int ans = 0;\n        for (int i = 0; i < n; i++) {\n            if\
        \ (L[i] > ans) ans = L[i];\n        }\n\n        for (int i = 0; i < n; i++)\
        \ {\n            if (i > 0) ans = Math.Max(ans, L[i - 1] + 1);\n           \
        \ if (i < n - 1) ans = Math.Max(ans, R[i + 1] + 1);\n            if (i >= 1\
        \ && i <= n - 2) {\n                long diff = (long)nums[i + 1] - nums[i -\
        \ 1];\n                if (diff % 2 == 0) {\n                    long d = diff\
        \ / 2;\n                    int curr = 1;\n                    if (i >= 2 &&\
        \ (long)nums[i - 1] - nums[i - 2] == d) {\n                        curr += L[i\
        \ - 1];\n                    } else {\n                        curr += 1;\n\
        \                    }\n                    if (i <= n - 3 && (long)nums[i +\
        \ 2] - nums[i + 1] == d) {\n                        curr += R[i + 1];\n    \
        \                } else {\n                        curr += 1;\n            \
        \        }\n                    ans = Math.Max(ans, curr);\n               \
        \ }\n            }\n        }\n        return ans;\n    }\n}"
      javascript: "/**\n * @param {number[]} nums\n * @return {number}\n */\nvar longestArithmetic\
        \ = function(nums) {\n    const n = nums.length;\n    if (n <= 2) return n;\n\
        \n    const L = new Array(n).fill(0);\n    const R = new Array(n).fill(0);\n\
        \n    L[0] = 1;\n    L[1] = 2;\n    for (let i = 2; i < n; i++) {\n        if\
        \ (nums[i] - nums[i - 1] === nums[i - 1] - nums[i - 2]) {\n            L[i]\
        \ = L[i - 1] + 1;\n        } else {\n            L[i] = 2;\n        }\n    }\n\
        \n    R[n - 1] = 1;\n    R[n - 2] = 2;\n    for (let i = n - 3; i >= 0; i--)\
        \ {\n        if (nums[i + 1] - nums[i] === nums[i + 2] - nums[i + 1]) {\n  \
        \          R[i] = R[i + 1] + 1;\n        } else {\n            R[i] = 2;\n \
        \       }\n    }\n\n    let ans = 0;\n    for (let i = 0; i < n; i++) {\n  \
        \      if (L[i] > ans) ans = L[i];\n    }\n\n    for (let i = 0; i < n; i++)\
        \ {\n        if (i > 0) ans = Math.max(ans, L[i - 1] + 1);\n        if (i <\
        \ n - 1) ans = Math.max(ans, R[i + 1] + 1);\n        if (i >= 1 && i <= n -\
        \ 2) {\n            let diff = nums[i + 1] - nums[i - 1];\n            if (diff\
        \ % 2 === 0) {\n                let d = diff / 2;\n                let curr\
        \ = 1;\n                if (i >= 2 && nums[i - 1] - nums[i - 2] === d) {\n \
        \                   curr += L[i - 1];\n                } else {\n          \
        \          curr += 1;\n                }\n                if (i <= n - 3 &&\
        \ nums[i + 2] - nums[i + 1] === d) {\n                    curr += R[i + 1];\n\
        \                } else {\n                    curr += 1;\n                }\n\
        \                ans = Math.max(ans, curr);\n            }\n        }\n    }\n\
        \    return ans;\n};"
      typescript: "function longestArithmetic(nums: number[]): number {\n    const n\
        \ = nums.length;\n    if (n <= 2) return n;\n\n    const L: number[] = new Array(n).fill(0);\n\
        \    const R: number[] = new Array(n).fill(0);\n\n    L[0] = 1;\n    L[1] =\
        \ 2;\n    for (let i = 2; i < n; i++) {\n        if (nums[i] - nums[i - 1] ===\
        \ nums[i - 1] - nums[i - 2]) {\n            L[i] = L[i - 1] + 1;\n        }\
        \ else {\n            L[i] = 2;\n        }\n    }\n\n    R[n - 1] = 1;\n   \
        \ R[n - 2] = 2;\n    for (let i = n - 3; i >= 0; i--) {\n        if (nums[i\
        \ + 1] - nums[i] === nums[i + 2] - nums[i + 1]) {\n            R[i] = R[i +\
        \ 1] + 1;\n        } else {\n            R[i] = 2;\n        }\n    }\n\n   \
        \ let ans = 0;\n    for (let i = 0; i < n; i++) {\n        if (L[i] > ans) ans\
        \ = L[i];\n    }\n\n    for (let i = 0; i < n; i++) {\n        if (i > 0) ans\
        \ = Math.max(ans, L[i - 1] + 1);\n        if (i < n - 1) ans = Math.max(ans,\
        \ R[i + 1] + 1);\n        if (i >= 1 && i <= n - 2) {\n            const diff\
        \ = nums[i + 1] - nums[i - 1];\n            if (diff % 2 === 0) {\n        \
        \        const d = diff / 2;\n                let curr = 1;\n              \
        \  if (i >= 2 && nums[i - 1] - nums[i - 2] === d) {\n                    curr\
        \ += L[i - 1];\n                } else {\n                    curr += 1;\n \
        \               }\n                if (i <= n - 3 && nums[i + 2] - nums[i +\
        \ 1] === d) {\n                    curr += R[i + 1];\n                } else\
        \ {\n                    curr += 1;\n                }\n                ans\
        \ = Math.max(ans, curr);\n            }\n        }\n    }\n    return ans;\n\
        };"
      php: "class Solution {\n\n    /**\n     * @param Integer[] $nums\n     * @return\
        \ Integer\n     */\n    function longestArithmetic($nums) {\n        $n = count($nums);\n\
        \        if ($n <= 2) return $n;\n\n        $L = array_fill(0, $n, 0);\n   \
        \     $R = array_fill(0, $n, 0);\n\n        $L[0] = 1;\n        $L[1] = 2;\n\
        \        for ($i = 2; $i < $n; $i++) {\n            if ($nums[$i] - $nums[$i\
        \ - 1] == $nums[$i - 1] - $nums[$i - 2]) {\n                $L[$i] = $L[$i -\
        \ 1] + 1;\n            } else {\n                $L[$i] = 2;\n            }\n\
        \        }\n\n        $R[$n - 1] = 1;\n        $R[$n - 2] = 2;\n        for\
        \ ($i = $n - 3; $i >= 0; $i--) {\n            if ($nums[$i + 1] - $nums[$i]\
        \ == $nums[$i + 2] - $nums[$i + 1]) {\n                $R[$i] = $R[$i + 1] +\
        \ 1;\n            } else {\n                $R[$i] = 2;\n            }\n   \
        \     }\n\n        $ans = 0;\n        foreach ($L as $val) {\n            if\
        \ ($val > $ans) $ans = $val;\n        }\n\n        for ($i = 0; $i < $n; $i++)\
        \ {\n            if ($i > 0) $ans = max($ans, $L[$i - 1] + 1);\n           \
        \ if ($i < $n - 1) $ans = max($ans, $R[$i + 1] + 1);\n            if ($i >=\
        \ 1 && $i <= $n - 2) {\n                $diff = $nums[$i + 1] - $nums[$i - 1];\n\
        \                if ($diff % 2 == 0) {\n                    $d = (int)($diff\
        \ / 2);\n                    $curr = 1;\n                    if ($i >= 2 &&\
        \ $nums[$i - 1] - $nums[$i - 2] == $d) {\n                        $curr += $L[$i\
        \ - 1];\n                    } else {\n                        $curr += 1;\n\
        \                    }\n                    if ($i <= $n - 3 && $nums[$i + 2]\
        \ - $nums[$i + 1] == $d) {\n                        $curr += $R[$i + 1];\n \
        \                   } else {\n                        $curr += 1;\n        \
        \            }\n                    $ans = max($ans, $curr);\n             \
        \   }\n            }\n        }\n        return $ans;\n    }\n}"
      swift: "class Solution {\n    func longestArithmetic(_ nums: [Int]) -> Int {\n\
        \        let n = nums.count\n        if n <= 2 { return n }\n\n        var L\
        \ = [Int](repeating: 0, count: n)\n        var R = [Int](repeating: 0, count:\
        \ n)\n\n        L[0] = 1\n        L[1] = 2\n        for i in 2..<n {\n     \
        \       if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2] {\n          \
        \      L[i] = L[i - 1] + 1\n            } else {\n                L[i] = 2\n\
        \            }\n        }\n\n        R[n - 1] = 1\n        R[n - 2] = 2\n  \
        \      for i in stride(from: n - 3, through: 0, by: -1) {\n            if nums[i\
        \ + 1] - nums[i] == nums[i + 2] - nums[i + 1] {\n                R[i] = R[i\
        \ + 1] + 1\n            } else {\n                R[i] = 2\n            }\n\
        \        }\n\n        var ans = 0\n        for i in 0..<n {\n            if\
        \ L[i] > ans { ans = L[i] }\n        }\n\n        for i in 0..<n {\n       \
        \     if i > 0 { ans = max(ans, L[i - 1] + 1) }\n            if i < n - 1 {\
        \ ans = max(ans, R[i + 1] + 1) }\n            if i >= 1 && i <= n - 2 {\n  \
        \              let diff = nums[i + 1] - nums[i - 1]\n                if diff\
        \ % 2 == 0 {\n                    let d = diff / 2\n                    var\
        \ curr = 1\n                    if i >= 2 && nums[i - 1] - nums[i - 2] == d\
        \ {\n                        curr += L[i - 1]\n                    } else {\n\
        \                        curr += 1\n                    }\n                \
        \    if i <= n - 3 && nums[i + 2] - nums[i + 1] == d {\n                   \
        \     curr += R[i + 1]\n                    } else {\n                     \
        \   curr += 1\n                    }\n                    ans = max(ans, curr)\n\
        \                }\n            }\n        }\n        return ans\n    }\n}"
      kotlin: "import kotlin.math.max\n\nclass Solution {\n    fun longestArithmetic(nums:\
        \ IntArray): Int {\n        val n = nums.size\n        if (n <= 2) return n\n\
        \n        val L = IntArray(n)\n        val R = IntArray(n)\n\n        L[0] =\
        \ 1\n        L[1] = 2\n        for (i in 2 until n) {\n            if (nums[i]\
        \ - nums[i - 1] == nums[i - 1] - nums[i - 2]) {\n                L[i] = L[i\
        \ - 1] + 1\n            } else {\n                L[i] = 2\n            }\n\
        \        }\n\n        R[n - 1] = 1\n        R[n - 2] = 2\n        for (i in\
        \ n - 3 downTo 0) {\n            if (nums[i + 1] - nums[i] == nums[i + 2] -\
        \ nums[i + 1]) {\n                R[i] = R[i + 1] + 1\n            } else {\n\
        \                R[i] = 2\n            }\n        }\n\n        var ans = 0\n\
        \        for (v in L) if (v > ans) ans = v\n\n        for (i in 0 until n) {\n\
        \            if (i > 0) {\n                ans = max(ans, L[i - 1] + 1)\n  \
        \          }\n            if (i < n - 1) {\n                ans = max(ans, R[i\
        \ + 1] + 1)\n            }\n            if (i >= 1 && i <= n - 2) {\n      \
        \          val diff = nums[i + 1].toLong() - nums[i - 1].toLong()\n        \
        \        if (diff % 2 == 0L) {\n                    val d = (diff / 2).toInt()\n\
        \                    var curr = 1\n                    if (i >= 2 && nums[i\
        \ - 1] - nums[i - 2] == d) {\n                        curr += L[i - 1]\n   \
        \                 } else {\n                        curr += 1\n            \
        \        }\n                    if (i <= n - 3 && nums[i + 2] - nums[i + 1]\
        \ == d) {\n                        curr += R[i + 1]\n                    } else\
        \ {\n                        curr += 1\n                    }\n            \
        \        ans = max(ans, curr)\n                }\n            }\n        }\n\
        \n        return ans\n    }\n}"
      dart: "import 'dart:math';\n\nclass Solution {\n  int longestArithmetic(List<int>\
        \ nums) {\n    int n = nums.length;\n    if (n <= 2) return n;\n\n    List<int>\
        \ L = List.filled(n, 0);\n    List<int> R = List.filled(n, 0);\n\n    L[0] =\
        \ 1;\n    L[1] = 2;\n    for (int i = 2; i < n; i++) {\n      if (nums[i] -\
        \ nums[i - 1] == nums[i - 1] - nums[i - 2]) {\n        L[i] = L[i - 1] + 1;\n\
        \      } else {\n        L[i] = 2;\n      }\n    }\n\n    R[n - 1] = 1;\n  \
        \  R[n - 2] = 2;\n    for (int i = n - 3; i >= 0; i--) {\n      if (nums[i +\
        \ 1] - nums[i] == nums[i + 2] - nums[i + 1]) {\n        R[i] = R[i + 1] + 1;\n\
        \      } else {\n        R[i] = 2;\n      }\n    }\n\n    int ans = 0;\n   \
        \ for (int v in L) {\n      if (v > ans) ans = v;\n    }\n\n    for (int i =\
        \ 0; i < n; i++) {\n      if (i > 0) {\n        ans = max(ans, L[i - 1] + 1);\n\
        \      }\n      if (i < n - 1) {\n        ans = max(ans, R[i + 1] + 1);\n  \
        \    }\n      if (i >= 1 && i <= n - 2) {\n        int diff = nums[i + 1] -\
        \ nums[i - 1];\n        if (diff % 2 == 0) {\n          int d = diff ~/ 2;\n\
        \          int curr = 1;\n          if (i >= 2 && nums[i - 1] - nums[i - 2]\
        \ == d) {\n            curr += L[i - 1];\n          } else {\n            curr\
        \ += 1;\n          }\n          if (i <= n - 3 && nums[i + 2] - nums[i + 1]\
        \ == d) {\n            curr += R[i + 1];\n          } else {\n            curr\
        \ += 1;\n          }\n          ans = max(ans, curr);\n        }\n      }\n\
        \    }\n\n    return ans;\n  }\n}"
      go: "func longestArithmetic(nums []int) int {\n    n := len(nums)\n    if n <=\
        \ 2 {\n        return n\n    }\n\n    L := make([]int, n)\n    R := make([]int,\
        \ n)\n\n    L[0], L[1] = 1, 2\n    for i := 2; i < n; i++ {\n        if nums[i]-nums[i-1]\
        \ == nums[i-1]-nums[i-2] {\n            L[i] = L[i-1] + 1\n        } else {\n\
        \            L[i] = 2\n        }\n    }\n\n    R[n-1], R[n-2] = 1, 2\n    for\
        \ i := n - 3; i >= 0; i-- {\n        if nums[i+1]-nums[i] == nums[i+2]-nums[i+1]\
        \ {\n            R[i] = R[i+1] + 1\n        } else {\n            R[i] = 2\n\
        \        }\n    }\n\n    ans := 0\n    for _, v := range L {\n        if v >\
        \ ans {\n            ans = v\n        }\n    }\n\n    for i := 0; i < n; i++\
        \ {\n        if i > 0 {\n            if L[i-1]+1 > ans {\n                ans\
        \ = L[i-1] + 1\n            }\n        }\n        if i < n-1 {\n           \
        \ if R[i+1]+1 > ans {\n                ans = R[i+1] + 1\n            }\n   \
        \     }\n        if i >= 1 && i <= n-2 {\n            diff := nums[i+1] - nums[i-1]\n\
        \            if diff%2 == 0 {\n                d := diff / 2\n             \
        \   curr := 1\n                if i >= 2 && nums[i-1]-nums[i-2] == d {\n   \
        \                 curr += L[i-1]\n                } else {\n               \
        \     curr += 1\n                }\n                if i <= n-3 && nums[i+2]-nums[i+1]\
        \ == d {\n                    curr += R[i+1]\n                } else {\n   \
        \                 curr += 1\n                }\n                if curr > ans\
        \ {\n                    ans = curr\n                }\n            }\n    \
        \    }\n    }\n\n    return ans\n}"
      ruby: "# @param {Integer[]} nums\n# @return {Integer}\ndef longest_arithmetic(nums)\n\
        \  n = nums.length\n  return n if n <= 2\n\n  l = Array.new(n, 0)\n  r = Array.new(n,\
        \ 0)\n\n  l[0], l[1] = 1, 2\n  (2...n).each do |i|\n    if nums[i] - nums[i\
        \ - 1] == nums[i - 1] - nums[i - 2]\n      l[i] = l[i - 1] + 1\n    else\n \
        \     l[i] = 2\n    end\n  end\n\n  r[n - 1], r[n - 2] = 1, 2\n  (n - 3).downto(0).each\
        \ do |i|\n    if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]\n      r[i]\
        \ = r[i + 1] + 1\n    else\n      r[i] = 2\n    end\n  end\n\n  ans = l.max\n\
        \  (0...n).each do |i|\n    ans = [ans, l[i - 1] + 1].max if i > 0\n    ans\
        \ = [ans, r[i + 1] + 1].max if i < n - 1\n    if i >= 1 && i <= n - 2\n    \
        \  diff = nums[i + 1] - nums[i - 1]\n      if diff % 2 == 0\n        d = diff\
        \ / 2\n        curr = 1\n        if i >= 2 && nums[i - 1] - nums[i - 2] == d\n\
        \          curr += l[i - 1]\n        else\n          curr += 1\n        end\n\
        \        if i <= n - 3 && nums[i + 2] - nums[i + 1] == d\n          curr +=\
        \ r[i + 1]\n        else\n          curr += 1\n        end\n        ans = [ans,\
        \ curr].max\n      end\n    end\n  end\n\n  ans\nend"
      scala: "object Solution {\n  def longestArithmetic(nums: Array[Int]): Int = {\n\
        \    val n = nums.length\n    if (n <= 2) return n\n\n    val L = new Array[Int](n)\n\
        \    val R = new Array[Int](n)\n\n    L(0) = 1\n    L(1) = 2\n    for (i <-\
        \ 2 until n) {\n      if (nums(i) - nums(i - 1) == nums(i - 1) - nums(i - 2))\
        \ {\n        L(i) = L(i - 1) + 1\n      } else {\n        L(i) = 2\n      }\n\
        \    }\n\n    R(n - 1) = 1\n    R(n - 2) = 2\n    for (i <- n - 3 to 0 by -1)\
        \ {\n      if (nums(i + 1) - nums(i) == nums(i + 2) - nums(i + 1)) {\n     \
        \   R(i) = R(i + 1) + 1\n      } else {\n        R(i) = 2\n      }\n    }\n\n\
        \    var ans = L.max\n\n    for (i <- 0 until n) {\n      if (i > 0) {\n   \
        \     ans = Math.max(ans, L(i - 1) + 1)\n      }\n      if (i < n - 1) {\n \
        \       ans = Math.max(ans, R(i + 1) + 1)\n      }\n      if (i >= 1 && i <=\
        \ n - 2) {\n        val diff = nums(i + 1).toLong - nums(i - 1).toLong\n   \
        \     if (diff % 2 == 0) {\n          val d = (diff / 2).toInt\n          var\
        \ curr = 1\n          if (i >= 2 && nums(i - 1) - nums(i - 2) == d) {\n    \
        \        curr += L(i - 1)\n          } else {\n            curr += 1\n     \
        \     }\n          if (i <= n - 3 && nums(i + 2) - nums(i + 1) == d) {\n   \
        \         curr += R(i + 1)\n          } else {\n            curr += 1\n    \
        \      }\n          ans = Math.max(ans, curr)\n        }\n      }\n    }\n\n\
        \    ans\n  }\n}"
      rust: "impl Solution {\n    pub fn longest_arithmetic(nums: Vec<i32>) -> i32 {\n\
        \        let n = nums.len();\n        if n <= 2 {\n            return n as i32;\n\
        \        }\n\n        let mut l = vec![0; n];\n        let mut r = vec![0; n];\n\
        \n        l[0] = 1;\n        l[1] = 2;\n        for i in 2..n {\n          \
        \  if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2] {\n               \
        \ l[i] = l[i - 1] + 1;\n            } else {\n                l[i] = 2;\n  \
        \          }\n        }\n\n        r[n - 1] = 1;\n        r[n - 2] = 2;\n  \
        \      for i in (0..n - 2).rev() {\n            if nums[i + 1] - nums[i] ==\
        \ nums[i + 2] - nums[i + 1] {\n                r[i] = r[i + 1] + 1;\n      \
        \      } else {\n                r[i] = 2;\n            }\n        }\n\n   \
        \     let mut ans = *l.iter().max().unwrap_or(&0);\n        for i in 0..n {\n\
        \            if i > 0 {\n                ans = ans.max(l[i - 1] + 1);\n    \
        \        }\n            if i < n - 1 {\n                ans = ans.max(r[i +\
        \ 1] + 1);\n            }\n            if i >= 1 && i <= n - 2 {\n         \
        \       let diff = nums[i + 1] - nums[i - 1];\n                if diff % 2 ==\
        \ 0 {\n                    let d = diff / 2;\n                    let mut curr\
        \ = 1;\n                    if i >= 2 && nums[i - 1] - nums[i - 2] == d {\n\
        \                        curr += l[i - 1];\n                    } else {\n \
        \                       curr += 1;\n                    }\n                \
        \    if i <= n - 3 && nums[i + 2] - nums[i + 1] == d {\n                   \
        \     curr += r[i + 1];\n                    } else {\n                    \
        \    curr += 1;\n                    }\n                    ans = ans.max(curr);\n\
        \                }\n            }\n        }\n        ans\n    }\n}"
      racket: "(define/contract (longest-arithmetic nums)\n  (-> (listof exact-integer?)\
        \ exact-integer?)\n  (define n (length nums))\n  (if (<= n 2)\n      n\n   \
        \   (let ([v (list->vector nums)]\n            [L (make-vector n 0)]\n     \
        \       [R (make-vector n 0)])\n        (vector-set! L 0 1)\n        (vector-set!\
        \ L 1 2)\n        (for ([i (in-range 2 n)])\n          (if (= (- (vector-ref\
        \ v i) (vector-ref v (- i 1)))\n                 (- (vector-ref v (- i 1)) (vector-ref\
        \ v (- i 2))))\n              (vector-set! L i (+ (vector-ref L (- i 1)) 1))\n\
        \              (vector-set! L i 2)))\n        (vector-set! R (- n 1) 1)\n  \
        \      (vector-set! R (- n 2) 2)\n        (for ([i (in-range (- n 3) -1 -1)])\n\
        \          (if (= (- (vector-ref v (+ i 1)) (vector-ref v i))\n            \
        \     (- (vector-ref v (+ i 2)) (vector-ref v (+ i 1))))\n              (vector-set!\
        \ R i (+ (vector-ref R (+ i 1)) 1))\n              (vector-set! R i 2)))\n \
        \       (let ([ans (for/fold ([m 0]) ([x (in-vector L)]) (max m x))])\n    \
        \      (for/fold ([ans ans]) ([i (in-range n)])\n            (let* ([ans1 (if\
        \ (> i 0) (max ans (+ (vector-ref L (- i 1)) 1)) ans)]\n                   [ans2\
        \ (if (< i (- n 1)) (max ans1 (+ (vector-ref R (+ i 1)) 1)) ans1)])\n      \
        \        (if (and (>= i 1) (<= i (- n 2)))\n                  (let ([diff (-\
        \ (vector-ref v (+ i 1)) (vector-ref v (- i 1)))])\n                    (if\
        \ (= (remainder diff 2) 0)\n                        (let* ([d (quotient diff\
        \ 2)]\n                               [curr 1]\n                           \
        \    [curr1 (+ curr (if (and (>= i 2) (= (- (vector-ref v (- i 1)) (vector-ref\
        \ v (- i 2))) d))\n                                                 (vector-ref\
        \ L (- i 1))\n                                                 1))]\n      \
        \                         [curr2 (+ curr1 (if (and (<= i (- n 3)) (= (- (vector-ref\
        \ v (+ i 2)) (vector-ref v (+ i 1))) d))\n                                 \
        \                (vector-ref R (+ i 1))\n                                  \
        \               1))])\n                          (max ans2 curr2))\n       \
        \                 ans2))\n                  ans2)))))))"
      erlang: "-spec longest_arithmetic(Nums :: [integer()]) -> integer().\nlongest_arithmetic(Nums)\
        \ ->\n    N = length(Nums),\n    if N =< 2 -> N;\n       true ->\n         \
        \  T = list_to_tuple(Nums),\n           L = compute_l(T, N),\n           R =\
        \ compute_r(T, N),\n           Ans0 = lists:foldl(fun(X, Acc) -> max(X, Acc)\
        \ end, 0, tuple_to_list(L)),\n           find_max(T, L, R, N, 1, Ans0)\n   \
        \ end.\n\ncompute_l(T, N) ->\n    V1 = element(1, T),\n    V2 = element(2, T),\n\
        \    LList = fill_l_list(T, 3, N, [2, 1], 2, V2, V1),\n    list_to_tuple(LList).\n\
        \nfill_l_list(_T, I, N, Acc, _PrevL, _VPrev, _VPrev2) when I > N ->\n    lists:reverse(Acc);\n\
        fill_l_list(T, I, N, Acc, PrevL, VPrev, VPrev2) ->\n    Vi = element(I, T),\n\
        \    NewVal = if (Vi - VPrev) =:= (VPrev - VPrev2) -> PrevL + 1;\n         \
        \       true -> 2\n             end,\n    fill_l_list(T, I + 1, N, [NewVal |\
        \ Acc], NewVal, Vi, VPrev).\n\ncompute_r(T, N) ->\n    VN = element(N, T),\n\
        \    VN_1 = element(N - 1, T),\n    RList = fill_r_list(T, N - 2, N, [2, 1],\
        \ 2, VN_1, VN),\n    list_to_tuple(RList).\n\nfill_r_list(_T, I, _N, Acc, _NextR,\
        \ _VNext, _VNext2) when I < 1 ->\n    Acc;\nfill_r_list(T, I, N, Acc, NextR,\
        \ VNext, VNext2) ->\n    Vi = element(I, T),\n    NewVal = if (VNext - Vi) =:=\
        \ (VNext2 - VNext) -> NextR + 1;\n                true -> 2\n             end,\n\
        \    fill_r_list(T, I - 1, N, [NewVal | Acc], NewVal, Vi, VNext).\n\nfind_max(_T,\
        \ _L, _R, N, I, Ans) when I > N -> Ans;\nfind_max(T, L, R, N, I, Ans) ->\n \
        \   Ans1 = if I > 1 -> max(Ans, element(I - 1, L) + 1);\n              true\
        \ -> Ans\n           end,\n    Ans2 = if I < N -> max(Ans1, element(I + 1, R)\
        \ + 1);\n              true -> Ans1\n           end,\n    Ans3 = if (I >= 2)\
        \ andalso (I =< N - 1) ->\n                    V_next = element(I + 1, T),\n\
        \                    V_prev = element(I - 1, T),\n                    Diff =\
        \ V_next - V_prev,\n                    if Diff rem 2 =:= 0 ->\n           \
        \             D = Diff div 2,\n                        Curr1 = 1,\n        \
        \                Curr2 = Curr1 + if (I >= 3) andalso (element(I - 1, T) - element(I\
        \ - 2, T) =:= D) -> element(I - 1, L); true -> 1 end,\n                    \
        \    Curr3 = Curr2 + if (I =< N - 2) andalso (element(I + 2, T) - element(I\
        \ + 1, T) =:= D) -> element(I + 1, R); true -> 1 end,\n                    \
        \    max(Ans2, Curr3);\n                       true -> Ans2\n              \
        \      end;\n                  true -> Ans2\n               end,\n    find_max(T,\
        \ L, R, N, I + 1, Ans3)."
      elixir: "defmodule Solution do\n  @spec longest_arithmetic(nums :: [integer])\
        \ :: integer\n  def longest_arithmetic(nums) do\n    n = length(nums)\n    if\
        \ n <= 2 do\n      n\n    else\n      t = List.to_tuple(nums)\n      l = compute_l(t,\
        \ n)\n      r = compute_r(t, n)\n\n      ans0 = Enum.max(Tuple.to_list(l))\n\
        \      find_max(t, l, r, n, 0, ans0)\n    end\n  end\n\n  defp compute_l(t,\
        \ n) do\n    l_list = fill_l_list(t, 2, n, [2, 1], 2, elem(t, 1), elem(t, 0))\n\
        \    List.to_tuple(l_list)\n  end\n\n  defp fill_l_list(_t, i, n, acc, _prev_l,\
        \ _v_prev, _v_prev2) when i >= n, do: Enum.reverse(acc)\n  defp fill_l_list(t,\
        \ i, n, acc, prev_l, v_prev, v_prev2) do\n    v_i = elem(t, i)\n    new_val\
        \ = if v_i - v_prev == v_prev - v_prev2, do: prev_l + 1, else: 2\n    fill_l_list(t,\
        \ i + 1, n, [new_val | acc], new_val, v_i, v_prev)\n  end\n\n  defp compute_r(t,\
        \ n) do\n    r_list = fill_r_list(t, n - 3, n, [2, 1], 2, elem(t, n - 2), elem(t,\
        \ n - 1))\n    List.to_tuple(r_list)\n  end\n\n  defp fill_r_list(_t, i, _n,\
        \ acc, _next_r, _v_next, _v_next2) when i < 0, do: acc\n  defp fill_r_list(t,\
        \ i, n, acc, next_r, v_next, v_next2) do\n    v_i = elem(t, i)\n    new_val\
        \ = if v_next - v_i == v_next2 - v_next, do: next_r + 1, else: 2\n    fill_r_list(t,\
        \ i - 1, n, [new_val | acc], new_val, v_i, v_next)\n  end\n\n  defp find_max(_t,\
        \ _l, _r, n, i, ans) when i >= n, do: ans\n  defp find_max(t, l, r, n, i, ans)\
        \ do\n    ans = if i > 0, do: max(ans, elem(l, i-1) + 1), else: ans\n    ans\
        \ = if i < n-1, do: max(ans, elem(r, i+1) + 1), else: ans\n    ans = if i >=\
        \ 1 and i <= n-2 do\n      diff = elem(t, i+1) - elem(t, i-1)\n      if rem(diff,\
        \ 2) == 0 do\n        d = div(diff, 2)\n        curr = 1\n        curr = curr\
        \ + (if i >= 2 and elem(t, i-1) - elem(t, i-2) == d, do: elem(l, i-1), else:\
        \ 1)\n        curr = curr + (if i <= n-3 and elem(t, i+2) - elem(t, i+1) ==\
        \ d, do: elem(r, i+1), else: 1)\n        max(ans, curr)\n      else\n      \
        \  ans\n      end\n    else\n      ans\n    end\n    find_max(t, l, r, n, i+1,\
        \ ans)\n  end\nend"
    approach: 'The algorithm employs dynamic programming to find the maximum length
      of an arithmetic subarray by considering all possible single-element replacements.
      We first precalculate two arrays: $L[i]$, the length of the longest arithmetic
      subarray ending at index $i$, and $R[i]$, the length of the longest arithmetic
      subarray starting at index $i$. These are computed in linear time by comparing
      current differences with previous ones. For instance, if $nums[i] - nums[i-1]
      == nums[i-1] - nums[i-2]$, then $L[i] = L[i-1] + 1$; otherwise, it resets to 2
      (the minimal length of a sequence including $i-1$ and $i$).


      To find the maximum length after at most one replacement, we iterate through every
      index $i$ as the candidate for change. We consider three cases for each $i$: extending
      the arithmetic sequence from the left ($L[i-1]+1$), extending the arithmetic sequence
      from the right ($R[i+1]+1$), or acting as a ''bridge'' between $nums[i-1]$ and
      $nums[i+1]$. The bridging case is possible if $nums[i+1] - nums[i-1]$ is even,
      allowing us to set $nums[i]$ to the midpoint value. If this midpoint difference
      $d$ matches the differences of the sequences ending at $i-1$ and starting at $i+1$,
      we can merge them into a single long arithmetic subarray of length $L[i-1] + 1
      + R[i+1]$. By taking the maximum result across all these cases and the original
      sequences, we determine the final answer.'
    time_complexity: O(n) where n is the length of the input array. The algorithm performs
      a constant number of linear scans over the array to precalculate the L and R arrays
      and to iterate through possible replacement indices.
    space_complexity: O(n) for the two auxiliary arrays L and R, which store the lengths
      of the longest arithmetic subarrays ending at and starting from each index.
    elapsed_time: 265.57574224472046
    model: gemini-3-flash-preview
    generated_at: 2026-12-17 04:09:43 UTC
---

## Problem #3872: Longest Arithmetic Sequence After Changing At Most One Element

**Difficulty:** Medium

**Topics:** Array, Enumeration

## Problem Description

<p>You are given an integer array <code>nums</code>.</p>

<p>A <span data-keyword="subarray">subarray</span> is <strong>arithmetic</strong> if the difference between consecutive elements in the subarray is constant.</p>

<p>You can replace <strong>at most one</strong> element in <code>nums</code> with any <strong>integer</strong>. Then, you select an arithmetic subarray from <code>nums</code>.</p>

<p>Return an integer denoting the <strong>maximum</strong> length of the arithmetic subarray you can select.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [9,7,5,10,1]</span></p>

<p><strong>Output:</strong> <span class="example-io">5</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li>Replace <code>nums[3] = 10</code> with 3. The array becomes <code>[9, 7, 5, 3, 1]</code>.</li>
	<li>Select the subarray <code>[<u><strong>9, 7, 5, 3, 1</strong></u>]</code>, which is arithmetic because consecutive elements have a common difference of -2.</li>
</ul>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [1,2,6,7]</span></p>

<p><strong>Output:</strong> <span class="example-io">3</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li>Replace <code>nums[0] = 1</code> with -2. The array becomes <code>[-2, 2, 6, 7]</code>.</li>
	<li>Select the subarray <code>[<u><strong>-2, 2, 6</strong></u>, 7]</code>, which is arithmetic because consecutive elements have a common difference of 4.</li>
</ul>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>4 &lt;= nums.length &lt;= 10<sup>5</sup></code></li>
	<li><code>1 &lt;= nums[i] &lt;= 10<sup>5</sup></code></li>
</ul>


## Hints

1. Precompute `L[i]` = length of longest arithmetic subarray ending at `i` using fixed differences.

2. Precompute `R[i]` = length of longest arithmetic subarray starting at `i`.

3. For each index `i` as the replaced element, check if neighbors allow a common difference `d = (nums[i+1] - nums[i-1]) / 2` and combine `L[i-1]` and `R[i+1]`.

4. Also consider extending only left or only right, and take the maximum over all positions.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The algorithm employs dynamic programming to find the maximum length of an arithmetic subarray by considering all possible single-element replacements. We first precalculate two arrays: $L[i]$, the length of the longest arithmetic subarray ending at index $i$, and $R[i]$, the length of the longest arithmetic subarray starting at index $i$. These are computed in linear time by comparing current differences with previous ones. For instance, if $nums[i] - nums[i-1] == nums[i-1] - nums[i-2]$, then $L[i] = L[i-1] + 1$; otherwise, it resets to 2 (the minimal length of a sequence including $i-1$ and $i$).

To find the maximum length after at most one replacement, we iterate through every index $i$ as the candidate for change. We consider three cases for each $i$: extending the arithmetic sequence from the left ($L[i-1]+1$), extending the arithmetic sequence from the right ($R[i+1]+1$), or acting as a 'bridge' between $nums[i-1]$ and $nums[i+1]$. The bridging case is possible if $nums[i+1] - nums[i-1]$ is even, allowing us to set $nums[i]$ to the midpoint value. If this midpoint difference $d$ matches the differences of the sequences ending at $i-1$ and starting at $i+1$, we can merge them into a single long arithmetic subarray of length $L[i-1] + 1 + R[i+1]$. By taking the maximum result across all these cases and the original sequences, we determine the final answer.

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
    int longestArithmetic(vector<int>& nums) {
        int n = nums.size();
        if (n <= 2) return n;

        vector<int> L(n), R(n);
        L[0] = 1;
        L[1] = 2;
        for (int i = 2; i < n; ++i) {
            if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2])
                L[i] = L[i - 1] + 1;
            else
                L[i] = 2;
        }

        R[n - 1] = 1;
        R[n - 2] = 2;
        for (int i = n - 3; i >= 0; --i) {
            if (nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1])
                R[i] = R[i + 1] + 1;
            else
                R[i] = 2;
        }

        int ans = 0;
        for (int i = 0; i < n; ++i) ans = max(ans, L[i]);

        for (int i = 0; i < n; ++i) {
            if (i > 0) ans = max(ans, L[i - 1] + 1);
            if (i < n - 1) ans = max(ans, R[i + 1] + 1);
            if (i >= 1 && i <= n - 2) {
                if ((nums[i + 1] - nums[i - 1]) % 2 == 0) {
                    int d = (nums[i + 1] - nums[i - 1]) / 2;
                    int curr = 1;
                    if (i >= 2 && nums[i - 1] - nums[i - 2] == d) curr += L[i - 1];
                    else curr += 1;
                    if (i <= n - 3 && nums[i + 2] - nums[i + 1] == d) curr += R[i + 1];
                    else curr += 1;
                    ans = max(ans, curr);
                }
            }
        }

        return ans;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public int longestArithmetic(int[] nums) {
        int n = nums.length;
        if (n <= 2) return n;

        int[] L = new int[n];
        int[] R = new int[n];

        L[0] = 1;
        L[1] = 2;
        for (int i = 2; i < n; i++) {
            if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]) {
                L[i] = L[i - 1] + 1;
            } else {
                L[i] = 2;
            }
        }

        R[n - 1] = 1;
        R[n - 2] = 2;
        for (int i = n - 3; i >= 0; i--) {
            if (nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]) {
                R[i] = R[i + 1] + 1;
            } else {
                R[i] = 2;
            }
        }

        int ans = 0;
        for (int i = 0; i < n; i++) ans = Math.max(ans, L[i]);

        for (int i = 0; i < n; i++) {
            if (i > 0) ans = Math.max(ans, L[i - 1] + 1);
            if (i < n - 1) ans = Math.max(ans, R[i + 1] + 1);
            if (i >= 1 && i <= n - 2) {
                if ((nums[i + 1] - nums[i - 1]) % 2 == 0) {
                    int d = (nums[i + 1] - nums[i - 1]) / 2;
                    int curr = 1;
                    if (i >= 2 && nums[i - 1] - nums[i - 2] == d) {
                        curr += L[i - 1];
                    } else {
                        curr += 1;
                    }
                    if (i <= n - 3 && nums[i + 2] - nums[i + 1] == d) {
                        curr += R[i + 1];
                    } else {
                        curr += 1;
                    }
                    ans = Math.max(ans, curr);
                }
            }
        }

        return ans;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 2:
            return n

        L = [0] * n
        R = [0] * n

        L[0], L[1] = 1, 2
        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                L[i] = L[i-1] + 1
            else:
                L[i] = 2

        R[n-1], R[n-2] = 1, 2
        for i in range(n-3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                R[i] = R[i+1] + 1
            else:
                R[i] = 2

        ans = max(L)
        for i in range(n):
            if i > 0:
                ans = max(ans, L[i-1] + 1)
            if i < n - 1:
                ans = max(ans, R[i+1] + 1)
            if 1 <= i <= n - 2:
                if (nums[i+1] - nums[i-1]) % 2 == 0:
                    d = (nums[i+1] - nums[i-1]) // 2
                    curr = 1
                    if i >= 2 and nums[i-1] - nums[i-2] == d:
                        curr += L[i-1]
                    else:
                        curr += 1
                    if i <= n - 3 and nums[i+2] - nums[i+1] == d:
                        curr += R[i+1]
                    else:
                        curr += 1
                    ans = max(ans, curr)
        return ans
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        L = [0] * n
        R = [0] * n

        L[0], L[1] = 1, 2
        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                L[i] = L[i-1] + 1
            else:
                L[i] = 2

        R[n-1], R[n-2] = 1, 2
        for i in range(n-3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                R[i] = R[i+1] + 1
            else:
                R[i] = 2

        ans = max(L)
        for i in range(n):
            if i > 0:
                ans = max(ans, L[i-1] + 1)
            if i < n - 1:
                ans = max(ans, R[i+1] + 1)
            if 1 <= i <= n - 2:
                diff = nums[i+1] - nums[i-1]
                if diff % 2 == 0:
                    d = diff // 2
                    curr = 1
                    if i >= 2 and nums[i-1] - nums[i-2] == d:
                        curr += L[i-1]
                    else:
                        curr += 1
                    if i <= n - 3 and nums[i+2] - nums[i+1] == d:
                        curr += R[i+1]
                    else:
                        curr += 1
                    ans = max(ans, curr)
        return ans
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
int longestArithmetic(int* nums, int numsSize) {
    if (numsSize <= 2) return numsSize;

    int* L = (int*)malloc(numsSize * sizeof(int));
    int* R = (int*)malloc(numsSize * sizeof(int));

    L[0] = 1;
    L[1] = 2;
    for (int i = 2; i < numsSize; i++) {
        if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2])
            L[i] = L[i - 1] + 1;
        else
            L[i] = 2;
    }

    R[numsSize - 1] = 1;
    R[numsSize - 2] = 2;
    for (int i = numsSize - 3; i >= 0; i--) {
        if (nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1])
            R[i] = R[i + 1] + 1;
        else
            R[i] = 2;
    }

    int ans = 0;
    for (int i = 0; i < numsSize; i++) if (L[i] > ans) ans = L[i];

    for (int i = 0; i < numsSize; i++) {
        if (i > 0) if (L[i - 1] + 1 > ans) ans = L[i - 1] + 1;
        if (i < numsSize - 1) if (R[i + 1] + 1 > ans) ans = R[i + 1] + 1;
        if (i >= 1 && i <= numsSize - 2) {
            if ((nums[i + 1] - nums[i - 1]) % 2 == 0) {
                int d = (nums[i + 1] - nums[i - 1]) / 2;
                int curr = 1;
                if (i >= 2 && nums[i - 1] - nums[i - 2] == d) curr += L[i - 1];
                else curr += 1;
                if (i <= numsSize - 3 && nums[i + 2] - nums[i + 1] == d) curr += R[i + 1];
                else curr += 1;
                if (curr > ans) ans = curr;
            }
        }
    }

    free(L);
    free(R);
    return ans;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public int LongestArithmetic(int[] nums) {
        int n = nums.Length;
        if (n <= 2) return n;

        int[] L = new int[n];
        int[] R = new int[n];

        L[0] = 1;
        L[1] = 2;
        for (int i = 2; i < n; i++) {
            if ((long)nums[i] - nums[i - 1] == (long)nums[i - 1] - nums[i - 2]) {
                L[i] = L[i - 1] + 1;
            } else {
                L[i] = 2;
            }
        }

        R[n - 1] = 1;
        R[n - 2] = 2;
        for (int i = n - 3; i >= 0; i--) {
            if ((long)nums[i + 1] - nums[i] == (long)nums[i + 2] - nums[i + 1]) {
                R[i] = R[i + 1] + 1;
            } else {
                R[i] = 2;
            }
        }

        int ans = 0;
        for (int i = 0; i < n; i++) {
            if (L[i] > ans) ans = L[i];
        }

        for (int i = 0; i < n; i++) {
            if (i > 0) ans = Math.Max(ans, L[i - 1] + 1);
            if (i < n - 1) ans = Math.Max(ans, R[i + 1] + 1);
            if (i >= 1 && i <= n - 2) {
                long diff = (long)nums[i + 1] - nums[i - 1];
                if (diff % 2 == 0) {
                    long d = diff / 2;
                    int curr = 1;
                    if (i >= 2 && (long)nums[i - 1] - nums[i - 2] == d) {
                        curr += L[i - 1];
                    } else {
                        curr += 1;
                    }
                    if (i <= n - 3 && (long)nums[i + 2] - nums[i + 1] == d) {
                        curr += R[i + 1];
                    } else {
                        curr += 1;
                    }
                    ans = Math.Max(ans, curr);
                }
            }
        }
        return ans;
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
var longestArithmetic = function(nums) {
    const n = nums.length;
    if (n <= 2) return n;

    const L = new Array(n).fill(0);
    const R = new Array(n).fill(0);

    L[0] = 1;
    L[1] = 2;
    for (let i = 2; i < n; i++) {
        if (nums[i] - nums[i - 1] === nums[i - 1] - nums[i - 2]) {
            L[i] = L[i - 1] + 1;
        } else {
            L[i] = 2;
        }
    }

    R[n - 1] = 1;
    R[n - 2] = 2;
    for (let i = n - 3; i >= 0; i--) {
        if (nums[i + 1] - nums[i] === nums[i + 2] - nums[i + 1]) {
            R[i] = R[i + 1] + 1;
        } else {
            R[i] = 2;
        }
    }

    let ans = 0;
    for (let i = 0; i < n; i++) {
        if (L[i] > ans) ans = L[i];
    }

    for (let i = 0; i < n; i++) {
        if (i > 0) ans = Math.max(ans, L[i - 1] + 1);
        if (i < n - 1) ans = Math.max(ans, R[i + 1] + 1);
        if (i >= 1 && i <= n - 2) {
            let diff = nums[i + 1] - nums[i - 1];
            if (diff % 2 === 0) {
                let d = diff / 2;
                let curr = 1;
                if (i >= 2 && nums[i - 1] - nums[i - 2] === d) {
                    curr += L[i - 1];
                } else {
                    curr += 1;
                }
                if (i <= n - 3 && nums[i + 2] - nums[i + 1] === d) {
                    curr += R[i + 1];
                } else {
                    curr += 1;
                }
                ans = Math.max(ans, curr);
            }
        }
    }
    return ans;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function longestArithmetic(nums: number[]): number {
    const n = nums.length;
    if (n <= 2) return n;

    const L: number[] = new Array(n).fill(0);
    const R: number[] = new Array(n).fill(0);

    L[0] = 1;
    L[1] = 2;
    for (let i = 2; i < n; i++) {
        if (nums[i] - nums[i - 1] === nums[i - 1] - nums[i - 2]) {
            L[i] = L[i - 1] + 1;
        } else {
            L[i] = 2;
        }
    }

    R[n - 1] = 1;
    R[n - 2] = 2;
    for (let i = n - 3; i >= 0; i--) {
        if (nums[i + 1] - nums[i] === nums[i + 2] - nums[i + 1]) {
            R[i] = R[i + 1] + 1;
        } else {
            R[i] = 2;
        }
    }

    let ans = 0;
    for (let i = 0; i < n; i++) {
        if (L[i] > ans) ans = L[i];
    }

    for (let i = 0; i < n; i++) {
        if (i > 0) ans = Math.max(ans, L[i - 1] + 1);
        if (i < n - 1) ans = Math.max(ans, R[i + 1] + 1);
        if (i >= 1 && i <= n - 2) {
            const diff = nums[i + 1] - nums[i - 1];
            if (diff % 2 === 0) {
                const d = diff / 2;
                let curr = 1;
                if (i >= 2 && nums[i - 1] - nums[i - 2] === d) {
                    curr += L[i - 1];
                } else {
                    curr += 1;
                }
                if (i <= n - 3 && nums[i + 2] - nums[i + 1] === d) {
                    curr += R[i + 1];
                } else {
                    curr += 1;
                }
                ans = Math.max(ans, curr);
            }
        }
    }
    return ans;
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
    function longestArithmetic($nums) {
        $n = count($nums);
        if ($n <= 2) return $n;

        $L = array_fill(0, $n, 0);
        $R = array_fill(0, $n, 0);

        $L[0] = 1;
        $L[1] = 2;
        for ($i = 2; $i < $n; $i++) {
            if ($nums[$i] - $nums[$i - 1] == $nums[$i - 1] - $nums[$i - 2]) {
                $L[$i] = $L[$i - 1] + 1;
            } else {
                $L[$i] = 2;
            }
        }

        $R[$n - 1] = 1;
        $R[$n - 2] = 2;
        for ($i = $n - 3; $i >= 0; $i--) {
            if ($nums[$i + 1] - $nums[$i] == $nums[$i + 2] - $nums[$i + 1]) {
                $R[$i] = $R[$i + 1] + 1;
            } else {
                $R[$i] = 2;
            }
        }

        $ans = 0;
        foreach ($L as $val) {
            if ($val > $ans) $ans = $val;
        }

        for ($i = 0; $i < $n; $i++) {
            if ($i > 0) $ans = max($ans, $L[$i - 1] + 1);
            if ($i < $n - 1) $ans = max($ans, $R[$i + 1] + 1);
            if ($i >= 1 && $i <= $n - 2) {
                $diff = $nums[$i + 1] - $nums[$i - 1];
                if ($diff % 2 == 0) {
                    $d = (int)($diff / 2);
                    $curr = 1;
                    if ($i >= 2 && $nums[$i - 1] - $nums[$i - 2] == $d) {
                        $curr += $L[$i - 1];
                    } else {
                        $curr += 1;
                    }
                    if ($i <= $n - 3 && $nums[$i + 2] - $nums[$i + 1] == $d) {
                        $curr += $R[$i + 1];
                    } else {
                        $curr += 1;
                    }
                    $ans = max($ans, $curr);
                }
            }
        }
        return $ans;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func longestArithmetic(_ nums: [Int]) -> Int {
        let n = nums.count
        if n <= 2 { return n }

        var L = [Int](repeating: 0, count: n)
        var R = [Int](repeating: 0, count: n)

        L[0] = 1
        L[1] = 2
        for i in 2..<n {
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2] {
                L[i] = L[i - 1] + 1
            } else {
                L[i] = 2
            }
        }

        R[n - 1] = 1
        R[n - 2] = 2
        for i in stride(from: n - 3, through: 0, by: -1) {
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1] {
                R[i] = R[i + 1] + 1
            } else {
                R[i] = 2
            }
        }

        var ans = 0
        for i in 0..<n {
            if L[i] > ans { ans = L[i] }
        }

        for i in 0..<n {
            if i > 0 { ans = max(ans, L[i - 1] + 1) }
            if i < n - 1 { ans = max(ans, R[i + 1] + 1) }
            if i >= 1 && i <= n - 2 {
                let diff = nums[i + 1] - nums[i - 1]
                if diff % 2 == 0 {
                    let d = diff / 2
                    var curr = 1
                    if i >= 2 && nums[i - 1] - nums[i - 2] == d {
                        curr += L[i - 1]
                    } else {
                        curr += 1
                    }
                    if i <= n - 3 && nums[i + 2] - nums[i + 1] == d {
                        curr += R[i + 1]
                    } else {
                        curr += 1
                    }
                    ans = max(ans, curr)
                }
            }
        }
        return ans
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
import kotlin.math.max

class Solution {
    fun longestArithmetic(nums: IntArray): Int {
        val n = nums.size
        if (n <= 2) return n

        val L = IntArray(n)
        val R = IntArray(n)

        L[0] = 1
        L[1] = 2
        for (i in 2 until n) {
            if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]) {
                L[i] = L[i - 1] + 1
            } else {
                L[i] = 2
            }
        }

        R[n - 1] = 1
        R[n - 2] = 2
        for (i in n - 3 downTo 0) {
            if (nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]) {
                R[i] = R[i + 1] + 1
            } else {
                R[i] = 2
            }
        }

        var ans = 0
        for (v in L) if (v > ans) ans = v

        for (i in 0 until n) {
            if (i > 0) {
                ans = max(ans, L[i - 1] + 1)
            }
            if (i < n - 1) {
                ans = max(ans, R[i + 1] + 1)
            }
            if (i >= 1 && i <= n - 2) {
                val diff = nums[i + 1].toLong() - nums[i - 1].toLong()
                if (diff % 2 == 0L) {
                    val d = (diff / 2).toInt()
                    var curr = 1
                    if (i >= 2 && nums[i - 1] - nums[i - 2] == d) {
                        curr += L[i - 1]
                    } else {
                        curr += 1
                    }
                    if (i <= n - 3 && nums[i + 2] - nums[i + 1] == d) {
                        curr += R[i + 1]
                    } else {
                        curr += 1
                    }
                    ans = max(ans, curr)
                }
            }
        }

        return ans
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
import 'dart:math';

class Solution {
  int longestArithmetic(List<int> nums) {
    int n = nums.length;
    if (n <= 2) return n;

    List<int> L = List.filled(n, 0);
    List<int> R = List.filled(n, 0);

    L[0] = 1;
    L[1] = 2;
    for (int i = 2; i < n; i++) {
      if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]) {
        L[i] = L[i - 1] + 1;
      } else {
        L[i] = 2;
      }
    }

    R[n - 1] = 1;
    R[n - 2] = 2;
    for (int i = n - 3; i >= 0; i--) {
      if (nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]) {
        R[i] = R[i + 1] + 1;
      } else {
        R[i] = 2;
      }
    }

    int ans = 0;
    for (int v in L) {
      if (v > ans) ans = v;
    }

    for (int i = 0; i < n; i++) {
      if (i > 0) {
        ans = max(ans, L[i - 1] + 1);
      }
      if (i < n - 1) {
        ans = max(ans, R[i + 1] + 1);
      }
      if (i >= 1 && i <= n - 2) {
        int diff = nums[i + 1] - nums[i - 1];
        if (diff % 2 == 0) {
          int d = diff ~/ 2;
          int curr = 1;
          if (i >= 2 && nums[i - 1] - nums[i - 2] == d) {
            curr += L[i - 1];
          } else {
            curr += 1;
          }
          if (i <= n - 3 && nums[i + 2] - nums[i + 1] == d) {
            curr += R[i + 1];
          } else {
            curr += 1;
          }
          ans = max(ans, curr);
        }
      }
    }

    return ans;
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func longestArithmetic(nums []int) int {
    n := len(nums)
    if n <= 2 {
        return n
    }

    L := make([]int, n)
    R := make([]int, n)

    L[0], L[1] = 1, 2
    for i := 2; i < n; i++ {
        if nums[i]-nums[i-1] == nums[i-1]-nums[i-2] {
            L[i] = L[i-1] + 1
        } else {
            L[i] = 2
        }
    }

    R[n-1], R[n-2] = 1, 2
    for i := n - 3; i >= 0; i-- {
        if nums[i+1]-nums[i] == nums[i+2]-nums[i+1] {
            R[i] = R[i+1] + 1
        } else {
            R[i] = 2
        }
    }

    ans := 0
    for _, v := range L {
        if v > ans {
            ans = v
        }
    }

    for i := 0; i < n; i++ {
        if i > 0 {
            if L[i-1]+1 > ans {
                ans = L[i-1] + 1
            }
        }
        if i < n-1 {
            if R[i+1]+1 > ans {
                ans = R[i+1] + 1
            }
        }
        if i >= 1 && i <= n-2 {
            diff := nums[i+1] - nums[i-1]
            if diff%2 == 0 {
                d := diff / 2
                curr := 1
                if i >= 2 && nums[i-1]-nums[i-2] == d {
                    curr += L[i-1]
                } else {
                    curr += 1
                }
                if i <= n-3 && nums[i+2]-nums[i+1] == d {
                    curr += R[i+1]
                } else {
                    curr += 1
                }
                if curr > ans {
                    ans = curr
                }
            }
        }
    }

    return ans
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer[]} nums
# @return {Integer}
def longest_arithmetic(nums)
  n = nums.length
  return n if n <= 2

  l = Array.new(n, 0)
  r = Array.new(n, 0)

  l[0], l[1] = 1, 2
  (2...n).each do |i|
    if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]
      l[i] = l[i - 1] + 1
    else
      l[i] = 2
    end
  end

  r[n - 1], r[n - 2] = 1, 2
  (n - 3).downto(0).each do |i|
    if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]
      r[i] = r[i + 1] + 1
    else
      r[i] = 2
    end
  end

  ans = l.max
  (0...n).each do |i|
    ans = [ans, l[i - 1] + 1].max if i > 0
    ans = [ans, r[i + 1] + 1].max if i < n - 1
    if i >= 1 && i <= n - 2
      diff = nums[i + 1] - nums[i - 1]
      if diff % 2 == 0
        d = diff / 2
        curr = 1
        if i >= 2 && nums[i - 1] - nums[i - 2] == d
          curr += l[i - 1]
        else
          curr += 1
        end
        if i <= n - 3 && nums[i + 2] - nums[i + 1] == d
          curr += r[i + 1]
        else
          curr += 1
        end
        ans = [ans, curr].max
      end
    end
  end

  ans
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
  def longestArithmetic(nums: Array[Int]): Int = {
    val n = nums.length
    if (n <= 2) return n

    val L = new Array[Int](n)
    val R = new Array[Int](n)

    L(0) = 1
    L(1) = 2
    for (i <- 2 until n) {
      if (nums(i) - nums(i - 1) == nums(i - 1) - nums(i - 2)) {
        L(i) = L(i - 1) + 1
      } else {
        L(i) = 2
      }
    }

    R(n - 1) = 1
    R(n - 2) = 2
    for (i <- n - 3 to 0 by -1) {
      if (nums(i + 1) - nums(i) == nums(i + 2) - nums(i + 1)) {
        R(i) = R(i + 1) + 1
      } else {
        R(i) = 2
      }
    }

    var ans = L.max

    for (i <- 0 until n) {
      if (i > 0) {
        ans = Math.max(ans, L(i - 1) + 1)
      }
      if (i < n - 1) {
        ans = Math.max(ans, R(i + 1) + 1)
      }
      if (i >= 1 && i <= n - 2) {
        val diff = nums(i + 1).toLong - nums(i - 1).toLong
        if (diff % 2 == 0) {
          val d = (diff / 2).toInt
          var curr = 1
          if (i >= 2 && nums(i - 1) - nums(i - 2) == d) {
            curr += L(i - 1)
          } else {
            curr += 1
          }
          if (i <= n - 3 && nums(i + 2) - nums(i + 1) == d) {
            curr += R(i + 1)
          } else {
            curr += 1
          }
          ans = Math.max(ans, curr)
        }
      }
    }

    ans
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn longest_arithmetic(nums: Vec<i32>) -> i32 {
        let n = nums.len();
        if n <= 2 {
            return n as i32;
        }

        let mut l = vec![0; n];
        let mut r = vec![0; n];

        l[0] = 1;
        l[1] = 2;
        for i in 2..n {
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2] {
                l[i] = l[i - 1] + 1;
            } else {
                l[i] = 2;
            }
        }

        r[n - 1] = 1;
        r[n - 2] = 2;
        for i in (0..n - 2).rev() {
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1] {
                r[i] = r[i + 1] + 1;
            } else {
                r[i] = 2;
            }
        }

        let mut ans = *l.iter().max().unwrap_or(&0);
        for i in 0..n {
            if i > 0 {
                ans = ans.max(l[i - 1] + 1);
            }
            if i < n - 1 {
                ans = ans.max(r[i + 1] + 1);
            }
            if i >= 1 && i <= n - 2 {
                let diff = nums[i + 1] - nums[i - 1];
                if diff % 2 == 0 {
                    let d = diff / 2;
                    let mut curr = 1;
                    if i >= 2 && nums[i - 1] - nums[i - 2] == d {
                        curr += l[i - 1];
                    } else {
                        curr += 1;
                    }
                    if i <= n - 3 && nums[i + 2] - nums[i + 1] == d {
                        curr += r[i + 1];
                    } else {
                        curr += 1;
                    }
                    ans = ans.max(curr);
                }
            }
        }
        ans
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (longest-arithmetic nums)
  (-> (listof exact-integer?) exact-integer?)
  (define n (length nums))
  (if (<= n 2)
      n
      (let ([v (list->vector nums)]
            [L (make-vector n 0)]
            [R (make-vector n 0)])
        (vector-set! L 0 1)
        (vector-set! L 1 2)
        (for ([i (in-range 2 n)])
          (if (= (- (vector-ref v i) (vector-ref v (- i 1)))
                 (- (vector-ref v (- i 1)) (vector-ref v (- i 2))))
              (vector-set! L i (+ (vector-ref L (- i 1)) 1))
              (vector-set! L i 2)))
        (vector-set! R (- n 1) 1)
        (vector-set! R (- n 2) 2)
        (for ([i (in-range (- n 3) -1 -1)])
          (if (= (- (vector-ref v (+ i 1)) (vector-ref v i))
                 (- (vector-ref v (+ i 2)) (vector-ref v (+ i 1))))
              (vector-set! R i (+ (vector-ref R (+ i 1)) 1))
              (vector-set! R i 2)))
        (let ([ans (for/fold ([m 0]) ([x (in-vector L)]) (max m x))])
          (for/fold ([ans ans]) ([i (in-range n)])
            (let* ([ans1 (if (> i 0) (max ans (+ (vector-ref L (- i 1)) 1)) ans)]
                   [ans2 (if (< i (- n 1)) (max ans1 (+ (vector-ref R (+ i 1)) 1)) ans1)])
              (if (and (>= i 1) (<= i (- n 2)))
                  (let ([diff (- (vector-ref v (+ i 1)) (vector-ref v (- i 1)))])
                    (if (= (remainder diff 2) 0)
                        (let* ([d (quotient diff 2)]
                               [curr 1]
                               [curr1 (+ curr (if (and (>= i 2) (= (- (vector-ref v (- i 1)) (vector-ref v (- i 2))) d))
                                                 (vector-ref L (- i 1))
                                                 1))]
                               [curr2 (+ curr1 (if (and (<= i (- n 3)) (= (- (vector-ref v (+ i 2)) (vector-ref v (+ i 1))) d))
                                                 (vector-ref R (+ i 1))
                                                 1))])
                          (max ans2 curr2))
                        ans2))
                  ans2)))))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec longest_arithmetic(Nums :: [integer()]) -> integer().
longest_arithmetic(Nums) ->
    N = length(Nums),
    if N =< 2 -> N;
       true ->
           T = list_to_tuple(Nums),
           L = compute_l(T, N),
           R = compute_r(T, N),
           Ans0 = lists:foldl(fun(X, Acc) -> max(X, Acc) end, 0, tuple_to_list(L)),
           find_max(T, L, R, N, 1, Ans0)
    end.

compute_l(T, N) ->
    V1 = element(1, T),
    V2 = element(2, T),
    LList = fill_l_list(T, 3, N, [2, 1], 2, V2, V1),
    list_to_tuple(LList).

fill_l_list(_T, I, N, Acc, _PrevL, _VPrev, _VPrev2) when I > N ->
    lists:reverse(Acc);
fill_l_list(T, I, N, Acc, PrevL, VPrev, VPrev2) ->
    Vi = element(I, T),
    NewVal = if (Vi - VPrev) =:= (VPrev - VPrev2) -> PrevL + 1;
                true -> 2
             end,
    fill_l_list(T, I + 1, N, [NewVal | Acc], NewVal, Vi, VPrev).

compute_r(T, N) ->
    VN = element(N, T),
    VN_1 = element(N - 1, T),
    RList = fill_r_list(T, N - 2, N, [2, 1], 2, VN_1, VN),
    list_to_tuple(RList).

fill_r_list(_T, I, _N, Acc, _NextR, _VNext, _VNext2) when I < 1 ->
    Acc;
fill_r_list(T, I, N, Acc, NextR, VNext, VNext2) ->
    Vi = element(I, T),
    NewVal = if (VNext - Vi) =:= (VNext2 - VNext) -> NextR + 1;
                true -> 2
             end,
    fill_r_list(T, I - 1, N, [NewVal | Acc], NewVal, Vi, VNext).

find_max(_T, _L, _R, N, I, Ans) when I > N -> Ans;
find_max(T, L, R, N, I, Ans) ->
    Ans1 = if I > 1 -> max(Ans, element(I - 1, L) + 1);
              true -> Ans
           end,
    Ans2 = if I < N -> max(Ans1, element(I + 1, R) + 1);
              true -> Ans1
           end,
    Ans3 = if (I >= 2) andalso (I =< N - 1) ->
                    V_next = element(I + 1, T),
                    V_prev = element(I - 1, T),
                    Diff = V_next - V_prev,
                    if Diff rem 2 =:= 0 ->
                        D = Diff div 2,
                        Curr1 = 1,
                        Curr2 = Curr1 + if (I >= 3) andalso (element(I - 1, T) - element(I - 2, T) =:= D) -> element(I - 1, L); true -> 1 end,
                        Curr3 = Curr2 + if (I =< N - 2) andalso (element(I + 2, T) - element(I + 1, T) =:= D) -> element(I + 1, R); true -> 1 end,
                        max(Ans2, Curr3);
                       true -> Ans2
                    end;
                  true -> Ans2
               end,
    find_max(T, L, R, N, I + 1, Ans3).
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec longest_arithmetic(nums :: [integer]) :: integer
  def longest_arithmetic(nums) do
    n = length(nums)
    if n <= 2 do
      n
    else
      t = List.to_tuple(nums)
      l = compute_l(t, n)
      r = compute_r(t, n)

      ans0 = Enum.max(Tuple.to_list(l))
      find_max(t, l, r, n, 0, ans0)
    end
  end

  defp compute_l(t, n) do
    l_list = fill_l_list(t, 2, n, [2, 1], 2, elem(t, 1), elem(t, 0))
    List.to_tuple(l_list)
  end

  defp fill_l_list(_t, i, n, acc, _prev_l, _v_prev, _v_prev2) when i >= n, do: Enum.reverse(acc)
  defp fill_l_list(t, i, n, acc, prev_l, v_prev, v_prev2) do
    v_i = elem(t, i)
    new_val = if v_i - v_prev == v_prev - v_prev2, do: prev_l + 1, else: 2
    fill_l_list(t, i + 1, n, [new_val | acc], new_val, v_i, v_prev)
  end

  defp compute_r(t, n) do
    r_list = fill_r_list(t, n - 3, n, [2, 1], 2, elem(t, n - 2), elem(t, n - 1))
    List.to_tuple(r_list)
  end

  defp fill_r_list(_t, i, _n, acc, _next_r, _v_next, _v_next2) when i < 0, do: acc
  defp fill_r_list(t, i, n, acc, next_r, v_next, v_next2) do
    v_i = elem(t, i)
    new_val = if v_next - v_i == v_next2 - v_next, do: next_r + 1, else: 2
    fill_r_list(t, i - 1, n, [new_val | acc], new_val, v_i, v_next)
  end

  defp find_max(_t, _l, _r, n, i, ans) when i >= n, do: ans
  defp find_max(t, l, r, n, i, ans) do
    ans = if i > 0, do: max(ans, elem(l, i-1) + 1), else: ans
    ans = if i < n-1, do: max(ans, elem(r, i+1) + 1), else: ans
    ans = if i >= 1 and i <= n-2 do
      diff = elem(t, i+1) - elem(t, i-1)
      if rem(diff, 2) == 0 do
        d = div(diff, 2)
        curr = 1
        curr = curr + (if i >= 2 and elem(t, i-1) - elem(t, i-2) == d, do: elem(l, i-1), else: 1)
        curr = curr + (if i <= n-3 and elem(t, i+2) - elem(t, i+1) == d, do: elem(r, i+1), else: 1)
        max(ans, curr)
      else
        ans
      end
    else
      ans
    end
    find_max(t, l, r, n, i+1, ans)
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(n) where n is the length of the input array. The algorithm performs a constant number of linear scans over the array to precalculate the L and R arrays and to iterate through possible replacement indices.
- **Space Complexity:** O(n) for the two auxiliary arrays L and R, which store the lengths of the longest arithmetic subarrays ending at and starting from each index.
