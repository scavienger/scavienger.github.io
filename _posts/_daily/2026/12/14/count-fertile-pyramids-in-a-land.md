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
        \ {\n        int m = grid.size();\n        int n = grid[0].size();\n       \
        \ int ans = 0;\n        vector<int> dp(n, 0), next_dp(n, 0);\n\n        for\
        \ (int j = 0; j < n; ++j) {\n            dp[j] = grid[m - 1][j];\n        }\n\
        \        for (int i = m - 2; i >= 0; --i) {\n            next_dp[0] = grid[i][0];\n\
        \            next_dp[n - 1] = grid[i][n - 1];\n            for (int j = 1; j\
        \ < n - 1; ++j) {\n                if (grid[i][j] == 0) {\n                \
        \    next_dp[j] = 0;\n                } else {\n                    next_dp[j]\
        \ = 1 + min({dp[j - 1], dp[j], dp[j + 1]});\n                    ans += next_dp[j]\
        \ - 1;\n                }\n            }\n            swap(dp, next_dp);\n \
        \       }\n\n        for (int j = 0; j < n; ++j) {\n            dp[j] = grid[0][j];\n\
        \        }\n        for (int i = 1; i < m; ++i) {\n            next_dp[0] =\
        \ grid[i][0];\n            next_dp[n - 1] = grid[i][n - 1];\n            for\
        \ (int j = 1; j < n - 1; ++j) {\n                if (grid[i][j] == 0) {\n  \
        \                  next_dp[j] = 0;\n                } else {\n             \
        \       next_dp[j] = 1 + min({dp[j - 1], dp[j], dp[j + 1]});\n             \
        \       ans += next_dp[j] - 1;\n                }\n            }\n         \
        \   swap(dp, next_dp);\n        }\n\n        return ans;\n    }\n};"
      java: "class Solution {\n    public int countPyramids(int[][] grid) {\n      \
        \  int m = grid.length;\n        int n = grid[0].length;\n        int ans =\
        \ 0;\n        int[] dp = new int[n];\n        int[] nextDp = new int[n];\n\n\
        \        for (int j = 0; j < n; j++) {\n            dp[j] = grid[m - 1][j];\n\
        \        }\n        for (int i = m - 2; i >= 0; i--) {\n            nextDp[0]\
        \ = grid[i][0];\n            nextDp[n - 1] = grid[i][n - 1];\n            for\
        \ (int j = 1; j < n - 1; j++) {\n                if (grid[i][j] == 0) {\n  \
        \                  nextDp[j] = 0;\n                } else {\n              \
        \      nextDp[j] = 1 + Math.min(dp[j - 1], Math.min(dp[j], dp[j + 1]));\n  \
        \                  ans += nextDp[j] - 1;\n                }\n            }\n\
        \            int[] temp = dp;\n            dp = nextDp;\n            nextDp\
        \ = temp;\n        }\n\n        for (int j = 0; j < n; j++) {\n            dp[j]\
        \ = grid[0][j];\n        }\n        for (int i = 1; i < m; i++) {\n        \
        \    nextDp[0] = grid[i][0];\n            nextDp[n - 1] = grid[i][n - 1];\n\
        \            for (int j = 1; j < n - 1; j++) {\n                if (grid[i][j]\
        \ == 0) {\n                    nextDp[j] = 0;\n                } else {\n  \
        \                  nextDp[j] = 1 + Math.min(dp[j - 1], Math.min(dp[j], dp[j\
        \ + 1]));\n                    ans += nextDp[j] - 1;\n                }\n  \
        \          }\n            int[] temp = dp;\n            dp = nextDp;\n     \
        \       nextDp = temp;\n        }\n\n        return ans;\n    }\n}"
      python: "class Solution(object):\n    def countPyramids(self, grid):\n       \
        \ \"\"\"\n        :type grid: List[List[int]]\n        :rtype: int\n       \
        \ \"\"\"\n        m = len(grid)\n        n = len(grid[0])\n        if m < 2\
        \ or n < 3:\n            return 0\n\n        ans = 0\n\n        dp = list(grid[m\
        \ - 1])\n        for i in range(m - 2, -1, -1):\n            row = grid[i]\n\
        \            next_dp = [0] * n\n            next_dp[0] = row[0]\n          \
        \  next_dp[n - 1] = row[n - 1]\n            for j in range(1, n - 1):\n    \
        \            if row[j]:\n                    h = dp[j - 1]\n               \
        \     if dp[j] < h:\n                        h = dp[j]\n                   \
        \ if dp[j + 1] < h:\n                        h = dp[j + 1]\n               \
        \     next_dp[j] = h + 1\n                    ans += h\n            dp = next_dp\n\
        \n        dp = list(grid[0])\n        for i in range(1, m):\n            row\
        \ = grid[i]\n            next_dp = [0] * n\n            next_dp[0] = row[0]\n\
        \            next_dp[n - 1] = row[n - 1]\n            for j in range(1, n -\
        \ 1):\n                if row[j]:\n                    h = dp[j - 1]\n     \
        \               if dp[j] < h:\n                        h = dp[j]\n         \
        \           if dp[j + 1] < h:\n                        h = dp[j + 1]\n     \
        \               next_dp[j] = h + 1\n                    ans += h\n         \
        \   dp = next_dp\n\n        return ans"
      python3: "class Solution:\n    def countPyramids(self, grid: list[list[int]])\
        \ -> int:\n        m = len(grid)\n        n = len(grid[0])\n        if m < 2\
        \ or n < 3:\n            return 0\n\n        ans = 0\n\n        dp = grid[m\
        \ - 1][:]\n        for i in range(m - 2, -1, -1):\n            row = grid[i]\n\
        \            next_dp = [0] * n\n            next_dp[0] = row[0]\n          \
        \  next_dp[n - 1] = row[n - 1]\n            for j in range(1, n - 1):\n    \
        \            if row[j]:\n                    h = dp[j - 1]\n               \
        \     if dp[j] < h:\n                        h = dp[j]\n                   \
        \ if dp[j + 1] < h:\n                        h = dp[j + 1]\n               \
        \     next_dp[j] = h + 1\n                    ans += h\n            dp = next_dp\n\
        \n        dp = grid[0][:]\n        for i in range(1, m):\n            row =\
        \ grid[i]\n            next_dp = [0] * n\n            next_dp[0] = row[0]\n\
        \            next_dp[n - 1] = row[n - 1]\n            for j in range(1, n -\
        \ 1):\n                if row[j]:\n                    h = dp[j - 1]\n     \
        \               if dp[j] < h:\n                        h = dp[j]\n         \
        \           if dp[j + 1] < h:\n                        h = dp[j + 1]\n     \
        \               next_dp[j] = h + 1\n                    ans += h\n         \
        \   dp = next_dp\n\n        return ans"
      c: "#include <stdlib.h>\n#include <string.h>\n\nint countPyramids(int** grid,\
        \ int gridSize, int* gridColSize) {\n    int m = gridSize;\n    int n = gridColSize[0];\n\
        \    if (m < 2 || n < 3) {\n        return 0;\n    }\n\n    int ans = 0;\n \
        \   int* dp = (int*)malloc(n * sizeof(int));\n    int* next_dp = (int*)malloc(n\
        \ * sizeof(int));\n\n    memcpy(dp, grid[m - 1], n * sizeof(int));\n    for\
        \ (int i = m - 2; i >= 0; i--) {\n        int* row = grid[i];\n        next_dp[0]\
        \ = row[0];\n        next_dp[n - 1] = row[n - 1];\n        for (int j = 1; j\
        \ < n - 1; j++) {\n            if (row[j]) {\n                int h = dp[j -\
        \ 1];\n                if (dp[j] < h) {\n                    h = dp[j];\n  \
        \              }\n                if (dp[j + 1] < h) {\n                   \
        \ h = dp[j + 1];\n                }\n                next_dp[j] = h + 1;\n \
        \               ans += h;\n            } else {\n                next_dp[j]\
        \ = 0;\n            }\n        }\n        int* temp = dp;\n        dp = next_dp;\n\
        \        next_dp = temp;\n    }\n\n    memcpy(dp, grid[0], n * sizeof(int));\n\
        \    for (int i = 1; i < m; i++) {\n        int* row = grid[i];\n        next_dp[0]\
        \ = row[0];\n        next_dp[n - 1] = row[n - 1];\n        for (int j = 1; j\
        \ < n - 1; j++) {\n            if (row[j]) {\n                int h = dp[j -\
        \ 1];\n                if (dp[j] < h) {\n                    h = dp[j];\n  \
        \              }\n                if (dp[j + 1] < h) {\n                   \
        \ h = dp[j + 1];\n                }\n                next_dp[j] = h + 1;\n \
        \               ans += h;\n            } else {\n                next_dp[j]\
        \ = 0;\n            }\n        }\n        int* temp = dp;\n        dp = next_dp;\n\
        \        next_dp = temp;\n    }\n\n    free(dp);\n    free(next_dp);\n    return\
        \ ans;\n}"
      csharp: "using System;\n\npublic class Solution {\n    public int CountPyramids(int[][]\
        \ grid) {\n        int m = grid.Length;\n        int n = grid[0].Length;\n \
        \       if (m < 2 || n < 3) {\n            return 0;\n        }\n\n        int\
        \ ans = 0;\n        int[] dp = new int[n];\n        int[] nextDp = new int[n];\n\
        \n        Array.Copy(grid[m - 1], dp, n);\n        for (int i = m - 2; i >=\
        \ 0; i--) {\n            int[] row = grid[i];\n            nextDp[0] = row[0];\n\
        \            nextDp[n - 1] = row[n - 1];\n            for (int j = 1; j < n\
        \ - 1; j++) {\n                if (row[j] == 1) {\n                    int h\
        \ = dp[j - 1];\n                    if (dp[j] < h) {\n                     \
        \   h = dp[j];\n                    }\n                    if (dp[j + 1] < h)\
        \ {\n                        h = dp[j + 1];\n                    }\n       \
        \             nextDp[j] = h + 1;\n                    ans += h;\n          \
        \      } else {\n                    nextDp[j] = 0;\n                }\n   \
        \         }\n            int[] temp = dp;\n            dp = nextDp;\n      \
        \      nextDp = temp;\n        }\n\n        Array.Copy(grid[0], dp, n);\n  \
        \      for (int i = 1; i < m; i++) {\n            int[] row = grid[i];\n   \
        \         nextDp[0] = row[0];\n            nextDp[n - 1] = row[n - 1];\n   \
        \         for (int j = 1; j < n - 1; j++) {\n                if (row[j] == 1)\
        \ {\n                    int h = dp[j - 1];\n                    if (dp[j] <\
        \ h) {\n                        h = dp[j];\n                    }\n        \
        \            if (dp[j + 1] < h) {\n                        h = dp[j + 1];\n\
        \                    }\n                    nextDp[j] = h + 1;\n           \
        \         ans += h;\n                } else {\n                    nextDp[j]\
        \ = 0;\n                }\n            }\n            int[] temp = dp;\n   \
        \         dp = nextDp;\n            nextDp = temp;\n        }\n\n        return\
        \ ans;\n    }\n}"
      javascript: "/**\n * @param {number[][]} grid\n * @return {number}\n */\nvar countPyramids\
        \ = function(grid) {\n    const m = grid.length;\n    const n = grid[0].length;\n\
        \    if (m < 2 || n < 3) {\n        return 0;\n    }\n\n    let ans = 0;\n \
        \   let dp = new Int32Array(grid[m - 1]);\n    let nextDp = new Int32Array(n);\n\
        \n    for (let i = m - 2; i >= 0; i--) {\n        const row = grid[i];\n   \
        \     nextDp[0] = row[0];\n        nextDp[n - 1] = row[n - 1];\n        for\
        \ (let j = 1; j < n - 1; j++) {\n            if (row[j] === 1) {\n         \
        \       let h = dp[j - 1];\n                if (dp[j] < h) {\n             \
        \       h = dp[j];\n                }\n                if (dp[j + 1] < h) {\n\
        \                    h = dp[j + 1];\n                }\n                nextDp[j]\
        \ = h + 1;\n                ans += h;\n            } else {\n              \
        \  nextDp[j] = 0;\n            }\n        }\n        const temp = dp;\n    \
        \    dp = nextDp;\n        nextDp = temp;\n    }\n\n    dp.set(grid[0]);\n \
        \   for (let i = 1; i < m; i++) {\n        const row = grid[i];\n        nextDp[0]\
        \ = row[0];\n        nextDp[n - 1] = row[n - 1];\n        for (let j = 1; j\
        \ < n - 1; j++) {\n            if (row[j] === 1) {\n                let h =\
        \ dp[j - 1];\n                if (dp[j] < h) {\n                    h = dp[j];\n\
        \                }\n                if (dp[j + 1] < h) {\n                 \
        \   h = dp[j + 1];\n                }\n                nextDp[j] = h + 1;\n\
        \                ans += h;\n            } else {\n                nextDp[j]\
        \ = 0;\n            }\n        }\n        const temp = dp;\n        dp = nextDp;\n\
        \        nextDp = temp;\n    }\n\n    return ans;\n};"
      typescript: "function countPyramids(grid: number[][]): number {\n    const m =\
        \ grid.length;\n    const n = grid[0].length;\n    if (m < 2 || n < 3) {\n \
        \       return 0;\n    }\n\n    let ans = 0;\n    let dp = new Int32Array(n);\n\
        \    let nextDp = new Int32Array(n);\n\n    const lastRow = grid[m - 1];\n \
        \   for (let j = 0; j < n; j++) {\n        dp[j] = lastRow[j];\n    }\n\n  \
        \  for (let i = m - 2; i >= 0; i--) {\n        const row = grid[i];\n      \
        \  nextDp[0] = row[0];\n        nextDp[n - 1] = row[n - 1];\n        for (let\
        \ j = 1; j < n - 1; j++) {\n            if (row[j] === 1) {\n              \
        \  let h = dp[j - 1];\n                if (dp[j] < h) h = dp[j];\n         \
        \       if (dp[j + 1] < h) h = dp[j + 1];\n                nextDp[j] = h + 1;\n\
        \                ans += h;\n            } else {\n                nextDp[j]\
        \ = 0;\n            }\n        }\n        const tmp = dp;\n        dp = nextDp;\n\
        \        nextDp = tmp;\n    }\n\n    const firstRow = grid[0];\n    for (let\
        \ j = 0; j < n; j++) {\n        dp[j] = firstRow[j];\n    }\n\n    for (let\
        \ i = 1; i < m; i++) {\n        const row = grid[i];\n        nextDp[0] = row[0];\n\
        \        nextDp[n - 1] = row[n - 1];\n        for (let j = 1; j < n - 1; j++)\
        \ {\n            if (row[j] === 1) {\n                let h = dp[j - 1];\n \
        \               if (dp[j] < h) h = dp[j];\n                if (dp[j + 1] < h)\
        \ h = dp[j + 1];\n                nextDp[j] = h + 1;\n                ans +=\
        \ h;\n            } else {\n                nextDp[j] = 0;\n            }\n\
        \        }\n        const tmp = dp;\n        dp = nextDp;\n        nextDp =\
        \ tmp;\n    }\n\n    return ans;\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer[][] $grid\n     * @return\
        \ Integer\n     */\n    function countPyramids($grid) {\n        $m = count($grid);\n\
        \        $n = count($grid[0]);\n        if ($m < 2 || $n < 3) {\n          \
        \  return 0;\n        }\n\n        $ans = 0;\n        $dp = $grid[$m - 1];\n\
        \        for ($i = $m - 2; $i >= 0; $i--) {\n            $row = $grid[$i];\n\
        \            $nextDp = array_fill(0, $n, 0);\n            $nextDp[0] = $row[0];\n\
        \            $nextDp[$n - 1] = $row[$n - 1];\n            for ($j = 1; $j <\
        \ $n - 1; $j++) {\n                if ($row[$j] === 1) {\n                 \
        \   $h = $dp[$j - 1];\n                    if ($dp[$j] < $h) {\n           \
        \             $h = $dp[$j];\n                    }\n                    if ($dp[$j\
        \ + 1] < $h) {\n                        $h = $dp[$j + 1];\n                \
        \    }\n                    $nextDp[$j] = $h + 1;\n                    $ans\
        \ += $h;\n                }\n            }\n            $dp = $nextDp;\n   \
        \     }\n\n        $dp = $grid[0];\n        for ($i = 1; $i < $m; $i++) {\n\
        \            $row = $grid[$i];\n            $nextDp = array_fill(0, $n, 0);\n\
        \            $nextDp[0] = $row[0];\n            $nextDp[$n - 1] = $row[$n -\
        \ 1];\n            for ($j = 1; $j < $n - 1; $j++) {\n                if ($row[$j]\
        \ === 1) {\n                    $h = $dp[$j - 1];\n                    if ($dp[$j]\
        \ < $h) {\n                        $h = $dp[$j];\n                    }\n  \
        \                  if ($dp[$j + 1] < $h) {\n                        $h = $dp[$j\
        \ + 1];\n                    }\n                    $nextDp[$j] = $h + 1;\n\
        \                    $ans += $h;\n                }\n            }\n       \
        \     $dp = $nextDp;\n        }\n\n        return $ans;\n    }\n}"
      swift: "class Solution {\n    func countPyramids(_ grid: [[Int]]) -> Int {\n \
        \       let m = grid.count\n        let n = grid[0].count\n        if m < 2\
        \ || n < 3 {\n            return 0\n        }\n\n        var ans = 0\n     \
        \   var dp = grid[m - 1]\n        var nextDp = [Int](repeating: 0, count: n)\n\
        \n        for i in stride(from: m - 2, through: 0, by: -1) {\n            let\
        \ row = grid[i]\n            nextDp[0] = row[0]\n            nextDp[n - 1] =\
        \ row[n - 1]\n            for j in 1..<(n - 1) {\n                if row[j]\
        \ == 1 {\n                    var h = dp[j - 1]\n                    if dp[j]\
        \ < h { h = dp[j] }\n                    if dp[j + 1] < h { h = dp[j + 1] }\n\
        \                    nextDp[j] = h + 1\n                    ans += h\n     \
        \           } else {\n                    nextDp[j] = 0\n                }\n\
        \            }\n            swap(&dp, &nextDp)\n        }\n\n        dp = grid[0]\n\
        \        for i in 1..<m {\n            let row = grid[i]\n            nextDp[0]\
        \ = row[0]\n            nextDp[n - 1] = row[n - 1]\n            for j in 1..<(n\
        \ - 1) {\n                if row[j] == 1 {\n                    var h = dp[j\
        \ - 1]\n                    if dp[j] < h { h = dp[j] }\n                   \
        \ if dp[j + 1] < h { h = dp[j + 1] }\n                    nextDp[j] = h + 1\n\
        \                    ans += h\n                } else {\n                  \
        \  nextDp[j] = 0\n                }\n            }\n            swap(&dp, &nextDp)\n\
        \        }\n\n        return ans\n    }\n}"
      kotlin: "class Solution {\n    fun countPyramids(grid: Array<IntArray>): Int {\n\
        \        val m = grid.size\n        val n = grid[0].size\n        if (m < 2\
        \ || n < 3) {\n            return 0\n        }\n\n        var ans = 0\n    \
        \    var dp = grid[m - 1].clone()\n        var nextDp = IntArray(n)\n\n    \
        \    for (i in m - 2 downTo 0) {\n            val row = grid[i]\n          \
        \  nextDp[0] = row[0]\n            nextDp[n - 1] = row[n - 1]\n            for\
        \ (j in 1 until n - 1) {\n                if (row[j] == 1) {\n             \
        \       var h = dp[j - 1]\n                    if (dp[j] < h) h = dp[j]\n  \
        \                  if (dp[j + 1] < h) h = dp[j + 1]\n                    nextDp[j]\
        \ = h + 1\n                    ans += h\n                } else {\n        \
        \            nextDp[j] = 0\n                }\n            }\n            val\
        \ tmp = dp\n            dp = nextDp\n            nextDp = tmp\n        }\n\n\
        \        System.arraycopy(grid[0], 0, dp, 0, n)\n        for (i in 1 until m)\
        \ {\n            val row = grid[i]\n            nextDp[0] = row[0]\n       \
        \     nextDp[n - 1] = row[n - 1]\n            for (j in 1 until n - 1) {\n \
        \               if (row[j] == 1) {\n                    var h = dp[j - 1]\n\
        \                    if (dp[j] < h) h = dp[j]\n                    if (dp[j\
        \ + 1] < h) h = dp[j + 1]\n                    nextDp[j] = h + 1\n         \
        \           ans += h\n                } else {\n                    nextDp[j]\
        \ = 0\n                }\n            }\n            val tmp = dp\n        \
        \    dp = nextDp\n            nextDp = tmp\n        }\n\n        return ans\n\
        \    }\n}"
      dart: "class Solution {\n  int countPyramids(List<List<int>> grid) {\n    int\
        \ m = grid.length;\n    int n = grid[0].length;\n    if (m < 2 || n < 3) {\n\
        \      return 0;\n    }\n\n    int ans = 0;\n    List<int> dp = List<int>.from(grid[m\
        \ - 1]);\n    List<int> nextDp = List<int>.filled(n, 0);\n\n    for (int i =\
        \ m - 2; i >= 0; i--) {\n      List<int> row = grid[i];\n      nextDp[0] = row[0];\n\
        \      nextDp[n - 1] = row[n - 1];\n      for (int j = 1; j < n - 1; j++) {\n\
        \        if (row[j] == 1) {\n          int h = dp[j - 1];\n          if (dp[j]\
        \ < h) {\n            h = dp[j];\n          }\n          if (dp[j + 1] < h)\
        \ {\n            h = dp[j + 1];\n          }\n          nextDp[j] = h + 1;\n\
        \          ans += h;\n        } else {\n          nextDp[j] = 0;\n        }\n\
        \      }\n      List<int> temp = dp;\n      dp = nextDp;\n      nextDp = temp;\n\
        \    }\n\n    for (int j = 0; j < n; j++) {\n      dp[j] = grid[0][j];\n   \
        \ }\n\n    for (int i = 1; i < m; i++) {\n      List<int> row = grid[i];\n \
        \     nextDp[0] = row[0];\n      nextDp[n - 1] = row[n - 1];\n      for (int\
        \ j = 1; j < n - 1; j++) {\n        if (row[j] == 1) {\n          int h = dp[j\
        \ - 1];\n          if (dp[j] < h) {\n            h = dp[j];\n          }\n \
        \         if (dp[j + 1] < h) {\n            h = dp[j + 1];\n          }\n  \
        \        nextDp[j] = h + 1;\n          ans += h;\n        } else {\n       \
        \   nextDp[j] = 0;\n        }\n      }\n      List<int> temp = dp;\n      dp\
        \ = nextDp;\n      nextDp = temp;\n    }\n\n    return ans;\n  }\n}"
      go: "func countPyramids(grid [][]int) int {\n\tm := len(grid)\n\tn := len(grid[0])\n\
        \tif m < 2 || n < 3 {\n\t\treturn 0\n\t}\n\n\tans := 0\n\tdp := make([]int,\
        \ n)\n\tnextDp := make([]int, n)\n\tcopy(dp, grid[m-1])\n\n\tfor i := m - 2;\
        \ i >= 0; i-- {\n\t\trow := grid[i]\n\t\tnextDp[0] = row[0]\n\t\tnextDp[n-1]\
        \ = row[n-1]\n\t\tfor j := 1; j < n-1; j++ {\n\t\t\tif row[j] == 1 {\n\t\t\t\
        \th := dp[j-1]\n\t\t\t\tif dp[j] < h {\n\t\t\t\t\th = dp[j]\n\t\t\t\t}\n\t\t\
        \t\tif dp[j+1] < h {\n\t\t\t\t\th = dp[j+1]\n\t\t\t\t}\n\t\t\t\tnextDp[j] =\
        \ h + 1\n\t\t\t\tans += h\n\t\t\t} else {\n\t\t\t\tnextDp[j] = 0\n\t\t\t}\n\t\
        \t}\n\t\tdp, nextDp = nextDp, dp\n\t}\n\n\tcopy(dp, grid[0])\n\tfor i := 1;\
        \ i < m; i++ {\n\t\trow := grid[i]\n\t\tnextDp[0] = row[0]\n\t\tnextDp[n-1]\
        \ = row[n-1]\n\t\tfor j := 1; j < n-1; j++ {\n\t\t\tif row[j] == 1 {\n\t\t\t\
        \th := dp[j-1]\n\t\t\t\tif dp[j] < h {\n\t\t\t\t\th = dp[j]\n\t\t\t\t}\n\t\t\
        \t\tif dp[j+1] < h {\n\t\t\t\t\th = dp[j+1]\n\t\t\t\t}\n\t\t\t\tnextDp[j] =\
        \ h + 1\n\t\t\t\tans += h\n\t\t\t} else {\n\t\t\t\tnextDp[j] = 0\n\t\t\t}\n\t\
        \t}\n\t\tdp, nextDp = nextDp, dp\n\t}\n\n\treturn ans\n}"
      ruby: "# @param {Integer[][]} grid\n# @return {Integer}\ndef count_pyramids(grid)\n\
        \  m = grid.length\n  n = grid[0].length\n  return 0 if m < 2 || n < 3\n\n \
        \ ans = 0\n  dp = grid[m - 1].dup\n  next_dp = Array.new(n, 0)\n  limit = n\
        \ - 2\n\n  i = m - 2\n  while i >= 0\n    row = grid[i]\n    next_dp[0] = row[0]\n\
        \    next_dp[n - 1] = row[n - 1]\n    j = 1\n    while j <= limit\n      if\
        \ row[j] == 1\n        h = dp[j - 1]\n        b = dp[j]\n        c = dp[j +\
        \ 1]\n        h = b if b < h\n        h = c if c < h\n        next_dp[j] = h\
        \ + 1\n        ans += h\n      else\n        next_dp[j] = 0\n      end\n   \
        \   j += 1\n    end\n    dp, next_dp = next_dp, dp\n    i -= 1\n  end\n\n  dp\
        \ = grid[0].dup\n  i = 1\n  while i < m\n    row = grid[i]\n    next_dp[0] =\
        \ row[0]\n    next_dp[n - 1] = row[n - 1]\n    j = 1\n    while j <= limit\n\
        \      if row[j] == 1\n        h = dp[j - 1]\n        b = dp[j]\n        c =\
        \ dp[j + 1]\n        h = b if b < h\n        h = c if c < h\n        next_dp[j]\
        \ = h + 1\n        ans += h\n      else\n        next_dp[j] = 0\n      end\n\
        \      j += 1\n    end\n    dp, next_dp = next_dp, dp\n    i += 1\n  end\n\n\
        \  ans\nend"
      scala: "object Solution {\n    def countPyramids(grid: Array[Array[Int]]): Int\
        \ = {\n        val m = grid.length\n        val n = grid(0).length\n       \
        \ if (m < 2 || n < 3) {\n            return 0\n        }\n\n        var ans\
        \ = 0\n        var dp = grid(m - 1).clone()\n        var nextDp = new Array[Int](n)\n\
        \n        var i = m - 2\n        while (i >= 0) {\n            val row = grid(i)\n\
        \            nextDp(0) = row(0)\n            nextDp(n - 1) = row(n - 1)\n  \
        \          var j = 1\n            while (j < n - 1) {\n                if (row(j)\
        \ == 1) {\n                    var h = dp(j - 1)\n                    if (dp(j)\
        \ < h) h = dp(j)\n                    if (dp(j + 1) < h) h = dp(j + 1)\n   \
        \                 nextDp(j) = h + 1\n                    ans += h\n        \
        \        } else {\n                    nextDp(j) = 0\n                }\n  \
        \              j += 1\n            }\n            val temp = dp\n          \
        \  dp = nextDp\n            nextDp = temp\n            i -= 1\n        }\n\n\
        \        System.arraycopy(grid(0), 0, dp, 0, n)\n        i = 1\n        while\
        \ (i < m) {\n            val row = grid(i)\n            nextDp(0) = row(0)\n\
        \            nextDp(n - 1) = row(n - 1)\n            var j = 1\n           \
        \ while (j < n - 1) {\n                if (row(j) == 1) {\n                \
        \    var h = dp(j - 1)\n                    if (dp(j) < h) h = dp(j)\n     \
        \               if (dp(j + 1) < h) h = dp(j + 1)\n                    nextDp(j)\
        \ = h + 1\n                    ans += h\n                } else {\n        \
        \            nextDp(j) = 0\n                }\n                j += 1\n    \
        \        }\n            val temp = dp\n            dp = nextDp\n           \
        \ nextDp = temp\n            i += 1\n        }\n\n        ans\n    }\n}"
      rust: "impl Solution {\n    pub fn count_pyramids(grid: Vec<Vec<i32>>) -> i32\
        \ {\n        let m = grid.len();\n        let n = grid[0].len();\n        if\
        \ m < 2 || n < 3 {\n            return 0;\n        }\n\n        let mut ans\
        \ = 0;\n        let mut dp = grid[m - 1].clone();\n        let mut next_dp =\
        \ vec![0; n];\n\n        for i in (0..m - 1).rev() {\n            let row =\
        \ &grid[i];\n            next_dp[0] = row[0];\n            next_dp[n - 1] =\
        \ row[n - 1];\n            for j in 1..n - 1 {\n                if row[j] ==\
        \ 1 {\n                    let h = dp[j - 1].min(dp[j]).min(dp[j + 1]);\n  \
        \                  next_dp[j] = h + 1;\n                    ans += h;\n    \
        \            } else {\n                    next_dp[j] = 0;\n               \
        \ }\n            }\n            std::mem::swap(&mut dp, &mut next_dp);\n   \
        \     }\n\n        dp.copy_from_slice(&grid[0]);\n        for i in 1..m {\n\
        \            let row = &grid[i];\n            next_dp[0] = row[0];\n       \
        \     next_dp[n - 1] = row[n - 1];\n            for j in 1..n - 1 {\n      \
        \          if row[j] == 1 {\n                    let h = dp[j - 1].min(dp[j]).min(dp[j\
        \ + 1]);\n                    next_dp[j] = h + 1;\n                    ans +=\
        \ h;\n                } else {\n                    next_dp[j] = 0;\n      \
        \          }\n            }\n            std::mem::swap(&mut dp, &mut next_dp);\n\
        \        }\n\n        ans\n    }\n}"
      racket: "(define/contract (count-pyramids grid)\n  (-> (listof (listof exact-integer?))\
        \ exact-integer?)\n  (define (step-row row dp ans)\n    (define first-val (car\
        \ row))\n    (let loop ([r (cdr row)]\n               [d0 (car dp)]\n      \
        \         [d1 (cadr dp)]\n               [d-rest (cddr dp)]\n              \
        \ [acc-dp (list first-val)]\n               [acc-ans ans])\n      (if (null?\
        \ d-rest)\n          (values (reverse (cons (car r) acc-dp)) acc-ans)\n    \
        \      (let ([d2 (car d-rest)]\n                [cell (car r)])\n          \
        \  (if (= cell 1)\n                (let ([h (min d0 d1 d2)])\n             \
        \     (loop (cdr r) d1 d2 (cdr d-rest) (cons (+ h 1) acc-dp) (+ acc-ans h)))\n\
        \                (loop (cdr r) d1 d2 (cdr d-rest) (cons 0 acc-dp) acc-ans))))))\n\
        \  (define (solve rows)\n    (let loop ([rest-rows (cdr rows)]\n           \
        \    [dp (car rows)]\n               [ans 0])\n      (if (null? rest-rows)\n\
        \          ans\n          (let-values ([(next-dp next-ans) (step-row (car rest-rows)\
        \ dp ans)])\n            (loop (cdr rest-rows) next-dp next-ans)))))\n  (define\
        \ m (length grid))\n  (define n (length (car grid)))\n  (if (or (< m 2) (< n\
        \ 3))\n      0\n      (+ (solve grid) (solve (reverse grid)))))"
      erlang: "-spec count_pyramids(Grid :: [[integer()]]) -> integer().\ncount_pyramids(Grid)\
        \ ->\n  case Grid of\n    [_] -> 0;\n    [First | _] ->\n      case First of\n\
        \        [_] -> 0;\n        [_, _] -> 0;\n        _ -> solve_pass(Grid) + solve_pass(lists:reverse(Grid))\n\
        \      end\n  end.\n\nsolve_pass([FirstRow | RestRows]) ->\n  solve_rows(RestRows,\
        \ FirstRow, 0).\n\nsolve_rows([], _Dp, Ans) ->\n  Ans;\nsolve_rows([[R0 | RRest]\
        \ | RestRows], [D0, D1 | DRest], Ans) ->\n  {NextDp, NextAns} = step_cols(RRest,\
        \ D0, D1, DRest, [R0], Ans),\n  solve_rows(RestRows, NextDp, NextAns).\n\nstep_cols([RLast],\
        \ _D0, _D1, [], AccDp, Ans) ->\n  {lists:reverse([RLast | AccDp]), Ans};\nstep_cols([Cell\
        \ | RRest], D0, D1, [D2 | DRest], AccDp, Ans) ->\n  case Cell of\n    1 ->\n\
        \      H = min(D0, min(D1, D2)),\n      step_cols(RRest, D1, D2, DRest, [H +\
        \ 1 | AccDp], Ans + H);\n    0 ->\n      step_cols(RRest, D1, D2, DRest, [0\
        \ | AccDp], Ans)\n  end."
      elixir: "defmodule Solution do\n  @spec count_pyramids(grid :: [[integer]]) ::\
        \ integer\n  def count_pyramids(grid) do\n    case grid do\n      [_] ->\n \
        \       0\n\n      [first | _] ->\n        case first do\n          [_] -> 0\n\
        \          [_, _] -> 0\n          _ -> solve_pass(grid) + solve_pass(Enum.reverse(grid))\n\
        \        end\n    end\n  end\n\n  defp solve_pass([first_row | rest_rows]) do\n\
        \    solve_rows(rest_rows, first_row, 0)\n  end\n\n  defp solve_rows([], _dp,\
        \ ans), do: ans\n\n  defp solve_rows([[r0 | r_rest] | rest_rows], [d0, d1 |\
        \ d_rest], ans) do\n    {next_dp, next_ans} = step_cols(r_rest, d0, d1, d_rest,\
        \ [r0], ans)\n    solve_rows(rest_rows, next_dp, next_ans)\n  end\n\n  defp\
        \ step_cols([r_last], _d0, _d1, [], acc_dp, ans) do\n    {Enum.reverse([r_last\
        \ | acc_dp]), ans}\n  end\n\n  defp step_cols([1 | r_rest], d0, d1, [d2 | d_rest],\
        \ acc_dp, ans) do\n    h = min(d0, min(d1, d2))\n    step_cols(r_rest, d1, d2,\
        \ d_rest, [h + 1 | acc_dp], ans + h)\n  end\n\n  defp step_cols([0 | r_rest],\
        \ _d0, d1, [d2 | d_rest], acc_dp, ans) do\n    step_cols(r_rest, d1, d2, d_rest,\
        \ [0 | acc_dp], ans)\n  end\nend"
    approach: 'We can solve this problem optimally using dynamic programming by observing
      the recursive structure of a pyramid. A cell (r, c) can serve as the apex of a
      regular pyramid of height h >= 2 if and only if the cell itself is fertile and
      the three cells directly beneath it—(r + 1, c - 1), (r + 1, c), and (r + 1, c
      + 1)—can each serve as the apex of a regular pyramid of height at least h - 1.
      Defining dp[r][c] as the maximum height of a pyramid with apex at (r, c), we have
      dp[r][c] = 0 if grid[r][c] == 0, and otherwise dp[r][c] = 1 + min(dp[r + 1][c
      - 1], dp[r + 1][c], dp[r + 1][c + 1]) when (r, c) is not on the bottom row or
      lateral boundaries (where dp[r][c] is simply grid[r][c]).


      Once we compute the maximum height dp[r][c] for an apex (r, c), any pyramid of
      height from 2 up to dp[r][c] rooted at (r, c) is valid, contributing max(0, dp[r][c]
      - 1) pyramids to the total count. Because dp[r][c] only depends on values from
      row r + 1, we can compute regular pyramids bottom-up using just a 1D rolling array
      of size n to optimize space. By symmetry, inverse pyramids are simply regular
      pyramids upside down, so we perform a second top-down pass with the same rolling
      array transition depending on row r - 1 and sum the counts from both passes.'
    time_complexity: O(m * n), where m is the number of rows and n is the number of
      columns. We perform two constant-work passes over the entire m x n grid—one bottom-up
      pass for regular pyramids and one top-down pass for inverse pyramids—processing
      each cell in O(1) time.
    space_complexity: O(n), where n is the number of columns. By processing the grid
      row by row and maintaining only the previous row's DP states in a 1D array of
      length n (along with a temporary variable or second row buffer of length n), we
      avoid allocating an O(m * n) 2D table.
    elapsed_time: 107.02023220062256
    model: gemini-4-carbon-low
    generated_at: 2026-12-14 08:14:53 UTC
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

## ✨ AI-Generated Solution (gemini-4-carbon-low)

### Approach

We can solve this problem optimally using dynamic programming by observing the recursive structure of a pyramid. A cell (r, c) can serve as the apex of a regular pyramid of height h >= 2 if and only if the cell itself is fertile and the three cells directly beneath it—(r + 1, c - 1), (r + 1, c), and (r + 1, c + 1)—can each serve as the apex of a regular pyramid of height at least h - 1. Defining dp[r][c] as the maximum height of a pyramid with apex at (r, c), we have dp[r][c] = 0 if grid[r][c] == 0, and otherwise dp[r][c] = 1 + min(dp[r + 1][c - 1], dp[r + 1][c], dp[r + 1][c + 1]) when (r, c) is not on the bottom row or lateral boundaries (where dp[r][c] is simply grid[r][c]).

Once we compute the maximum height dp[r][c] for an apex (r, c), any pyramid of height from 2 up to dp[r][c] rooted at (r, c) is valid, contributing max(0, dp[r][c] - 1) pyramids to the total count. Because dp[r][c] only depends on values from row r + 1, we can compute regular pyramids bottom-up using just a 1D rolling array of size n to optimize space. By symmetry, inverse pyramids are simply regular pyramids upside down, so we perform a second top-down pass with the same rolling array transition depending on row r - 1 and sum the counts from both passes.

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
        int m = grid.size();
        int n = grid[0].size();
        int ans = 0;
        vector<int> dp(n, 0), next_dp(n, 0);

        for (int j = 0; j < n; ++j) {
            dp[j] = grid[m - 1][j];
        }
        for (int i = m - 2; i >= 0; --i) {
            next_dp[0] = grid[i][0];
            next_dp[n - 1] = grid[i][n - 1];
            for (int j = 1; j < n - 1; ++j) {
                if (grid[i][j] == 0) {
                    next_dp[j] = 0;
                } else {
                    next_dp[j] = 1 + min({dp[j - 1], dp[j], dp[j + 1]});
                    ans += next_dp[j] - 1;
                }
            }
            swap(dp, next_dp);
        }

        for (int j = 0; j < n; ++j) {
            dp[j] = grid[0][j];
        }
        for (int i = 1; i < m; ++i) {
            next_dp[0] = grid[i][0];
            next_dp[n - 1] = grid[i][n - 1];
            for (int j = 1; j < n - 1; ++j) {
                if (grid[i][j] == 0) {
                    next_dp[j] = 0;
                } else {
                    next_dp[j] = 1 + min({dp[j - 1], dp[j], dp[j + 1]});
                    ans += next_dp[j] - 1;
                }
            }
            swap(dp, next_dp);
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
    public int countPyramids(int[][] grid) {
        int m = grid.length;
        int n = grid[0].length;
        int ans = 0;
        int[] dp = new int[n];
        int[] nextDp = new int[n];

        for (int j = 0; j < n; j++) {
            dp[j] = grid[m - 1][j];
        }
        for (int i = m - 2; i >= 0; i--) {
            nextDp[0] = grid[i][0];
            nextDp[n - 1] = grid[i][n - 1];
            for (int j = 1; j < n - 1; j++) {
                if (grid[i][j] == 0) {
                    nextDp[j] = 0;
                } else {
                    nextDp[j] = 1 + Math.min(dp[j - 1], Math.min(dp[j], dp[j + 1]));
                    ans += nextDp[j] - 1;
                }
            }
            int[] temp = dp;
            dp = nextDp;
            nextDp = temp;
        }

        for (int j = 0; j < n; j++) {
            dp[j] = grid[0][j];
        }
        for (int i = 1; i < m; i++) {
            nextDp[0] = grid[i][0];
            nextDp[n - 1] = grid[i][n - 1];
            for (int j = 1; j < n - 1; j++) {
                if (grid[i][j] == 0) {
                    nextDp[j] = 0;
                } else {
                    nextDp[j] = 1 + Math.min(dp[j - 1], Math.min(dp[j], dp[j + 1]));
                    ans += nextDp[j] - 1;
                }
            }
            int[] temp = dp;
            dp = nextDp;
            nextDp = temp;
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
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m = len(grid)
        n = len(grid[0])
        if m < 2 or n < 3:
            return 0

        ans = 0

        dp = list(grid[m - 1])
        for i in range(m - 2, -1, -1):
            row = grid[i]
            next_dp = [0] * n
            next_dp[0] = row[0]
            next_dp[n - 1] = row[n - 1]
            for j in range(1, n - 1):
                if row[j]:
                    h = dp[j - 1]
                    if dp[j] < h:
                        h = dp[j]
                    if dp[j + 1] < h:
                        h = dp[j + 1]
                    next_dp[j] = h + 1
                    ans += h
            dp = next_dp

        dp = list(grid[0])
        for i in range(1, m):
            row = grid[i]
            next_dp = [0] * n
            next_dp[0] = row[0]
            next_dp[n - 1] = row[n - 1]
            for j in range(1, n - 1):
                if row[j]:
                    h = dp[j - 1]
                    if dp[j] < h:
                        h = dp[j]
                    if dp[j + 1] < h:
                        h = dp[j + 1]
                    next_dp[j] = h + 1
                    ans += h
            dp = next_dp

        return ans
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        if m < 2 or n < 3:
            return 0

        ans = 0

        dp = grid[m - 1][:]
        for i in range(m - 2, -1, -1):
            row = grid[i]
            next_dp = [0] * n
            next_dp[0] = row[0]
            next_dp[n - 1] = row[n - 1]
            for j in range(1, n - 1):
                if row[j]:
                    h = dp[j - 1]
                    if dp[j] < h:
                        h = dp[j]
                    if dp[j + 1] < h:
                        h = dp[j + 1]
                    next_dp[j] = h + 1
                    ans += h
            dp = next_dp

        dp = grid[0][:]
        for i in range(1, m):
            row = grid[i]
            next_dp = [0] * n
            next_dp[0] = row[0]
            next_dp[n - 1] = row[n - 1]
            for j in range(1, n - 1):
                if row[j]:
                    h = dp[j - 1]
                    if dp[j] < h:
                        h = dp[j]
                    if dp[j + 1] < h:
                        h = dp[j + 1]
                    next_dp[j] = h + 1
                    ans += h
            dp = next_dp

        return ans
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
#include <stdlib.h>
#include <string.h>

int countPyramids(int** grid, int gridSize, int* gridColSize) {
    int m = gridSize;
    int n = gridColSize[0];
    if (m < 2 || n < 3) {
        return 0;
    }

    int ans = 0;
    int* dp = (int*)malloc(n * sizeof(int));
    int* next_dp = (int*)malloc(n * sizeof(int));

    memcpy(dp, grid[m - 1], n * sizeof(int));
    for (int i = m - 2; i >= 0; i--) {
        int* row = grid[i];
        next_dp[0] = row[0];
        next_dp[n - 1] = row[n - 1];
        for (int j = 1; j < n - 1; j++) {
            if (row[j]) {
                int h = dp[j - 1];
                if (dp[j] < h) {
                    h = dp[j];
                }
                if (dp[j + 1] < h) {
                    h = dp[j + 1];
                }
                next_dp[j] = h + 1;
                ans += h;
            } else {
                next_dp[j] = 0;
            }
        }
        int* temp = dp;
        dp = next_dp;
        next_dp = temp;
    }

    memcpy(dp, grid[0], n * sizeof(int));
    for (int i = 1; i < m; i++) {
        int* row = grid[i];
        next_dp[0] = row[0];
        next_dp[n - 1] = row[n - 1];
        for (int j = 1; j < n - 1; j++) {
            if (row[j]) {
                int h = dp[j - 1];
                if (dp[j] < h) {
                    h = dp[j];
                }
                if (dp[j + 1] < h) {
                    h = dp[j + 1];
                }
                next_dp[j] = h + 1;
                ans += h;
            } else {
                next_dp[j] = 0;
            }
        }
        int* temp = dp;
        dp = next_dp;
        next_dp = temp;
    }

    free(dp);
    free(next_dp);
    return ans;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
using System;

public class Solution {
    public int CountPyramids(int[][] grid) {
        int m = grid.Length;
        int n = grid[0].Length;
        if (m < 2 || n < 3) {
            return 0;
        }

        int ans = 0;
        int[] dp = new int[n];
        int[] nextDp = new int[n];

        Array.Copy(grid[m - 1], dp, n);
        for (int i = m - 2; i >= 0; i--) {
            int[] row = grid[i];
            nextDp[0] = row[0];
            nextDp[n - 1] = row[n - 1];
            for (int j = 1; j < n - 1; j++) {
                if (row[j] == 1) {
                    int h = dp[j - 1];
                    if (dp[j] < h) {
                        h = dp[j];
                    }
                    if (dp[j + 1] < h) {
                        h = dp[j + 1];
                    }
                    nextDp[j] = h + 1;
                    ans += h;
                } else {
                    nextDp[j] = 0;
                }
            }
            int[] temp = dp;
            dp = nextDp;
            nextDp = temp;
        }

        Array.Copy(grid[0], dp, n);
        for (int i = 1; i < m; i++) {
            int[] row = grid[i];
            nextDp[0] = row[0];
            nextDp[n - 1] = row[n - 1];
            for (int j = 1; j < n - 1; j++) {
                if (row[j] == 1) {
                    int h = dp[j - 1];
                    if (dp[j] < h) {
                        h = dp[j];
                    }
                    if (dp[j + 1] < h) {
                        h = dp[j + 1];
                    }
                    nextDp[j] = h + 1;
                    ans += h;
                } else {
                    nextDp[j] = 0;
                }
            }
            int[] temp = dp;
            dp = nextDp;
            nextDp = temp;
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
 * @param {number[][]} grid
 * @return {number}
 */
var countPyramids = function(grid) {
    const m = grid.length;
    const n = grid[0].length;
    if (m < 2 || n < 3) {
        return 0;
    }

    let ans = 0;
    let dp = new Int32Array(grid[m - 1]);
    let nextDp = new Int32Array(n);

    for (let i = m - 2; i >= 0; i--) {
        const row = grid[i];
        nextDp[0] = row[0];
        nextDp[n - 1] = row[n - 1];
        for (let j = 1; j < n - 1; j++) {
            if (row[j] === 1) {
                let h = dp[j - 1];
                if (dp[j] < h) {
                    h = dp[j];
                }
                if (dp[j + 1] < h) {
                    h = dp[j + 1];
                }
                nextDp[j] = h + 1;
                ans += h;
            } else {
                nextDp[j] = 0;
            }
        }
        const temp = dp;
        dp = nextDp;
        nextDp = temp;
    }

    dp.set(grid[0]);
    for (let i = 1; i < m; i++) {
        const row = grid[i];
        nextDp[0] = row[0];
        nextDp[n - 1] = row[n - 1];
        for (let j = 1; j < n - 1; j++) {
            if (row[j] === 1) {
                let h = dp[j - 1];
                if (dp[j] < h) {
                    h = dp[j];
                }
                if (dp[j + 1] < h) {
                    h = dp[j + 1];
                }
                nextDp[j] = h + 1;
                ans += h;
            } else {
                nextDp[j] = 0;
            }
        }
        const temp = dp;
        dp = nextDp;
        nextDp = temp;
    }

    return ans;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function countPyramids(grid: number[][]): number {
    const m = grid.length;
    const n = grid[0].length;
    if (m < 2 || n < 3) {
        return 0;
    }

    let ans = 0;
    let dp = new Int32Array(n);
    let nextDp = new Int32Array(n);

    const lastRow = grid[m - 1];
    for (let j = 0; j < n; j++) {
        dp[j] = lastRow[j];
    }

    for (let i = m - 2; i >= 0; i--) {
        const row = grid[i];
        nextDp[0] = row[0];
        nextDp[n - 1] = row[n - 1];
        for (let j = 1; j < n - 1; j++) {
            if (row[j] === 1) {
                let h = dp[j - 1];
                if (dp[j] < h) h = dp[j];
                if (dp[j + 1] < h) h = dp[j + 1];
                nextDp[j] = h + 1;
                ans += h;
            } else {
                nextDp[j] = 0;
            }
        }
        const tmp = dp;
        dp = nextDp;
        nextDp = tmp;
    }

    const firstRow = grid[0];
    for (let j = 0; j < n; j++) {
        dp[j] = firstRow[j];
    }

    for (let i = 1; i < m; i++) {
        const row = grid[i];
        nextDp[0] = row[0];
        nextDp[n - 1] = row[n - 1];
        for (let j = 1; j < n - 1; j++) {
            if (row[j] === 1) {
                let h = dp[j - 1];
                if (dp[j] < h) h = dp[j];
                if (dp[j + 1] < h) h = dp[j + 1];
                nextDp[j] = h + 1;
                ans += h;
            } else {
                nextDp[j] = 0;
            }
        }
        const tmp = dp;
        dp = nextDp;
        nextDp = tmp;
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
     * @param Integer[][] $grid
     * @return Integer
     */
    function countPyramids($grid) {
        $m = count($grid);
        $n = count($grid[0]);
        if ($m < 2 || $n < 3) {
            return 0;
        }

        $ans = 0;
        $dp = $grid[$m - 1];
        for ($i = $m - 2; $i >= 0; $i--) {
            $row = $grid[$i];
            $nextDp = array_fill(0, $n, 0);
            $nextDp[0] = $row[0];
            $nextDp[$n - 1] = $row[$n - 1];
            for ($j = 1; $j < $n - 1; $j++) {
                if ($row[$j] === 1) {
                    $h = $dp[$j - 1];
                    if ($dp[$j] < $h) {
                        $h = $dp[$j];
                    }
                    if ($dp[$j + 1] < $h) {
                        $h = $dp[$j + 1];
                    }
                    $nextDp[$j] = $h + 1;
                    $ans += $h;
                }
            }
            $dp = $nextDp;
        }

        $dp = $grid[0];
        for ($i = 1; $i < $m; $i++) {
            $row = $grid[$i];
            $nextDp = array_fill(0, $n, 0);
            $nextDp[0] = $row[0];
            $nextDp[$n - 1] = $row[$n - 1];
            for ($j = 1; $j < $n - 1; $j++) {
                if ($row[$j] === 1) {
                    $h = $dp[$j - 1];
                    if ($dp[$j] < $h) {
                        $h = $dp[$j];
                    }
                    if ($dp[$j + 1] < $h) {
                        $h = $dp[$j + 1];
                    }
                    $nextDp[$j] = $h + 1;
                    $ans += $h;
                }
            }
            $dp = $nextDp;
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
    func countPyramids(_ grid: [[Int]]) -> Int {
        let m = grid.count
        let n = grid[0].count
        if m < 2 || n < 3 {
            return 0
        }

        var ans = 0
        var dp = grid[m - 1]
        var nextDp = [Int](repeating: 0, count: n)

        for i in stride(from: m - 2, through: 0, by: -1) {
            let row = grid[i]
            nextDp[0] = row[0]
            nextDp[n - 1] = row[n - 1]
            for j in 1..<(n - 1) {
                if row[j] == 1 {
                    var h = dp[j - 1]
                    if dp[j] < h { h = dp[j] }
                    if dp[j + 1] < h { h = dp[j + 1] }
                    nextDp[j] = h + 1
                    ans += h
                } else {
                    nextDp[j] = 0
                }
            }
            swap(&dp, &nextDp)
        }

        dp = grid[0]
        for i in 1..<m {
            let row = grid[i]
            nextDp[0] = row[0]
            nextDp[n - 1] = row[n - 1]
            for j in 1..<(n - 1) {
                if row[j] == 1 {
                    var h = dp[j - 1]
                    if dp[j] < h { h = dp[j] }
                    if dp[j + 1] < h { h = dp[j + 1] }
                    nextDp[j] = h + 1
                    ans += h
                } else {
                    nextDp[j] = 0
                }
            }
            swap(&dp, &nextDp)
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
    fun countPyramids(grid: Array<IntArray>): Int {
        val m = grid.size
        val n = grid[0].size
        if (m < 2 || n < 3) {
            return 0
        }

        var ans = 0
        var dp = grid[m - 1].clone()
        var nextDp = IntArray(n)

        for (i in m - 2 downTo 0) {
            val row = grid[i]
            nextDp[0] = row[0]
            nextDp[n - 1] = row[n - 1]
            for (j in 1 until n - 1) {
                if (row[j] == 1) {
                    var h = dp[j - 1]
                    if (dp[j] < h) h = dp[j]
                    if (dp[j + 1] < h) h = dp[j + 1]
                    nextDp[j] = h + 1
                    ans += h
                } else {
                    nextDp[j] = 0
                }
            }
            val tmp = dp
            dp = nextDp
            nextDp = tmp
        }

        System.arraycopy(grid[0], 0, dp, 0, n)
        for (i in 1 until m) {
            val row = grid[i]
            nextDp[0] = row[0]
            nextDp[n - 1] = row[n - 1]
            for (j in 1 until n - 1) {
                if (row[j] == 1) {
                    var h = dp[j - 1]
                    if (dp[j] < h) h = dp[j]
                    if (dp[j + 1] < h) h = dp[j + 1]
                    nextDp[j] = h + 1
                    ans += h
                } else {
                    nextDp[j] = 0
                }
            }
            val tmp = dp
            dp = nextDp
            nextDp = tmp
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
class Solution {
  int countPyramids(List<List<int>> grid) {
    int m = grid.length;
    int n = grid[0].length;
    if (m < 2 || n < 3) {
      return 0;
    }

    int ans = 0;
    List<int> dp = List<int>.from(grid[m - 1]);
    List<int> nextDp = List<int>.filled(n, 0);

    for (int i = m - 2; i >= 0; i--) {
      List<int> row = grid[i];
      nextDp[0] = row[0];
      nextDp[n - 1] = row[n - 1];
      for (int j = 1; j < n - 1; j++) {
        if (row[j] == 1) {
          int h = dp[j - 1];
          if (dp[j] < h) {
            h = dp[j];
          }
          if (dp[j + 1] < h) {
            h = dp[j + 1];
          }
          nextDp[j] = h + 1;
          ans += h;
        } else {
          nextDp[j] = 0;
        }
      }
      List<int> temp = dp;
      dp = nextDp;
      nextDp = temp;
    }

    for (int j = 0; j < n; j++) {
      dp[j] = grid[0][j];
    }

    for (int i = 1; i < m; i++) {
      List<int> row = grid[i];
      nextDp[0] = row[0];
      nextDp[n - 1] = row[n - 1];
      for (int j = 1; j < n - 1; j++) {
        if (row[j] == 1) {
          int h = dp[j - 1];
          if (dp[j] < h) {
            h = dp[j];
          }
          if (dp[j + 1] < h) {
            h = dp[j + 1];
          }
          nextDp[j] = h + 1;
          ans += h;
        } else {
          nextDp[j] = 0;
        }
      }
      List<int> temp = dp;
      dp = nextDp;
      nextDp = temp;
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
func countPyramids(grid [][]int) int {
	m := len(grid)
	n := len(grid[0])
	if m < 2 || n < 3 {
		return 0
	}

	ans := 0
	dp := make([]int, n)
	nextDp := make([]int, n)
	copy(dp, grid[m-1])

	for i := m - 2; i >= 0; i-- {
		row := grid[i]
		nextDp[0] = row[0]
		nextDp[n-1] = row[n-1]
		for j := 1; j < n-1; j++ {
			if row[j] == 1 {
				h := dp[j-1]
				if dp[j] < h {
					h = dp[j]
				}
				if dp[j+1] < h {
					h = dp[j+1]
				}
				nextDp[j] = h + 1
				ans += h
			} else {
				nextDp[j] = 0
			}
		}
		dp, nextDp = nextDp, dp
	}

	copy(dp, grid[0])
	for i := 1; i < m; i++ {
		row := grid[i]
		nextDp[0] = row[0]
		nextDp[n-1] = row[n-1]
		for j := 1; j < n-1; j++ {
			if row[j] == 1 {
				h := dp[j-1]
				if dp[j] < h {
					h = dp[j]
				}
				if dp[j+1] < h {
					h = dp[j+1]
				}
				nextDp[j] = h + 1
				ans += h
			} else {
				nextDp[j] = 0
			}
		}
		dp, nextDp = nextDp, dp
	}

	return ans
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
  m = grid.length
  n = grid[0].length
  return 0 if m < 2 || n < 3

  ans = 0
  dp = grid[m - 1].dup
  next_dp = Array.new(n, 0)
  limit = n - 2

  i = m - 2
  while i >= 0
    row = grid[i]
    next_dp[0] = row[0]
    next_dp[n - 1] = row[n - 1]
    j = 1
    while j <= limit
      if row[j] == 1
        h = dp[j - 1]
        b = dp[j]
        c = dp[j + 1]
        h = b if b < h
        h = c if c < h
        next_dp[j] = h + 1
        ans += h
      else
        next_dp[j] = 0
      end
      j += 1
    end
    dp, next_dp = next_dp, dp
    i -= 1
  end

  dp = grid[0].dup
  i = 1
  while i < m
    row = grid[i]
    next_dp[0] = row[0]
    next_dp[n - 1] = row[n - 1]
    j = 1
    while j <= limit
      if row[j] == 1
        h = dp[j - 1]
        b = dp[j]
        c = dp[j + 1]
        h = b if b < h
        h = c if c < h
        next_dp[j] = h + 1
        ans += h
      else
        next_dp[j] = 0
      end
      j += 1
    end
    dp, next_dp = next_dp, dp
    i += 1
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
    def countPyramids(grid: Array[Array[Int]]): Int = {
        val m = grid.length
        val n = grid(0).length
        if (m < 2 || n < 3) {
            return 0
        }

        var ans = 0
        var dp = grid(m - 1).clone()
        var nextDp = new Array[Int](n)

        var i = m - 2
        while (i >= 0) {
            val row = grid(i)
            nextDp(0) = row(0)
            nextDp(n - 1) = row(n - 1)
            var j = 1
            while (j < n - 1) {
                if (row(j) == 1) {
                    var h = dp(j - 1)
                    if (dp(j) < h) h = dp(j)
                    if (dp(j + 1) < h) h = dp(j + 1)
                    nextDp(j) = h + 1
                    ans += h
                } else {
                    nextDp(j) = 0
                }
                j += 1
            }
            val temp = dp
            dp = nextDp
            nextDp = temp
            i -= 1
        }

        System.arraycopy(grid(0), 0, dp, 0, n)
        i = 1
        while (i < m) {
            val row = grid(i)
            nextDp(0) = row(0)
            nextDp(n - 1) = row(n - 1)
            var j = 1
            while (j < n - 1) {
                if (row(j) == 1) {
                    var h = dp(j - 1)
                    if (dp(j) < h) h = dp(j)
                    if (dp(j + 1) < h) h = dp(j + 1)
                    nextDp(j) = h + 1
                    ans += h
                } else {
                    nextDp(j) = 0
                }
                j += 1
            }
            val temp = dp
            dp = nextDp
            nextDp = temp
            i += 1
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
    pub fn count_pyramids(grid: Vec<Vec<i32>>) -> i32 {
        let m = grid.len();
        let n = grid[0].len();
        if m < 2 || n < 3 {
            return 0;
        }

        let mut ans = 0;
        let mut dp = grid[m - 1].clone();
        let mut next_dp = vec![0; n];

        for i in (0..m - 1).rev() {
            let row = &grid[i];
            next_dp[0] = row[0];
            next_dp[n - 1] = row[n - 1];
            for j in 1..n - 1 {
                if row[j] == 1 {
                    let h = dp[j - 1].min(dp[j]).min(dp[j + 1]);
                    next_dp[j] = h + 1;
                    ans += h;
                } else {
                    next_dp[j] = 0;
                }
            }
            std::mem::swap(&mut dp, &mut next_dp);
        }

        dp.copy_from_slice(&grid[0]);
        for i in 1..m {
            let row = &grid[i];
            next_dp[0] = row[0];
            next_dp[n - 1] = row[n - 1];
            for j in 1..n - 1 {
                if row[j] == 1 {
                    let h = dp[j - 1].min(dp[j]).min(dp[j + 1]);
                    next_dp[j] = h + 1;
                    ans += h;
                } else {
                    next_dp[j] = 0;
                }
            }
            std::mem::swap(&mut dp, &mut next_dp);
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
(define/contract (count-pyramids grid)
  (-> (listof (listof exact-integer?)) exact-integer?)
  (define (step-row row dp ans)
    (define first-val (car row))
    (let loop ([r (cdr row)]
               [d0 (car dp)]
               [d1 (cadr dp)]
               [d-rest (cddr dp)]
               [acc-dp (list first-val)]
               [acc-ans ans])
      (if (null? d-rest)
          (values (reverse (cons (car r) acc-dp)) acc-ans)
          (let ([d2 (car d-rest)]
                [cell (car r)])
            (if (= cell 1)
                (let ([h (min d0 d1 d2)])
                  (loop (cdr r) d1 d2 (cdr d-rest) (cons (+ h 1) acc-dp) (+ acc-ans h)))
                (loop (cdr r) d1 d2 (cdr d-rest) (cons 0 acc-dp) acc-ans))))))
  (define (solve rows)
    (let loop ([rest-rows (cdr rows)]
               [dp (car rows)]
               [ans 0])
      (if (null? rest-rows)
          ans
          (let-values ([(next-dp next-ans) (step-row (car rest-rows) dp ans)])
            (loop (cdr rest-rows) next-dp next-ans)))))
  (define m (length grid))
  (define n (length (car grid)))
  (if (or (< m 2) (< n 3))
      0
      (+ (solve grid) (solve (reverse grid)))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec count_pyramids(Grid :: [[integer()]]) -> integer().
count_pyramids(Grid) ->
  case Grid of
    [_] -> 0;
    [First | _] ->
      case First of
        [_] -> 0;
        [_, _] -> 0;
        _ -> solve_pass(Grid) + solve_pass(lists:reverse(Grid))
      end
  end.

solve_pass([FirstRow | RestRows]) ->
  solve_rows(RestRows, FirstRow, 0).

solve_rows([], _Dp, Ans) ->
  Ans;
solve_rows([[R0 | RRest] | RestRows], [D0, D1 | DRest], Ans) ->
  {NextDp, NextAns} = step_cols(RRest, D0, D1, DRest, [R0], Ans),
  solve_rows(RestRows, NextDp, NextAns).

step_cols([RLast], _D0, _D1, [], AccDp, Ans) ->
  {lists:reverse([RLast | AccDp]), Ans};
step_cols([Cell | RRest], D0, D1, [D2 | DRest], AccDp, Ans) ->
  case Cell of
    1 ->
      H = min(D0, min(D1, D2)),
      step_cols(RRest, D1, D2, DRest, [H + 1 | AccDp], Ans + H);
    0 ->
      step_cols(RRest, D1, D2, DRest, [0 | AccDp], Ans)
  end.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec count_pyramids(grid :: [[integer]]) :: integer
  def count_pyramids(grid) do
    case grid do
      [_] ->
        0

      [first | _] ->
        case first do
          [_] -> 0
          [_, _] -> 0
          _ -> solve_pass(grid) + solve_pass(Enum.reverse(grid))
        end
    end
  end

  defp solve_pass([first_row | rest_rows]) do
    solve_rows(rest_rows, first_row, 0)
  end

  defp solve_rows([], _dp, ans), do: ans

  defp solve_rows([[r0 | r_rest] | rest_rows], [d0, d1 | d_rest], ans) do
    {next_dp, next_ans} = step_cols(r_rest, d0, d1, d_rest, [r0], ans)
    solve_rows(rest_rows, next_dp, next_ans)
  end

  defp step_cols([r_last], _d0, _d1, [], acc_dp, ans) do
    {Enum.reverse([r_last | acc_dp]), ans}
  end

  defp step_cols([1 | r_rest], d0, d1, [d2 | d_rest], acc_dp, ans) do
    h = min(d0, min(d1, d2))
    step_cols(r_rest, d1, d2, d_rest, [h + 1 | acc_dp], ans + h)
  end

  defp step_cols([0 | r_rest], _d0, d1, [d2 | d_rest], acc_dp, ans) do
    step_cols(r_rest, d1, d2, d_rest, [0 | acc_dp], ans)
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(m * n), where m is the number of rows and n is the number of columns. We perform two constant-work passes over the entire m x n grid—one bottom-up pass for regular pyramids and one top-down pass for inverse pyramids—processing each cell in O(1) time.
- **Space Complexity:** O(n), where n is the number of columns. By processing the grid row by row and maintaining only the previous row's DP states in a 1D array of length n (along with a temporary variable or second row buffer of length n), we avoid allocating an O(m * n) 2D table.
