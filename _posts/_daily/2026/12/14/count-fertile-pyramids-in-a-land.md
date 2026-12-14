---
layout: post
title: "Count Fertile Pyramids in a Land"
date: 2026-12-14 09:00:00 +0900
categories: [LeetCode, Hard]
tags: ["Array", "Dynamic Programming", "Matrix"]
difficulty: Hard
leetcode_url: https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    int countPyramids(vector<vector<int>>& grid)\
        \ {\n        auto count = [](vector<vector<int>> g) {\n            int m = g.size(),\
        \ n = g[0].size();\n            int total = 0;\n            for (int r = m -\
        \ 2; r >= 0; --r) {\n                for (int c = 1; c < n - 1; ++c) {\n   \
        \                 if (g[r][c] == 1) {\n                        g[r][c] = 1 +\
        \ min({g[r + 1][c - 1], g[r + 1][c], g[r + 1][c + 1]});\n                  \
        \      total += g[r][c] - 1;\n                    }\n                }\n   \
        \         }\n            return total;\n        };\n\n        int ans = count(grid);\n\
        \        reverse(grid.begin(), grid.end());\n        ans += count(grid);\n \
        \       return ans;\n    }\n};"
      java: "class Solution {\n    public int countPyramids(int[][] grid) {\n      \
        \  int ans = count(grid);\n        int m = grid.length;\n        for (int i\
        \ = 0; i < m / 2; ++i) {\n            int[] temp = grid[i];\n            grid[i]\
        \ = grid[m - 1 - i];\n            grid[m - 1 - i] = temp;\n        }\n     \
        \   ans += count(grid);\n        return ans;\n    }\n\n    private int count(int[][]\
        \ grid) {\n        int m = grid.length;\n        int n = grid[0].length;\n \
        \       int[][] dp = new int[m][n];\n        int total = 0;\n        for (int\
        \ r = 0; r < m; ++r) {\n            for (int c = 0; c < n; ++c) {\n        \
        \        dp[r][c] = grid[r][c];\n            }\n        }\n        for (int\
        \ r = m - 2; r >= 0; --r) {\n            for (int c = 1; c < n - 1; ++c) {\n\
        \                if (dp[r][c] == 1) {\n                    dp[r][c] = 1 + Math.min(dp[r\
        \ + 1][c], Math.min(dp[r + 1][c - 1], dp[r + 1][c + 1]));\n                \
        \    total += dp[r][c] - 1;\n                }\n            }\n        }\n \
        \       return total;\n    }\n}"
      python: "class Solution(object):\n    def countPyramids(self, grid):\n       \
        \ \"\"\"\n        :type grid: List[List[int]]\n        :rtype: int\n       \
        \ \"\"\"\n        def count(g):\n            m, n = len(g), len(g[0])\n    \
        \        dp = [row[:] for row in g]\n            total = 0\n            for\
        \ r in range(m - 2, -1, -1):\n                for c in range(1, n - 1):\n  \
        \                  if dp[r][c] == 1:\n                        dp[r][c] = 1 +\
        \ min(dp[r + 1][c - 1], dp[r + 1][c], dp[r + 1][c + 1])\n                  \
        \      total += dp[r][c] - 1\n            return total\n\n        return count(grid)\
        \ + count(grid[::-1])"
      python3: "class Solution:\n    def countPyramids(self, grid: list[list[int]])\
        \ -> int:\n        def count(g: list[list[int]]) -> int:\n            m, n =\
        \ len(g), len(g[0])\n            dp = [row[:] for row in g]\n            total\
        \ = 0\n            for r in range(m - 2, -1, -1):\n                for c in\
        \ range(1, n - 1):\n                    if dp[r][c] == 1:\n                \
        \        dp[r][c] = 1 + min(dp[r + 1][c - 1], dp[r + 1][c], dp[r + 1][c + 1])\n\
        \                        total += dp[r][c] - 1\n            return total\n\n\
        \        return count(grid) + count(grid[::-1])"
      c: "int countHelper(int** grid, int m, int n, int reverse) {\n    int* dp = (int*)malloc(m\
        \ * n * sizeof(int));\n    for (int r = 0; r < m; ++r) {\n        int src_r\
        \ = reverse ? (m - 1 - r) : r;\n        for (int c = 0; c < n; ++c) {\n    \
        \        dp[r * n + c] = grid[src_r][c];\n        }\n    }\n    int total =\
        \ 0;\n    for (int r = m - 2; r >= 0; --r) {\n        for (int c = 1; c < n\
        \ - 1; ++c) {\n            if (dp[r * n + c] == 1) {\n                int left\
        \ = dp[(r + 1) * n + (c - 1)];\n                int mid = dp[(r + 1) * n + c];\n\
        \                int right = dp[(r + 1) * n + (c + 1)];\n                int\
        \ min_val = left < mid ? left : mid;\n                if (right < min_val) min_val\
        \ = right;\n                dp[r * n + c] = 1 + min_val;\n                total\
        \ += dp[r * n + c] - 1;\n            }\n        }\n    }\n    free(dp);\n  \
        \  return total;\n}\n\nint countPyramids(int** grid, int gridSize, int* gridColSize)\
        \ {\n    int m = gridSize;\n    int n = gridColSize[0];\n    return countHelper(grid,\
        \ m, n, 0) + countHelper(grid, m, n, 1);\n}"
      csharp: "public class Solution {\n    private int Count(int[][] grid, bool reverse)\
        \ {\n        int m = grid.Length;\n        int n = grid[0].Length;\n       \
        \ int[][] dp = new int[m][];\n        for (int r = 0; r < m; ++r) {\n      \
        \      dp[r] = new int[n];\n            int srcR = reverse ? (m - 1 - r) : r;\n\
        \            for (int c = 0; c < n; ++c) {\n                dp[r][c] = grid[srcR][c];\n\
        \            }\n        }\n        int total = 0;\n        for (int r = m -\
        \ 2; r >= 0; --r) {\n            for (int c = 1; c < n - 1; ++c) {\n       \
        \         if (dp[r][c] == 1) {\n                    dp[r][c] = 1 + Math.Min(dp[r\
        \ + 1][c - 1], Math.Min(dp[r + 1][c], dp[r + 1][c + 1]));\n                \
        \    total += dp[r][c] - 1;\n                }\n            }\n        }\n \
        \       return total;\n    }\n\n    public int CountPyramids(int[][] grid) {\n\
        \        return Count(grid, false) + Count(grid, true);\n    }\n}"
      javascript: "/**\n * @param {number[][]} grid\n * @return {number}\n */\nvar countPyramids\
        \ = function(grid) {\n    const count = (g) => {\n        const m = g.length;\n\
        \        const n = g[0].length;\n        const dp = g.map(row => [...row]);\n\
        \        let total = 0;\n        for (let r = m - 2; r >= 0; --r) {\n      \
        \      for (let c = 1; c < n - 1; ++c) {\n                if (dp[r][c] === 1)\
        \ {\n                    dp[r][c] = 1 + Math.min(dp[r + 1][c - 1], dp[r + 1][c],\
        \ dp[r + 1][c + 1]);\n                    total += dp[r][c] - 1;\n         \
        \       }\n            }\n        }\n        return total;\n    };\n\n    return\
        \ count(grid) + count(grid.slice().reverse());\n};"
      typescript: "function countPyramids(grid: number[][]): number {\n    function\
        \ solve(g: number[][]): number {\n        const m = g.length;\n        if (m\
        \ < 2) return 0;\n        const n = g[0].length;\n        const dp: number[][]\
        \ = g.map(row => [...row]);\n        let total = 0;\n        for (let r = m\
        \ - 2; r >= 0; r--) {\n            for (let c = 1; c < n - 1; c++) {\n     \
        \           if (dp[r][c] === 1) {\n                    dp[r][c] = 1 + Math.min(dp[r\
        \ + 1][c - 1], dp[r + 1][c], dp[r + 1][c + 1]);\n                    total +=\
        \ dp[r][c] - 1;\n                }\n            }\n        }\n        return\
        \ total;\n    }\n\n    const reversedGrid = [...grid].reverse();\n    return\
        \ solve(grid) + solve(reversedGrid);\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer[][] $grid\n     * @return\
        \ Integer\n     */\n    function countPyramids($grid) {\n        return $this->solve($grid)\
        \ + $this->solve(array_reverse($grid));\n    }\n\n    private function solve($g)\
        \ {\n        $m = count($g);\n        if ($m < 2) return 0;\n        $n = count($g[0]);\n\
        \        $dp = $g;\n        $total = 0;\n        for ($r = $m - 2; $r >= 0;\
        \ $r--) {\n            for ($c = 1; $c < $n - 1; $c++) {\n                if\
        \ ($dp[$r][$c] == 1) {\n                    $dp[$r][$c] = 1 + min($dp[$r + 1][$c\
        \ - 1], $dp[$r + 1][$c], $dp[$r + 1][$c + 1]);\n                    $total +=\
        \ $dp[$r][$c] - 1;\n                }\n            }\n        }\n        return\
        \ $total;\n    }\n}"
      swift: "class Solution {\n    func countPyramids(_ grid: [[Int]]) -> Int {\n \
        \       func solve(_ g: [[Int]]) -> Int {\n            let m = g.count\n   \
        \         if m < 2 { return 0 }\n            let n = g[0].count\n          \
        \  var dp = g\n            var total = 0\n            for r in (0...(m - 2)).reversed()\
        \ {\n                for c in 1..<(n - 1) {\n                    if dp[r][c]\
        \ == 1 {\n                        let mn = min(dp[r + 1][c - 1], min(dp[r +\
        \ 1][c], dp[r + 1][c + 1]))\n                        dp[r][c] = 1 + mn\n   \
        \                     total += dp[r][c] - 1\n                    }\n       \
        \         }\n            }\n            return total\n        }\n\n        let\
        \ reversedGrid: [[Int]] = Array(grid.reversed())\n        return solve(grid)\
        \ + solve(reversedGrid)\n    }\n}"
      kotlin: "class Solution {\n    fun countPyramids(grid: Array<IntArray>): Int {\n\
        \        fun solve(g: Array<IntArray>): Int {\n            val m = g.size\n\
        \            if (m < 2) return 0\n            val n = g[0].size\n          \
        \  val dp = Array(m) { r -> g[r].copyOf() }\n            var total = 0\n   \
        \         for (r in m - 2 downTo 0) {\n                for (c in 1 until n -\
        \ 1) {\n                    if (dp[r][c] == 1) {\n                        val\
        \ mn = minOf(dp[r + 1][c - 1], minOf(dp[r + 1][c], dp[r + 1][c + 1]))\n    \
        \                    dp[r][c] = 1 + mn\n                        total += dp[r][c]\
        \ - 1\n                    }\n                }\n            }\n           \
        \ return total\n        }\n\n        val reversedGrid = grid.copyOf().apply\
        \ { reverse() }\n        return solve(grid) + solve(reversedGrid)\n    }\n}"
      dart: "class Solution {\n  int countPyramids(List<List<int>> grid) {\n    int\
        \ solve(List<List<int>> g) {\n      int m = g.length;\n      int n = g[0].length;\n\
        \      List<List<int>> dp = List.generate(m, (i) => List<int>.from(g[i]));\n\
        \      int total = 0;\n      for (int r = m - 2; r >= 0; r--) {\n        for\
        \ (int c = 1; c < n - 1; c++) {\n          if (dp[r][c] == 1) {\n          \
        \  int v1 = dp[r + 1][c - 1];\n            int v2 = dp[r + 1][c];\n        \
        \    int v3 = dp[r + 1][c + 1];\n            int minVal = v1;\n            if\
        \ (v2 < minVal) minVal = v2;\n            if (v3 < minVal) minVal = v3;\n  \
        \          dp[r][c] = 1 + minVal;\n            total += dp[r][c] - 1;\n    \
        \      }\n        }\n      }\n      return total;\n    }\n\n    return solve(grid)\
        \ + solve(grid.reversed.toList());\n  }\n}"
      go: "func countPyramids(grid [][]int) int {\n    solve := func(g [][]int) int\
        \ {\n        m := len(g)\n        n := len(g[0])\n        dp := make([][]int,\
        \ m)\n        for i := range g {\n            dp[i] = make([]int, n)\n     \
        \       copy(dp[i], g[i])\n        }\n        total := 0\n        for r := m\
        \ - 2; r >= 0; r-- {\n            for c := 1; c < n - 1; c++ {\n           \
        \     if dp[r][c] == 1 {\n                    v1 := dp[r+1][c-1]\n         \
        \           v2 := dp[r+1][c]\n                    v3 := dp[r+1][c+1]\n     \
        \               minVal := v1\n                    if v2 < minVal { minVal =\
        \ v2 }\n                    if v3 < minVal { minVal = v3 }\n               \
        \     dp[r][c] = 1 + minVal\n                    total += dp[r][c] - 1\n   \
        \             }\n            }\n        }\n        return total\n    }\n\n \
        \   m := len(grid)\n    revGrid := make([][]int, m)\n    for i := 0; i < m;\
        \ i++ {\n        revGrid[i] = grid[m-1-i]\n    }\n\n    return solve(grid) +\
        \ solve(revGrid)\n}"
      ruby: "# @param {Integer[][]} grid\n# @return {Integer}\ndef count_pyramids(grid)\n\
        \  count_func = lambda do |g|\n    m = g.length\n    n = g[0].length\n    dp\
        \ = g.map(&:dup)\n    total = 0\n    (m - 2).downto(0) do |r|\n      (1...(n\
        \ - 1)).each do |c|\n        if dp[r][c] == 1\n          v1 = dp[r + 1][c -\
        \ 1]\n          v2 = dp[r + 1][c]\n          v3 = dp[r + 1][c + 1]\n       \
        \   min_v = v1\n          min_v = v2 if v2 < min_v\n          min_v = v3 if\
        \ v3 < min_v\n          dp[r][c] = 1 + min_v\n          total += dp[r][c] -\
        \ 1\n        end\n      end\n    end\n    total\n  end\n  count_func.call(grid)\
        \ + count_func.call(grid.reverse)\nend"
      scala: "object Solution {\n    def countPyramids(grid: Array[Array[Int]]): Int\
        \ = {\n        def count(g: Array[Array[Int]]): Int = {\n            val m =\
        \ g.length\n            val n = g(0).length\n            val dp = Array.ofDim[Int](m,\
        \ n)\n            for (i <- 0 until m) {\n                System.arraycopy(g(i),\
        \ 0, dp(i), 0, n)\n            }\n            var total = 0\n            for\
        \ (r <- m - 2 to 0 by -1) {\n                for (c <- 1 until n - 1) {\n  \
        \                  if (dp(r)(c) == 1) {\n                        val v1 = dp(r\
        \ + 1)(c - 1)\n                        val v2 = dp(r + 1)(c)\n             \
        \           val v3 = dp(r + 1)(c + 1)\n                        var minVal =\
        \ v1\n                        if (v2 < minVal) minVal = v2\n               \
        \         if (v3 < minVal) minVal = v3\n                        dp(r)(c) = 1\
        \ + minVal\n                        total += dp(r)(c) - 1\n                \
        \    }\n                }\n            }\n            total\n        }\n   \
        \     count(grid) + count(grid.reverse)\n    }\n}"
      rust: "impl Solution {\n    pub fn count_pyramids(grid: Vec<Vec<i32>>) -> i32\
        \ {\n        fn count_helper(grid: &[Vec<i32>]) -> i32 {\n            let m\
        \ = grid.len();\n            if m == 0 {\n                return 0;\n      \
        \      }\n            let n = grid[0].len();\n            if m < 2 || n < 3\
        \ {\n                return 0;\n            }\n\n            let mut dp = grid.to_vec();\n\
        \            let mut total = 0;\n\n            for r in (0..m - 1).rev() {\n\
        \                for c in 1..n - 1 {\n                    if dp[r][c] == 1 {\n\
        \                        let v1 = dp[r + 1][c - 1];\n                      \
        \  let v2 = dp[r + 1][c];\n                        let v3 = dp[r + 1][c + 1];\n\
        \                        let val = 1 + v1.min(v2).min(v3);\n               \
        \         dp[r][c] = val;\n                        total += val - 1;\n     \
        \               }\n                }\n            }\n            total\n   \
        \     }\n\n        let mut g2 = grid.clone();\n        g2.reverse();\n     \
        \   count_helper(&grid) + count_helper(&g2)\n    }\n}"
      racket: "(define/contract (count-pyramids grid)\n  (-> (listof (listof exact-integer?))\
        \ exact-integer?)\n  (define (count-helper g)\n    (if (null? g)\n        0\n\
        \        (let* ([m (length g)]\n               [n (length (first g))])\n   \
        \       (if (or (< m 2) (< n 3))\n              0\n              (let ([dp (for/vector\
        \ ([row g]) (list->vector row))]\n                    [total 0])\n         \
        \       (for ([r (in-range (- m 2) -1 -1)])\n                  (let ([curr (vector-ref\
        \ dp r)]\n                        [next (vector-ref dp (+ r 1))])\n        \
        \            (for ([c (in-range 1 (- n 1))])\n                      (when (=\
        \ (vector-ref curr c) 1)\n                        (let* ([v1 (vector-ref next\
        \ (- c 1))]\n                               [v2 (vector-ref next c)]\n     \
        \                          [v3 (vector-ref next (+ c 1))]\n                \
        \               [val (+ 1 (min v1 v2 v3))])\n                          (vector-set!\
        \ curr c val)\n                          (set! total (+ total (- val 1))))))))\n\
        \                total)))))\n  (+ (count-helper grid) (count-helper (reverse\
        \ grid))))"
      erlang: "-spec count_pyramids(Grid :: [[integer()]]) -> integer().\ncount_pyramids(Grid)\
        \ ->\n    count_helper(Grid) + count_helper(lists:reverse(Grid)).\n\ncount_helper(Grid)\
        \ ->\n    case lists:reverse(Grid) of\n        [] -> 0;\n        [LastRow |\
        \ RestRows] ->\n            {Total, _} = lists:foldl(fun(CurrRow, {AccTotal,\
        \ PrevDP}) ->\n                NewDP = compute_row(CurrRow, PrevDP),\n     \
        \           RowSum = lists:foldl(fun(X, Acc) ->\n                    if X >\
        \ 1 -> Acc + X - 1; true -> Acc end\n                end, 0, NewDP),\n     \
        \           {AccTotal + RowSum, NewDP}\n            end, {0, LastRow}, RestRows),\n\
        \            Total\n    end.\n\ncompute_row([C1 | RestC], PrevDP) ->\n    [C1\
        \ | compute_mid(RestC, PrevDP, [])];\ncompute_row([], _) -> [].\n\ncompute_mid([C\
        \ | RestC], [P1, P2, P3 | RestP], Acc) ->\n    Val = if C =:= 1 -> min(P1, min(P2,\
        \ P3)) + 1; true -> 0 end,\n    compute_mid(RestC, [P2, P3 | RestP], [Val |\
        \ Acc]);\ncompute_mid([CLast], [_P1, _P2], Acc) ->\n    lists:reverse([CLast\
        \ | Acc]);\ncompute_mid([], _, Acc) ->\n    lists:reverse(Acc)."
      elixir: "defmodule Solution do\n  @spec count_pyramids(grid :: [[integer]]) ::\
        \ integer\n  def count_pyramids(grid) do\n    count_helper(grid) + count_helper(Enum.reverse(grid))\n\
        \  end\n\n  defp count_helper(grid) do\n    case Enum.reverse(grid) do\n   \
        \   [] -> 0\n      [last_row | rest_rows] ->\n        {total, _} = Enum.reduce(rest_rows,\
        \ {0, last_row}, fn curr_row, {acc_total, prev_dp} ->\n          new_dp = compute_row(curr_row,\
        \ prev_dp)\n          row_sum = Enum.reduce(new_dp, 0, fn x, acc -> if x > 1,\
        \ do: acc + x - 1, else: acc end)\n          {acc_total + row_sum, new_dp}\n\
        \        end)\n        total\n    end\n  end\n\n  defp compute_row(curr_row,\
        \ prev_dp) do\n    case curr_row do\n      [c1 | rest_c] -> [c1 | compute_mid(rest_c,\
        \ prev_dp, [])]\n      [] -> []\n    end\n  end\n\n  defp compute_mid([c | rc],\
        \ [p1, p2, p3 | rp], acc) do\n    val = if c == 1, do: 1 + min(p1, min(p2, p3)),\
        \ else: 0\n    compute_mid(rc, [p2, p3 | rp], [val | acc])\n  end\n  defp compute_mid([c_last],\
        \ [_p1, _p2], acc), do: Enum.reverse([c_last | acc])\n  defp compute_mid([],\
        \ _, acc), do: Enum.reverse(acc)\nend"
    approach: 'A pyramidal plot of height $h \ge 2$ with apex at $(r, c)$ requires the
      cell itself to be fertile, along with valid sub-pyramids of height at least $h
      - 1$ rooted at $(r + 1, c - 1)$, $(r + 1, c)$, and $(r + 1, c + 1)$. By induction,
      the union of the spans of these three adjacent pyramids on row $r + d$ covers
      the exact span $[c - d, c + d]$ needed for a pyramid of height $h$ rooted at $(r,
      c)$. Therefore, if $grid[r][c] == 1$, the maximum height of a pyramid with apex
      $(r, c)$ satisfies the recurrence relation $dp[r][c] = 1 + \min(dp[r + 1][c -
      1], dp[r + 1][c], dp[r + 1][c + 1])$. For any apex with maximum height $h$, it
      contributes $\max(0, h - 1)$ valid pyramids of height at least 2.


      To count both regular and inverse pyramidal plots, we define a helper function
      that performs the bottom-up dynamic programming traversal on a given grid. We
      first call this function on the original grid to count all regular pyramids. Then,
      we vertically flip the grid (or traverse from top to bottom) and execute the identical
      counting logic to find all inverse pyramids. Summing the counts from both passes
      yields the total number of valid plots.'
    time_complexity: O(m * n) where m and n are the dimensions of the grid. Each cell
      is processed a constant number of times during the two dynamic programming passes.
    space_complexity: O(m * n) to maintain the dynamic programming table (or O(n) if
      space-optimized, or O(m * n) for storing the grid state during vertical reversal).
    elapsed_time: 376.9802830219269
    model: gemini-3-flash-preview
    generated_at: 2026-12-14 11:55:28 UTC
---

## Problem #2088: Count Fertile Pyramids in a Land

**Difficulty:** Hard

**Topics:** Array, Dynamic Programming, Matrix

## Problem Description

<p>A farmer has a <strong>rectangular grid</strong> of land with <code>m</code> rows and <code>n</code> columns that can be divided into unit cells. Each cell is either <strong>fertile</strong> (represented by a <code>1</code>) or <strong>barren</strong> (represented by a <code>0</code>). All cells outside the grid are considered barren.</p>

<p>A <strong>pyramidal plot</strong> of land can be defined as a set of cells with the following criteria:</p>

<ol>
	<li>The number of cells in the set has to be <strong>greater than </strong><code>1</code> and all cells must be <strong>fertile</strong>.</li>
	<li>The <strong>apex</strong> of a pyramid is the <strong>topmost</strong> cell of the pyramid. The <strong>height</strong> of a pyramid is the number of rows it covers. Let <code>(r, c)</code> be the apex of the pyramid, and its height be <code>h</code>. Then, the plot comprises of cells <code>(i, j)</code> where <code>r &lt;= i &lt;= r + h - 1</code> <strong>and</strong> <code>c - (i - r) &lt;= j &lt;= c + (i - r)</code>.</li>
</ol>

<p>An <strong>inverse pyramidal plot</strong> of land can be defined as a set of cells with similar criteria:</p>

<ol>
	<li>The number of cells in the set has to be <strong>greater than </strong><code>1</code> and all cells must be <strong>fertile</strong>.</li>
	<li>The <strong>apex</strong> of an inverse pyramid is the <strong>bottommost</strong> cell of the inverse pyramid. The <strong>height</strong> of an inverse pyramid is the number of rows it covers. Let <code>(r, c)</code> be the apex of the pyramid, and its height be <code>h</code>. Then, the plot comprises of cells <code>(i, j)</code> where <code>r - h + 1 &lt;= i &lt;= r</code> <strong>and</strong> <code>c - (r - i) &lt;= j &lt;= c + (r - i)</code>.</li>
</ol>

<p>Some examples of valid and invalid pyramidal (and inverse pyramidal) plots are shown below. Black cells indicate fertile cells.</p>
<img src="https://assets.leetcode.com/uploads/2021/11/08/image.png" style="width: 700px; height: 156px;" />
<p>Given a <strong>0-indexed</strong> <code>m x n</code> binary matrix <code>grid</code> representing the farmland, return <em>the <strong>total number</strong> of pyramidal and inverse pyramidal plots that can be found in</em> <code>grid</code>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/12/22/1.JPG" style="width: 575px; height: 109px;" />
<pre>
<strong>Input:</strong> grid = [[0,1,1,0],[1,1,1,1]]
<strong>Output:</strong> 2
<strong>Explanation:</strong> The 2 possible pyramidal plots are shown in blue and red respectively.
There are no inverse pyramidal plots in this grid. 
Hence total number of pyramidal and inverse pyramidal plots is 2 + 0 = 2.
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/12/22/2.JPG" style="width: 502px; height: 120px;" />
<pre>
<strong>Input:</strong> grid = [[1,1,1],[1,1,1]]
<strong>Output:</strong> 2
<strong>Explanation:</strong> The pyramidal plot is shown in blue, and the inverse pyramidal plot is shown in red. 
Hence the total number of plots is 1 + 1 = 2.
</pre>

<p><strong class="example">Example 3:</strong></p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/12/22/3.JPG" style="width: 676px; height: 148px;" />
<pre>
<strong>Input:</strong> grid = [[1,1,1,1,0],[1,1,1,1,1],[1,1,1,1,1],[0,1,0,0,1]]
<strong>Output:</strong> 13
<strong>Explanation:</strong> There are 7 pyramidal plots, 3 of which are shown in the 2nd and 3rd figures.
There are 6 inverse pyramidal plots, 2 of which are shown in the last figure.
The total number of plots is 7 + 6 = 13.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>m == grid.length</code></li>
	<li><code>n == grid[i].length</code></li>
	<li><code>1 &lt;= m, n &lt;= 1000</code></li>
	<li><code>1 &lt;= m * n &lt;= 10<sup>5</sup></code></li>
	<li><code>grid[i][j]</code> is either <code>0</code> or <code>1</code>.</li>
</ul>


## Hints

1. Think about how dynamic programming can help solve the problem.

2. For any fixed cell (r, c), can you calculate the maximum height of the pyramid for which it is the apex? Let us denote this value as dp[r][c].

3. How will the values at dp[r+1][c-1] and dp[r+1][c+1] help in determining the value at dp[r][c]?

4. For the cell (r, c), is there a relation between the number of pyramids for which it serves as the apex and dp[r][c]? How does it help in calculating the answer?

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

A pyramidal plot of height $h \ge 2$ with apex at $(r, c)$ requires the cell itself to be fertile, along with valid sub-pyramids of height at least $h - 1$ rooted at $(r + 1, c - 1)$, $(r + 1, c)$, and $(r + 1, c + 1)$. By induction, the union of the spans of these three adjacent pyramids on row $r + d$ covers the exact span $[c - d, c + d]$ needed for a pyramid of height $h$ rooted at $(r, c)$. Therefore, if $grid[r][c] == 1$, the maximum height of a pyramid with apex $(r, c)$ satisfies the recurrence relation $dp[r][c] = 1 + \min(dp[r + 1][c - 1], dp[r + 1][c], dp[r + 1][c + 1])$. For any apex with maximum height $h$, it contributes $\max(0, h - 1)$ valid pyramids of height at least 2.

To count both regular and inverse pyramidal plots, we define a helper function that performs the bottom-up dynamic programming traversal on a given grid. We first call this function on the original grid to count all regular pyramids. Then, we vertically flip the grid (or traverse from top to bottom) and execute the identical counting logic to find all inverse pyramids. Summing the counts from both passes yields the total number of valid plots.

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
    int countPyramids(vector<vector<int>>& grid) {
        auto count = [](vector<vector<int>> g) {
            int m = g.size(), n = g[0].size();
            int total = 0;
            for (int r = m - 2; r >= 0; --r) {
                for (int c = 1; c < n - 1; ++c) {
                    if (g[r][c] == 1) {
                        g[r][c] = 1 + min({g[r + 1][c - 1], g[r + 1][c], g[r + 1][c + 1]});
                        total += g[r][c] - 1;
                    }
                }
            }
            return total;
        };

        int ans = count(grid);
        reverse(grid.begin(), grid.end());
        ans += count(grid);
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
    public int countPyramids(int[][] grid) {
        int ans = count(grid);
        int m = grid.length;
        for (int i = 0; i < m / 2; ++i) {
            int[] temp = grid[i];
            grid[i] = grid[m - 1 - i];
            grid[m - 1 - i] = temp;
        }
        ans += count(grid);
        return ans;
    }

    private int count(int[][] grid) {
        int m = grid.length;
        int n = grid[0].length;
        int[][] dp = new int[m][n];
        int total = 0;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                dp[r][c] = grid[r][c];
            }
        }
        for (int r = m - 2; r >= 0; --r) {
            for (int c = 1; c < n - 1; ++c) {
                if (dp[r][c] == 1) {
                    dp[r][c] = 1 + Math.min(dp[r + 1][c], Math.min(dp[r + 1][c - 1], dp[r + 1][c + 1]));
                    total += dp[r][c] - 1;
                }
            }
        }
        return total;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        def count(g):
            m, n = len(g), len(g[0])
            dp = [row[:] for row in g]
            total = 0
            for r in range(m - 2, -1, -1):
                for c in range(1, n - 1):
                    if dp[r][c] == 1:
                        dp[r][c] = 1 + min(dp[r + 1][c - 1], dp[r + 1][c], dp[r + 1][c + 1])
                        total += dp[r][c] - 1
            return total

        return count(grid) + count(grid[::-1])
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count(g: list[list[int]]) -> int:
            m, n = len(g), len(g[0])
            dp = [row[:] for row in g]
            total = 0
            for r in range(m - 2, -1, -1):
                for c in range(1, n - 1):
                    if dp[r][c] == 1:
                        dp[r][c] = 1 + min(dp[r + 1][c - 1], dp[r + 1][c], dp[r + 1][c + 1])
                        total += dp[r][c] - 1
            return total

        return count(grid) + count(grid[::-1])
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
int countHelper(int** grid, int m, int n, int reverse) {
    int* dp = (int*)malloc(m * n * sizeof(int));
    for (int r = 0; r < m; ++r) {
        int src_r = reverse ? (m - 1 - r) : r;
        for (int c = 0; c < n; ++c) {
            dp[r * n + c] = grid[src_r][c];
        }
    }
    int total = 0;
    for (int r = m - 2; r >= 0; --r) {
        for (int c = 1; c < n - 1; ++c) {
            if (dp[r * n + c] == 1) {
                int left = dp[(r + 1) * n + (c - 1)];
                int mid = dp[(r + 1) * n + c];
                int right = dp[(r + 1) * n + (c + 1)];
                int min_val = left < mid ? left : mid;
                if (right < min_val) min_val = right;
                dp[r * n + c] = 1 + min_val;
                total += dp[r * n + c] - 1;
            }
        }
    }
    free(dp);
    return total;
}

int countPyramids(int** grid, int gridSize, int* gridColSize) {
    int m = gridSize;
    int n = gridColSize[0];
    return countHelper(grid, m, n, 0) + countHelper(grid, m, n, 1);
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    private int Count(int[][] grid, bool reverse) {
        int m = grid.Length;
        int n = grid[0].Length;
        int[][] dp = new int[m][];
        for (int r = 0; r < m; ++r) {
            dp[r] = new int[n];
            int srcR = reverse ? (m - 1 - r) : r;
            for (int c = 0; c < n; ++c) {
                dp[r][c] = grid[srcR][c];
            }
        }
        int total = 0;
        for (int r = m - 2; r >= 0; --r) {
            for (int c = 1; c < n - 1; ++c) {
                if (dp[r][c] == 1) {
                    dp[r][c] = 1 + Math.Min(dp[r + 1][c - 1], Math.Min(dp[r + 1][c], dp[r + 1][c + 1]));
                    total += dp[r][c] - 1;
                }
            }
        }
        return total;
    }

    public int CountPyramids(int[][] grid) {
        return Count(grid, false) + Count(grid, true);
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
/**
 * @param {number[][]} grid
 * @return {number}
 */
var countPyramids = function(grid) {
    const count = (g) => {
        const m = g.length;
        const n = g[0].length;
        const dp = g.map(row => [...row]);
        let total = 0;
        for (let r = m - 2; r >= 0; --r) {
            for (let c = 1; c < n - 1; ++c) {
                if (dp[r][c] === 1) {
                    dp[r][c] = 1 + Math.min(dp[r + 1][c - 1], dp[r + 1][c], dp[r + 1][c + 1]);
                    total += dp[r][c] - 1;
                }
            }
        }
        return total;
    };

    return count(grid) + count(grid.slice().reverse());
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function countPyramids(grid: number[][]): number {
    function solve(g: number[][]): number {
        const m = g.length;
        if (m < 2) return 0;
        const n = g[0].length;
        const dp: number[][] = g.map(row => [...row]);
        let total = 0;
        for (let r = m - 2; r >= 0; r--) {
            for (let c = 1; c < n - 1; c++) {
                if (dp[r][c] === 1) {
                    dp[r][c] = 1 + Math.min(dp[r + 1][c - 1], dp[r + 1][c], dp[r + 1][c + 1]);
                    total += dp[r][c] - 1;
                }
            }
        }
        return total;
    }

    const reversedGrid = [...grid].reverse();
    return solve(grid) + solve(reversedGrid);
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
class Solution {

    /**
     * @param Integer[][] $grid
     * @return Integer
     */
    function countPyramids($grid) {
        return $this->solve($grid) + $this->solve(array_reverse($grid));
    }

    private function solve($g) {
        $m = count($g);
        if ($m < 2) return 0;
        $n = count($g[0]);
        $dp = $g;
        $total = 0;
        for ($r = $m - 2; $r >= 0; $r--) {
            for ($c = 1; $c < $n - 1; $c++) {
                if ($dp[$r][$c] == 1) {
                    $dp[$r][$c] = 1 + min($dp[$r + 1][$c - 1], $dp[$r + 1][$c], $dp[$r + 1][$c + 1]);
                    $total += $dp[$r][$c] - 1;
                }
            }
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
    func countPyramids(_ grid: [[Int]]) -> Int {
        func solve(_ g: [[Int]]) -> Int {
            let m = g.count
            if m < 2 { return 0 }
            let n = g[0].count
            var dp = g
            var total = 0
            for r in (0...(m - 2)).reversed() {
                for c in 1..<(n - 1) {
                    if dp[r][c] == 1 {
                        let mn = min(dp[r + 1][c - 1], min(dp[r + 1][c], dp[r + 1][c + 1]))
                        dp[r][c] = 1 + mn
                        total += dp[r][c] - 1
                    }
                }
            }
            return total
        }

        let reversedGrid: [[Int]] = Array(grid.reversed())
        return solve(grid) + solve(reversedGrid)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun countPyramids(grid: Array<IntArray>): Int {
        fun solve(g: Array<IntArray>): Int {
            val m = g.size
            if (m < 2) return 0
            val n = g[0].size
            val dp = Array(m) { r -> g[r].copyOf() }
            var total = 0
            for (r in m - 2 downTo 0) {
                for (c in 1 until n - 1) {
                    if (dp[r][c] == 1) {
                        val mn = minOf(dp[r + 1][c - 1], minOf(dp[r + 1][c], dp[r + 1][c + 1]))
                        dp[r][c] = 1 + mn
                        total += dp[r][c] - 1
                    }
                }
            }
            return total
        }

        val reversedGrid = grid.copyOf().apply { reverse() }
        return solve(grid) + solve(reversedGrid)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  int countPyramids(List<List<int>> grid) {
    int solve(List<List<int>> g) {
      int m = g.length;
      int n = g[0].length;
      List<List<int>> dp = List.generate(m, (i) => List<int>.from(g[i]));
      int total = 0;
      for (int r = m - 2; r >= 0; r--) {
        for (int c = 1; c < n - 1; c++) {
          if (dp[r][c] == 1) {
            int v1 = dp[r + 1][c - 1];
            int v2 = dp[r + 1][c];
            int v3 = dp[r + 1][c + 1];
            int minVal = v1;
            if (v2 < minVal) minVal = v2;
            if (v3 < minVal) minVal = v3;
            dp[r][c] = 1 + minVal;
            total += dp[r][c] - 1;
          }
        }
      }
      return total;
    }

    return solve(grid) + solve(grid.reversed.toList());
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func countPyramids(grid [][]int) int {
    solve := func(g [][]int) int {
        m := len(g)
        n := len(g[0])
        dp := make([][]int, m)
        for i := range g {
            dp[i] = make([]int, n)
            copy(dp[i], g[i])
        }
        total := 0
        for r := m - 2; r >= 0; r-- {
            for c := 1; c < n - 1; c++ {
                if dp[r][c] == 1 {
                    v1 := dp[r+1][c-1]
                    v2 := dp[r+1][c]
                    v3 := dp[r+1][c+1]
                    minVal := v1
                    if v2 < minVal { minVal = v2 }
                    if v3 < minVal { minVal = v3 }
                    dp[r][c] = 1 + minVal
                    total += dp[r][c] - 1
                }
            }
        }
        return total
    }

    m := len(grid)
    revGrid := make([][]int, m)
    for i := 0; i < m; i++ {
        revGrid[i] = grid[m-1-i]
    }

    return solve(grid) + solve(revGrid)
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer[][]} grid
# @return {Integer}
def count_pyramids(grid)
  count_func = lambda do |g|
    m = g.length
    n = g[0].length
    dp = g.map(&:dup)
    total = 0
    (m - 2).downto(0) do |r|
      (1...(n - 1)).each do |c|
        if dp[r][c] == 1
          v1 = dp[r + 1][c - 1]
          v2 = dp[r + 1][c]
          v3 = dp[r + 1][c + 1]
          min_v = v1
          min_v = v2 if v2 < min_v
          min_v = v3 if v3 < min_v
          dp[r][c] = 1 + min_v
          total += dp[r][c] - 1
        end
      end
    end
    total
  end
  count_func.call(grid) + count_func.call(grid.reverse)
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def countPyramids(grid: Array[Array[Int]]): Int = {
        def count(g: Array[Array[Int]]): Int = {
            val m = g.length
            val n = g(0).length
            val dp = Array.ofDim[Int](m, n)
            for (i <- 0 until m) {
                System.arraycopy(g(i), 0, dp(i), 0, n)
            }
            var total = 0
            for (r <- m - 2 to 0 by -1) {
                for (c <- 1 until n - 1) {
                    if (dp(r)(c) == 1) {
                        val v1 = dp(r + 1)(c - 1)
                        val v2 = dp(r + 1)(c)
                        val v3 = dp(r + 1)(c + 1)
                        var minVal = v1
                        if (v2 < minVal) minVal = v2
                        if (v3 < minVal) minVal = v3
                        dp(r)(c) = 1 + minVal
                        total += dp(r)(c) - 1
                    }
                }
            }
            total
        }
        count(grid) + count(grid.reverse)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn count_pyramids(grid: Vec<Vec<i32>>) -> i32 {
        fn count_helper(grid: &[Vec<i32>]) -> i32 {
            let m = grid.len();
            if m == 0 {
                return 0;
            }
            let n = grid[0].len();
            if m < 2 || n < 3 {
                return 0;
            }

            let mut dp = grid.to_vec();
            let mut total = 0;

            for r in (0..m - 1).rev() {
                for c in 1..n - 1 {
                    if dp[r][c] == 1 {
                        let v1 = dp[r + 1][c - 1];
                        let v2 = dp[r + 1][c];
                        let v3 = dp[r + 1][c + 1];
                        let val = 1 + v1.min(v2).min(v3);
                        dp[r][c] = val;
                        total += val - 1;
                    }
                }
            }
            total
        }

        let mut g2 = grid.clone();
        g2.reverse();
        count_helper(&grid) + count_helper(&g2)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (count-pyramids grid)
  (-> (listof (listof exact-integer?)) exact-integer?)
  (define (count-helper g)
    (if (null? g)
        0
        (let* ([m (length g)]
               [n (length (first g))])
          (if (or (< m 2) (< n 3))
              0
              (let ([dp (for/vector ([row g]) (list->vector row))]
                    [total 0])
                (for ([r (in-range (- m 2) -1 -1)])
                  (let ([curr (vector-ref dp r)]
                        [next (vector-ref dp (+ r 1))])
                    (for ([c (in-range 1 (- n 1))])
                      (when (= (vector-ref curr c) 1)
                        (let* ([v1 (vector-ref next (- c 1))]
                               [v2 (vector-ref next c)]
                               [v3 (vector-ref next (+ c 1))]
                               [val (+ 1 (min v1 v2 v3))])
                          (vector-set! curr c val)
                          (set! total (+ total (- val 1))))))))
                total)))))
  (+ (count-helper grid) (count-helper (reverse grid))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec count_pyramids(Grid :: [[integer()]]) -> integer().
count_pyramids(Grid) ->
    count_helper(Grid) + count_helper(lists:reverse(Grid)).

count_helper(Grid) ->
    case lists:reverse(Grid) of
        [] -> 0;
        [LastRow | RestRows] ->
            {Total, _} = lists:foldl(fun(CurrRow, {AccTotal, PrevDP}) ->
                NewDP = compute_row(CurrRow, PrevDP),
                RowSum = lists:foldl(fun(X, Acc) ->
                    if X > 1 -> Acc + X - 1; true -> Acc end
                end, 0, NewDP),
                {AccTotal + RowSum, NewDP}
            end, {0, LastRow}, RestRows),
            Total
    end.

compute_row([C1 | RestC], PrevDP) ->
    [C1 | compute_mid(RestC, PrevDP, [])];
compute_row([], _) -> [].

compute_mid([C | RestC], [P1, P2, P3 | RestP], Acc) ->
    Val = if C =:= 1 -> min(P1, min(P2, P3)) + 1; true -> 0 end,
    compute_mid(RestC, [P2, P3 | RestP], [Val | Acc]);
compute_mid([CLast], [_P1, _P2], Acc) ->
    lists:reverse([CLast | Acc]);
compute_mid([], _, Acc) ->
    lists:reverse(Acc).
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec count_pyramids(grid :: [[integer]]) :: integer
  def count_pyramids(grid) do
    count_helper(grid) + count_helper(Enum.reverse(grid))
  end

  defp count_helper(grid) do
    case Enum.reverse(grid) do
      [] -> 0
      [last_row | rest_rows] ->
        {total, _} = Enum.reduce(rest_rows, {0, last_row}, fn curr_row, {acc_total, prev_dp} ->
          new_dp = compute_row(curr_row, prev_dp)
          row_sum = Enum.reduce(new_dp, 0, fn x, acc -> if x > 1, do: acc + x - 1, else: acc end)
          {acc_total + row_sum, new_dp}
        end)
        total
    end
  end

  defp compute_row(curr_row, prev_dp) do
    case curr_row do
      [c1 | rest_c] -> [c1 | compute_mid(rest_c, prev_dp, [])]
      [] -> []
    end
  end

  defp compute_mid([c | rc], [p1, p2, p3 | rp], acc) do
    val = if c == 1, do: 1 + min(p1, min(p2, p3)), else: 0
    compute_mid(rc, [p2, p3 | rp], [val | acc])
  end
  defp compute_mid([c_last], [_p1, _p2], acc), do: Enum.reverse([c_last | acc])
  defp compute_mid([], _, acc), do: Enum.reverse(acc)
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(m * n) where m and n are the dimensions of the grid. Each cell is processed a constant number of times during the two dynamic programming passes.
- **Space Complexity:** O(m * n) to maintain the dynamic programming table (or O(n) if space-optimized, or O(m * n) for storing the grid state during vertical reversal).
