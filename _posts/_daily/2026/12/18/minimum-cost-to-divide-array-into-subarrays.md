---
layout: post
title: "Minimum Cost to Divide Array Into Subarrays"
date: 2026-12-18 09:00:00 +0900
categories: [LeetCode, Hard]
tags: ["Array", "Dynamic Programming", "Prefix Sum", "Li Chao Tree"]
difficulty: Hard
leetcode_url: https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\nlong long minimumCost(vector<int>& nums, vector<int>&\
        \ cost, int k) {\nint n = nums.size();\nvector<long long> sn(n), sc(n);\nsn[0]\
        \ = nums[0];\nsc[0] = cost[0];\nfor (int i = 1; i < n; ++i) {\n    sn[i] = sn[i\
        \ - 1] + nums[i];\n    sc[i] = sc[i - 1] + cost[i];\n}\n\nvector<long long>\
        \ dp(n + 1, 0);\nfor (int i = n - 1; i >= 0; --i) {\n    long long current_min\
        \ = -1;\n    long long sc_i_prev = (i > 0) ? sc[i - 1] : 0;\n    for (int x\
        \ = i; x < n; ++x) {\n        long long current_subarray_cost = (sn[x] + (long\
        \ long)k) * (sc[x] - sc_i_prev);\n        long long increment_cost = (long long)k\
        \ * (sc[n - 1] - sc[x]);\n        long long total = current_subarray_cost +\
        \ dp[x + 1] + increment_cost;\n        if (current_min == -1 || total < current_min)\
        \ {\n            current_min = total;\n        }\n    }\n    dp[i] = current_min;\n\
        }\nreturn dp[0];\n}\n};"
      java: "class Solution {\n    public long minimumCost(int[] nums, int[] cost, int\
        \ k) {\n        int n = nums.length;\n        long[] sn = new long[n];\n   \
        \     long[] sc = new long[n];\n        sn[0] = nums[0];\n        sc[0] = cost[0];\n\
        \        for (int i = 1; i < n; i++) {\n            sn[i] = sn[i - 1] + nums[i];\n\
        \            sc[i] = sc[i - 1] + cost[i];\n        }\n\n        long[] dp =\
        \ new long[n + 1];\n        for (int i = n - 1; i >= 0; i--) {\n           \
        \ long currentMin = Long.MAX_VALUE;\n            long sc_i_prev = (i > 0) ?\
        \ sc[i - 1] : 0;\n            for (int x = i; x < n; x++) {\n              \
        \  long currentSubarrayCost = (sn[x] + (long) k) * (sc[x] - sc_i_prev);\n  \
        \              long incrementCost = (long) k * (sc[n - 1] - sc[x]);\n      \
        \          long total = currentSubarrayCost + dp[x + 1] + incrementCost;\n \
        \               if (total < currentMin) {\n                    currentMin =\
        \ total;\n                }\n            }\n            dp[i] = currentMin;\n\
        \        }\n        return dp[0];\n    }\n}"
      python: "class Solution(object):\n    def minimumCost(self, nums, cost, k):\n\
        \        \"\"\"\n        :type nums: List[int]\n        :type cost: List[int]\n\
        \        :type k: int\n        :rtype: int\n        \"\"\"\n        n = len(nums)\n\
        \        sn = [0] * n\n        sc = [0] * n\n        sn[0] = nums[0]\n     \
        \   sc[0] = cost[0]\n        for i in range(1, n):\n            sn[i] = sn[i\
        \ - 1] + nums[i]\n            sc[i] = sc[i - 1] + cost[i]\n\n        dp = [0]\
        \ * (n + 1)\n        for i in range(n - 1, -1, -1):\n            current_min\
        \ = float('inf')\n            sc_i_prev = sc[i - 1] if i > 0 else 0\n      \
        \      for x in range(i, n):\n                # Formula: (prefixSumNums[x] +\
        \ k) * (sumCost[i..x]) + DP[x+1] + k * sumCost[x+1..n-1]\n                total\
        \ = (sn[x] + k) * (sc[x] - sc_i_prev) + dp[x + 1] + k * (sc[n - 1] - sc[x])\n\
        \                if total < current_min:\n                    current_min =\
        \ total\n            dp[i] = current_min\n        return dp[0]"
      python3: "class Solution:\n    def minimumCost(self, nums: List[int], cost: List[int],\
        \ k: int) -> int:\n        n = len(nums)\n        sn = [0] * n\n        sc =\
        \ [0] * n\n        sn[0] = nums[0]\n        sc[0] = cost[0]\n        for i in\
        \ range(1, n):\n            sn[i] = sn[i - 1] + nums[i]\n            sc[i] =\
        \ sc[i - 1] + cost[i]\n\n        dp = [0] * (n + 1)\n        for i in range(n\
        \ - 1, -1, -1):\n            current_min = float('inf')\n            sc_i_prev\
        \ = sc[i - 1] if i > 0 else 0\n            for x in range(i, n):\n         \
        \       # Formula: (prefixSumNums[x] + k) * (sumCost[i..x]) + DP[x+1] + k *\
        \ sumCost[x+1..n-1]\n                total = (sn[x] + k) * (sc[x] - sc_i_prev)\
        \ + dp[x + 1] + k * (sc[n - 1] - sc[x])\n                if total < current_min:\n\
        \                    current_min = total\n            dp[i] = current_min\n\
        \        return dp[0]"
      c: "#include <stdlib.h>\n#include <limits.h>\n\nlong long minimumCost(int* nums,\
        \ int numsSize, int* cost, int costSize, int k) {\n    int n = numsSize;\n \
        \   long long* sn = (long long*)malloc(n * sizeof(long long));\n    long long*\
        \ sc = (long long*)malloc(n * sizeof(long long));\n    sn[0] = nums[0];\n  \
        \  sc[0] = cost[0];\n    for (int i = 1; i < n; i++) {\n        sn[i] = sn[i\
        \ - 1] + (long long)nums[i];\n        sc[i] = sc[i - 1] + (long long)cost[i];\n\
        \    }\n\n    long long* dp = (long long*)malloc((n + 1) * sizeof(long long));\n\
        \    dp[n] = 0;\n\n    for (int i = n - 1; i >= 0; i--) {\n        long long\
        \ current_min = LLONG_MAX;\n        long long sc_i_prev = (i > 0) ? sc[i - 1]\
        \ : 0;\n        for (int x = i; x < n; x++) {\n            long long total =\
        \ (sn[x] + k) * (sc[x] - sc_i_prev) + dp[x + 1] + (long long)k * (sc[n - 1]\
        \ - sc[x]);\n            if (total < current_min) {\n                current_min\
        \ = total;\n            }\n        }\n        dp[i] = current_min;\n    }\n\n\
        \    long long result = dp[0];\n    free(sn);\n    free(sc);\n    free(dp);\n\
        \    return result;\n}"
      csharp: "using System;\n\npublic class Solution {\n    public long MinimumCost(int[]\
        \ nums, int[] cost, int k) {\n        int n = nums.Length;\n        long[] sn\
        \ = new long[n];\n        long[] sc = new long[n];\n        sn[0] = nums[0];\n\
        \        sc[0] = cost[0];\n        for (int i = 1; i < n; i++) {\n         \
        \   sn[i] = sn[i - 1] + (long)nums[i];\n            sc[i] = sc[i - 1] + (long)cost[i];\n\
        \        }\n\n        long[] dp = new long[n + 1];\n        dp[n] = 0;\n\n \
        \       for (int i = n - 1; i >= 0; i--) {\n            long currentMin = long.MaxValue;\n\
        \            long scIPrev = (i > 0) ? sc[i - 1] : 0;\n            for (int x\
        \ = i; x < n; x++) {\n                long total = (sn[x] + k) * (sc[x] - scIPrev)\
        \ + dp[x + 1] + (long)k * (sc[n - 1] - sc[x]);\n                if (total <\
        \ currentMin) {\n                    currentMin = total;\n                }\n\
        \            }\n            dp[i] = currentMin;\n        }\n\n        return\
        \ dp[0];\n    }\n}"
      javascript: "/**\n * @param {number[]} nums\n * @param {number[]} cost\n * @param\
        \ {number} k\n * @return {number}\n */\nvar minimumCost = function(nums, cost,\
        \ k) {\n    const n = nums.length;\n    const sn = new Array(n);\n    const\
        \ sc = new Array(n);\n    sn[0] = nums[0];\n    sc[0] = cost[0];\n    for (let\
        \ i = 1; i < n; i++) {\n        sn[i] = sn[i - 1] + nums[i];\n        sc[i]\
        \ = sc[i - 1] + cost[i];\n    }\n\n    const dp = new Array(n + 1);\n    dp[n]\
        \ = 0;\n    for (let i = n - 1; i >= 0; i--) {\n        let currentMin = Infinity;\n\
        \        const scIPrev = (i > 0) ? sc[i - 1] : 0;\n        for (let x = i; x\
        \ < n; x++) {\n            const total = (sn[x] + k) * (sc[x] - scIPrev) + dp[x\
        \ + 1] + k * (sc[n - 1] - sc[x]);\n            if (total < currentMin) {\n \
        \               currentMin = total;\n            }\n        }\n        dp[i]\
        \ = currentMin;\n    }\n\n    return dp[0];\n};"
      typescript: "function minimumCost(nums: number[], cost: number[], k: number):\
        \ number {\n    const n = nums.length;\n    const sn = new Array(n).fill(0);\n\
        \    const sc = new Array(n).fill(0);\n    sn[0] = nums[0];\n    sc[0] = cost[0];\n\
        \    for (let i = 1; i < n; i++) {\n        sn[i] = sn[i - 1] + nums[i];\n \
        \       sc[i] = sc[i - 1] + cost[i];\n    }\n\n    const dp = new Array(n +\
        \ 1).fill(0);\n    for (let i = n - 1; i >= 0; i--) {\n        let currentMin\
        \ = Infinity;\n        const sc_i_prev = i > 0 ? sc[i - 1] : 0;\n        for\
        \ (let x = i; x < n; x++) {\n            const total = (sn[x] + k) * (sc[x]\
        \ - sc_i_prev) + dp[x + 1] + k * (sc[n - 1] - sc[x]);\n            if (total\
        \ < currentMin) {\n                currentMin = total;\n            }\n    \
        \    }\n        dp[i] = currentMin;\n    }\n    return dp[0];\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer[] $nums\n     * @param\
        \ Integer[] $cost\n     * @param Integer $k\n     * @return Integer\n     */\n\
        \    function minimumCost($nums, $cost, $k) {\n        $n = count($nums);\n\
        \        $sn = array_fill(0, $n, 0);\n        $sc = array_fill(0, $n, 0);\n\
        \        $sn[0] = $nums[0];\n        $sc[0] = $cost[0];\n        for ($i = 1;\
        \ $i < $n; $i++) {\n            $sn[$i] = $sn[$i - 1] + $nums[$i];\n       \
        \     $sc[$i] = $sc[$i - 1] + $cost[$i];\n        }\n\n        $dp = array_fill(0,\
        \ $n + 1, 0);\n        for ($i = $n - 1; $i >= 0; $i--) {\n            $current_min\
        \ = PHP_INT_MAX;\n            $sc_i_prev = ($i > 0) ? $sc[$i - 1] : 0;\n   \
        \         for ($x = $i; $x < $n; $x++) {\n                $total = ($sn[$x]\
        \ + $k) * ($sc[$x] - $sc_i_prev) + $dp[$x + 1] + $k * ($sc[$n - 1] - $sc[$x]);\n\
        \                if ($total < $current_min) {\n                    $current_min\
        \ = $total;\n                }\n            }\n            $dp[$i] = $current_min;\n\
        \        }\n        return $dp[0];\n    }\n}"
      swift: "class Solution {\n    func minimumCost(_ nums: [Int], _ cost: [Int], _\
        \ k: Int) -> Int {\n        let n = nums.count\n        var sn = Array(repeating:\
        \ 0, count: n)\n        var sc = Array(repeating: 0, count: n)\n        sn[0]\
        \ = nums[0]\n        sc[0] = cost[0]\n        for i in 1..<n {\n           \
        \ sn[i] = sn[i - 1] + nums[i]\n            sc[i] = sc[i - 1] + cost[i]\n   \
        \     }\n\n        var dp = Array(repeating: 0, count: n + 1)\n        for i\
        \ in (0..<n).reversed() {\n            var currentMin = Int.max\n          \
        \  let sc_i_prev = i > 0 ? sc[i - 1] : 0\n            for x in i..<n {\n   \
        \             let total = (sn[x] + k) * (sc[x] - sc_i_prev) + dp[x + 1] + k\
        \ * (sc[n - 1] - sc[x])\n                if total < currentMin {\n         \
        \           currentMin = total\n                }\n            }\n         \
        \   dp[i] = currentMin\n        }\n        return dp[0]\n    }\n}"
      kotlin: "class Solution {\n    fun minimumCost(nums: IntArray, cost: IntArray,\
        \ k: Int): Long {\n        val n = nums.size\n        val sn = LongArray(n)\n\
        \        val sc = LongArray(n)\n        sn[0] = nums[0].toLong()\n        sc[0]\
        \ = cost[0].toLong()\n        for (i in 1 until n) {\n            sn[i] = sn[i\
        \ - 1] + nums[i].toLong()\n            sc[i] = sc[i - 1] + cost[i].toLong()\n\
        \        }\n\n        val dp = LongArray(n + 1)\n        for (i in n - 1 downTo\
        \ 0) {\n            var currentMin = Long.MAX_VALUE\n            val scIPrev\
        \ = if (i > 0) sc[i - 1] else 0L\n            for (x in i until n) {\n     \
        \           val total = (sn[x] + k.toLong()) * (sc[x] - scIPrev) + dp[x + 1]\
        \ + k.toLong() * (sc[n - 1] - sc[x])\n                if (total < currentMin)\
        \ {\n                    currentMin = total\n                }\n           \
        \ }\n            dp[i] = currentMin\n        }\n        return dp[0]\n    }\n\
        }"
      dart: "class Solution {\n  int minimumCost(List<int> nums, List<int> cost, int\
        \ k) {\n    int n = nums.length;\n    List<int> sn = List<int>.filled(n, 0);\n\
        \    List<int> sc = List<int>.filled(n, 0);\n    sn[0] = nums[0];\n    sc[0]\
        \ = cost[0];\n    for (int i = 1; i < n; i++) {\n      sn[i] = sn[i - 1] + nums[i];\n\
        \      sc[i] = sc[i - 1] + cost[i];\n    }\n\n    List<int> dp = List<int>.filled(n\
        \ + 1, 0);\n    for (int i = n - 1; i >= 0; i--) {\n      int currentMin = -1;\n\
        \      int scIPrev = (i > 0) ? sc[i - 1] : 0;\n      for (int x = i; x < n;\
        \ x++) {\n        int total = (sn[x] + k) * (sc[x] - scIPrev) + dp[x + 1] +\
        \ k * (sc[n - 1] - sc[x]);\n        if (currentMin == -1 || total < currentMin)\
        \ {\n          currentMin = total;\n        }\n      }\n      dp[i] = currentMin;\n\
        \    }\n    return dp[0];\n  }\n}"
      go: "func minimumCost(nums []int, cost []int, k int) int64 {\n\tn := len(nums)\n\
        \tsn := make([]int64, n)\n\tsc := make([]int64, n)\n\tsn[0] = int64(nums[0])\n\
        \tsc[0] = int64(cost[0])\n\tfor i := 1; i < n; i++ {\n\t\tsn[i] = sn[i-1] +\
        \ int64(nums[i])\n\t\tsc[i] = sc[i-1] + int64(cost[i])\n\t}\n\n\tdp := make([]int64,\
        \ n+1)\n\tfor i := n - 1; i >= 0; i-- {\n\t\tvar currentMin int64 = -1\n\t\t\
        var scIPrev int64 = 0\n\t\tif i > 0 {\n\t\t\tscIPrev = sc[i-1]\n\t\t}\n\t\t\
        for x := i; x < n; x++ {\n\t\t\ttotal := (sn[x] + int64(k)) * (sc[x] - scIPrev)\
        \ + dp[x+1] + int64(k)*(sc[n-1]-sc[x])\n\t\t\tif currentMin == -1 || total <\
        \ currentMin {\n\t\t\t\tcurrentMin = total\n\t\t\t}\n\t\t}\n\t\tdp[i] = currentMin\n\
        \t}\n\treturn dp[0]\n}"
      ruby: "# @param {Integer[]} nums\n# @param {Integer[]} cost\n# @param {Integer}\
        \ k\n# @return {Integer}\ndef minimum_cost(nums, cost, k)\n  n = nums.length\n\
        \  sn = Array.new(n, 0)\n  sc = Array.new(n, 0)\n  sn[0] = nums[0]\n  sc[0]\
        \ = cost[0]\n  (1...n).each do |i|\n    sn[i] = sn[i - 1] + nums[i]\n    sc[i]\
        \ = sc[i - 1] + cost[i]\n  end\n\n  dp = Array.new(n + 1, 0)\n  (n - 1).downto(0)\
        \ do |i|\n    current_min = Float::INFINITY\n    sc_i_prev = i > 0 ? sc[i -\
        \ 1] : 0\n    (i...n).each do |x|\n      total = (sn[x] + k) * (sc[x] - sc_i_prev)\
        \ + dp[x + 1] + k * (sc[n - 1] - sc[x])\n      current_min = total if total\
        \ < current_min\n    end\n    dp[i] = current_min\n  end\n  dp[0]\nend"
      scala: "object Solution {\n    def minimumCost(nums: Array[Int], cost: Array[Int],\
        \ k: Int): Long = {\n        val n = nums.length\n        val sn = new Array[Long](n)\n\
        \        val sc = new Array[Long](n)\n        sn(0) = nums(0).toLong\n     \
        \   sc(0) = cost(0).toLong\n        for (i <- 1 until n) {\n            sn(i)\
        \ = sn(i - 1) + nums(i).toLong\n            sc(i) = sc(i - 1) + cost(i).toLong\n\
        \        }\n\n        val dp = new Array[Long](n + 1)\n        dp(n) = 0L\n\
        \        for (i <- (n - 1) to 0 by -1) {\n            var currentMin = Long.MaxValue\n\
        \            val scIPrev = if (i > 0) sc(i - 1) else 0L\n            for (x\
        \ <- i until n) {\n                val total = (sn(x) + k.toLong) * (sc(x) -\
        \ scIPrev) + dp(x + 1) + k.toLong * (sc(n - 1) - sc(x))\n                if\
        \ (total < currentMin) {\n                    currentMin = total\n         \
        \       }\n            }\n            dp(i) = currentMin\n        }\n      \
        \  dp(0)\n    }\n}"
      rust: "impl Solution {\n    pub fn minimum_cost(nums: Vec<i32>, cost: Vec<i32>,\
        \ k: i32) -> i64 {\n        let n = nums.len();\n        let mut sn = vec![0i64;\
        \ n];\n        let mut sc = vec![0i64; n];\n        let mut current_sn = 0i64;\n\
        \        let mut current_sc = 0i64;\n        for i in 0..n {\n            current_sn\
        \ += nums[i] as i64;\n            current_sc += cost[i] as i64;\n          \
        \  sn[i] = current_sn;\n            sc[i] = current_sc;\n        }\n\n     \
        \   let mut dp = vec![0i64; n + 1];\n        let k64 = k as i64;\n        let\
        \ total_sc = sc[n - 1];\n\n        for i in (0..n).rev() {\n            let\
        \ mut min_val: i64 = -1;\n            let sc_i_prev = if i > 0 { sc[i - 1] }\
        \ else { 0 };\n            for x in i..n {\n                let total = (sn[x]\
        \ + k64) * (sc[x] - sc_i_prev) + dp[x + 1] + k64 * (total_sc - sc[x]);\n   \
        \             if min_val == -1 || total < min_val {\n                    min_val\
        \ = total;\n                }\n            }\n            dp[i] = min_val;\n\
        \        }\n        dp[0]\n    }\n}"
      racket: "(define/contract (minimum-cost nums cost k)\n  (-> (listof exact-integer?)\
        \ (listof exact-integer?) exact-integer? exact-integer?)\n  (let* ([n (length\
        \ nums)]\n         [nums-vec (list->vector nums)]\n         [cost-vec (list->vector\
        \ cost)]\n         [sn (make-vector n 0)]\n         [sc (make-vector n 0)]\n\
        \         [dp (make-vector (+ n 1) 0)])\n    (vector-set! sn 0 (vector-ref nums-vec\
        \ 0))\n    (vector-set! sc 0 (vector-ref cost-vec 0))\n    (for ([i (in-range\
        \ 1 n)])\n      (vector-set! sn i (+ (vector-ref sn (- i 1)) (vector-ref nums-vec\
        \ i)))\n      (vector-set! sc i (+ (vector-ref sc (- i 1)) (vector-ref cost-vec\
        \ i))))\n\n    (for ([i (in-range (- n 1) -1 -1)])\n      (let ([sc-i-prev (if\
        \ (> i 0) (vector-ref sc (- i 1)) 0)]\n            [min-val #f])\n        (for\
        \ ([x (in-range i n)])\n          (let* ([sn-x (vector-ref sn x)]\n        \
        \         [sc-x (vector-ref sc x)]\n                 [sc-n-1 (vector-ref sc\
        \ (- n 1))]\n                 [dp-x-plus-1 (vector-ref dp (+ x 1))]\n      \
        \           [total (+ (* (+ sn-x k) (- sc-x sc-i-prev)) \n                 \
        \          dp-x-plus-1 \n                           (* k (- sc-n-1 sc-x)))])\n\
        \            (if (or (not min-val) (< total min-val))\n                (set!\
        \ min-val total)\n                #t)))\n        (vector-set! dp i min-val)))\n\
        \    (vector-ref dp 0)))"
      erlang: "-spec minimum_cost(Nums :: [integer()], Cost :: [integer()], K :: integer())\
        \ -> integer().\nminimum_cost(Nums, Cost, K) ->\n    N = length(Nums),\n   \
        \ NumsTup = list_to_tuple(Nums),\n    CostTup = list_to_tuple(Cost),\n    {SNList,\
        \ SCList, _, _} = lists:foldl(fun(Idx, {AccN, AccC, LastN, LastC}) ->\n    \
        \    NewN = LastN + element(Idx, NumsTup),\n        NewC = LastC + element(Idx,\
        \ CostTup),\n        {[NewN | AccN], [NewC | AccC], NewN, NewC}\n    end, {[],\
        \ [], 0, 0}, lists:seq(1, N)),\n    SNTuple = list_to_tuple(lists:reverse(SNList)),\n\
        \    SCTuple = list_to_tuple(lists:reverse(SCList)),\n    compute_dp(N - 1,\
        \ N, SNTuple, SCTuple, K, #{N => 0}).\n\ncompute_dp(I, N, SNTuple, SCTuple,\
        \ K, DpMap) when I >= 0 ->\n    ScIPrev = if I > 0 -> element(I, SCTuple); true\
        \ -> 0 end,\n    ScNMinus1 = element(N, SCTuple),\n    MinVal = find_min(I,\
        \ N, SNTuple, SCTuple, K, DpMap, ScIPrev, ScNMinus1, undefined),\n    compute_dp(I\
        \ - 1, N, SNTuple, SCTuple, K, maps:put(I, MinVal, DpMap));\ncompute_dp(_I,\
        \ _N, _SNTuple, _SCTuple, _K, DpMap) ->\n    maps:get(0, DpMap).\n\nfind_min(X,\
        \ N, SNTuple, SCTuple, K, DpMap, ScIPrev, ScNMinus1, MinVal) when X < N ->\n\
        \    SnX = element(X + 1, SNTuple),\n    ScX = element(X + 1, SCTuple),\n  \
        \  DpXPlus1 = maps:get(X + 1, DpMap),\n    Total = (SnX + K) * (ScX - ScIPrev)\
        \ + DpXPlus1 + K * (ScNMinus1 - ScX),\n    NewMin = case MinVal of\n       \
        \ undefined -> Total;\n        _ when Total < MinVal -> Total;\n        _ ->\
        \ MinVal\n    end,\n    find_min(X + 1, N, SNTuple, SCTuple, K, DpMap, ScIPrev,\
        \ ScNMinus1, NewMin);\nfind_min(_X, _N, _SNTuple, _SCTuple, _K, _DpMap, _ScIPrev,\
        \ _ScNMinus1, MinVal) ->\n    MinVal."
      elixir: "defmodule Solution do\n  @spec minimum_cost(nums :: [integer], cost ::\
        \ [integer], k :: integer) :: integer\n  def minimum_cost(nums, cost, k) do\n\
        \    n = length(nums)\n    nums_vec = List.to_tuple(nums)\n    cost_vec = List.to_tuple(cost)\n\
        \n    {sn_list, sc_list, _, _} = Enum.reduce(0..n-1, {[], [], 0, 0}, fn i, {sn_acc,\
        \ sc_acc, ln, lc} ->\n      nn = ln + elem(nums_vec, i)\n      nc = lc + elem(cost_vec,\
        \ i)\n      {[nn | sn_acc], [nc | sc_acc], nn, nc}\n    end)\n\n    sn = sn_list\
        \ |> Enum.reverse() |> List.to_tuple()\n    sc = sc_list |> Enum.reverse() |>\
        \ List.to_tuple()\n    sc_n_minus_1 = elem(sc, n - 1)\n\n    dp = Enum.reduce((n\
        \ - 1)..0, %{n => 0}, fn i, dp_acc ->\n      sc_i_prev = if i > 0, do: elem(sc,\
        \ i - 1), else: 0\n\n      current_min = Enum.reduce(i..(n - 1), nil, fn x,\
        \ min_v ->\n        total = (elem(sn, x) + k) * (elem(sc, x) - sc_i_prev) +\
        \ Map.get(dp_acc, x + 1) + k * (sc_n_minus_1 - elem(sc, x))\n        if min_v\
        \ == nil or total < min_v, do: total, else: min_v\n      end)\n\n      Map.put(dp_acc,\
        \ i, current_min)\n    end)\n\n    Map.get(dp, 0)\n  end\nend"
    approach: 'The problem can be solved using dynamic programming with a suffix-based
      approach. Let $DP[i]$ be the minimum cost to divide the suffix of the array starting
      at index $i$, assuming that the first subarray in this suffix has a relative index
      of 1. The key insight lies in how the total cost changes when we prepend a new
      subarray: if a suffix starting at $x+1$ has a cost $DP[x+1]$, and we add a new
      first subarray from $i$ to $x$, all subsequent subarrays in the suffix have their
      indices increased by 1. This increment adds $k \times \text{SumCost}(x+1 \dots
      n-1)$ to the total cost because each subsequent subarray''s cost is multiplied
      by $(k \cdot (j+1))$ instead of $(k \cdot j)$.


      Based on this intuition, the recurrence relation is $DP[i] = \min_{i \le x < n}
      \{ (S_n[x] + k) \cdot (S_c[x] - S_c[i-1]) + DP[x+1] + k \cdot (S_c[n-1] - S_c[x])
      \}$, where $S_n$ and $S_c$ are the prefix sums of `nums` and `cost` respectively.
      By iterating from $n-1$ down to 0, we can compute each $DP[i]$ in $O(n)$ time
      by checking all possible split points $x$. The base case is $DP[n] = 0$. The final
      answer is $DP[0]$, representing the minimum cost to divide the entire array starting
      with the first subarray.'
    time_complexity: O(N^2) where N is the length of the input arrays. We compute N
      states in the DP table, and each state requires a linear scan from the current
      index to the end of the array to find the optimal split point.
    space_complexity: O(N) because we store the DP table and the prefix sum arrays for
      both nums and cost, each of which has a size proportional to N.
    elapsed_time: 287.9281668663025
    model: gemini-3-flash-preview
    generated_at: 2026-12-18 03:33:03 UTC
---

## Problem #3500: Minimum Cost to Divide Array Into Subarrays

**Difficulty:** Hard

**Topics:** Array, Dynamic Programming, Prefix Sum, Li Chao Tree

## Problem Description

<p>You are given two integer arrays, <code>nums</code> and <code>cost</code>, of the same size, and an integer <code>k</code>.</p>

<p>You can divide <code>nums</code> into <span data-keyword="subarray-nonempty">subarrays</span>. The cost of the <code>i<sup>th</sup></code> subarray consisting of elements <code>nums[l..r]</code> is:</p>

<ul>
	<li><code>(nums[0] + nums[1] + ... + nums[r] + k * i) * (cost[l] + cost[l + 1] + ... + cost[r])</code>.</li>
</ul>

<p><strong>Note</strong> that <code>i</code> represents the order of the subarray: 1 for the first subarray, 2 for the second, and so on.</p>

<p>Return the <strong>minimum</strong> total cost possible from any valid division.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [3,1,4], cost = [4,6,6], k = 1</span></p>

<p><strong>Output:</strong> <span class="example-io">110</span></p>

<p><strong>Explanation:</strong></p>
The minimum total cost possible can be achieved by dividing <code>nums</code> into subarrays <code>[3, 1]</code> and <code>[4]</code>.

<ul>
	<li>The cost of the first subarray <code>[3,1]</code> is <code>(3 + 1 + 1 * 1) * (4 + 6) = 50</code>.</li>
	<li>The cost of the second subarray <code>[4]</code> is <code>(3 + 1 + 4 + 1 * 2) * 6 = 60</code>.</li>
</ul>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [4,8,5,1,14,2,2,12,1], cost = [7,2,8,4,2,2,1,1,2], k = 7</span></p>

<p><strong>Output:</strong> 985</p>

<p><strong>Explanation:</strong></p>
The minimum total cost possible can be achieved by dividing <code>nums</code> into subarrays <code>[4, 8, 5, 1]</code>, <code>[14, 2, 2]</code>, and <code>[12, 1]</code>.

<ul>
	<li>The cost of the first subarray <code>[4, 8, 5, 1]</code> is <code>(4 + 8 + 5 + 1 + 7 * 1) * (7 + 2 + 8 + 4) = 525</code>.</li>
	<li>The cost of the second subarray <code>[14, 2, 2]</code> is <code>(4 + 8 + 5 + 1 + 14 + 2 + 2 + 7 * 2) * (2 + 2 + 1) = 250</code>.</li>
	<li>The cost of the third subarray <code>[12, 1]</code> is <code>(4 + 8 + 5 + 1 + 14 + 2 + 2 + 12 + 1 + 7 * 3) * (1 + 2) = 210</code>.</li>
</ul>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 1000</code></li>
	<li><code>cost.length == nums.length</code></li>
	<li><code>1 &lt;= nums[i], cost[i] &lt;= 1000</code></li>
	<li><code>1 &lt;= k &lt;= 1000</code></li>
</ul>


## Hints

1. `dp[i]` is the minimum cost to split the array suffix starting at `i`.

2. Observe that no matter how many subarrays we have, if we have the first subarray on the left, the total cost of the previous subarrays increases by `k * total_cost_of_the_subarray`. This is because when we increase `i` to `(i + 1)`, the cost increase is just the suffix sum of the cost array.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The problem can be solved using dynamic programming with a suffix-based approach. Let $DP[i]$ be the minimum cost to divide the suffix of the array starting at index $i$, assuming that the first subarray in this suffix has a relative index of 1. The key insight lies in how the total cost changes when we prepend a new subarray: if a suffix starting at $x+1$ has a cost $DP[x+1]$, and we add a new first subarray from $i$ to $x$, all subsequent subarrays in the suffix have their indices increased by 1. This increment adds $k \times \text{SumCost}(x+1 \dots n-1)$ to the total cost because each subsequent subarray's cost is multiplied by $(k \cdot (j+1))$ instead of $(k \cdot j)$.

Based on this intuition, the recurrence relation is $DP[i] = \min_{i \le x < n} \{ (S_n[x] + k) \cdot (S_c[x] - S_c[i-1]) + DP[x+1] + k \cdot (S_c[n-1] - S_c[x]) \}$, where $S_n$ and $S_c$ are the prefix sums of `nums` and `cost` respectively. By iterating from $n-1$ down to 0, we can compute each $DP[i]$ in $O(n)$ time by checking all possible split points $x$. The base case is $DP[n] = 0$. The final answer is $DP[0]$, representing the minimum cost to divide the entire array starting with the first subarray.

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
long long minimumCost(vector<int>& nums, vector<int>& cost, int k) {
int n = nums.size();
vector<long long> sn(n), sc(n);
sn[0] = nums[0];
sc[0] = cost[0];
for (int i = 1; i < n; ++i) {
    sn[i] = sn[i - 1] + nums[i];
    sc[i] = sc[i - 1] + cost[i];
}

vector<long long> dp(n + 1, 0);
for (int i = n - 1; i >= 0; --i) {
    long long current_min = -1;
    long long sc_i_prev = (i > 0) ? sc[i - 1] : 0;
    for (int x = i; x < n; ++x) {
        long long current_subarray_cost = (sn[x] + (long long)k) * (sc[x] - sc_i_prev);
        long long increment_cost = (long long)k * (sc[n - 1] - sc[x]);
        long long total = current_subarray_cost + dp[x + 1] + increment_cost;
        if (current_min == -1 || total < current_min) {
            current_min = total;
        }
    }
    dp[i] = current_min;
}
return dp[0];
}
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public long minimumCost(int[] nums, int[] cost, int k) {
        int n = nums.length;
        long[] sn = new long[n];
        long[] sc = new long[n];
        sn[0] = nums[0];
        sc[0] = cost[0];
        for (int i = 1; i < n; i++) {
            sn[i] = sn[i - 1] + nums[i];
            sc[i] = sc[i - 1] + cost[i];
        }

        long[] dp = new long[n + 1];
        for (int i = n - 1; i >= 0; i--) {
            long currentMin = Long.MAX_VALUE;
            long sc_i_prev = (i > 0) ? sc[i - 1] : 0;
            for (int x = i; x < n; x++) {
                long currentSubarrayCost = (sn[x] + (long) k) * (sc[x] - sc_i_prev);
                long incrementCost = (long) k * (sc[n - 1] - sc[x]);
                long total = currentSubarrayCost + dp[x + 1] + incrementCost;
                if (total < currentMin) {
                    currentMin = total;
                }
            }
            dp[i] = currentMin;
        }
        return dp[0];
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        sn = [0] * n
        sc = [0] * n
        sn[0] = nums[0]
        sc[0] = cost[0]
        for i in range(1, n):
            sn[i] = sn[i - 1] + nums[i]
            sc[i] = sc[i - 1] + cost[i]

        dp = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            current_min = float('inf')
            sc_i_prev = sc[i - 1] if i > 0 else 0
            for x in range(i, n):
                # Formula: (prefixSumNums[x] + k) * (sumCost[i..x]) + DP[x+1] + k * sumCost[x+1..n-1]
                total = (sn[x] + k) * (sc[x] - sc_i_prev) + dp[x + 1] + k * (sc[n - 1] - sc[x])
                if total < current_min:
                    current_min = total
            dp[i] = current_min
        return dp[0]
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        sn = [0] * n
        sc = [0] * n
        sn[0] = nums[0]
        sc[0] = cost[0]
        for i in range(1, n):
            sn[i] = sn[i - 1] + nums[i]
            sc[i] = sc[i - 1] + cost[i]

        dp = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            current_min = float('inf')
            sc_i_prev = sc[i - 1] if i > 0 else 0
            for x in range(i, n):
                # Formula: (prefixSumNums[x] + k) * (sumCost[i..x]) + DP[x+1] + k * sumCost[x+1..n-1]
                total = (sn[x] + k) * (sc[x] - sc_i_prev) + dp[x + 1] + k * (sc[n - 1] - sc[x])
                if total < current_min:
                    current_min = total
            dp[i] = current_min
        return dp[0]
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
#include <stdlib.h>
#include <limits.h>

long long minimumCost(int* nums, int numsSize, int* cost, int costSize, int k) {
    int n = numsSize;
    long long* sn = (long long*)malloc(n * sizeof(long long));
    long long* sc = (long long*)malloc(n * sizeof(long long));
    sn[0] = nums[0];
    sc[0] = cost[0];
    for (int i = 1; i < n; i++) {
        sn[i] = sn[i - 1] + (long long)nums[i];
        sc[i] = sc[i - 1] + (long long)cost[i];
    }

    long long* dp = (long long*)malloc((n + 1) * sizeof(long long));
    dp[n] = 0;

    for (int i = n - 1; i >= 0; i--) {
        long long current_min = LLONG_MAX;
        long long sc_i_prev = (i > 0) ? sc[i - 1] : 0;
        for (int x = i; x < n; x++) {
            long long total = (sn[x] + k) * (sc[x] - sc_i_prev) + dp[x + 1] + (long long)k * (sc[n - 1] - sc[x]);
            if (total < current_min) {
                current_min = total;
            }
        }
        dp[i] = current_min;
    }

    long long result = dp[0];
    free(sn);
    free(sc);
    free(dp);
    return result;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
using System;

public class Solution {
    public long MinimumCost(int[] nums, int[] cost, int k) {
        int n = nums.Length;
        long[] sn = new long[n];
        long[] sc = new long[n];
        sn[0] = nums[0];
        sc[0] = cost[0];
        for (int i = 1; i < n; i++) {
            sn[i] = sn[i - 1] + (long)nums[i];
            sc[i] = sc[i - 1] + (long)cost[i];
        }

        long[] dp = new long[n + 1];
        dp[n] = 0;

        for (int i = n - 1; i >= 0; i--) {
            long currentMin = long.MaxValue;
            long scIPrev = (i > 0) ? sc[i - 1] : 0;
            for (int x = i; x < n; x++) {
                long total = (sn[x] + k) * (sc[x] - scIPrev) + dp[x + 1] + (long)k * (sc[n - 1] - sc[x]);
                if (total < currentMin) {
                    currentMin = total;
                }
            }
            dp[i] = currentMin;
        }

        return dp[0];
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
 * @param {number[]} cost
 * @param {number} k
 * @return {number}
 */
var minimumCost = function(nums, cost, k) {
    const n = nums.length;
    const sn = new Array(n);
    const sc = new Array(n);
    sn[0] = nums[0];
    sc[0] = cost[0];
    for (let i = 1; i < n; i++) {
        sn[i] = sn[i - 1] + nums[i];
        sc[i] = sc[i - 1] + cost[i];
    }

    const dp = new Array(n + 1);
    dp[n] = 0;
    for (let i = n - 1; i >= 0; i--) {
        let currentMin = Infinity;
        const scIPrev = (i > 0) ? sc[i - 1] : 0;
        for (let x = i; x < n; x++) {
            const total = (sn[x] + k) * (sc[x] - scIPrev) + dp[x + 1] + k * (sc[n - 1] - sc[x]);
            if (total < currentMin) {
                currentMin = total;
            }
        }
        dp[i] = currentMin;
    }

    return dp[0];
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function minimumCost(nums: number[], cost: number[], k: number): number {
    const n = nums.length;
    const sn = new Array(n).fill(0);
    const sc = new Array(n).fill(0);
    sn[0] = nums[0];
    sc[0] = cost[0];
    for (let i = 1; i < n; i++) {
        sn[i] = sn[i - 1] + nums[i];
        sc[i] = sc[i - 1] + cost[i];
    }

    const dp = new Array(n + 1).fill(0);
    for (let i = n - 1; i >= 0; i--) {
        let currentMin = Infinity;
        const sc_i_prev = i > 0 ? sc[i - 1] : 0;
        for (let x = i; x < n; x++) {
            const total = (sn[x] + k) * (sc[x] - sc_i_prev) + dp[x + 1] + k * (sc[n - 1] - sc[x]);
            if (total < currentMin) {
                currentMin = total;
            }
        }
        dp[i] = currentMin;
    }
    return dp[0];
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
     * @param Integer[] $cost
     * @param Integer $k
     * @return Integer
     */
    function minimumCost($nums, $cost, $k) {
        $n = count($nums);
        $sn = array_fill(0, $n, 0);
        $sc = array_fill(0, $n, 0);
        $sn[0] = $nums[0];
        $sc[0] = $cost[0];
        for ($i = 1; $i < $n; $i++) {
            $sn[$i] = $sn[$i - 1] + $nums[$i];
            $sc[$i] = $sc[$i - 1] + $cost[$i];
        }

        $dp = array_fill(0, $n + 1, 0);
        for ($i = $n - 1; $i >= 0; $i--) {
            $current_min = PHP_INT_MAX;
            $sc_i_prev = ($i > 0) ? $sc[$i - 1] : 0;
            for ($x = $i; $x < $n; $x++) {
                $total = ($sn[$x] + $k) * ($sc[$x] - $sc_i_prev) + $dp[$x + 1] + $k * ($sc[$n - 1] - $sc[$x]);
                if ($total < $current_min) {
                    $current_min = $total;
                }
            }
            $dp[$i] = $current_min;
        }
        return $dp[0];
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func minimumCost(_ nums: [Int], _ cost: [Int], _ k: Int) -> Int {
        let n = nums.count
        var sn = Array(repeating: 0, count: n)
        var sc = Array(repeating: 0, count: n)
        sn[0] = nums[0]
        sc[0] = cost[0]
        for i in 1..<n {
            sn[i] = sn[i - 1] + nums[i]
            sc[i] = sc[i - 1] + cost[i]
        }

        var dp = Array(repeating: 0, count: n + 1)
        for i in (0..<n).reversed() {
            var currentMin = Int.max
            let sc_i_prev = i > 0 ? sc[i - 1] : 0
            for x in i..<n {
                let total = (sn[x] + k) * (sc[x] - sc_i_prev) + dp[x + 1] + k * (sc[n - 1] - sc[x])
                if total < currentMin {
                    currentMin = total
                }
            }
            dp[i] = currentMin
        }
        return dp[0]
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun minimumCost(nums: IntArray, cost: IntArray, k: Int): Long {
        val n = nums.size
        val sn = LongArray(n)
        val sc = LongArray(n)
        sn[0] = nums[0].toLong()
        sc[0] = cost[0].toLong()
        for (i in 1 until n) {
            sn[i] = sn[i - 1] + nums[i].toLong()
            sc[i] = sc[i - 1] + cost[i].toLong()
        }

        val dp = LongArray(n + 1)
        for (i in n - 1 downTo 0) {
            var currentMin = Long.MAX_VALUE
            val scIPrev = if (i > 0) sc[i - 1] else 0L
            for (x in i until n) {
                val total = (sn[x] + k.toLong()) * (sc[x] - scIPrev) + dp[x + 1] + k.toLong() * (sc[n - 1] - sc[x])
                if (total < currentMin) {
                    currentMin = total
                }
            }
            dp[i] = currentMin
        }
        return dp[0]
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  int minimumCost(List<int> nums, List<int> cost, int k) {
    int n = nums.length;
    List<int> sn = List<int>.filled(n, 0);
    List<int> sc = List<int>.filled(n, 0);
    sn[0] = nums[0];
    sc[0] = cost[0];
    for (int i = 1; i < n; i++) {
      sn[i] = sn[i - 1] + nums[i];
      sc[i] = sc[i - 1] + cost[i];
    }

    List<int> dp = List<int>.filled(n + 1, 0);
    for (int i = n - 1; i >= 0; i--) {
      int currentMin = -1;
      int scIPrev = (i > 0) ? sc[i - 1] : 0;
      for (int x = i; x < n; x++) {
        int total = (sn[x] + k) * (sc[x] - scIPrev) + dp[x + 1] + k * (sc[n - 1] - sc[x]);
        if (currentMin == -1 || total < currentMin) {
          currentMin = total;
        }
      }
      dp[i] = currentMin;
    }
    return dp[0];
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func minimumCost(nums []int, cost []int, k int) int64 {
	n := len(nums)
	sn := make([]int64, n)
	sc := make([]int64, n)
	sn[0] = int64(nums[0])
	sc[0] = int64(cost[0])
	for i := 1; i < n; i++ {
		sn[i] = sn[i-1] + int64(nums[i])
		sc[i] = sc[i-1] + int64(cost[i])
	}

	dp := make([]int64, n+1)
	for i := n - 1; i >= 0; i-- {
		var currentMin int64 = -1
		var scIPrev int64 = 0
		if i > 0 {
			scIPrev = sc[i-1]
		}
		for x := i; x < n; x++ {
			total := (sn[x] + int64(k)) * (sc[x] - scIPrev) + dp[x+1] + int64(k)*(sc[n-1]-sc[x])
			if currentMin == -1 || total < currentMin {
				currentMin = total
			}
		}
		dp[i] = currentMin
	}
	return dp[0]
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer[]} nums
# @param {Integer[]} cost
# @param {Integer} k
# @return {Integer}
def minimum_cost(nums, cost, k)
  n = nums.length
  sn = Array.new(n, 0)
  sc = Array.new(n, 0)
  sn[0] = nums[0]
  sc[0] = cost[0]
  (1...n).each do |i|
    sn[i] = sn[i - 1] + nums[i]
    sc[i] = sc[i - 1] + cost[i]
  end

  dp = Array.new(n + 1, 0)
  (n - 1).downto(0) do |i|
    current_min = Float::INFINITY
    sc_i_prev = i > 0 ? sc[i - 1] : 0
    (i...n).each do |x|
      total = (sn[x] + k) * (sc[x] - sc_i_prev) + dp[x + 1] + k * (sc[n - 1] - sc[x])
      current_min = total if total < current_min
    end
    dp[i] = current_min
  end
  dp[0]
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def minimumCost(nums: Array[Int], cost: Array[Int], k: Int): Long = {
        val n = nums.length
        val sn = new Array[Long](n)
        val sc = new Array[Long](n)
        sn(0) = nums(0).toLong
        sc(0) = cost(0).toLong
        for (i <- 1 until n) {
            sn(i) = sn(i - 1) + nums(i).toLong
            sc(i) = sc(i - 1) + cost(i).toLong
        }

        val dp = new Array[Long](n + 1)
        dp(n) = 0L
        for (i <- (n - 1) to 0 by -1) {
            var currentMin = Long.MaxValue
            val scIPrev = if (i > 0) sc(i - 1) else 0L
            for (x <- i until n) {
                val total = (sn(x) + k.toLong) * (sc(x) - scIPrev) + dp(x + 1) + k.toLong * (sc(n - 1) - sc(x))
                if (total < currentMin) {
                    currentMin = total
                }
            }
            dp(i) = currentMin
        }
        dp(0)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn minimum_cost(nums: Vec<i32>, cost: Vec<i32>, k: i32) -> i64 {
        let n = nums.len();
        let mut sn = vec![0i64; n];
        let mut sc = vec![0i64; n];
        let mut current_sn = 0i64;
        let mut current_sc = 0i64;
        for i in 0..n {
            current_sn += nums[i] as i64;
            current_sc += cost[i] as i64;
            sn[i] = current_sn;
            sc[i] = current_sc;
        }

        let mut dp = vec![0i64; n + 1];
        let k64 = k as i64;
        let total_sc = sc[n - 1];

        for i in (0..n).rev() {
            let mut min_val: i64 = -1;
            let sc_i_prev = if i > 0 { sc[i - 1] } else { 0 };
            for x in i..n {
                let total = (sn[x] + k64) * (sc[x] - sc_i_prev) + dp[x + 1] + k64 * (total_sc - sc[x]);
                if min_val == -1 || total < min_val {
                    min_val = total;
                }
            }
            dp[i] = min_val;
        }
        dp[0]
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (minimum-cost nums cost k)
  (-> (listof exact-integer?) (listof exact-integer?) exact-integer? exact-integer?)
  (let* ([n (length nums)]
         [nums-vec (list->vector nums)]
         [cost-vec (list->vector cost)]
         [sn (make-vector n 0)]
         [sc (make-vector n 0)]
         [dp (make-vector (+ n 1) 0)])
    (vector-set! sn 0 (vector-ref nums-vec 0))
    (vector-set! sc 0 (vector-ref cost-vec 0))
    (for ([i (in-range 1 n)])
      (vector-set! sn i (+ (vector-ref sn (- i 1)) (vector-ref nums-vec i)))
      (vector-set! sc i (+ (vector-ref sc (- i 1)) (vector-ref cost-vec i))))

    (for ([i (in-range (- n 1) -1 -1)])
      (let ([sc-i-prev (if (> i 0) (vector-ref sc (- i 1)) 0)]
            [min-val #f])
        (for ([x (in-range i n)])
          (let* ([sn-x (vector-ref sn x)]
                 [sc-x (vector-ref sc x)]
                 [sc-n-1 (vector-ref sc (- n 1))]
                 [dp-x-plus-1 (vector-ref dp (+ x 1))]
                 [total (+ (* (+ sn-x k) (- sc-x sc-i-prev)) 
                           dp-x-plus-1 
                           (* k (- sc-n-1 sc-x)))])
            (if (or (not min-val) (< total min-val))
                (set! min-val total)
                #t)))
        (vector-set! dp i min-val)))
    (vector-ref dp 0)))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec minimum_cost(Nums :: [integer()], Cost :: [integer()], K :: integer()) -> integer().
minimum_cost(Nums, Cost, K) ->
    N = length(Nums),
    NumsTup = list_to_tuple(Nums),
    CostTup = list_to_tuple(Cost),
    {SNList, SCList, _, _} = lists:foldl(fun(Idx, {AccN, AccC, LastN, LastC}) ->
        NewN = LastN + element(Idx, NumsTup),
        NewC = LastC + element(Idx, CostTup),
        {[NewN | AccN], [NewC | AccC], NewN, NewC}
    end, {[], [], 0, 0}, lists:seq(1, N)),
    SNTuple = list_to_tuple(lists:reverse(SNList)),
    SCTuple = list_to_tuple(lists:reverse(SCList)),
    compute_dp(N - 1, N, SNTuple, SCTuple, K, #{N => 0}).

compute_dp(I, N, SNTuple, SCTuple, K, DpMap) when I >= 0 ->
    ScIPrev = if I > 0 -> element(I, SCTuple); true -> 0 end,
    ScNMinus1 = element(N, SCTuple),
    MinVal = find_min(I, N, SNTuple, SCTuple, K, DpMap, ScIPrev, ScNMinus1, undefined),
    compute_dp(I - 1, N, SNTuple, SCTuple, K, maps:put(I, MinVal, DpMap));
compute_dp(_I, _N, _SNTuple, _SCTuple, _K, DpMap) ->
    maps:get(0, DpMap).

find_min(X, N, SNTuple, SCTuple, K, DpMap, ScIPrev, ScNMinus1, MinVal) when X < N ->
    SnX = element(X + 1, SNTuple),
    ScX = element(X + 1, SCTuple),
    DpXPlus1 = maps:get(X + 1, DpMap),
    Total = (SnX + K) * (ScX - ScIPrev) + DpXPlus1 + K * (ScNMinus1 - ScX),
    NewMin = case MinVal of
        undefined -> Total;
        _ when Total < MinVal -> Total;
        _ -> MinVal
    end,
    find_min(X + 1, N, SNTuple, SCTuple, K, DpMap, ScIPrev, ScNMinus1, NewMin);
find_min(_X, _N, _SNTuple, _SCTuple, _K, _DpMap, _ScIPrev, _ScNMinus1, MinVal) ->
    MinVal.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec minimum_cost(nums :: [integer], cost :: [integer], k :: integer) :: integer
  def minimum_cost(nums, cost, k) do
    n = length(nums)
    nums_vec = List.to_tuple(nums)
    cost_vec = List.to_tuple(cost)

    {sn_list, sc_list, _, _} = Enum.reduce(0..n-1, {[], [], 0, 0}, fn i, {sn_acc, sc_acc, ln, lc} ->
      nn = ln + elem(nums_vec, i)
      nc = lc + elem(cost_vec, i)
      {[nn | sn_acc], [nc | sc_acc], nn, nc}
    end)

    sn = sn_list |> Enum.reverse() |> List.to_tuple()
    sc = sc_list |> Enum.reverse() |> List.to_tuple()
    sc_n_minus_1 = elem(sc, n - 1)

    dp = Enum.reduce((n - 1)..0, %{n => 0}, fn i, dp_acc ->
      sc_i_prev = if i > 0, do: elem(sc, i - 1), else: 0

      current_min = Enum.reduce(i..(n - 1), nil, fn x, min_v ->
        total = (elem(sn, x) + k) * (elem(sc, x) - sc_i_prev) + Map.get(dp_acc, x + 1) + k * (sc_n_minus_1 - elem(sc, x))
        if min_v == nil or total < min_v, do: total, else: min_v
      end)

      Map.put(dp_acc, i, current_min)
    end)

    Map.get(dp, 0)
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(N^2) where N is the length of the input arrays. We compute N states in the DP table, and each state requires a linear scan from the current index to the end of the array to find the optimal split point.
- **Space Complexity:** O(N) because we store the DP table and the prefix sum arrays for both nums and cost, each of which has a size proportional to N.
