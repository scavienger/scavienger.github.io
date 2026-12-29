---
layout: post
title: "Maximum Profit from Valid Topological Order in DAG"
date: 2026-12-29 09:00:00 +0900
categories: [LeetCode, Hard]
tags: ["Array", "Dynamic Programming", "Bit Manipulation", "Graph Theory", "Topological Sort", "Bitmask"]
difficulty: Hard
leetcode_url: https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    int maxProfit(int n, vector<vector<int>>&\
        \ edges, vector<int>& score) {\n        vector<int> pre(n, 0);\n        for\
        \ (const auto& edge : edges) {\n            pre[edge[1]] |= (1 << edge[0]);\n\
        \        }\n\n        vector<long long> dp(1 << n, -1);\n        dp[0] = 0;\n\
        \n        for (int mask = 0; mask < (1 << n); ++mask) {\n            if (dp[mask]\
        \ == -1) continue;\n\n            int pos = __builtin_popcount(mask) + 1;\n\
        \            for (int i = 0; i < n; ++i) {\n                if (!(mask & (1\
        \ << i)) && (mask & pre[i]) == pre[i]) {\n                    int next_mask\
        \ = mask | (1 << i);\n                    long long next_profit = dp[mask] +\
        \ (long long)score[i] * pos;\n                    if (next_profit > dp[next_mask])\
        \ {\n                        dp[next_mask] = next_profit;\n                \
        \    }\n                }\n            }\n        }\n\n        return (int)dp[(1\
        \ << n) - 1];\n    }\n};"
      java: "import java.util.*;\n\nclass Solution {\n    public int maxProfit(int n,\
        \ int[][] edges, int[] score) {\n        int[] pre = new int[n];\n        for\
        \ (int[] edge : edges) {\n            pre[edge[1]] |= (1 << edge[0]);\n    \
        \    }\n\n        long[] dp = new long[1 << n];\n        Arrays.fill(dp, -1);\n\
        \        dp[0] = 0;\n\n        for (int mask = 0; mask < (1 << n); mask++) {\n\
        \            if (dp[mask] == -1) continue;\n\n            int pos = Integer.bitCount(mask)\
        \ + 1;\n            for (int i = 0; i < n; i++) {\n                if ((mask\
        \ & (1 << i)) == 0 && (mask & pre[i]) == pre[i]) {\n                    int\
        \ nextMask = mask | (1 << i);\n                    long nextProfit = dp[mask]\
        \ + (long) score[i] * pos;\n                    if (nextProfit > dp[nextMask])\
        \ {\n                        dp[nextMask] = nextProfit;\n                  \
        \  }\n                }\n            }\n        }\n\n        return (int) dp[(1\
        \ << n) - 1];\n    }\n}"
      python: "class Solution(object):\n    def maxProfit(self, n, edges, score):\n\
        \        \"\"\"\n        :type n: int\n        :type edges: List[List[int]]\n\
        \        :type score: List[int]\n        :rtype: int\n        \"\"\"\n     \
        \   pre = [0] * n\n        for u, v in edges:\n            pre[v] |= (1 << u)\n\
        \n        # Precompute bit counts for faster lookup\n        counts = [0] *\
        \ (1 << n)\n        for mask in range(1, 1 << n):\n            counts[mask]\
        \ = counts[mask >> 1] + (mask & 1)\n\n        dp = [-1] * (1 << n)\n       \
        \ dp[0] = 0\n\n        # Prepare cached data to minimize inner loop overhead\n\
        \        pre_score_bit = []\n        for i in range(n):\n            pre_score_bit.append((pre[i],\
        \ score[i], 1 << i))\n\n        for mask in range(1 << n):\n            dp_mask\
        \ = dp[mask]\n            if dp_mask < 0:\n                continue\n\n    \
        \        pos = counts[mask] + 1\n            for p, s, b in pre_score_bit:\n\
        \                if not (mask & b) and (mask & p) == p:\n                  \
        \  nm = mask | b\n                    new_val = dp_mask + s * pos\n        \
        \            if new_val > dp[nm]:\n                        dp[nm] = new_val\n\
        \n        return dp[(1 << n) - 1]"
      python3: "class Solution:\n    def maxProfit(self, n: int, edges: list[list[int]],\
        \ score: list[int]) -> int:\n        pre = [0] * n\n        for u, v in edges:\n\
        \            pre[v] |= (1 << u)\n\n        num_masks = 1 << n\n        counts\
        \ = [0] * num_masks\n        for mask in range(1, num_masks):\n            counts[mask]\
        \ = counts[mask >> 1] + (mask & 1)\n\n        dp = [-1] * num_masks\n      \
        \  dp[0] = 0\n\n        pre_score_bit = []\n        for i in range(n):\n   \
        \         pre_score_bit.append((pre[i], score[i], 1 << i))\n\n        for mask\
        \ in range(num_masks):\n            dp_mask = dp[mask]\n            if dp_mask\
        \ < 0:\n                continue\n\n            pos = counts[mask] + 1\n   \
        \         for p, s, b in pre_score_bit:\n                if not (mask & b) and\
        \ (mask & p) == p:\n                    nm = mask | b\n                    new_val\
        \ = dp_mask + s * pos\n                    if new_val > dp[nm]:\n          \
        \              dp[nm] = new_val\n\n        return dp[num_masks - 1]"
      c: "#include <stdlib.h>\n#include <string.h>\n\nint maxProfit(int n, int** edges,\
        \ int edgesSize, int* edgesColSize, int* score, int scoreSize) {\n    int* pre\
        \ = (int*)calloc(n, sizeof(int));\n    for (int i = 0; i < edgesSize; i++) {\n\
        \        int u = edges[i][0];\n        int v = edges[i][1];\n        pre[v]\
        \ |= (1 << u);\n    }\n\n    int num_masks = (1 << n);\n    int* dp = (int*)malloc(num_masks\
        \ * sizeof(int));\n    for (int i = 0; i < num_masks; i++) {\n        dp[i]\
        \ = -1;\n    }\n    dp[0] = 0;\n\n    for (int mask = 0; mask < num_masks; mask++)\
        \ {\n        if (dp[mask] == -1) {\n            continue;\n        }\n\n   \
        \     int pos = __builtin_popcount((unsigned int)mask) + 1;\n        for (int\
        \ i = 0; i < n; i++) {\n            if (!(mask & (1 << i)) && (mask & pre[i])\
        \ == pre[i]) {\n                int nm = mask | (1 << i);\n                int\
        \ new_val = dp[mask] + score[i] * pos;\n                if (new_val > dp[nm])\
        \ {\n                    dp[nm] = new_val;\n                }\n            }\n\
        \        }\n    }\n\n    int result = dp[num_masks - 1];\n    free(pre);\n \
        \   free(dp);\n    return result;\n}"
      csharp: "using System;\nusing System.Numerics;\n\npublic class Solution {\n  \
        \  public int MaxProfit(int n, int[][] edges, int[] score) {\n        int[]\
        \ pre = new int[n];\n        foreach (var edge in edges) {\n            pre[edge[1]]\
        \ |= (1 << edge[0]);\n        }\n\n        int numMasks = 1 << n;\n        int[]\
        \ dp = new int[numMasks];\n        Array.Fill(dp, -1);\n        dp[0] = 0;\n\
        \n        for (int mask = 0; mask < numMasks; mask++) {\n            if (dp[mask]\
        \ == -1) {\n                continue;\n            }\n\n            int pos\
        \ = BitOperations.PopCount((uint)mask) + 1;\n            for (int i = 0; i <\
        \ n; i++) {\n                if ((mask & (1 << i)) == 0 && (mask & pre[i]) ==\
        \ pre[i]) {\n                    int nm = mask | (1 << i);\n               \
        \     int newVal = dp[mask] + score[i] * pos;\n                    if (newVal\
        \ > dp[nm]) {\n                        dp[nm] = newVal;\n                  \
        \  }\n                }\n            }\n        }\n\n        return dp[numMasks\
        \ - 1];\n    }\n}"
      javascript: "/**\n * @param {number} n\n * @param {number[][]} edges\n * @param\
        \ {number[]} score\n * @return {number}\n */\nvar maxProfit = function(n, edges,\
        \ score) {\n    const pre = new Int32Array(n);\n    for (let i = 0; i < edges.length;\
        \ i++) {\n        pre[edges[i][1]] |= (1 << edges[i][0]);\n    }\n\n    const\
        \ numMasks = 1 << n;\n    const dp = new Int32Array(numMasks).fill(-1);\n  \
        \  dp[0] = 0;\n\n    const counts = new Int32Array(numMasks);\n    for (let\
        \ i = 1; i < numMasks; i++) {\n        counts[i] = counts[i >> 1] + (i & 1);\n\
        \    }\n\n    const preMasks = new Int32Array(n);\n    const nodeScores = new\
        \ Int32Array(n);\n    const nodeBits = new Int32Array(n);\n    for (let i =\
        \ 0; i < n; i++) {\n        preMasks[i] = pre[i];\n        nodeScores[i] = score[i];\n\
        \        nodeBits[i] = 1 << i;\n    }\n\n    for (let mask = 0; mask < numMasks;\
        \ mask++) {\n        const dpMask = dp[mask];\n        if (dpMask === -1) {\n\
        \            continue;\n        }\n\n        const pos = counts[mask] + 1;\n\
        \        for (let i = 0; i < n; i++) {\n            const b = nodeBits[i];\n\
        \            if (!(mask & b) && (mask & preMasks[i]) === preMasks[i]) {\n  \
        \              const nm = mask | b;\n                const newVal = dpMask +\
        \ nodeScores[i] * pos;\n                if (newVal > dp[nm]) {\n           \
        \         dp[nm] = newVal;\n                }\n            }\n        }\n  \
        \  }\n\n    return dp[numMasks - 1];\n};"
      typescript: "function maxProfit(n: number, edges: number[][], score: number[]):\
        \ number {\n    const pre = new Int32Array(n);\n    for (const edge of edges)\
        \ {\n        pre[edge[1]] |= (1 << edge[0]);\n    }\n\n    const num_masks =\
        \ 1 << n;\n    const counts = new Int32Array(num_masks);\n    for (let mask\
        \ = 1; mask < num_masks; mask++) {\n        counts[mask] = counts[mask >> 1]\
        \ + (mask & 1);\n    }\n\n    const dp = new Int32Array(num_masks).fill(-1);\n\
        \    dp[0] = 0;\n\n    const bits = new Int32Array(n);\n    for (let i = 0;\
        \ i < n; i++) {\n        bits[i] = 1 << i;\n    }\n\n    for (let mask = 0;\
        \ mask < num_masks; mask++) {\n        const current_dp = dp[mask];\n      \
        \  if (current_dp === -1) continue;\n\n        const pos = counts[mask] + 1;\n\
        \        for (let i = 0; i < n; i++) {\n            const b = bits[i];\n   \
        \         if (!(mask & b)) {\n                const p = pre[i];\n          \
        \      if ((mask & p) === p) {\n                    const nm = mask | b;\n \
        \                   const newVal = current_dp + score[i] * pos;\n          \
        \          if (newVal > dp[nm]) {\n                        dp[nm] = newVal;\n\
        \                    }\n                }\n            }\n        }\n    }\n\
        \n    return dp[num_masks - 1];\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer $n\n     * @param Integer[][]\
        \ $edges\n     * @param Integer[] $score\n     * @return Integer\n     */\n\
        \    function maxProfit($n, $edges, $score) {\n        $pre = array_fill(0,\
        \ $n, 0);\n        foreach ($edges as $edge) {\n            $pre[$edge[1]] |=\
        \ (1 << $edge[0]);\n        }\n\n        $num_masks = 1 << $n;\n        $dp\
        \ = new SplFixedArray($num_masks);\n        for ($i = 0; $i < $num_masks; $i++)\
        \ {\n            $dp[$i] = -1;\n        }\n        $dp[0] = 0;\n\n        $counts\
        \ = new SplFixedArray($num_masks);\n        $counts[0] = 0;\n        for ($mask\
        \ = 1; $mask < $num_masks; $mask++) {\n            $counts[$mask] = $counts[$mask\
        \ >> 1] + ($mask & 1);\n        }\n\n        $bits = new SplFixedArray($n);\n\
        \        for ($i = 0; $i < $n; $i++) {\n            $bits[$i] = 1 << $i;\n \
        \       }\n\n        for ($mask = 0; $mask < $num_masks; $mask++) {\n      \
        \      $d_m = $dp[$mask];\n            if ($d_m === -1) continue;\n\n      \
        \      $pos = $counts[$mask] + 1;\n            for ($i = 0; $i < $n; $i++) {\n\
        \                $b = $bits[$i];\n                if (!($mask & $b)) {\n   \
        \                 $p = $pre[$i];\n                    if (($mask & $p) === $p)\
        \ {\n                        $nm = $mask | $b;\n                        $v =\
        \ $d_m + $score[$i] * $pos;\n                        if ($v > $dp[$nm]) {\n\
        \                            $dp[$nm] = $v;\n                        }\n   \
        \                 }\n                }\n            }\n        }\n\n       \
        \ return $dp[$num_masks - 1];\n    }\n}"
      swift: "class Solution {\n    func maxProfit(_ n: Int, _ edges: [[Int]], _ score:\
        \ [Int]) -> Int {\n        var pre = [Int](repeating: 0, count: n)\n       \
        \ for edge in edges {\n            pre[edge[1]] |= (1 << edge[0])\n        }\n\
        \n        let numMasks = 1 << n\n        var dp = [Int](repeating: -1, count:\
        \ numMasks)\n        dp[0] = 0\n\n        for mask in 0..<numMasks {\n     \
        \       if dp[mask] == -1 { continue }\n\n            let pos = mask.nonzeroBitCount\
        \ + 1\n            for i in 0..<n {\n                let b = 1 << i\n      \
        \          if (mask & b) == 0 {\n                    let p = pre[i]\n      \
        \              if (mask & p) == p {\n                        let nm = mask |\
        \ b\n                        let newVal = dp[mask] + score[i] * pos\n      \
        \                  if newVal > dp[nm] {\n                            dp[nm]\
        \ = newVal\n                        }\n                    }\n             \
        \   }\n            }\n        }\n\n        return dp[numMasks - 1]\n    }\n}"
      kotlin: "class Solution {\n    fun maxProfit(n: Int, edges: Array<IntArray>, score:\
        \ IntArray): Int {\n        val pre = IntArray(n)\n        for (edge in edges)\
        \ {\n            pre[edge[1]] = pre[edge[1]] or (1 shl edge[0])\n        }\n\
        \n        val numMasks = 1 shl n\n        val dp = IntArray(numMasks) { -1 }\n\
        \        dp[0] = 0\n\n        val bits = IntArray(n)\n        for (i in 0 until\
        \ n) {\n            bits[i] = 1 shl i\n        }\n\n        for (mask in 0 until\
        \ numMasks) {\n            val currentDp = dp[mask]\n            if (currentDp\
        \ == -1) continue\n\n            val pos = java.lang.Integer.bitCount(mask)\
        \ + 1\n            for (i in 0 until n) {\n                val b = bits[i]\n\
        \                if ((mask and b) == 0) {\n                    val p = pre[i]\n\
        \                    if ((mask and p) == p) {\n                        val nm\
        \ = mask or b\n                        val newVal = currentDp + score[i] * pos\n\
        \                        if (newVal > dp[nm]) {\n                          \
        \  dp[nm] = newVal\n                        }\n                    }\n     \
        \           }\n            }\n        }\n\n        return dp[numMasks - 1]\n\
        \    }\n}"
      dart: "import 'dart:typed_data';\n\nclass Solution {\n  int maxProfit(int n, List<List<int>>\
        \ edges, List<int> score) {\n    final pre = Int32List(n);\n    for (final edge\
        \ in edges) {\n      pre[edge[1]] |= (1 << edge[0]);\n    }\n\n    final numMasks\
        \ = 1 << n;\n    final counts = Int32List(numMasks);\n    for (int i = 1; i\
        \ < numMasks; i++) {\n      counts[i] = counts[i >> 1] + (i & 1);\n    }\n\n\
        \    final dp = Int32List(numMasks)..fillRange(0, numMasks, -1);\n    dp[0]\
        \ = 0;\n\n    final bits = Int32List(n);\n    final combined = Int32List(n);\n\
        \    for (int i = 0; i < n; i++) {\n      bits[i] = 1 << i;\n      combined[i]\
        \ = pre[i] | bits[i];\n    }\n\n    for (int mask = 0; mask < numMasks; mask++)\
        \ {\n      final dpMask = dp[mask];\n      if (dpMask == -1) continue;\n\n \
        \     final pos = counts[mask] + 1;\n      for (int i = 0; i < n; i++) {\n \
        \       if ((mask & combined[i]) == pre[i]) {\n          final nm = mask | bits[i];\n\
        \          final newVal = dpMask + score[i] * pos;\n          if (newVal > dp[nm])\
        \ {\n            dp[nm] = newVal;\n          }\n        }\n      }\n    }\n\n\
        \    return dp[numMasks - 1];\n  }\n}"
      go: "import \"math/bits\"\n\nfunc maxProfit(n int, edges [][]int, score []int)\
        \ int {\n    pre := make([]int, n)\n    for _, edge := range edges {\n     \
        \   pre[edge[1]] |= (1 << uint(edge[0]))\n    }\n\n    numMasks := 1 << uint(n)\n\
        \    dp := make([]int, numMasks)\n    for i := range dp {\n        dp[i] = -1\n\
        \    }\n    dp[0] = 0\n\n    bitsArr := make([]int, n)\n    combined := make([]int,\
        \ n)\n    for i := 0; i < n; i++ {\n        bitsArr[i] = 1 << uint(i)\n    \
        \    combined[i] = pre[i] | bitsArr[i]\n    }\n\n    for mask := 0; mask < numMasks;\
        \ mask++ {\n        if dp[mask] == -1 {\n            continue\n        }\n\n\
        \        pos := bits.OnesCount(uint(mask)) + 1\n        for i := 0; i < n; i++\
        \ {\n            if (mask & combined[i]) == pre[i] {\n                nm :=\
        \ mask | bitsArr[i]\n                newVal := dp[mask] + score[i]*pos\n   \
        \             if newVal > dp[nm] {\n                    dp[nm] = newVal\n  \
        \              }\n            }\n        }\n    }\n\n    return dp[numMasks-1]\n\
        }"
      ruby: "# @param {Integer} n\n# @param {Integer[][]} edges\n# @param {Integer[]}\
        \ score\n# @return {Integer}\ndef max_profit(n, edges, score)\n  pre = Array.new(n,\
        \ 0)\n  edges.each { |u, v| pre[v] |= (1 << u) }\n\n  num_masks = 1 << n\n \
        \ counts = Array.new(num_masks, 0)\n  m = 1\n  while m < num_masks\n    counts[m]\
        \ = counts[m >> 1] + (m & 1)\n    m += 1\n  end\n\n  dp = Array.new(num_masks,\
        \ -1)\n  dp[0] = 0\n\n  pres = Array.new(n) { |i| pre[i] }\n  bits = Array.new(n)\
        \ { |i| 1 << i }\n  combined = Array.new(n) { |i| pres[i] | bits[i] }\n  scores\
        \ = Array.new(n) { |i| score[i] }\n\n  m = 0\n  while m < num_masks\n    dp_m\
        \ = dp[m]\n    if dp_m >= 0\n      pos = counts[m] + 1\n      i = 0\n      while\
        \ i < n\n        if (m & combined[i]) == pres[i]\n          nm = m | bits[i]\n\
        \          nv = dp_m + scores[i] * pos\n          dp[nm] = nv if nv > dp[nm]\n\
        \        end\n        i += 1\n      end\n    end\n    m += 1\n  end\n\n  dp[num_masks\
        \ - 1]\nend"
      scala: "object Solution {\n    def maxProfit(n: Int, edges: Array[Array[Int]],\
        \ score: Array[Int]): Int = {\n        val pre = new Array[Int](n)\n       \
        \ var idx = 0\n        while (idx < edges.length) {\n            pre(edges(idx)(1))\
        \ |= (1 << edges(idx)(0))\n            idx += 1\n        }\n\n        val numMasks\
        \ = 1 << n\n        val dp = Array.fill(numMasks)(-1)\n        dp(0) = 0\n\n\
        \        val combined = new Array[Int](n)\n        val bits = new Array[Int](n)\n\
        \        var i = 0\n        while (i < n) {\n            bits(i) = 1 << i\n\
        \            combined(i) = pre(i) | bits(i)\n            i += 1\n        }\n\
        \n        var mask = 0\n        while (mask < numMasks) {\n            val dpMask\
        \ = dp(mask)\n            if (dpMask != -1) {\n                val pos = java.lang.Integer.bitCount(mask)\
        \ + 1\n                var j = 0\n                while (j < n) {\n        \
        \            if ((mask & combined(j)) == pre(j)) {\n                       \
        \ val nm = mask | bits(j)\n                        val nv = dpMask + score(j)\
        \ * pos\n                        if (nv > dp(nm)) {\n                      \
        \      dp(nm) = nv\n                        }\n                    }\n     \
        \               j += 1\n                }\n            }\n            mask +=\
        \ 1\n        }\n\n        dp(numMasks - 1)\n    }\n}"
      rust: "impl Solution {\n    pub fn max_profit(n: i32, edges: Vec<Vec<i32>>, score:\
        \ Vec<i32>) -> i32 {\n        let n = n as usize;\n        let mut pre = vec![0;\
        \ n];\n        for edge in edges {\n            pre[edge[1] as usize] |= 1 <<\
        \ edge[0];\n        }\n        let num_masks = 1 << n;\n        let mut dp =\
        \ vec![-1i32; num_masks];\n        dp[0] = 0;\n\n        let pre_score_bit:\
        \ Vec<(usize, i32, usize)> = (0..n)\n            .map(|i| (pre[i], score[i],\
        \ 1 << i))\n            .collect();\n\n        for mask in 0..num_masks {\n\
        \            let d = dp[mask];\n            if d < 0 {\n                continue;\n\
        \            }\n            let pos = (mask.count_ones() as i32) + 1;\n    \
        \        for &(p, s, b) in &pre_score_bit {\n                if (mask & b) ==\
        \ 0 && (mask & p) == p {\n                    let nm = mask | b;\n         \
        \           let nv = d + s * pos;\n                    if nv > dp[nm] {\n  \
        \                      dp[nm] = nv;\n                    }\n               \
        \ }\n            }\n        }\n        dp[num_masks - 1]\n    }\n}"
      racket: "(require racket/fixnum)\n\n(define/contract (max-profit n edges score)\n\
        \  (-> exact-integer? (listof (listof exact-integer?)) (listof exact-integer?)\
        \ exact-integer?)\n  (let* ([num-masks (fxarithmetic-shift 1 n)]\n         [pre\
        \ (make-fxvector n 0)]\n         [scores (list->vector score)]\n         [dp\
        \ (make-fxvector num-masks -1)])\n    (for ([edge edges])\n      (let ([u (first\
        \ edge)] [v (second edge)])\n        (fxvector-set! pre v (fxbitwise-ior (fxvector-ref\
        \ pre v) (fxarithmetic-shift 1 u)))))\n    (fxvector-set! dp 0 0)\n    (for\
        \ ([mask (in-range num-masks)])\n      (let ([d (fxvector-ref dp mask)])\n \
        \       (when (>= d 0)\n          (let ([pos (fx+ (bitwise-bit-count mask) 1)])\n\
        \            (for ([i (in-range n)])\n              (let* ([bit (fxarithmetic-shift\
        \ 1 i)]\n                     [p-i (fxvector-ref pre i)])\n                (when\
        \ (and (fx= (fxbitwise-and mask bit) 0)\n                           (fx= (fxbitwise-and\
        \ mask p-i) p-i))\n                  (let* ([nm (fxbitwise-ior mask bit)]\n\
        \                         [nv (fx+ d (fx* (vector-ref scores i) pos))])\n  \
        \                  (when (fx> nv (fxvector-ref dp nm))\n                   \
        \   (fxvector-set! dp nm nv))))))))))\n    (fxvector-ref dp (fx- num-masks 1))))"
      erlang: "-spec max_profit(N :: integer(), Edges :: [[integer()]], Score :: [integer()])\
        \ -> integer().\nmax_profit(N, Edges, Score) ->\n    Pre = build_pre(N, Edges),\n\
        \    Scores = list_to_tuple(Score),\n    NumMasks = 1 bsl N,\n    DP = atomics:new(NumMasks,\
        \ [{signed, true}]),\n    init_dp(DP, 1, NumMasks),\n    atomics:put(DP, 1,\
        \ 0),\n    Popcounts = atomics:new(NumMasks, [{signed, true}]),\n    atomics:put(Popcounts,\
        \ 1, 0),\n    init_popcounts(Popcounts, 1, NumMasks),\n    PreScoreBit = [{1\
        \ bsl I, element(I + 1, Pre), element(I + 1, Scores)} || I <- lists:seq(0, N\
        \ - 1)],\n    loop_masks(0, NumMasks, PreScoreBit, DP, Popcounts),\n    atomics:get(DP,\
        \ NumMasks).\n\nbuild_pre(N, Edges) ->\n    EmptyPre = erlang:make_tuple(N,\
        \ 0),\n    lists:foldl(fun([U, V], Acc) ->\n        Old = element(V + 1, Acc),\n\
        \        setelement(V + 1, Acc, Old bor (1 bsl U))\n    end, EmptyPre, Edges).\n\
        \ninit_dp(DP, I, NumMasks) when I =< NumMasks ->\n    atomics:put(DP, I, -1),\n\
        \    init_dp(DP, I + 1, NumMasks);\ninit_dp(_, _, _) -> ok.\n\ninit_popcounts(Popcounts,\
        \ M, NumMasks) when M < NumMasks ->\n    Val = atomics:get(Popcounts, (M bsr\
        \ 1) + 1) + (M band 1),\n    atomics:put(Popcounts, M + 1, Val),\n    init_popcounts(Popcounts,\
        \ M + 1, NumMasks);\ninit_popcounts(_, _, _) -> ok.\n\nloop_masks(Mask, NumMasks,\
        \ PreScoreBit, DP, Popcounts) when Mask < NumMasks ->\n    D = atomics:get(DP,\
        \ Mask + 1),\n    if D >= 0 ->\n        Pos = atomics:get(Popcounts, Mask +\
        \ 1) + 1,\n        loop_nodes(PreScoreBit, Mask, D, Pos, DP);\n    true -> ok\n\
        \    end,\n    loop_masks(Mask + 1, NumMasks, PreScoreBit, DP, Popcounts);\n\
        loop_masks(_, _, _, _, _) -> ok.\n\nloop_nodes([], _, _, _, _) -> ok;\nloop_nodes([{Bit,\
        \ PreI, ScoreI} | T], Mask, D, Pos, DP) ->\n    if (Mask band Bit) == 0, (Mask\
        \ band PreI) == PreI ->\n        NM1 = (Mask bor Bit) + 1,\n        NV = D +\
        \ ScoreI * Pos,\n        Current = atomics:get(DP, NM1),\n        if NV > Current\
        \ -> atomics:put(DP, NM1, NV); true -> ok end;\n    true -> ok\n    end,\n \
        \   loop_nodes(T, Mask, D, Pos, DP)."
      elixir: "defmodule Solution do\n  import Bitwise\n\n  @spec max_profit(n :: integer,\
        \ edges :: [[integer]], score :: [integer]) :: integer\n  def max_profit(n,\
        \ edges, score) do\n    num_masks = 1 <<< n\n    pre_tuple = build_pre(n, edges)\n\
        \    scores_tuple = List.to_tuple(score)\n\n    dp = :atomics.new(num_masks,\
        \ [{:signed, true}])\n    init_dp(dp, 1, num_masks)\n    :atomics.put(dp, 1,\
        \ 0)\n\n    popcounts = :atomics.new(num_masks, [{:signed, true}])\n    :atomics.put(popcounts,\
        \ 1, 0)\n    init_popcounts(popcounts, 1, num_masks)\n\n    pre_score_bit =\
        \ for i <- 0..(n - 1) do\n      {1 <<< i, elem(pre_tuple, i), elem(scores_tuple,\
        \ i)}\n    end\n\n    loop_masks(0, num_masks, pre_score_bit, dp, popcounts)\n\
        \    :atomics.get(dp, num_masks)\n  end\n\n  defp build_pre(n, edges) do\n \
        \   empty_pre = :erlang.make_tuple(n, 0)\n    Enum.reduce(edges, empty_pre,\
        \ fn [u, v], acc ->\n      old = elem(acc, v)\n      put_elem(acc, v, old |||\
        \ (1 <<< u))\n    end)\n  end\n\n  defp init_dp(dp, i, num_masks) when i <=\
        \ num_masks do\n    :atomics.put(dp, i, -1)\n    init_dp(dp, i + 1, num_masks)\n\
        \  end\n  defp init_dp(_, _, _), do: :ok\n\n  defp init_popcounts(popcounts,\
        \ mask, num_masks) when mask < num_masks do\n    val = :atomics.get(popcounts,\
        \ (mask >>> 1) + 1) + (mask &&& 1)\n    :atomics.put(popcounts, mask + 1, val)\n\
        \    init_popcounts(popcounts, mask + 1, num_masks)\n  end\n  defp init_popcounts(_,\
        \ _, _), do: :ok\n\n  defp loop_masks(mask, num_masks, pre_score_bit, dp, popcounts)\
        \ when mask < num_masks do\n    d = :atomics.get(dp, mask + 1)\n    if d >=\
        \ 0 do\n      pos = :atomics.get(popcounts, mask + 1) + 1\n      loop_nodes(pre_score_bit,\
        \ mask, d, pos, dp)\n    end\n    loop_masks(mask + 1, num_masks, pre_score_bit,\
        \ dp, popcounts)\n  end\n  defp loop_masks(_, _, _, _, _), do: :ok\n\n  defp\
        \ loop_nodes([{bit, pre_i, score_i} | t], mask, d, pos, dp) do\n    if (mask\
        \ &&& bit) == 0 and (mask &&& pre_i) == pre_i do\n      nm1 = (mask ||| bit)\
        \ + 1\n      nv = d + score_i * pos\n      current = :atomics.get(dp, nm1)\n\
        \      if nv > current do\n        :atomics.put(dp, nm1, nv)\n      end\n  \
        \  end\n    loop_nodes(t, mask, d, pos, dp)\n  end\n  defp loop_nodes([], _,\
        \ _, _, _), do: :ok\nend"
    approach: This problem is efficiently solved using dynamic programming with bitmasking.
      We define `dp[mask]` as the maximum profit achievable using a set of nodes represented
      by `mask`, where each set bit corresponds to a node already included in the topological
      prefix. Since the profit depends on the 1-based position in the processing order,
      and each node must satisfy its dependency constraints, the size of the mask (number
      of set bits) naturally indicates the position of the next node to be added. For
      each state `mask`, we iterate through all nodes `i` not yet in the set; if node
      `i`'s predecessors (precomputed as a bitmask) are all present in the current `mask`,
      we can transition to a new state by adding node `i` with its score multiplied
      by `popcount(mask) + 1`.
    time_complexity: O(n * 2^n) with one-paragraph explanation. There are $2^n$ possible
      bitmask states representing sets of processed nodes. For each state, we iterate
      through $n$ nodes to check for valid topological additions, performing bitwise
      operations and updates in $O(1)$ time. With $n=22$, $n \cdot 2^n \approx 9.2 \times
      10^7$, which is efficient enough for execution within standard time limits in
      performance-oriented languages like C++ and Java.
    space_complexity: O(2^n) with one-paragraph explanation. We maintain a dynamic programming
      array to store the maximum profit for every possible set of nodes. For $n=22$,
      this array contains $2^{22}$ elements (approximately $4.19$ million). Using 64-bit
      integers for the DP table consumes about $32$ MB of memory, well within the constraints
      of modern competitive programming environments.
    elapsed_time: 490.3711607456207
    model: gemini-3-flash-preview
    generated_at: 2026-12-29 05:35:59 UTC
---

## Problem #3530: Maximum Profit from Valid Topological Order in DAG

**Difficulty:** Hard

**Topics:** Array, Dynamic Programming, Bit Manipulation, Graph Theory, Topological Sort, Bitmask

## Problem Description

<p>You are given a <strong>Directed Acyclic Graph (DAG)</strong> with <code>n</code> nodes labeled from <code>0</code> to <code>n - 1</code>, represented by a 2D array <code>edges</code>, where <code>edges[i] = [u<sub>i</sub>, v<sub>i</sub>]</code> indicates a directed edge from node <code>u<sub>i</sub></code> to <code>v<sub>i</sub></code>. Each node has an associated <strong>score</strong> given in an array <code>score</code>, where <code>score[i]</code> represents the score of node <code>i</code>.</p>

<p>You must process the nodes in a <strong>valid topological order</strong>. Each node is assigned a <strong>1-based position</strong> in the processing order.</p>

<p>The <strong>profit</strong> is calculated by summing up the product of each node&#39;s score and its position in the ordering.</p>

<p>Return the <strong>maximum </strong>possible profit achievable with an optimal topological order.</p>

<p>A <strong>topological order</strong> of a DAG is a linear ordering of its nodes such that for every directed edge <code>u &rarr; v</code>, node <code>u</code> comes before <code>v</code> in the ordering.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">n = 2, edges = [[0,1]], score = [2,3]</span></p>

<p><strong>Output:</strong> <span class="example-io">8</span></p>

<p><strong>Explanation:</strong></p>

<p><img src="https://assets.leetcode.com/uploads/2025/03/10/screenshot-2025-03-11-at-021131.png" style="width: 200px; height: 89px;" /></p>

<p>Node 1 depends on node 0, so a valid order is <code>[0, 1]</code>.</p>

<table style="border: 1px solid black;">
	<thead>
		<tr>
			<th style="border: 1px solid black;">Node</th>
			<th style="border: 1px solid black;">Processing Order</th>
			<th style="border: 1px solid black;">Score</th>
			<th style="border: 1px solid black;">Multiplier</th>
			<th style="border: 1px solid black;">Profit Calculation</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td style="border: 1px solid black;">0</td>
			<td style="border: 1px solid black;">1st</td>
			<td style="border: 1px solid black;">2</td>
			<td style="border: 1px solid black;">1</td>
			<td style="border: 1px solid black;">2 &times; 1 = 2</td>
		</tr>
		<tr>
			<td style="border: 1px solid black;">1</td>
			<td style="border: 1px solid black;">2nd</td>
			<td style="border: 1px solid black;">3</td>
			<td style="border: 1px solid black;">2</td>
			<td style="border: 1px solid black;">3 &times; 2 = 6</td>
		</tr>
	</tbody>
</table>

<p>The maximum total profit achievable over all valid topological orders is <code>2 + 6 = 8</code>.</p>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">n = 3, edges = [[0,1],[0,2]], score = [1,6,3]</span></p>

<p><strong>Output:</strong> <span class="example-io">25</span></p>

<p><strong>Explanation:</strong></p>

<p><img alt="" src="https://assets.leetcode.com/uploads/2025/03/10/screenshot-2025-03-11-at-023558.png" style="width: 200px; height: 124px;" /></p>

<p>Nodes 1 and 2 depend on node 0, so the most optimal valid order is <code>[0, 2, 1]</code>.</p>

<table data-end="1197" data-start="851" node="[object Object]" style="border: 1px solid black;">
	<thead data-end="920" data-start="851">
		<tr data-end="920" data-start="851">
			<th data-end="858" data-start="851" style="border: 1px solid black;">Node</th>
			<th data-end="877" data-start="858" style="border: 1px solid black;">Processing Order</th>
			<th data-end="885" data-start="877" style="border: 1px solid black;">Score</th>
			<th data-end="898" data-start="885" style="border: 1px solid black;">Multiplier</th>
			<th data-end="920" data-start="898" style="border: 1px solid black;">Profit Calculation</th>
		</tr>
	</thead>
	<tbody data-end="1197" data-start="991">
		<tr data-end="1059" data-start="991">
			<td style="border: 1px solid black;">0</td>
			<td style="border: 1px solid black;">1st</td>
			<td style="border: 1px solid black;">1</td>
			<td style="border: 1px solid black;">1</td>
			<td style="border: 1px solid black;">1 &times; 1 = 1</td>
		</tr>
		<tr data-end="1128" data-start="1060">
			<td style="border: 1px solid black;">2</td>
			<td style="border: 1px solid black;">2nd</td>
			<td style="border: 1px solid black;">3</td>
			<td style="border: 1px solid black;">2</td>
			<td style="border: 1px solid black;">3 &times; 2 = 6</td>
		</tr>
		<tr data-end="1197" data-start="1129">
			<td style="border: 1px solid black;">1</td>
			<td style="border: 1px solid black;">3rd</td>
			<td style="border: 1px solid black;">6</td>
			<td style="border: 1px solid black;">3</td>
			<td style="border: 1px solid black;">6 &times; 3 = 18</td>
		</tr>
	</tbody>
</table>

<p>The maximum total profit achievable over all valid topological orders is <code>1 + 6 + 18 = 25</code>.</p>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= n == score.length &lt;= 22</code></li>
	<li><code>1 &lt;= score[i] &lt;= 10<sup>5</sup></code></li>
	<li><code>0 &lt;= edges.length &lt;= n * (n - 1) / 2</code></li>
	<li><code>edges[i] == [u<sub>i</sub>, v<sub>i</sub>]</code> denotes a directed edge from <code>u<sub>i</sub></code> to <code>v<sub>i</sub></code>.</li>
	<li><code>0 &lt;= u<sub>i</sub>, v<sub>i</sub> &lt; n</code></li>
	<li><code>u<sub>i</sub> != v<sub>i</sub></code></li>
	<li>The input graph is <strong>guaranteed</strong> to be a <strong>DAG</strong>.</li>
	<li>There are no duplicate edges.</li>
</ul>


## Hints

1. Use bitmask dynamic programming.

2. States are `mask` = (bits such that if a bit is set, it means the corresponding node is removed).

3. Try maintaining the `degrees` across function calls.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

This problem is efficiently solved using dynamic programming with bitmasking. We define `dp[mask]` as the maximum profit achievable using a set of nodes represented by `mask`, where each set bit corresponds to a node already included in the topological prefix. Since the profit depends on the 1-based position in the processing order, and each node must satisfy its dependency constraints, the size of the mask (number of set bits) naturally indicates the position of the next node to be added. For each state `mask`, we iterate through all nodes `i` not yet in the set; if node `i`'s predecessors (precomputed as a bitmask) are all present in the current `mask`, we can transition to a new state by adding node `i` with its score multiplied by `popcount(mask) + 1`.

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
    int maxProfit(int n, vector<vector<int>>& edges, vector<int>& score) {
        vector<int> pre(n, 0);
        for (const auto& edge : edges) {
            pre[edge[1]] |= (1 << edge[0]);
        }

        vector<long long> dp(1 << n, -1);
        dp[0] = 0;

        for (int mask = 0; mask < (1 << n); ++mask) {
            if (dp[mask] == -1) continue;

            int pos = __builtin_popcount(mask) + 1;
            for (int i = 0; i < n; ++i) {
                if (!(mask & (1 << i)) && (mask & pre[i]) == pre[i]) {
                    int next_mask = mask | (1 << i);
                    long long next_profit = dp[mask] + (long long)score[i] * pos;
                    if (next_profit > dp[next_mask]) {
                        dp[next_mask] = next_profit;
                    }
                }
            }
        }

        return (int)dp[(1 << n) - 1];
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
    public int maxProfit(int n, int[][] edges, int[] score) {
        int[] pre = new int[n];
        for (int[] edge : edges) {
            pre[edge[1]] |= (1 << edge[0]);
        }

        long[] dp = new long[1 << n];
        Arrays.fill(dp, -1);
        dp[0] = 0;

        for (int mask = 0; mask < (1 << n); mask++) {
            if (dp[mask] == -1) continue;

            int pos = Integer.bitCount(mask) + 1;
            for (int i = 0; i < n; i++) {
                if ((mask & (1 << i)) == 0 && (mask & pre[i]) == pre[i]) {
                    int nextMask = mask | (1 << i);
                    long nextProfit = dp[mask] + (long) score[i] * pos;
                    if (nextProfit > dp[nextMask]) {
                        dp[nextMask] = nextProfit;
                    }
                }
            }
        }

        return (int) dp[(1 << n) - 1];
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def maxProfit(self, n, edges, score):
        """
        :type n: int
        :type edges: List[List[int]]
        :type score: List[int]
        :rtype: int
        """
        pre = [0] * n
        for u, v in edges:
            pre[v] |= (1 << u)

        # Precompute bit counts for faster lookup
        counts = [0] * (1 << n)
        for mask in range(1, 1 << n):
            counts[mask] = counts[mask >> 1] + (mask & 1)

        dp = [-1] * (1 << n)
        dp[0] = 0

        # Prepare cached data to minimize inner loop overhead
        pre_score_bit = []
        for i in range(n):
            pre_score_bit.append((pre[i], score[i], 1 << i))

        for mask in range(1 << n):
            dp_mask = dp[mask]
            if dp_mask < 0:
                continue

            pos = counts[mask] + 1
            for p, s, b in pre_score_bit:
                if not (mask & b) and (mask & p) == p:
                    nm = mask | b
                    new_val = dp_mask + s * pos
                    if new_val > dp[nm]:
                        dp[nm] = new_val

        return dp[(1 << n) - 1]
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        pre = [0] * n
        for u, v in edges:
            pre[v] |= (1 << u)

        num_masks = 1 << n
        counts = [0] * num_masks
        for mask in range(1, num_masks):
            counts[mask] = counts[mask >> 1] + (mask & 1)

        dp = [-1] * num_masks
        dp[0] = 0

        pre_score_bit = []
        for i in range(n):
            pre_score_bit.append((pre[i], score[i], 1 << i))

        for mask in range(num_masks):
            dp_mask = dp[mask]
            if dp_mask < 0:
                continue

            pos = counts[mask] + 1
            for p, s, b in pre_score_bit:
                if not (mask & b) and (mask & p) == p:
                    nm = mask | b
                    new_val = dp_mask + s * pos
                    if new_val > dp[nm]:
                        dp[nm] = new_val

        return dp[num_masks - 1]
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
#include <stdlib.h>
#include <string.h>

int maxProfit(int n, int** edges, int edgesSize, int* edgesColSize, int* score, int scoreSize) {
    int* pre = (int*)calloc(n, sizeof(int));
    for (int i = 0; i < edgesSize; i++) {
        int u = edges[i][0];
        int v = edges[i][1];
        pre[v] |= (1 << u);
    }

    int num_masks = (1 << n);
    int* dp = (int*)malloc(num_masks * sizeof(int));
    for (int i = 0; i < num_masks; i++) {
        dp[i] = -1;
    }
    dp[0] = 0;

    for (int mask = 0; mask < num_masks; mask++) {
        if (dp[mask] == -1) {
            continue;
        }

        int pos = __builtin_popcount((unsigned int)mask) + 1;
        for (int i = 0; i < n; i++) {
            if (!(mask & (1 << i)) && (mask & pre[i]) == pre[i]) {
                int nm = mask | (1 << i);
                int new_val = dp[mask] + score[i] * pos;
                if (new_val > dp[nm]) {
                    dp[nm] = new_val;
                }
            }
        }
    }

    int result = dp[num_masks - 1];
    free(pre);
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
using System.Numerics;

public class Solution {
    public int MaxProfit(int n, int[][] edges, int[] score) {
        int[] pre = new int[n];
        foreach (var edge in edges) {
            pre[edge[1]] |= (1 << edge[0]);
        }

        int numMasks = 1 << n;
        int[] dp = new int[numMasks];
        Array.Fill(dp, -1);
        dp[0] = 0;

        for (int mask = 0; mask < numMasks; mask++) {
            if (dp[mask] == -1) {
                continue;
            }

            int pos = BitOperations.PopCount((uint)mask) + 1;
            for (int i = 0; i < n; i++) {
                if ((mask & (1 << i)) == 0 && (mask & pre[i]) == pre[i]) {
                    int nm = mask | (1 << i);
                    int newVal = dp[mask] + score[i] * pos;
                    if (newVal > dp[nm]) {
                        dp[nm] = newVal;
                    }
                }
            }
        }

        return dp[numMasks - 1];
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
/**
 * @param {number} n
 * @param {number[][]} edges
 * @param {number[]} score
 * @return {number}
 */
var maxProfit = function(n, edges, score) {
    const pre = new Int32Array(n);
    for (let i = 0; i < edges.length; i++) {
        pre[edges[i][1]] |= (1 << edges[i][0]);
    }

    const numMasks = 1 << n;
    const dp = new Int32Array(numMasks).fill(-1);
    dp[0] = 0;

    const counts = new Int32Array(numMasks);
    for (let i = 1; i < numMasks; i++) {
        counts[i] = counts[i >> 1] + (i & 1);
    }

    const preMasks = new Int32Array(n);
    const nodeScores = new Int32Array(n);
    const nodeBits = new Int32Array(n);
    for (let i = 0; i < n; i++) {
        preMasks[i] = pre[i];
        nodeScores[i] = score[i];
        nodeBits[i] = 1 << i;
    }

    for (let mask = 0; mask < numMasks; mask++) {
        const dpMask = dp[mask];
        if (dpMask === -1) {
            continue;
        }

        const pos = counts[mask] + 1;
        for (let i = 0; i < n; i++) {
            const b = nodeBits[i];
            if (!(mask & b) && (mask & preMasks[i]) === preMasks[i]) {
                const nm = mask | b;
                const newVal = dpMask + nodeScores[i] * pos;
                if (newVal > dp[nm]) {
                    dp[nm] = newVal;
                }
            }
        }
    }

    return dp[numMasks - 1];
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function maxProfit(n: number, edges: number[][], score: number[]): number {
    const pre = new Int32Array(n);
    for (const edge of edges) {
        pre[edge[1]] |= (1 << edge[0]);
    }

    const num_masks = 1 << n;
    const counts = new Int32Array(num_masks);
    for (let mask = 1; mask < num_masks; mask++) {
        counts[mask] = counts[mask >> 1] + (mask & 1);
    }

    const dp = new Int32Array(num_masks).fill(-1);
    dp[0] = 0;

    const bits = new Int32Array(n);
    for (let i = 0; i < n; i++) {
        bits[i] = 1 << i;
    }

    for (let mask = 0; mask < num_masks; mask++) {
        const current_dp = dp[mask];
        if (current_dp === -1) continue;

        const pos = counts[mask] + 1;
        for (let i = 0; i < n; i++) {
            const b = bits[i];
            if (!(mask & b)) {
                const p = pre[i];
                if ((mask & p) === p) {
                    const nm = mask | b;
                    const newVal = current_dp + score[i] * pos;
                    if (newVal > dp[nm]) {
                        dp[nm] = newVal;
                    }
                }
            }
        }
    }

    return dp[num_masks - 1];
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
class Solution {

    /**
     * @param Integer $n
     * @param Integer[][] $edges
     * @param Integer[] $score
     * @return Integer
     */
    function maxProfit($n, $edges, $score) {
        $pre = array_fill(0, $n, 0);
        foreach ($edges as $edge) {
            $pre[$edge[1]] |= (1 << $edge[0]);
        }

        $num_masks = 1 << $n;
        $dp = new SplFixedArray($num_masks);
        for ($i = 0; $i < $num_masks; $i++) {
            $dp[$i] = -1;
        }
        $dp[0] = 0;

        $counts = new SplFixedArray($num_masks);
        $counts[0] = 0;
        for ($mask = 1; $mask < $num_masks; $mask++) {
            $counts[$mask] = $counts[$mask >> 1] + ($mask & 1);
        }

        $bits = new SplFixedArray($n);
        for ($i = 0; $i < $n; $i++) {
            $bits[$i] = 1 << $i;
        }

        for ($mask = 0; $mask < $num_masks; $mask++) {
            $d_m = $dp[$mask];
            if ($d_m === -1) continue;

            $pos = $counts[$mask] + 1;
            for ($i = 0; $i < $n; $i++) {
                $b = $bits[$i];
                if (!($mask & $b)) {
                    $p = $pre[$i];
                    if (($mask & $p) === $p) {
                        $nm = $mask | $b;
                        $v = $d_m + $score[$i] * $pos;
                        if ($v > $dp[$nm]) {
                            $dp[$nm] = $v;
                        }
                    }
                }
            }
        }

        return $dp[$num_masks - 1];
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func maxProfit(_ n: Int, _ edges: [[Int]], _ score: [Int]) -> Int {
        var pre = [Int](repeating: 0, count: n)
        for edge in edges {
            pre[edge[1]] |= (1 << edge[0])
        }

        let numMasks = 1 << n
        var dp = [Int](repeating: -1, count: numMasks)
        dp[0] = 0

        for mask in 0..<numMasks {
            if dp[mask] == -1 { continue }

            let pos = mask.nonzeroBitCount + 1
            for i in 0..<n {
                let b = 1 << i
                if (mask & b) == 0 {
                    let p = pre[i]
                    if (mask & p) == p {
                        let nm = mask | b
                        let newVal = dp[mask] + score[i] * pos
                        if newVal > dp[nm] {
                            dp[nm] = newVal
                        }
                    }
                }
            }
        }

        return dp[numMasks - 1]
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun maxProfit(n: Int, edges: Array<IntArray>, score: IntArray): Int {
        val pre = IntArray(n)
        for (edge in edges) {
            pre[edge[1]] = pre[edge[1]] or (1 shl edge[0])
        }

        val numMasks = 1 shl n
        val dp = IntArray(numMasks) { -1 }
        dp[0] = 0

        val bits = IntArray(n)
        for (i in 0 until n) {
            bits[i] = 1 shl i
        }

        for (mask in 0 until numMasks) {
            val currentDp = dp[mask]
            if (currentDp == -1) continue

            val pos = java.lang.Integer.bitCount(mask) + 1
            for (i in 0 until n) {
                val b = bits[i]
                if ((mask and b) == 0) {
                    val p = pre[i]
                    if ((mask and p) == p) {
                        val nm = mask or b
                        val newVal = currentDp + score[i] * pos
                        if (newVal > dp[nm]) {
                            dp[nm] = newVal
                        }
                    }
                }
            }
        }

        return dp[numMasks - 1]
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
import 'dart:typed_data';

class Solution {
  int maxProfit(int n, List<List<int>> edges, List<int> score) {
    final pre = Int32List(n);
    for (final edge in edges) {
      pre[edge[1]] |= (1 << edge[0]);
    }

    final numMasks = 1 << n;
    final counts = Int32List(numMasks);
    for (int i = 1; i < numMasks; i++) {
      counts[i] = counts[i >> 1] + (i & 1);
    }

    final dp = Int32List(numMasks)..fillRange(0, numMasks, -1);
    dp[0] = 0;

    final bits = Int32List(n);
    final combined = Int32List(n);
    for (int i = 0; i < n; i++) {
      bits[i] = 1 << i;
      combined[i] = pre[i] | bits[i];
    }

    for (int mask = 0; mask < numMasks; mask++) {
      final dpMask = dp[mask];
      if (dpMask == -1) continue;

      final pos = counts[mask] + 1;
      for (int i = 0; i < n; i++) {
        if ((mask & combined[i]) == pre[i]) {
          final nm = mask | bits[i];
          final newVal = dpMask + score[i] * pos;
          if (newVal > dp[nm]) {
            dp[nm] = newVal;
          }
        }
      }
    }

    return dp[numMasks - 1];
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
import "math/bits"

func maxProfit(n int, edges [][]int, score []int) int {
    pre := make([]int, n)
    for _, edge := range edges {
        pre[edge[1]] |= (1 << uint(edge[0]))
    }

    numMasks := 1 << uint(n)
    dp := make([]int, numMasks)
    for i := range dp {
        dp[i] = -1
    }
    dp[0] = 0

    bitsArr := make([]int, n)
    combined := make([]int, n)
    for i := 0; i < n; i++ {
        bitsArr[i] = 1 << uint(i)
        combined[i] = pre[i] | bitsArr[i]
    }

    for mask := 0; mask < numMasks; mask++ {
        if dp[mask] == -1 {
            continue
        }

        pos := bits.OnesCount(uint(mask)) + 1
        for i := 0; i < n; i++ {
            if (mask & combined[i]) == pre[i] {
                nm := mask | bitsArr[i]
                newVal := dp[mask] + score[i]*pos
                if newVal > dp[nm] {
                    dp[nm] = newVal
                }
            }
        }
    }

    return dp[numMasks-1]
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer} n
# @param {Integer[][]} edges
# @param {Integer[]} score
# @return {Integer}
def max_profit(n, edges, score)
  pre = Array.new(n, 0)
  edges.each { |u, v| pre[v] |= (1 << u) }

  num_masks = 1 << n
  counts = Array.new(num_masks, 0)
  m = 1
  while m < num_masks
    counts[m] = counts[m >> 1] + (m & 1)
    m += 1
  end

  dp = Array.new(num_masks, -1)
  dp[0] = 0

  pres = Array.new(n) { |i| pre[i] }
  bits = Array.new(n) { |i| 1 << i }
  combined = Array.new(n) { |i| pres[i] | bits[i] }
  scores = Array.new(n) { |i| score[i] }

  m = 0
  while m < num_masks
    dp_m = dp[m]
    if dp_m >= 0
      pos = counts[m] + 1
      i = 0
      while i < n
        if (m & combined[i]) == pres[i]
          nm = m | bits[i]
          nv = dp_m + scores[i] * pos
          dp[nm] = nv if nv > dp[nm]
        end
        i += 1
      end
    end
    m += 1
  end

  dp[num_masks - 1]
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def maxProfit(n: Int, edges: Array[Array[Int]], score: Array[Int]): Int = {
        val pre = new Array[Int](n)
        var idx = 0
        while (idx < edges.length) {
            pre(edges(idx)(1)) |= (1 << edges(idx)(0))
            idx += 1
        }

        val numMasks = 1 << n
        val dp = Array.fill(numMasks)(-1)
        dp(0) = 0

        val combined = new Array[Int](n)
        val bits = new Array[Int](n)
        var i = 0
        while (i < n) {
            bits(i) = 1 << i
            combined(i) = pre(i) | bits(i)
            i += 1
        }

        var mask = 0
        while (mask < numMasks) {
            val dpMask = dp(mask)
            if (dpMask != -1) {
                val pos = java.lang.Integer.bitCount(mask) + 1
                var j = 0
                while (j < n) {
                    if ((mask & combined(j)) == pre(j)) {
                        val nm = mask | bits(j)
                        val nv = dpMask + score(j) * pos
                        if (nv > dp(nm)) {
                            dp(nm) = nv
                        }
                    }
                    j += 1
                }
            }
            mask += 1
        }

        dp(numMasks - 1)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn max_profit(n: i32, edges: Vec<Vec<i32>>, score: Vec<i32>) -> i32 {
        let n = n as usize;
        let mut pre = vec![0; n];
        for edge in edges {
            pre[edge[1] as usize] |= 1 << edge[0];
        }
        let num_masks = 1 << n;
        let mut dp = vec![-1i32; num_masks];
        dp[0] = 0;

        let pre_score_bit: Vec<(usize, i32, usize)> = (0..n)
            .map(|i| (pre[i], score[i], 1 << i))
            .collect();

        for mask in 0..num_masks {
            let d = dp[mask];
            if d < 0 {
                continue;
            }
            let pos = (mask.count_ones() as i32) + 1;
            for &(p, s, b) in &pre_score_bit {
                if (mask & b) == 0 && (mask & p) == p {
                    let nm = mask | b;
                    let nv = d + s * pos;
                    if nv > dp[nm] {
                        dp[nm] = nv;
                    }
                }
            }
        }
        dp[num_masks - 1]
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(require racket/fixnum)

(define/contract (max-profit n edges score)
  (-> exact-integer? (listof (listof exact-integer?)) (listof exact-integer?) exact-integer?)
  (let* ([num-masks (fxarithmetic-shift 1 n)]
         [pre (make-fxvector n 0)]
         [scores (list->vector score)]
         [dp (make-fxvector num-masks -1)])
    (for ([edge edges])
      (let ([u (first edge)] [v (second edge)])
        (fxvector-set! pre v (fxbitwise-ior (fxvector-ref pre v) (fxarithmetic-shift 1 u)))))
    (fxvector-set! dp 0 0)
    (for ([mask (in-range num-masks)])
      (let ([d (fxvector-ref dp mask)])
        (when (>= d 0)
          (let ([pos (fx+ (bitwise-bit-count mask) 1)])
            (for ([i (in-range n)])
              (let* ([bit (fxarithmetic-shift 1 i)]
                     [p-i (fxvector-ref pre i)])
                (when (and (fx= (fxbitwise-and mask bit) 0)
                           (fx= (fxbitwise-and mask p-i) p-i))
                  (let* ([nm (fxbitwise-ior mask bit)]
                         [nv (fx+ d (fx* (vector-ref scores i) pos))])
                    (when (fx> nv (fxvector-ref dp nm))
                      (fxvector-set! dp nm nv))))))))))
    (fxvector-ref dp (fx- num-masks 1))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec max_profit(N :: integer(), Edges :: [[integer()]], Score :: [integer()]) -> integer().
max_profit(N, Edges, Score) ->
    Pre = build_pre(N, Edges),
    Scores = list_to_tuple(Score),
    NumMasks = 1 bsl N,
    DP = atomics:new(NumMasks, [{signed, true}]),
    init_dp(DP, 1, NumMasks),
    atomics:put(DP, 1, 0),
    Popcounts = atomics:new(NumMasks, [{signed, true}]),
    atomics:put(Popcounts, 1, 0),
    init_popcounts(Popcounts, 1, NumMasks),
    PreScoreBit = [{1 bsl I, element(I + 1, Pre), element(I + 1, Scores)} || I <- lists:seq(0, N - 1)],
    loop_masks(0, NumMasks, PreScoreBit, DP, Popcounts),
    atomics:get(DP, NumMasks).

build_pre(N, Edges) ->
    EmptyPre = erlang:make_tuple(N, 0),
    lists:foldl(fun([U, V], Acc) ->
        Old = element(V + 1, Acc),
        setelement(V + 1, Acc, Old bor (1 bsl U))
    end, EmptyPre, Edges).

init_dp(DP, I, NumMasks) when I =< NumMasks ->
    atomics:put(DP, I, -1),
    init_dp(DP, I + 1, NumMasks);
init_dp(_, _, _) -> ok.

init_popcounts(Popcounts, M, NumMasks) when M < NumMasks ->
    Val = atomics:get(Popcounts, (M bsr 1) + 1) + (M band 1),
    atomics:put(Popcounts, M + 1, Val),
    init_popcounts(Popcounts, M + 1, NumMasks);
init_popcounts(_, _, _) -> ok.

loop_masks(Mask, NumMasks, PreScoreBit, DP, Popcounts) when Mask < NumMasks ->
    D = atomics:get(DP, Mask + 1),
    if D >= 0 ->
        Pos = atomics:get(Popcounts, Mask + 1) + 1,
        loop_nodes(PreScoreBit, Mask, D, Pos, DP);
    true -> ok
    end,
    loop_masks(Mask + 1, NumMasks, PreScoreBit, DP, Popcounts);
loop_masks(_, _, _, _, _) -> ok.

loop_nodes([], _, _, _, _) -> ok;
loop_nodes([{Bit, PreI, ScoreI} | T], Mask, D, Pos, DP) ->
    if (Mask band Bit) == 0, (Mask band PreI) == PreI ->
        NM1 = (Mask bor Bit) + 1,
        NV = D + ScoreI * Pos,
        Current = atomics:get(DP, NM1),
        if NV > Current -> atomics:put(DP, NM1, NV); true -> ok end;
    true -> ok
    end,
    loop_nodes(T, Mask, D, Pos, DP).
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  import Bitwise

  @spec max_profit(n :: integer, edges :: [[integer]], score :: [integer]) :: integer
  def max_profit(n, edges, score) do
    num_masks = 1 <<< n
    pre_tuple = build_pre(n, edges)
    scores_tuple = List.to_tuple(score)

    dp = :atomics.new(num_masks, [{:signed, true}])
    init_dp(dp, 1, num_masks)
    :atomics.put(dp, 1, 0)

    popcounts = :atomics.new(num_masks, [{:signed, true}])
    :atomics.put(popcounts, 1, 0)
    init_popcounts(popcounts, 1, num_masks)

    pre_score_bit = for i <- 0..(n - 1) do
      {1 <<< i, elem(pre_tuple, i), elem(scores_tuple, i)}
    end

    loop_masks(0, num_masks, pre_score_bit, dp, popcounts)
    :atomics.get(dp, num_masks)
  end

  defp build_pre(n, edges) do
    empty_pre = :erlang.make_tuple(n, 0)
    Enum.reduce(edges, empty_pre, fn [u, v], acc ->
      old = elem(acc, v)
      put_elem(acc, v, old ||| (1 <<< u))
    end)
  end

  defp init_dp(dp, i, num_masks) when i <= num_masks do
    :atomics.put(dp, i, -1)
    init_dp(dp, i + 1, num_masks)
  end
  defp init_dp(_, _, _), do: :ok

  defp init_popcounts(popcounts, mask, num_masks) when mask < num_masks do
    val = :atomics.get(popcounts, (mask >>> 1) + 1) + (mask &&& 1)
    :atomics.put(popcounts, mask + 1, val)
    init_popcounts(popcounts, mask + 1, num_masks)
  end
  defp init_popcounts(_, _, _), do: :ok

  defp loop_masks(mask, num_masks, pre_score_bit, dp, popcounts) when mask < num_masks do
    d = :atomics.get(dp, mask + 1)
    if d >= 0 do
      pos = :atomics.get(popcounts, mask + 1) + 1
      loop_nodes(pre_score_bit, mask, d, pos, dp)
    end
    loop_masks(mask + 1, num_masks, pre_score_bit, dp, popcounts)
  end
  defp loop_masks(_, _, _, _, _), do: :ok

  defp loop_nodes([{bit, pre_i, score_i} | t], mask, d, pos, dp) do
    if (mask &&& bit) == 0 and (mask &&& pre_i) == pre_i do
      nm1 = (mask ||| bit) + 1
      nv = d + score_i * pos
      current = :atomics.get(dp, nm1)
      if nv > current do
        :atomics.put(dp, nm1, nv)
      end
    end
    loop_nodes(t, mask, d, pos, dp)
  end
  defp loop_nodes([], _, _, _, _), do: :ok
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(n * 2^n) with one-paragraph explanation. There are $2^n$ possible bitmask states representing sets of processed nodes. For each state, we iterate through $n$ nodes to check for valid topological additions, performing bitwise operations and updates in $O(1)$ time. With $n=22$, $n \cdot 2^n \approx 9.2 \times 10^7$, which is efficient enough for execution within standard time limits in performance-oriented languages like C++ and Java.
- **Space Complexity:** O(2^n) with one-paragraph explanation. We maintain a dynamic programming array to store the maximum profit for every possible set of nodes. For $n=22$, this array contains $2^{22}$ elements (approximately $4.19$ million). Using 64-bit integers for the DP table consumes about $32$ MB of memory, well within the constraints of modern competitive programming environments.
