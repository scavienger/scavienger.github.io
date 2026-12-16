---
layout: post
title: "Longest Non-Decreasing Subarray After Replacing at Most One Element"
date: 2026-12-16 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["Array", "Dynamic Programming"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
ai_solutions:
  - solutions:
      cpp: '// Generation failed for C++

        // Reason: Parsing failed'
      java: '// Generation failed for Java

        // Reason: Parsing failed'
      python: '// Generation failed for Python

        // Reason: Parsing failed'
      python3: '// Generation failed for Python3

        // Reason: Parsing failed'
      c: '// Generation failed for C

        // Reason: Parsing failed'
      csharp: "public class Solution {\n    public int LongestSubarray(int[] nums) {\n\
        \        int n = nums.Length;\n        if (n <= 1) return n;\n\n        int[]\
        \ pref = new int[n];\n        int[] suff = new int[n];\n\n        pref[0] =\
        \ 1;\n        for (int i = 1; i < n; i++) {\n            pref[i] = (nums[i]\
        \ >= nums[i - 1]) ? pref[i - 1] + 1 : 1;\n        }\n\n        suff[n - 1] =\
        \ 1;\n        for (int i = n - 2; i >= 0; i--) {\n            suff[i] = (nums[i]\
        \ <= nums[i + 1]) ? suff[i + 1] + 1 : 1;\n        }\n\n        int ans = 0;\n\
        \        for (int i = 0; i < n; i++) {\n            ans = System.Math.Max(ans,\
        \ pref[i]);\n        }\n\n        for (int i = 0; i < n; i++) {\n          \
        \  int p = (i > 0) ? pref[i - 1] : 0;\n            int s = (i < n - 1) ? suff[i\
        \ + 1] : 0;\n\n            ans = System.Math.Max(ans, p + 1);\n            ans\
        \ = System.Math.Max(ans, s + 1);\n\n            if (i > 0 && i < n - 1 && nums[i\
        \ - 1] <= nums[i + 1]) {\n                ans = System.Math.Max(ans, p + 1 +\
        \ s);\n            }\n        }\n\n        return ans;\n    }\n}"
      javascript: "/**\n * @param {number[]} nums\n * @return {number}\n */\nvar longestSubarray\
        \ = function(nums) {\n    let n = nums.length;\n    if (n <= 1) return n;\n\n\
        \    let pref = new Array(n).fill(1);\n    let suff = new Array(n).fill(1);\n\
        \n    for (let i = 1; i < n; i++) {\n        if (nums[i] >= nums[i - 1]) {\n\
        \            pref[i] = pref[i - 1] + 1;\n        }\n    }\n\n    for (let i\
        \ = n - 2; i >= 0; i--) {\n        if (nums[i] <= nums[i + 1]) {\n         \
        \   suff[i] = suff[i + 1] + 1;\n        }\n    }\n\n    let ans = 0;\n    for\
        \ (let i = 0; i < n; i++) {\n        if (pref[i] > ans) ans = pref[i];\n   \
        \ }\n\n    for (let i = 0; i < n; i++) {\n        let p = (i > 0) ? pref[i -\
        \ 1] : 0;\n        let s = (i < n - 1) ? suff[i + 1] : 0;\n\n        ans = Math.max(ans,\
        \ p + 1);\n        ans = Math.max(ans, s + 1);\n\n        if (i > 0 && i < n\
        \ - 1 && nums[i - 1] <= nums[i + 1]) {\n            ans = Math.max(ans, p +\
        \ 1 + s);\n        }\n    }\n\n    return ans;\n};"
      typescript: "function longestSubarray(nums: number[]): number {\n    const n =\
        \ nums.length;\n    if (n <= 1) return n;\n\n    const pref: number[] = new\
        \ Array(n).fill(1);\n    const suff: number[] = new Array(n).fill(1);\n\n  \
        \  for (let i = 1; i < n; i++) {\n        if (nums[i] >= nums[i - 1]) {\n  \
        \          pref[i] = pref[i - 1] + 1;\n        }\n    }\n\n    for (let i =\
        \ n - 2; i >= 0; i--) {\n        if (nums[i] <= nums[i + 1]) {\n           \
        \ suff[i] = suff[i + 1] + 1;\n        }\n    }\n\n    let ans = 0;\n    for\
        \ (let i = 0; i < n; i++) {\n        if (pref[i] > ans) ans = pref[i];\n   \
        \ }\n\n    for (let i = 0; i < n; i++) {\n        let p = (i > 0) ? pref[i -\
        \ 1] : 0;\n        let s = (i < n - 1) ? suff[i + 1] : 0;\n\n        ans = Math.max(ans,\
        \ p + 1);\n        ans = Math.max(ans, s + 1);\n\n        if (i > 0 && i < n\
        \ - 1 && nums[i - 1] <= nums[i + 1]) {\n            ans = Math.max(ans, p +\
        \ 1 + s);\n        }\n    }\n\n    return ans;\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer[] $nums\n     * @return\
        \ Integer\n     */\n    function longestSubarray($nums) {\n        $n = count($nums);\n\
        \        if ($n <= 1) return $n;\n\n        $pref = array_fill(0, $n, 1);\n\
        \        $suff = array_fill(0, $n, 1);\n\n        for ($i = 1; $i < $n; $i++)\
        \ {\n            if ($nums[$i] >= $nums[$i - 1]) {\n                $pref[$i]\
        \ = $pref[$i - 1] + 1;\n            }\n        }\n\n        for ($i = $n - 2;\
        \ $i >= 0; $i--) {\n            if ($nums[$i] <= $nums[$i + 1]) {\n        \
        \        $suff[$i] = $suff[$i + 1] + 1;\n            }\n        }\n\n      \
        \  $ans = 0;\n        for ($i = 0; $i < $n; $i++) {\n            $ans = max($ans,\
        \ $pref[$i]);\n        }\n\n        for ($i = 0; $i < $n; $i++) {\n        \
        \    $p = ($i > 0) ? $pref[$i - 1] : 0;\n            $s = ($i < $n - 1) ? $suff[$i\
        \ + 1] : 0;\n\n            $ans = max($ans, $p + 1);\n            $ans = max($ans,\
        \ $s + 1);\n\n            if ($i > 0 && $i < $n - 1 && $nums[$i - 1] <= $nums[$i\
        \ + 1]) {\n                $ans = max($ans, $p + 1 + $s);\n            }\n \
        \       }\n\n        return $ans;\n    }\n}"
      swift: "class Solution {\n    func longestSubarray(_ nums: [Int]) -> Int {\n \
        \       let n = nums.count\n        if n <= 1 { return n }\n\n        var pref\
        \ = [Int](repeating: 1, count: n)\n        var suff = [Int](repeating: 1, count:\
        \ n)\n\n        for i in 1..<n {\n            if nums[i] >= nums[i - 1] {\n\
        \                pref[i] = pref[i - 1] + 1\n            }\n        }\n\n   \
        \     for i in (0..<n - 1).reversed() {\n            if nums[i] <= nums[i +\
        \ 1] {\n                suff[i] = suff[i + 1] + 1\n            }\n        }\n\
        \n        var ans = 0\n        for i in 0..<n {\n            ans = max(ans,\
        \ pref[i])\n        }\n\n        for i in 0..<n {\n            let p = (i >\
        \ 0) ? pref[i - 1] : 0\n            let s = (i < n - 1) ? suff[i + 1] : 0\n\n\
        \            ans = max(ans, p + 1)\n            ans = max(ans, s + 1)\n\n  \
        \          if i > 0 && i < n - 1 && nums[i - 1] <= nums[i + 1] {\n         \
        \       ans = max(ans, p + 1 + s)\n            }\n        }\n\n        return\
        \ ans\n    }\n}"
      kotlin: "class Solution {\n    fun longestSubarray(nums: IntArray): Int {\n  \
        \      val n = nums.size\n        if (n <= 1) return n\n        val pref = IntArray(n)\n\
        \        val suff = IntArray(n)\n        pref[0] = 1\n        for (i in 1 until\
        \ n) {\n            pref[i] = if (nums[i] >= nums[i - 1]) pref[i - 1] + 1 else\
        \ 1\n        }\n        suff[n - 1] = 1\n        for (i in n - 2 downTo 0) {\n\
        \            suff[i] = if (nums[i] <= nums[i + 1]) suff[i + 1] + 1 else 1\n\
        \        }\n        var maxLen = 0\n        for (i in 0 until n) {\n       \
        \     if (pref[i] > maxLen) maxLen = pref[i]\n            val left = if (i >\
        \ 0) pref[i - 1] else 0\n            val right = if (i < n - 1) suff[i + 1]\
        \ else 0\n            if (left + 1 > maxLen) maxLen = left + 1\n           \
        \ if (1 + right > maxLen) maxLen = 1 + right\n            if (i > 0 && i < n\
        \ - 1 && nums[i - 1] <= nums[i + 1]) {\n                if (left + 1 + right\
        \ > maxLen) maxLen = left + 1 + right\n            }\n        }\n        return\
        \ maxLen\n    }\n}"
      dart: "class Solution {\n  int longestSubarray(List<int> nums) {\n    int n =\
        \ nums.length;\n    if (n <= 1) return n;\n    List<int> pref = List<int>.filled(n,\
        \ 0);\n    List<int> suff = List<int>.filled(n, 0);\n    pref[0] = 1;\n    for\
        \ (int i = 1; i < n; i++) {\n      pref[i] = (nums[i] >= nums[i - 1]) ? pref[i\
        \ - 1] + 1 : 1;\n    }\n    suff[n - 1] = 1;\n    for (int i = n - 2; i >= 0;\
        \ i--) {\n      suff[i] = (nums[i] <= nums[i + 1]) ? suff[i + 1] + 1 : 1;\n\
        \    }\n    int maxLen = 0;\n    for (int i = 0; i < n; i++) {\n      if (pref[i]\
        \ > maxLen) maxLen = pref[i];\n      int left = (i > 0) ? pref[i - 1] : 0;\n\
        \      int right = (i < n - 1) ? suff[i + 1] : 0;\n      if (left + 1 > maxLen)\
        \ maxLen = left + 1;\n      if (1 + right > maxLen) maxLen = 1 + right;\n  \
        \    if (i > 0 && i < n - 1 && nums[i - 1] <= nums[i + 1]) {\n        if (left\
        \ + 1 + right > maxLen) maxLen = left + 1 + right;\n      }\n    }\n    return\
        \ maxLen;\n  }\n}"
      go: "func longestSubarray(nums []int) int {\n    n := len(nums)\n    if n <= 1\
        \ {\n        return n\n    }\n    pref := make([]int, n)\n    suff := make([]int,\
        \ n)\n    pref[0] = 1\n    for i := 1; i < n; i++ {\n        if nums[i] >= nums[i-1]\
        \ {\n            pref[i] = pref[i-1] + 1\n        } else {\n            pref[i]\
        \ = 1\n        }\n    }\n    suff[n-1] = 1\n    for i := n - 2; i >= 0; i--\
        \ {\n        if nums[i] <= nums[i+1] {\n            suff[i] = suff[i+1] + 1\n\
        \        } else {\n            suff[i] = 1\n        }\n    }\n    maxLen :=\
        \ 0\n    for i := 0; i < n; i++ {\n        if pref[i] > maxLen {\n         \
        \   maxLen = pref[i]\n        }\n        left := 0\n        if i > 0 {\n   \
        \         left = pref[i-1]\n        }\n        right := 0\n        if i < n-1\
        \ {\n            right = suff[i+1]\n        }\n        if left+1 > maxLen {\n\
        \            maxLen = left + 1\n        }\n        if 1+right > maxLen {\n \
        \           maxLen = 1 + right\n        }\n        if i > 0 && i < n-1 && nums[i-1]\
        \ <= nums[i+1] {\n            if left+1+right > maxLen {\n                maxLen\
        \ = left + 1 + right\n            }\n        }\n    }\n    return maxLen\n}"
      ruby: "# @param {Integer[]} nums\n# @return {Integer}\ndef longest_subarray(nums)\n\
        \    n = nums.length\n    return n if n <= 1\n    pref = Array.new(n, 0)\n \
        \   suff = Array.new(n, 0)\n    pref[0] = 1\n    (1...n).each do |i|\n     \
        \   pref[i] = nums[i] >= nums[i - 1] ? pref[i - 1] + 1 : 1\n    end\n    suff[n\
        \ - 1] = 1\n    (n - 2).downto(0).each do |i|\n        suff[i] = nums[i] <=\
        \ nums[i + 1] ? suff[i + 1] + 1 : 1\n    end\n    max_len = 0\n    (0...n).each\
        \ do |i|\n        max_len = [max_len, pref[i]].max\n        left = i > 0 ? pref[i\
        \ - 1] : 0\n        right = i < n - 1 ? suff[i + 1] : 0\n        max_len = [max_len,\
        \ left + 1].max\n        max_len = [max_len, 1 + right].max\n        if i >\
        \ 0 && i < n - 1 && nums[i - 1] <= nums[i + 1]\n            max_len = [max_len,\
        \ left + 1 + right].max\n        end\n    end\n    max_len\nend"
      scala: "object Solution {\n    def longestSubarray(nums: Array[Int]): Int = {\n\
        \        val n = nums.length\n        if (n <= 1) return n\n        val pref\
        \ = new Array[Int](n)\n        val suff = new Array[Int](n)\n        pref(0)\
        \ = 1\n        for (i <- 1 until n) {\n            pref(i) = if (nums(i) >=\
        \ nums(i - 1)) pref(i - 1) + 1 else 1\n        }\n        suff(n - 1) = 1\n\
        \        for (i <- (n - 2) to 0 by -1) {\n            suff(i) = if (nums(i)\
        \ <= nums(i + 1)) suff(i + 1) + 1 else 1\n        }\n        var maxLen = 0\n\
        \        for (i <- 0 until n) {\n            if (pref(i) > maxLen) maxLen =\
        \ pref(i)\n            val left = if (i > 0) pref(i - 1) else 0\n          \
        \  val right = if (i < n - 1) suff(i + 1) else 0\n            if (left + 1 >\
        \ maxLen) maxLen = left + 1\n            if (1 + right > maxLen) maxLen = 1\
        \ + right\n            if (i > 0 && i < n - 1 && nums(i - 1) <= nums(i + 1))\
        \ {\n                if (left + 1 + right > maxLen) maxLen = left + 1 + right\n\
        \            }\n        }\n        maxLen\n    }\n}"
      rust: "impl Solution {\n    pub fn longest_subarray(nums: Vec<i32>) -> i32 {\n\
        \        let n = nums.len();\n        if n <= 1 {\n            return n as i32;\n\
        \        }\n\n        let mut pref = vec![1; n];\n        for i in 1..n {\n\
        \            if nums[i] >= nums[i - 1] {\n                pref[i] = pref[i -\
        \ 1] + 1;\n            }\n        }\n\n        let mut suff = vec![1; n];\n\
        \        for i in (0..n - 1).rev() {\n            if nums[i] <= nums[i + 1]\
        \ {\n                suff[i] = suff[i + 1] + 1;\n            }\n        }\n\n\
        \        let mut ans = 0;\n        for &x in pref.iter() {\n            if x\
        \ > ans {\n                ans = x;\n            }\n        }\n\n        for\
        \ i in 0..n {\n            let p_val = if i > 0 { pref[i - 1] } else { 0 };\n\
        \            let s_val = if i < n - 1 { suff[i + 1] } else { 0 };\n\n      \
        \      let cur = if i > 0 && i < n - 1 && nums[i - 1] <= nums[i + 1] {\n   \
        \             p_val + 1 + s_val\n            } else {\n                (p_val\
        \ + 1).max(s_val + 1)\n            };\n\n            if cur > ans {\n      \
        \          ans = cur;\n            }\n        }\n\n        ans\n    }\n}"
      racket: "(define/contract (longest-subarray nums)\n  (-> (listof exact-integer?)\
        \ exact-integer?)\n  (let* ([n (length nums)]\n         [arr (list->vector nums)]\n\
        \         [pref (make-vector n 1)]\n         [suff (make-vector n 1)])\n   \
        \ (if (<= n 1)\n        n\n        (begin\n          (for ([i (in-range 1 n)])\n\
        \            (when (>= (vector-ref arr i) (vector-ref arr (- i 1)))\n      \
        \        (vector-set! pref i (+ (vector-ref pref (- i 1)) 1))))\n          (for\
        \ ([i (in-range (- n 2) -1 -1)])\n            (when (<= (vector-ref arr i) (vector-ref\
        \ arr (+ i 1)))\n              (vector-set! suff i (+ (vector-ref suff (+ i\
        \ 1)) 1))))\n          (let ([initial-ans (for/fold ([m 0]) ([x (in-vector pref)])\
        \ (max m x))])\n            (for/fold ([ans initial-ans]) ([i (in-range n)])\n\
        \              (let* ([p-val (if (> i 0) (vector-ref pref (- i 1)) 0)]\n   \
        \                  [s-val (if (< i (- n 1)) (vector-ref suff (+ i 1)) 0)]\n\
        \                     [cur (if (and (> i 0) (< i (- n 1)) (<= (vector-ref arr\
        \ (- i 1)) (vector-ref arr (+ i 1))))\n                              (+ p-val\
        \ 1 s-val)\n                              (max (+ p-val 1) (+ s-val 1)))])\n\
        \                (max ans cur))))))))"
      erlang: "-spec longest_subarray(Nums :: [integer()]) -> integer().\nlongest_subarray(Nums)\
        \ ->\n    N = length(Nums),\n    if\n        N =< 1 -> N;\n        true ->\n\
        \            Arr = list_to_tuple(Nums),\n            Pref = build_pref(Arr,\
        \ N),\n            Suff = build_suff(Arr, N),\n            InitialMax = lists:max(tuple_to_list(Pref)),\n\
        \            find_max(Arr, Pref, Suff, N, 1, InitialMax)\n    end.\n\nbuild_pref(Arr,\
        \ N) ->\n    List = build_pref_list(Arr, N, 2, [1], 1),\n    list_to_tuple(lists:reverse(List)).\n\
        \nbuild_pref_list(_Arr, N, I, Acc, _Prev) when I > N ->\n    Acc;\nbuild_pref_list(Arr,\
        \ N, I, Acc, Prev) ->\n    Val = if\n        element(I, Arr) >= element(I -\
        \ 1, Arr) -> Prev + 1;\n        true -> 1\n    end,\n    build_pref_list(Arr,\
        \ N, I + 1, [Val | Acc], Val).\n\nbuild_suff(Arr, N) ->\n    List = build_suff_rev(Arr,\
        \ N, N - 1, [1], 1),\n    list_to_tuple(List).\n\nbuild_suff_rev(_Arr, _N, I,\
        \ Acc, _NextSuff) when I < 1 ->\n    Acc;\nbuild_suff_rev(Arr, N, I, Acc, NextSuff)\
        \ ->\n    Val = if\n        element(I, Arr) =< element(I + 1, Arr) -> NextSuff\
        \ + 1;\n        true -> 1\n    end,\n    build_suff_rev(Arr, N, I - 1, [Val\
        \ | Acc], Val).\n\nfind_max(_Arr, _Pref, _Suff, N, I, Ans) when I > N ->\n \
        \   Ans;\nfind_max(Arr, Pref, Suff, N, I, Ans) ->\n    PVal = if I > 1 -> element(I\
        \ - 1, Pref); true -> 0 end,\n    SVal = if I < N -> element(I + 1, Suff); true\
        \ -> 0 end,\n    Cur = if\n        (I > 1) andalso (I < N) andalso (element(I\
        \ - 1, Arr) =< element(I + 1, Arr)) ->\n            PVal + 1 + SVal;\n     \
        \   true ->\n            max(PVal + 1, SVal + 1)\n    end,\n    find_max(Arr,\
        \ Pref, Suff, N, I + 1, max(Ans, Cur))."
      elixir: "defmodule Solution do\n  @spec longest_subarray(nums :: [integer]) ::\
        \ integer\n  def longest_subarray(nums) do\n    n = length(nums)\n    if n <=\
        \ 1 do\n      n\n    else\n      arr = List.to_tuple(nums)\n\n      {pref_list,\
        \ _} = Enum.reduce(1..(n - 1)//1, {[1], 1}, fn i, {acc, prev_pref} ->\n    \
        \    val = if elem(arr, i) >= elem(arr, i - 1), do: prev_pref + 1, else: 1\n\
        \        {[val | acc], val}\n      end)\n      pref = pref_list |> Enum.reverse()\
        \ |> List.to_tuple()\n\n      {suff_list, _} = Enum.reduce((n - 2)..0//-1, {[1],\
        \ 1}, fn i, {acc, next_suff} ->\n        val = if elem(arr, i) <= elem(arr,\
        \ i + 1), do: next_suff + 1, else: 1\n        {[val | acc], val}\n      end)\n\
        \      suff = List.to_tuple(suff_list)\n\n      initial_max = pref |> Tuple.to_list()\
        \ |> Enum.max()\n\n      Enum.reduce(0..(n - 1)//1, initial_max, fn i, acc_ans\
        \ ->\n        p_val = if i > 0, do: elem(pref, i - 1), else: 0\n        s_val\
        \ = if i < n - 1, do: elem(suff, i + 1), else: 0\n        cur = if i > 0 and\
        \ i < n - 1 and elem(arr, i - 1) <= elem(arr, i + 1) do\n          p_val + 1\
        \ + s_val\n        else\n          max(p_val + 1, s_val + 1)\n        end\n\
        \        max(acc_ans, cur)\n      end)\n    end\n  end\nend"
    approach: 'The algorithm uses precomputed prefix and suffix arrays to determine
      the lengths of non-decreasing subarrays. We define ''pref[i]'' as the length of
      the longest non-decreasing subarray ending at index ''i'', and ''suff[i]'' as
      the length of the longest non-decreasing subarray starting at index ''i''. These
      arrays are filled in linear time: ''pref[i]'' is calculated by comparing ''nums[i]''
      with ''nums[i-1]'', and ''suff[i]'' is calculated by comparing ''nums[i]'' with
      ''nums[i+1]''. This establishes the baseline lengths of existing non-decreasing
      segments throughout the array.


      To find the longest non-decreasing subarray possible after replacing at most one
      element, we iterate through each index ''i'' and consider replacing ''nums[i]''.
      If we replace ''nums[i]'', we can potentially merge the non-decreasing segment
      ending at ''i-1'' with the one starting at ''i+1'', provided ''nums[i-1] <= nums[i+1]''.
      This yields a new length of ''pref[i-1] + 1 + suff[i+1]''. We also consider simpler
      cases where ''nums[i]'' is replaced to extend only the previous segment (''pref[i-1]
      + 1'') or the subsequent segment (''1 + suff[i+1]''). The final result is the
      maximum of these potential lengths and the original maximum subarray length without
      any replacements.'
    time_complexity: 'O(n) where n is the number of elements in the array. We perform
      three linear passes: one to compute the prefix array, one to compute the suffix
      array, and one to iterate through the array to find the maximum possible length
      after a replacement.'
    space_complexity: O(n) for storing the prefix and suffix arrays, each of which has
      a size equal to the input array.
    elapsed_time: 310.3511416912079
    model: gemini-3-flash-preview
    generated_at: 2026-12-16 10:48:42 UTC
---

## Problem #3738: Longest Non-Decreasing Subarray After Replacing at Most One Element

**Difficulty:** Medium

**Topics:** Array, Dynamic Programming

## Problem Description

<p>You are given an integer array <code>nums</code>.</p>

<p>You are allowed to replace <strong>at most</strong> one element in the array with any other integer value of your choice.</p>

<p>Return the length of the <strong>longest non-decreasing <span data-keyword="subarray">subarray</span></strong> that can be obtained after performing at most one replacement.</p>

<p>An array is said to be <strong>non-decreasing</strong> if each element is greater than or equal to its previous one (if it exists).</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [1,2,3,1,2]</span></p>

<p><strong>Output:</strong> <span class="example-io">4</span></p>

<p><strong>Explanation:</strong></p>

<p>Replacing <code>nums[3] = 1</code> with 3 gives the array [1, 2, 3, 3, 2].</p>

<p>The longest non-decreasing subarray is [1, 2, 3, 3], which has a length of 4.</p>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [2,2,2,2,2]</span></p>

<p><strong>Output:</strong> <span class="example-io">5</span></p>

<p><strong>Explanation:</strong></p>

<p>All elements in <code>nums</code> are equal, so it is already non-decreasing and the entire <code>nums</code> forms a subarray of length 5.</p>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 10<sup>5</sup></code></li>
	<li><code>-10<sup>9</sup> &lt;= nums[i] &lt;= 10<sup>9</sup></code>​​​​​​​</li>
</ul>


## Hints

1. Use prefix and suffix arrays

2. Create a prefix array where `pref[i]` denotes the maximum-length non-decreasing subarray ending at `i`

3. Create a suffix array where `suff[i]` denotes the maximum-length non-decreasing subarray starting at `i`

4. Let the initial maximum be `max(max(pref), max(suff))`

5. For each index `i`, try to combine the prefix ending at `i - 1` and the suffix starting at `i + 1` if possible; also consider the maximum without combining them

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The algorithm uses precomputed prefix and suffix arrays to determine the lengths of non-decreasing subarrays. We define 'pref[i]' as the length of the longest non-decreasing subarray ending at index 'i', and 'suff[i]' as the length of the longest non-decreasing subarray starting at index 'i'. These arrays are filled in linear time: 'pref[i]' is calculated by comparing 'nums[i]' with 'nums[i-1]', and 'suff[i]' is calculated by comparing 'nums[i]' with 'nums[i+1]'. This establishes the baseline lengths of existing non-decreasing segments throughout the array.

To find the longest non-decreasing subarray possible after replacing at most one element, we iterate through each index 'i' and consider replacing 'nums[i]'. If we replace 'nums[i]', we can potentially merge the non-decreasing segment ending at 'i-1' with the one starting at 'i+1', provided 'nums[i-1] <= nums[i+1]'. This yields a new length of 'pref[i-1] + 1 + suff[i+1]'. We also consider simpler cases where 'nums[i]' is replaced to extend only the previous segment ('pref[i-1] + 1') or the subsequent segment ('1 + suff[i+1]'). The final result is the maximum of these potential lengths and the original maximum subarray length without any replacements.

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
// Generation failed for C++
// Reason: Parsing failed
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
// Generation failed for Java
// Reason: Parsing failed
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
// Generation failed for Python
// Reason: Parsing failed
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
// Generation failed for Python3
// Reason: Parsing failed
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
// Generation failed for C
// Reason: Parsing failed
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public int LongestSubarray(int[] nums) {
        int n = nums.Length;
        if (n <= 1) return n;

        int[] pref = new int[n];
        int[] suff = new int[n];

        pref[0] = 1;
        for (int i = 1; i < n; i++) {
            pref[i] = (nums[i] >= nums[i - 1]) ? pref[i - 1] + 1 : 1;
        }

        suff[n - 1] = 1;
        for (int i = n - 2; i >= 0; i--) {
            suff[i] = (nums[i] <= nums[i + 1]) ? suff[i + 1] + 1 : 1;
        }

        int ans = 0;
        for (int i = 0; i < n; i++) {
            ans = System.Math.Max(ans, pref[i]);
        }

        for (int i = 0; i < n; i++) {
            int p = (i > 0) ? pref[i - 1] : 0;
            int s = (i < n - 1) ? suff[i + 1] : 0;

            ans = System.Math.Max(ans, p + 1);
            ans = System.Math.Max(ans, s + 1);

            if (i > 0 && i < n - 1 && nums[i - 1] <= nums[i + 1]) {
                ans = System.Math.Max(ans, p + 1 + s);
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
var longestSubarray = function(nums) {
    let n = nums.length;
    if (n <= 1) return n;

    let pref = new Array(n).fill(1);
    let suff = new Array(n).fill(1);

    for (let i = 1; i < n; i++) {
        if (nums[i] >= nums[i - 1]) {
            pref[i] = pref[i - 1] + 1;
        }
    }

    for (let i = n - 2; i >= 0; i--) {
        if (nums[i] <= nums[i + 1]) {
            suff[i] = suff[i + 1] + 1;
        }
    }

    let ans = 0;
    for (let i = 0; i < n; i++) {
        if (pref[i] > ans) ans = pref[i];
    }

    for (let i = 0; i < n; i++) {
        let p = (i > 0) ? pref[i - 1] : 0;
        let s = (i < n - 1) ? suff[i + 1] : 0;

        ans = Math.max(ans, p + 1);
        ans = Math.max(ans, s + 1);

        if (i > 0 && i < n - 1 && nums[i - 1] <= nums[i + 1]) {
            ans = Math.max(ans, p + 1 + s);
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
function longestSubarray(nums: number[]): number {
    const n = nums.length;
    if (n <= 1) return n;

    const pref: number[] = new Array(n).fill(1);
    const suff: number[] = new Array(n).fill(1);

    for (let i = 1; i < n; i++) {
        if (nums[i] >= nums[i - 1]) {
            pref[i] = pref[i - 1] + 1;
        }
    }

    for (let i = n - 2; i >= 0; i--) {
        if (nums[i] <= nums[i + 1]) {
            suff[i] = suff[i + 1] + 1;
        }
    }

    let ans = 0;
    for (let i = 0; i < n; i++) {
        if (pref[i] > ans) ans = pref[i];
    }

    for (let i = 0; i < n; i++) {
        let p = (i > 0) ? pref[i - 1] : 0;
        let s = (i < n - 1) ? suff[i + 1] : 0;

        ans = Math.max(ans, p + 1);
        ans = Math.max(ans, s + 1);

        if (i > 0 && i < n - 1 && nums[i - 1] <= nums[i + 1]) {
            ans = Math.max(ans, p + 1 + s);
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
    function longestSubarray($nums) {
        $n = count($nums);
        if ($n <= 1) return $n;

        $pref = array_fill(0, $n, 1);
        $suff = array_fill(0, $n, 1);

        for ($i = 1; $i < $n; $i++) {
            if ($nums[$i] >= $nums[$i - 1]) {
                $pref[$i] = $pref[$i - 1] + 1;
            }
        }

        for ($i = $n - 2; $i >= 0; $i--) {
            if ($nums[$i] <= $nums[$i + 1]) {
                $suff[$i] = $suff[$i + 1] + 1;
            }
        }

        $ans = 0;
        for ($i = 0; $i < $n; $i++) {
            $ans = max($ans, $pref[$i]);
        }

        for ($i = 0; $i < $n; $i++) {
            $p = ($i > 0) ? $pref[$i - 1] : 0;
            $s = ($i < $n - 1) ? $suff[$i + 1] : 0;

            $ans = max($ans, $p + 1);
            $ans = max($ans, $s + 1);

            if ($i > 0 && $i < $n - 1 && $nums[$i - 1] <= $nums[$i + 1]) {
                $ans = max($ans, $p + 1 + $s);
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
    func longestSubarray(_ nums: [Int]) -> Int {
        let n = nums.count
        if n <= 1 { return n }

        var pref = [Int](repeating: 1, count: n)
        var suff = [Int](repeating: 1, count: n)

        for i in 1..<n {
            if nums[i] >= nums[i - 1] {
                pref[i] = pref[i - 1] + 1
            }
        }

        for i in (0..<n - 1).reversed() {
            if nums[i] <= nums[i + 1] {
                suff[i] = suff[i + 1] + 1
            }
        }

        var ans = 0
        for i in 0..<n {
            ans = max(ans, pref[i])
        }

        for i in 0..<n {
            let p = (i > 0) ? pref[i - 1] : 0
            let s = (i < n - 1) ? suff[i + 1] : 0

            ans = max(ans, p + 1)
            ans = max(ans, s + 1)

            if i > 0 && i < n - 1 && nums[i - 1] <= nums[i + 1] {
                ans = max(ans, p + 1 + s)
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
class Solution {
    fun longestSubarray(nums: IntArray): Int {
        val n = nums.size
        if (n <= 1) return n
        val pref = IntArray(n)
        val suff = IntArray(n)
        pref[0] = 1
        for (i in 1 until n) {
            pref[i] = if (nums[i] >= nums[i - 1]) pref[i - 1] + 1 else 1
        }
        suff[n - 1] = 1
        for (i in n - 2 downTo 0) {
            suff[i] = if (nums[i] <= nums[i + 1]) suff[i + 1] + 1 else 1
        }
        var maxLen = 0
        for (i in 0 until n) {
            if (pref[i] > maxLen) maxLen = pref[i]
            val left = if (i > 0) pref[i - 1] else 0
            val right = if (i < n - 1) suff[i + 1] else 0
            if (left + 1 > maxLen) maxLen = left + 1
            if (1 + right > maxLen) maxLen = 1 + right
            if (i > 0 && i < n - 1 && nums[i - 1] <= nums[i + 1]) {
                if (left + 1 + right > maxLen) maxLen = left + 1 + right
            }
        }
        return maxLen
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  int longestSubarray(List<int> nums) {
    int n = nums.length;
    if (n <= 1) return n;
    List<int> pref = List<int>.filled(n, 0);
    List<int> suff = List<int>.filled(n, 0);
    pref[0] = 1;
    for (int i = 1; i < n; i++) {
      pref[i] = (nums[i] >= nums[i - 1]) ? pref[i - 1] + 1 : 1;
    }
    suff[n - 1] = 1;
    for (int i = n - 2; i >= 0; i--) {
      suff[i] = (nums[i] <= nums[i + 1]) ? suff[i + 1] + 1 : 1;
    }
    int maxLen = 0;
    for (int i = 0; i < n; i++) {
      if (pref[i] > maxLen) maxLen = pref[i];
      int left = (i > 0) ? pref[i - 1] : 0;
      int right = (i < n - 1) ? suff[i + 1] : 0;
      if (left + 1 > maxLen) maxLen = left + 1;
      if (1 + right > maxLen) maxLen = 1 + right;
      if (i > 0 && i < n - 1 && nums[i - 1] <= nums[i + 1]) {
        if (left + 1 + right > maxLen) maxLen = left + 1 + right;
      }
    }
    return maxLen;
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func longestSubarray(nums []int) int {
    n := len(nums)
    if n <= 1 {
        return n
    }
    pref := make([]int, n)
    suff := make([]int, n)
    pref[0] = 1
    for i := 1; i < n; i++ {
        if nums[i] >= nums[i-1] {
            pref[i] = pref[i-1] + 1
        } else {
            pref[i] = 1
        }
    }
    suff[n-1] = 1
    for i := n - 2; i >= 0; i-- {
        if nums[i] <= nums[i+1] {
            suff[i] = suff[i+1] + 1
        } else {
            suff[i] = 1
        }
    }
    maxLen := 0
    for i := 0; i < n; i++ {
        if pref[i] > maxLen {
            maxLen = pref[i]
        }
        left := 0
        if i > 0 {
            left = pref[i-1]
        }
        right := 0
        if i < n-1 {
            right = suff[i+1]
        }
        if left+1 > maxLen {
            maxLen = left + 1
        }
        if 1+right > maxLen {
            maxLen = 1 + right
        }
        if i > 0 && i < n-1 && nums[i-1] <= nums[i+1] {
            if left+1+right > maxLen {
                maxLen = left + 1 + right
            }
        }
    }
    return maxLen
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer[]} nums
# @return {Integer}
def longest_subarray(nums)
    n = nums.length
    return n if n <= 1
    pref = Array.new(n, 0)
    suff = Array.new(n, 0)
    pref[0] = 1
    (1...n).each do |i|
        pref[i] = nums[i] >= nums[i - 1] ? pref[i - 1] + 1 : 1
    end
    suff[n - 1] = 1
    (n - 2).downto(0).each do |i|
        suff[i] = nums[i] <= nums[i + 1] ? suff[i + 1] + 1 : 1
    end
    max_len = 0
    (0...n).each do |i|
        max_len = [max_len, pref[i]].max
        left = i > 0 ? pref[i - 1] : 0
        right = i < n - 1 ? suff[i + 1] : 0
        max_len = [max_len, left + 1].max
        max_len = [max_len, 1 + right].max
        if i > 0 && i < n - 1 && nums[i - 1] <= nums[i + 1]
            max_len = [max_len, left + 1 + right].max
        end
    end
    max_len
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def longestSubarray(nums: Array[Int]): Int = {
        val n = nums.length
        if (n <= 1) return n
        val pref = new Array[Int](n)
        val suff = new Array[Int](n)
        pref(0) = 1
        for (i <- 1 until n) {
            pref(i) = if (nums(i) >= nums(i - 1)) pref(i - 1) + 1 else 1
        }
        suff(n - 1) = 1
        for (i <- (n - 2) to 0 by -1) {
            suff(i) = if (nums(i) <= nums(i + 1)) suff(i + 1) + 1 else 1
        }
        var maxLen = 0
        for (i <- 0 until n) {
            if (pref(i) > maxLen) maxLen = pref(i)
            val left = if (i > 0) pref(i - 1) else 0
            val right = if (i < n - 1) suff(i + 1) else 0
            if (left + 1 > maxLen) maxLen = left + 1
            if (1 + right > maxLen) maxLen = 1 + right
            if (i > 0 && i < n - 1 && nums(i - 1) <= nums(i + 1)) {
                if (left + 1 + right > maxLen) maxLen = left + 1 + right
            }
        }
        maxLen
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn longest_subarray(nums: Vec<i32>) -> i32 {
        let n = nums.len();
        if n <= 1 {
            return n as i32;
        }

        let mut pref = vec![1; n];
        for i in 1..n {
            if nums[i] >= nums[i - 1] {
                pref[i] = pref[i - 1] + 1;
            }
        }

        let mut suff = vec![1; n];
        for i in (0..n - 1).rev() {
            if nums[i] <= nums[i + 1] {
                suff[i] = suff[i + 1] + 1;
            }
        }

        let mut ans = 0;
        for &x in pref.iter() {
            if x > ans {
                ans = x;
            }
        }

        for i in 0..n {
            let p_val = if i > 0 { pref[i - 1] } else { 0 };
            let s_val = if i < n - 1 { suff[i + 1] } else { 0 };

            let cur = if i > 0 && i < n - 1 && nums[i - 1] <= nums[i + 1] {
                p_val + 1 + s_val
            } else {
                (p_val + 1).max(s_val + 1)
            };

            if cur > ans {
                ans = cur;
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
(define/contract (longest-subarray nums)
  (-> (listof exact-integer?) exact-integer?)
  (let* ([n (length nums)]
         [arr (list->vector nums)]
         [pref (make-vector n 1)]
         [suff (make-vector n 1)])
    (if (<= n 1)
        n
        (begin
          (for ([i (in-range 1 n)])
            (when (>= (vector-ref arr i) (vector-ref arr (- i 1)))
              (vector-set! pref i (+ (vector-ref pref (- i 1)) 1))))
          (for ([i (in-range (- n 2) -1 -1)])
            (when (<= (vector-ref arr i) (vector-ref arr (+ i 1)))
              (vector-set! suff i (+ (vector-ref suff (+ i 1)) 1))))
          (let ([initial-ans (for/fold ([m 0]) ([x (in-vector pref)]) (max m x))])
            (for/fold ([ans initial-ans]) ([i (in-range n)])
              (let* ([p-val (if (> i 0) (vector-ref pref (- i 1)) 0)]
                     [s-val (if (< i (- n 1)) (vector-ref suff (+ i 1)) 0)]
                     [cur (if (and (> i 0) (< i (- n 1)) (<= (vector-ref arr (- i 1)) (vector-ref arr (+ i 1))))
                              (+ p-val 1 s-val)
                              (max (+ p-val 1) (+ s-val 1)))])
                (max ans cur))))))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec longest_subarray(Nums :: [integer()]) -> integer().
longest_subarray(Nums) ->
    N = length(Nums),
    if
        N =< 1 -> N;
        true ->
            Arr = list_to_tuple(Nums),
            Pref = build_pref(Arr, N),
            Suff = build_suff(Arr, N),
            InitialMax = lists:max(tuple_to_list(Pref)),
            find_max(Arr, Pref, Suff, N, 1, InitialMax)
    end.

build_pref(Arr, N) ->
    List = build_pref_list(Arr, N, 2, [1], 1),
    list_to_tuple(lists:reverse(List)).

build_pref_list(_Arr, N, I, Acc, _Prev) when I > N ->
    Acc;
build_pref_list(Arr, N, I, Acc, Prev) ->
    Val = if
        element(I, Arr) >= element(I - 1, Arr) -> Prev + 1;
        true -> 1
    end,
    build_pref_list(Arr, N, I + 1, [Val | Acc], Val).

build_suff(Arr, N) ->
    List = build_suff_rev(Arr, N, N - 1, [1], 1),
    list_to_tuple(List).

build_suff_rev(_Arr, _N, I, Acc, _NextSuff) when I < 1 ->
    Acc;
build_suff_rev(Arr, N, I, Acc, NextSuff) ->
    Val = if
        element(I, Arr) =< element(I + 1, Arr) -> NextSuff + 1;
        true -> 1
    end,
    build_suff_rev(Arr, N, I - 1, [Val | Acc], Val).

find_max(_Arr, _Pref, _Suff, N, I, Ans) when I > N ->
    Ans;
find_max(Arr, Pref, Suff, N, I, Ans) ->
    PVal = if I > 1 -> element(I - 1, Pref); true -> 0 end,
    SVal = if I < N -> element(I + 1, Suff); true -> 0 end,
    Cur = if
        (I > 1) andalso (I < N) andalso (element(I - 1, Arr) =< element(I + 1, Arr)) ->
            PVal + 1 + SVal;
        true ->
            max(PVal + 1, SVal + 1)
    end,
    find_max(Arr, Pref, Suff, N, I + 1, max(Ans, Cur)).
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec longest_subarray(nums :: [integer]) :: integer
  def longest_subarray(nums) do
    n = length(nums)
    if n <= 1 do
      n
    else
      arr = List.to_tuple(nums)

      {pref_list, _} = Enum.reduce(1..(n - 1)//1, {[1], 1}, fn i, {acc, prev_pref} ->
        val = if elem(arr, i) >= elem(arr, i - 1), do: prev_pref + 1, else: 1
        {[val | acc], val}
      end)
      pref = pref_list |> Enum.reverse() |> List.to_tuple()

      {suff_list, _} = Enum.reduce((n - 2)..0//-1, {[1], 1}, fn i, {acc, next_suff} ->
        val = if elem(arr, i) <= elem(arr, i + 1), do: next_suff + 1, else: 1
        {[val | acc], val}
      end)
      suff = List.to_tuple(suff_list)

      initial_max = pref |> Tuple.to_list() |> Enum.max()

      Enum.reduce(0..(n - 1)//1, initial_max, fn i, acc_ans ->
        p_val = if i > 0, do: elem(pref, i - 1), else: 0
        s_val = if i < n - 1, do: elem(suff, i + 1), else: 0
        cur = if i > 0 and i < n - 1 and elem(arr, i - 1) <= elem(arr, i + 1) do
          p_val + 1 + s_val
        else
          max(p_val + 1, s_val + 1)
        end
        max(acc_ans, cur)
      end)
    end
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(n) where n is the number of elements in the array. We perform three linear passes: one to compute the prefix array, one to compute the suffix array, and one to iterate through the array to find the maximum possible length after a replacement.
- **Space Complexity:** O(n) for storing the prefix and suffix arrays, each of which has a size equal to the input array.
