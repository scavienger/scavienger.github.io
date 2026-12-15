---
layout: post
title: "Find All Groups of Farmland"
date: 2026-12-15 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["Array", "Depth-First Search", "Breadth-First Search", "Matrix"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/find-all-groups-of-farmland/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    vector<vector<int>> findFarmland(vector<vector<int>>&\
        \ land) {\n        int m = land.size();\n        int n = land[0].size();\n \
        \       vector<vector<int>> result;\n\n        for (int i = 0; i < m; ++i) {\n\
        \            for (int j = 0; j < n; ++j) {\n                if (land[i][j] ==\
        \ 1) {\n                    if ((i == 0 || land[i - 1][j] == 0) && (j == 0 ||\
        \ land[i][j - 1] == 0)) {\n                        int r2 = i;\n           \
        \             int c2 = j;\n                        while (r2 + 1 < m && land[r2\
        \ + 1][j] == 1) {\n                            r2++;\n                     \
        \   }\n                        while (c2 + 1 < n && land[i][c2 + 1] == 1) {\n\
        \                            c2++;\n                        }\n            \
        \            result.push_back({i, j, r2, c2});\n                    }\n    \
        \            }\n            }\n        }\n\n        return result;\n    }\n\
        };"
      java: "class Solution {\n    public int[][] findFarmland(int[][] land) {\n   \
        \     int m = land.length;\n        int n = land[0].length;\n        List<int[]>\
        \ result = new ArrayList<>();\n\n        for (int i = 0; i < m; i++) {\n   \
        \         for (int j = 0; j < n; j++) {\n                if (land[i][j] == 1)\
        \ {\n                    if ((i == 0 || land[i - 1][j] == 0) && (j == 0 || land[i][j\
        \ - 1] == 0)) {\n                        int r2 = i;\n                     \
        \   int c2 = j;\n                        while (r2 + 1 < m && land[r2 + 1][j]\
        \ == 1) {\n                            r2++;\n                        }\n  \
        \                      while (c2 + 1 < n && land[i][c2 + 1] == 1) {\n      \
        \                      c2++;\n                        }\n                  \
        \      result.add(new int[]{i, j, r2, c2});\n                    }\n       \
        \         }\n            }\n        }\n\n        return result.toArray(new int[result.size()][]);\n\
        \    }\n}"
      python: "class Solution(object):\n    def findFarmland(self, land):\n        \"\
        \"\"\n        :type land: List[List[int]]\n        :rtype: List[List[int]]\n\
        \        \"\"\"\n        m = len(land)\n        n = len(land[0])\n        result\
        \ = []\n\n        for i in range(m):\n            for j in range(n):\n     \
        \           if land[i][j] == 1:\n                    if (i == 0 or land[i -\
        \ 1][j] == 0) and (j == 0 or land[i][j - 1] == 0):\n                       \
        \ r2, c2 = i, j\n                        while r2 + 1 < m and land[r2 + 1][j]\
        \ == 1:\n                            r2 += 1\n                        while\
        \ c2 + 1 < n and land[i][c2 + 1] == 1:\n                            c2 += 1\n\
        \                        result.append([i, j, r2, c2])\n\n        return result"
      python3: "class Solution:\n    def findFarmland(self, land: list[list[int]]) ->\
        \ list[list[int]]:\n        m = len(land)\n        n = len(land[0])\n      \
        \  result = []\n\n        for i in range(m):\n            for j in range(n):\n\
        \                if land[i][j] == 1:\n                    if (i == 0 or land[i\
        \ - 1][j] == 0) and (j == 0 or land[i][j - 1] == 0):\n                     \
        \   r2, c2 = i, j\n                        while r2 + 1 < m and land[r2 + 1][j]\
        \ == 1:\n                            r2 += 1\n                        while\
        \ c2 + 1 < n and land[i][c2 + 1] == 1:\n                            c2 += 1\n\
        \                        result.append([i, j, r2, c2])\n\n        return result"
      c: "/**\n * Return an array of arrays of size *returnSize.\n * The sizes of the\
        \ arrays are returned as *returnColumnSizes array.\n * Note: Both returned array\
        \ and *columnSizes array must be malloced, assume caller calls free().\n */\n\
        int** findFarmland(int** land, int landSize, int* landColSize, int* returnSize,\
        \ int** returnColumnSizes) {\n    int capacity = 16;\n    int count = 0;\n \
        \   int** result = (int**)malloc(capacity * sizeof(int*));\n\n    for (int i\
        \ = 0; i < landSize; ++i) {\n        for (int j = 0; j < landColSize[i]; ++j)\
        \ {\n            if (land[i][j] == 1) {\n                if ((i == 0 || land[i\
        \ - 1][j] == 0) && (j == 0 || land[i][j - 1] == 0)) {\n                    int\
        \ r2 = i;\n                    int c2 = j;\n                    while (r2 +\
        \ 1 < landSize && land[r2 + 1][j] == 1) {\n                        r2++;\n \
        \                   }\n                    while (c2 + 1 < landColSize[i] &&\
        \ land[i][c2 + 1] == 1) {\n                        c2++;\n                 \
        \   }\n\n                    if (count >= capacity) {\n                    \
        \    capacity *= 2;\n                        result = (int**)realloc(result,\
        \ capacity * sizeof(int*));\n                    }\n                    result[count]\
        \ = (int*)malloc(4 * sizeof(int));\n                    result[count][0] = i;\n\
        \                    result[count][1] = j;\n                    result[count][2]\
        \ = r2;\n                    result[count][3] = c2;\n                    count++;\n\
        \                }\n            }\n        }\n    }\n\n    *returnSize = count;\n\
        \    *returnColumnSizes = (int*)malloc(count * sizeof(int));\n    for (int i\
        \ = 0; i < count; ++i) {\n        (*returnColumnSizes)[i] = 4;\n    }\n\n  \
        \  return result;\n}"
      csharp: "using System.Collections.Generic;\n\npublic class Solution {\n    public\
        \ int[][] FindFarmland(int[][] land) {\n        int m = land.Length;\n     \
        \   int n = land[0].Length;\n        List<int[]> result = new List<int[]>();\n\
        \n        for (int i = 0; i < m; i++) {\n            for (int j = 0; j < n;\
        \ j++) {\n                if (land[i][j] == 1) {\n                    if ((i\
        \ == 0 || land[i - 1][j] == 0) && (j == 0 || land[i][j - 1] == 0)) {\n     \
        \                   int r2 = i;\n                        int c2 = j;\n     \
        \                   while (r2 + 1 < m && land[r2 + 1][j] == 1) {\n         \
        \                   r2++;\n                        }\n                     \
        \   while (c2 + 1 < n && land[i][c2 + 1] == 1) {\n                         \
        \   c2++;\n                        }\n                        result.Add(new\
        \ int[] { i, j, r2, c2 });\n                    }\n                }\n     \
        \       }\n        }\n\n        return result.ToArray();\n    }\n}"
      javascript: "/**\n * @param {number[][]} land\n * @return {number[][]}\n */\n\
        var findFarmland = function(land) {\n    const m = land.length;\n    const n\
        \ = land[0].length;\n    const result = [];\n\n    for (let i = 0; i < m; i++)\
        \ {\n        for (let j = 0; j < n; j++) {\n            if (land[i][j] === 1)\
        \ {\n                if ((i === 0 || land[i - 1][j] === 0) && (j === 0 || land[i][j\
        \ - 1] === 0)) {\n                    let r2 = i;\n                    let c2\
        \ = j;\n                    while (r2 + 1 < m && land[r2 + 1][j] === 1) {\n\
        \                        r2++;\n                    }\n                    while\
        \ (c2 + 1 < n && land[i][c2 + 1] === 1) {\n                        c2++;\n \
        \                   }\n                    result.push([i, j, r2, c2]);\n  \
        \              }\n            }\n        }\n    }\n\n    return result;\n};"
      typescript: "function findFarmland(land: number[][]): number[][] {\n    const\
        \ m = land.length;\n    const n = land[0].length;\n    const result: number[][]\
        \ = [];\n\n    for (let i = 0; i < m; i++) {\n        for (let j = 0; j < n;\
        \ j++) {\n            if (land[i][j] === 1) {\n                if ((i === 0\
        \ || land[i - 1][j] === 0) && (j === 0 || land[i][j - 1] === 0)) {\n       \
        \             let r2 = i;\n                    let c2 = j;\n               \
        \     while (r2 + 1 < m && land[r2 + 1][j] === 1) {\n                      \
        \  r2++;\n                    }\n                    while (c2 + 1 < n && land[i][c2\
        \ + 1] === 1) {\n                        c2++;\n                    }\n    \
        \                result.push([i, j, r2, c2]);\n                }\n         \
        \   }\n        }\n    }\n\n    return result;\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer[][] $land\n     * @return\
        \ Integer[][]\n     */\n    function findFarmland($land) {\n        $m = count($land);\n\
        \        $n = count($land[0]);\n        $result = [];\n\n        for ($i = 0;\
        \ $i < $m; $i++) {\n            for ($j = 0; $j < $n; $j++) {\n            \
        \    if ($land[$i][$j] == 1) {\n                    if (($i == 0 || $land[$i\
        \ - 1][$j] == 0) && ($j == 0 || $land[$i][$j - 1] == 0)) {\n               \
        \         $r2 = $i;\n                        $c2 = $j;\n                   \
        \     while ($r2 + 1 < $m && $land[$r2 + 1][$j] == 1) {\n                  \
        \          $r2++;\n                        }\n                        while\
        \ ($c2 + 1 < $n && $land[$i][$c2 + 1] == 1) {\n                            $c2++;\n\
        \                        }\n                        $result[] = [$i, $j, $r2,\
        \ $c2];\n                    }\n                }\n            }\n        }\n\
        \n        return $result;\n    }\n}"
      swift: "class Solution {\n    func findFarmland(_ land: [[Int]]) -> [[Int]] {\n\
        \        let m = land.count\n        let n = land[0].count\n        var result\
        \ = [[Int]]()\n\n        for i in 0..<m {\n            for j in 0..<n {\n  \
        \              if land[i][j] == 1 {\n                    if (i == 0 || land[i\
        \ - 1][j] == 0) && (j == 0 || land[i][j - 1] == 0) {\n                     \
        \   var r2 = i\n                        var c2 = j\n                       \
        \ while r2 + 1 < m && land[r2 + 1][j] == 1 {\n                            r2\
        \ += 1\n                        }\n                        while c2 + 1 < n\
        \ && land[i][c2 + 1] == 1 {\n                            c2 += 1\n         \
        \               }\n                        result.append([i, j, r2, c2])\n \
        \                   }\n                }\n            }\n        }\n\n     \
        \   return result\n    }\n}"
      kotlin: "class Solution {\n    fun findFarmland(land: Array<IntArray>): Array<IntArray>\
        \ {\n        val m = land.size\n        val n = land[0].size\n        val result\
        \ = mutableListOf<IntArray>()\n\n        for (i in 0 until m) {\n          \
        \  for (j in 0 until n) {\n                if (land[i][j] == 1) {\n        \
        \            if ((i == 0 || land[i - 1][j] == 0) && (j == 0 || land[i][j - 1]\
        \ == 0)) {\n                        var r2 = i\n                        var\
        \ c2 = j\n                        while (r2 + 1 < m && land[r2 + 1][j] == 1)\
        \ {\n                            r2++\n                        }\n         \
        \               while (c2 + 1 < n && land[i][c2 + 1] == 1) {\n             \
        \               c2++\n                        }\n                        result.add(intArrayOf(i,\
        \ j, r2, c2))\n                    }\n                }\n            }\n   \
        \     }\n\n        return result.toTypedArray()\n    }\n}"
      dart: "class Solution {\n  List<List<int>> findFarmland(List<List<int>> land)\
        \ {\n    int m = land.length;\n    int n = land[0].length;\n    List<List<int>>\
        \ result = [];\n\n    for (int i = 0; i < m; i++) {\n      for (int j = 0; j\
        \ < n; j++) {\n        if (land[i][j] == 1) {\n          if ((i == 0 || land[i\
        \ - 1][j] == 0) && (j == 0 || land[i][j - 1] == 0)) {\n            int r2 =\
        \ i;\n            int c2 = j;\n            while (r2 + 1 < m && land[r2 + 1][j]\
        \ == 1) {\n              r2++;\n            }\n            while (c2 + 1 < n\
        \ && land[i][c2 + 1] == 1) {\n              c2++;\n            }\n         \
        \   result.add([i, j, r2, c2]);\n          }\n        }\n      }\n    }\n\n\
        \    return result;\n  }\n}"
      go: "func findFarmland(land [][]int) [][]int {\n    m := len(land)\n    n := len(land[0])\n\
        \    result := make([][]int, 0)\n\n    for i := 0; i < m; i++ {\n        for\
        \ j := 0; j < n; j++ {\n            if land[i][j] == 1 {\n                if\
        \ (i == 0 || land[i-1][j] == 0) && (j == 0 || land[i][j-1] == 0) {\n       \
        \             r2, c2 := i, j\n                    for r2+1 < m && land[r2+1][j]\
        \ == 1 {\n                        r2++\n                    }\n            \
        \        for c2+1 < n && land[i][c2+1] == 1 {\n                        c2++\n\
        \                    }\n                    result = append(result, []int{i,\
        \ j, r2, c2})\n                }\n            }\n        }\n    }\n\n    return\
        \ result\n}"
      ruby: "# @param {Integer[][]} land\n# @return {Integer[][]}\ndef find_farmland(land)\n\
        \    m = land.length\n    n = land[0].length\n    result = []\n\n    (0...m).each\
        \ do |i|\n        (0...n).each do |j|\n            if land[i][j] == 1\n    \
        \            if (i == 0 || land[i - 1][j] == 0) && (j == 0 || land[i][j - 1]\
        \ == 0)\n                    r2 = i\n                    c2 = j\n          \
        \          while r2 + 1 < m && land[r2 + 1][j] == 1\n                      \
        \  r2 += 1\n                    end\n                    while c2 + 1 < n &&\
        \ land[i][c2 + 1] == 1\n                        c2 += 1\n                  \
        \  end\n                    result << [i, j, r2, c2]\n                end\n\
        \            end\n        end\n    end\n\n    result\nend"
      scala: "object Solution {\n    def findFarmland(land: Array[Array[Int]]): Array[Array[Int]]\
        \ = {\n        val m = land.length\n        val n = land(0).length\n       \
        \ val result = scala.collection.mutable.ArrayBuffer[Array[Int]]()\n\n      \
        \  for (i <- 0 until m) {\n            for (j <- 0 until n) {\n            \
        \    if (land(i)(j) == 1) {\n                    if ((i == 0 || land(i - 1)(j)\
        \ == 0) && (j == 0 || land(i)(j - 1) == 0)) {\n                        var r2\
        \ = i\n                        var c2 = j\n                        while (r2\
        \ + 1 < m && land(r2 + 1)(j) == 1) {\n                            r2 += 1\n\
        \                        }\n                        while (c2 + 1 < n && land(i)(c2\
        \ + 1) == 1) {\n                            c2 += 1\n                      \
        \  }\n                        result += Array(i, j, r2, c2)\n              \
        \      }\n                }\n            }\n        }\n\n        result.toArray\n\
        \    }\n}"
      rust: "impl Solution {\n    pub fn find_farmland(land: Vec<Vec<i32>>) -> Vec<Vec<i32>>\
        \ {\n        let m = land.len();\n        let n = land[0].len();\n        let\
        \ mut result = Vec::new();\n\n        for i in 0..m {\n            for j in\
        \ 0..n {\n                if land[i][j] == 1 {\n                    if (i ==\
        \ 0 || land[i - 1][j] == 0) && (j == 0 || land[i][j - 1] == 0) {\n         \
        \               let mut r2 = i;\n                        let mut c2 = j;\n \
        \                       while r2 + 1 < m && land[r2 + 1][j] == 1 {\n       \
        \                     r2 += 1;\n                        }\n                \
        \        while c2 + 1 < n && land[i][c2 + 1] == 1 {\n                      \
        \      c2 += 1;\n                        }\n                        result.push(vec![i\
        \ as i32, j as i32, r2 as i32, c2 as i32]);\n                    }\n       \
        \         }\n            }\n        }\n\n        result\n    }\n}"
      racket: "(define/contract (find-farmland land)\n  (-> (listof (listof exact-integer?))\
        \ (listof (listof exact-integer?)))\n  (let* ([m (length land)]\n         [n\
        \ (length (car land))]\n         [rows (list->vector (map list->vector land))])\n\
        \    (let loop-i ([i 0] [acc '()])\n      (if (= i m)\n          (reverse acc)\n\
        \          (let loop-j ([j 0] [acc-j acc])\n            (if (= j n)\n      \
        \          (loop-i (+ i 1) acc-j)\n                (let ([val (vector-ref (vector-ref\
        \ rows i) j)])\n                  (if (and (= val 1)\n                     \
        \      (or (= i 0) (= (vector-ref (vector-ref rows (- i 1)) j) 0))\n       \
        \                    (or (= j 0) (= (vector-ref (vector-ref rows i) (- j 1))\
        \ 0)))\n                      (let* ([r2 (let loop-r ([curr-i i])\n        \
        \                           (if (and (< (+ curr-i 1) m)\n                  \
        \                          (= (vector-ref (vector-ref rows (+ curr-i 1)) j)\
        \ 1))\n                                       (loop-r (+ curr-i 1))\n      \
        \                                 curr-i))]\n                             [c2\
        \ (let loop-c ([curr-j j])\n                                   (if (and (< (+\
        \ curr-j 1) n)\n                                            (= (vector-ref (vector-ref\
        \ rows i) (+ curr-j 1)) 1))\n                                       (loop-c\
        \ (+ curr-j 1))\n                                       curr-j))])\n       \
        \                 (loop-j (+ j 1) (cons (list i j r2 c2) acc-j)))\n        \
        \              (loop-j (+ j 1) acc-j)))))))))"
      erlang: "-spec find_farmland(Land :: [[integer()]]) -> [[integer()]].\nfind_farmland(Land)\
        \ ->\n    M = length(Land),\n    N = length(hd(Land)),\n    LandTuple = list_to_tuple([list_to_tuple(Row)\
        \ || Row <- Land]),\n    find_farmland_recursive(LandTuple, M, N, 0, 0, []).\n\
        \nfind_farmland_recursive(LandTuple, M, N, I, J, Acc) when I == M ->\n    lists:reverse(Acc);\n\
        find_farmland_recursive(LandTuple, M, N, I, J, Acc) when J == N ->\n    find_farmland_recursive(LandTuple,\
        \ M, N, I + 1, 0, Acc);\nfind_farmland_recursive(LandTuple, M, N, I, J, Acc)\
        \ ->\n    Row = element(I + 1, LandTuple),\n    Val = element(J + 1, Row),\n\
        \    TopLeft = (I == 0 orelse element(J + 1, element(I, LandTuple)) == 0) andalso\n\
        \              (J == 0 orelse element(J, Row) == 0),\n    NewAcc = case {Val,\
        \ TopLeft} of\n        {1, true} ->\n            R2 = find_r_bottom(LandTuple,\
        \ M, I, J),\n            C2 = find_c_right(LandTuple, N, I, J),\n          \
        \  [[I, J, R2, C2] | Acc];\n        _ -> Acc\n    end,\n    find_farmland_recursive(LandTuple,\
        \ M, N, I, J + 1, NewAcc).\n\nfind_r_bottom(LandTuple, M, I, J) ->\n    case\
        \ I + 1 < M andalso element(J + 1, element(I + 2, LandTuple)) == 1 of\n    \
        \    true -> find_r_bottom(LandTuple, M, I + 1, J);\n        false -> I\n  \
        \  end.\n\nfind_c_right(LandTuple, N, I, J) ->\n    case J + 1 < N andalso element(J\
        \ + 2, element(I + 1, LandTuple)) == 1 of\n        true -> find_c_right(LandTuple,\
        \ N, I, J + 1);\n        false -> J\n    end."
      elixir: "defmodule Solution do\n  @spec find_farmland(land :: [[integer]]) ::\
        \ [[integer]]\n  def find_farmland(land) do\n    m = length(land)\n    n = length(hd(land))\n\
        \n    land_map = for {row, r} <- Enum.with_index(land),\n                  \
        \ {val, c} <- Enum.with_index(row),\n                   into: %{}, do: {{r,\
        \ c}, val}\n\n    for r <- 0..(m - 1),\n        c <- 0..(n - 1),\n        land_map[{r,\
        \ c}] == 1,\n        (r == 0 or land_map[{r - 1, c}] == 0),\n        (c == 0\
        \ or land_map[{r, c - 1}] == 0) do\n\n      r2 = find_r_bottom(land_map, m,\
        \ r, c)\n      c2 = find_c_right(land_map, n, r, c)\n      [r, c, r2, c2]\n\
        \    end\n  end\n\n  defp find_r_bottom(land_map, m, r, c) do\n    if r + 1\
        \ < m and land_map[{r + 1, c}] == 1 do\n      find_r_bottom(land_map, m, r +\
        \ 1, c)\n    else\n      r\n    end\n  end\n\n  defp find_c_right(land_map,\
        \ n, r, c) do\n    if c + 1 < n and land_map[{r, c + 1}] == 1 do\n      find_c_right(land_map,\
        \ n, r, c + 1)\n    else\n      c\n    end\n  end\nend"
    approach: 'Since each group of farmland is guaranteed to be rectangular and no two
      groups are four-directionally adjacent, the top-left corner of each group can
      be uniquely identified. A cell at row r and column c is the top-left corner of
      a farmland group if and only if land[r][c] is 1, there is no farmland directly
      above it (r == 0 or land[r - 1][c] == 0), and there is no farmland directly to
      its left (c == 0 or land[r][c - 1] == 0). Any other cell in the same rectangle
      will have farmland either above it or to its left, preventing it from being misidentified
      as a starting corner.


      Once a top-left corner (r1, c1) is discovered, the bottom-right corner (r2, c2)
      can be determined directly by expanding along the farmland''s boundaries. We can
      advance r2 downward as long as the cell below remains 1, and advance c2 to the
      right as long as the cell to the right remains 1. Because the farmland is guaranteed
      to be a solid rectangle, the resulting coordinates [r1, c1, r2, c2] completely
      specify the group, allowing us to find all farmlands in a single pass without
      modifying the input array or using recursion.'
    time_complexity: O(m * n), where m and n are the dimensions of the land matrix.
      We examine each cell once to check if it is a top-left corner, and tracing the
      boundaries of each farmland rectangle visits only the outer edges of each group
      at most once.
    space_complexity: O(1) auxiliary space, as the algorithm does not use extra data
      structures or recursion, and only stores the coordinates for the result list.
    elapsed_time: 555.1055364608765
    model: gemini-3-flash-preview
    generated_at: 2026-12-15 17:59:26 UTC
---

## Problem #1992: Find All Groups of Farmland

**Difficulty:** Medium

**Topics:** Array, Depth-First Search, Breadth-First Search, Matrix

## Problem Description

<p>You are given a <strong>0-indexed</strong> <code>m x n</code> binary matrix <code>land</code> where a <code>0</code> represents a hectare of forested land and a <code>1</code> represents a hectare of farmland.</p>

<p>To keep the land organized, there are designated rectangular areas of hectares that consist <strong>entirely</strong> of farmland. These rectangular areas are called <strong>groups</strong>. No two groups are adjacent, meaning farmland in one group is <strong>not</strong> four-directionally adjacent to another farmland in a different group.</p>

<p><code>land</code> can be represented by a coordinate system where the top left corner of <code>land</code> is <code>(0, 0)</code> and the bottom right corner of <code>land</code> is <code>(m-1, n-1)</code>. Find the coordinates of the top left and bottom right corner of each <strong>group</strong> of farmland. A <strong>group</strong> of farmland with a top left corner at <code>(r<sub>1</sub>, c<sub>1</sub>)</code> and a bottom right corner at <code>(r<sub>2</sub>, c<sub>2</sub>)</code> is represented by the 4-length array <code>[r<sub>1</sub>, c<sub>1</sub>, r<sub>2</sub>, c<sub>2</sub>].</code></p>

<p>Return <em>a 2D array containing the 4-length arrays described above for each <strong>group</strong> of farmland in </em><code>land</code><em>. If there are no groups of farmland, return an empty array. You may return the answer in <strong>any order</strong></em>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/07/27/screenshot-2021-07-27-at-12-23-15-copy-of-diagram-drawio-diagrams-net.png" style="width: 300px; height: 300px;" />
<pre>
<strong>Input:</strong> land = [[1,0,0],[0,1,1],[0,1,1]]
<strong>Output:</strong> [[0,0,0,0],[1,1,2,2]]
<strong>Explanation:</strong>
The first group has a top left corner at land[0][0] and a bottom right corner at land[0][0].
The second group has a top left corner at land[1][1] and a bottom right corner at land[2][2].
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/07/27/screenshot-2021-07-27-at-12-30-26-copy-of-diagram-drawio-diagrams-net.png" style="width: 200px; height: 200px;" />
<pre>
<strong>Input:</strong> land = [[1,1],[1,1]]
<strong>Output:</strong> [[0,0,1,1]]
<strong>Explanation:</strong>
The first group has a top left corner at land[0][0] and a bottom right corner at land[1][1].
</pre>

<p><strong class="example">Example 3:</strong></p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/07/27/screenshot-2021-07-27-at-12-32-24-copy-of-diagram-drawio-diagrams-net.png" style="width: 100px; height: 100px;" />
<pre>
<strong>Input:</strong> land = [[0]]
<strong>Output:</strong> []
<strong>Explanation:</strong>
There are no groups of farmland.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>m == land.length</code></li>
	<li><code>n == land[i].length</code></li>
	<li><code>1 &lt;= m, n &lt;= 300</code></li>
	<li><code>land</code> consists of only <code>0</code>&#39;s and <code>1</code>&#39;s.</li>
	<li>Groups of farmland are <strong>rectangular</strong> in shape.</li>
</ul>


## Hints

1. Since every group of farmland is rectangular, the top left corner of each group will have the smallest x-coordinate and y-coordinate of any farmland in the group.

2. Similarly, the bottom right corner of each group will have the largest x-coordinate and y-coordinate of any farmland in the group.

3. Use DFS to traverse through different groups of farmlands and keep track of the smallest and largest x-coordinate and y-coordinates you have seen in each group.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

Since each group of farmland is guaranteed to be rectangular and no two groups are four-directionally adjacent, the top-left corner of each group can be uniquely identified. A cell at row r and column c is the top-left corner of a farmland group if and only if land[r][c] is 1, there is no farmland directly above it (r == 0 or land[r - 1][c] == 0), and there is no farmland directly to its left (c == 0 or land[r][c - 1] == 0). Any other cell in the same rectangle will have farmland either above it or to its left, preventing it from being misidentified as a starting corner.

Once a top-left corner (r1, c1) is discovered, the bottom-right corner (r2, c2) can be determined directly by expanding along the farmland's boundaries. We can advance r2 downward as long as the cell below remains 1, and advance c2 to the right as long as the cell to the right remains 1. Because the farmland is guaranteed to be a solid rectangle, the resulting coordinates [r1, c1, r2, c2] completely specify the group, allowing us to find all farmlands in a single pass without modifying the input array or using recursion.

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
    vector<vector<int>> findFarmland(vector<vector<int>>& land) {
        int m = land.size();
        int n = land[0].size();
        vector<vector<int>> result;

        for (int i = 0; i < m; ++i) {
            for (int j = 0; j < n; ++j) {
                if (land[i][j] == 1) {
                    if ((i == 0 || land[i - 1][j] == 0) && (j == 0 || land[i][j - 1] == 0)) {
                        int r2 = i;
                        int c2 = j;
                        while (r2 + 1 < m && land[r2 + 1][j] == 1) {
                            r2++;
                        }
                        while (c2 + 1 < n && land[i][c2 + 1] == 1) {
                            c2++;
                        }
                        result.push_back({i, j, r2, c2});
                    }
                }
            }
        }

        return result;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public int[][] findFarmland(int[][] land) {
        int m = land.length;
        int n = land[0].length;
        List<int[]> result = new ArrayList<>();

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (land[i][j] == 1) {
                    if ((i == 0 || land[i - 1][j] == 0) && (j == 0 || land[i][j - 1] == 0)) {
                        int r2 = i;
                        int c2 = j;
                        while (r2 + 1 < m && land[r2 + 1][j] == 1) {
                            r2++;
                        }
                        while (c2 + 1 < n && land[i][c2 + 1] == 1) {
                            c2++;
                        }
                        result.add(new int[]{i, j, r2, c2});
                    }
                }
            }
        }

        return result.toArray(new int[result.size()][]);
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def findFarmland(self, land):
        """
        :type land: List[List[int]]
        :rtype: List[List[int]]
        """
        m = len(land)
        n = len(land[0])
        result = []

        for i in range(m):
            for j in range(n):
                if land[i][j] == 1:
                    if (i == 0 or land[i - 1][j] == 0) and (j == 0 or land[i][j - 1] == 0):
                        r2, c2 = i, j
                        while r2 + 1 < m and land[r2 + 1][j] == 1:
                            r2 += 1
                        while c2 + 1 < n and land[i][c2 + 1] == 1:
                            c2 += 1
                        result.append([i, j, r2, c2])

        return result
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m = len(land)
        n = len(land[0])
        result = []

        for i in range(m):
            for j in range(n):
                if land[i][j] == 1:
                    if (i == 0 or land[i - 1][j] == 0) and (j == 0 or land[i][j - 1] == 0):
                        r2, c2 = i, j
                        while r2 + 1 < m and land[r2 + 1][j] == 1:
                            r2 += 1
                        while c2 + 1 < n and land[i][c2 + 1] == 1:
                            c2 += 1
                        result.append([i, j, r2, c2])

        return result
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
/**
 * Return an array of arrays of size *returnSize.
 * The sizes of the arrays are returned as *returnColumnSizes array.
 * Note: Both returned array and *columnSizes array must be malloced, assume caller calls free().
 */
int** findFarmland(int** land, int landSize, int* landColSize, int* returnSize, int** returnColumnSizes) {
    int capacity = 16;
    int count = 0;
    int** result = (int**)malloc(capacity * sizeof(int*));

    for (int i = 0; i < landSize; ++i) {
        for (int j = 0; j < landColSize[i]; ++j) {
            if (land[i][j] == 1) {
                if ((i == 0 || land[i - 1][j] == 0) && (j == 0 || land[i][j - 1] == 0)) {
                    int r2 = i;
                    int c2 = j;
                    while (r2 + 1 < landSize && land[r2 + 1][j] == 1) {
                        r2++;
                    }
                    while (c2 + 1 < landColSize[i] && land[i][c2 + 1] == 1) {
                        c2++;
                    }

                    if (count >= capacity) {
                        capacity *= 2;
                        result = (int**)realloc(result, capacity * sizeof(int*));
                    }
                    result[count] = (int*)malloc(4 * sizeof(int));
                    result[count][0] = i;
                    result[count][1] = j;
                    result[count][2] = r2;
                    result[count][3] = c2;
                    count++;
                }
            }
        }
    }

    *returnSize = count;
    *returnColumnSizes = (int*)malloc(count * sizeof(int));
    for (int i = 0; i < count; ++i) {
        (*returnColumnSizes)[i] = 4;
    }

    return result;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
using System.Collections.Generic;

public class Solution {
    public int[][] FindFarmland(int[][] land) {
        int m = land.Length;
        int n = land[0].Length;
        List<int[]> result = new List<int[]>();

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (land[i][j] == 1) {
                    if ((i == 0 || land[i - 1][j] == 0) && (j == 0 || land[i][j - 1] == 0)) {
                        int r2 = i;
                        int c2 = j;
                        while (r2 + 1 < m && land[r2 + 1][j] == 1) {
                            r2++;
                        }
                        while (c2 + 1 < n && land[i][c2 + 1] == 1) {
                            c2++;
                        }
                        result.Add(new int[] { i, j, r2, c2 });
                    }
                }
            }
        }

        return result.ToArray();
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
/**
 * @param {number[][]} land
 * @return {number[][]}
 */
var findFarmland = function(land) {
    const m = land.length;
    const n = land[0].length;
    const result = [];

    for (let i = 0; i < m; i++) {
        for (let j = 0; j < n; j++) {
            if (land[i][j] === 1) {
                if ((i === 0 || land[i - 1][j] === 0) && (j === 0 || land[i][j - 1] === 0)) {
                    let r2 = i;
                    let c2 = j;
                    while (r2 + 1 < m && land[r2 + 1][j] === 1) {
                        r2++;
                    }
                    while (c2 + 1 < n && land[i][c2 + 1] === 1) {
                        c2++;
                    }
                    result.push([i, j, r2, c2]);
                }
            }
        }
    }

    return result;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function findFarmland(land: number[][]): number[][] {
    const m = land.length;
    const n = land[0].length;
    const result: number[][] = [];

    for (let i = 0; i < m; i++) {
        for (let j = 0; j < n; j++) {
            if (land[i][j] === 1) {
                if ((i === 0 || land[i - 1][j] === 0) && (j === 0 || land[i][j - 1] === 0)) {
                    let r2 = i;
                    let c2 = j;
                    while (r2 + 1 < m && land[r2 + 1][j] === 1) {
                        r2++;
                    }
                    while (c2 + 1 < n && land[i][c2 + 1] === 1) {
                        c2++;
                    }
                    result.push([i, j, r2, c2]);
                }
            }
        }
    }

    return result;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
class Solution {

    /**
     * @param Integer[][] $land
     * @return Integer[][]
     */
    function findFarmland($land) {
        $m = count($land);
        $n = count($land[0]);
        $result = [];

        for ($i = 0; $i < $m; $i++) {
            for ($j = 0; $j < $n; $j++) {
                if ($land[$i][$j] == 1) {
                    if (($i == 0 || $land[$i - 1][$j] == 0) && ($j == 0 || $land[$i][$j - 1] == 0)) {
                        $r2 = $i;
                        $c2 = $j;
                        while ($r2 + 1 < $m && $land[$r2 + 1][$j] == 1) {
                            $r2++;
                        }
                        while ($c2 + 1 < $n && $land[$i][$c2 + 1] == 1) {
                            $c2++;
                        }
                        $result[] = [$i, $j, $r2, $c2];
                    }
                }
            }
        }

        return $result;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func findFarmland(_ land: [[Int]]) -> [[Int]] {
        let m = land.count
        let n = land[0].count
        var result = [[Int]]()

        for i in 0..<m {
            for j in 0..<n {
                if land[i][j] == 1 {
                    if (i == 0 || land[i - 1][j] == 0) && (j == 0 || land[i][j - 1] == 0) {
                        var r2 = i
                        var c2 = j
                        while r2 + 1 < m && land[r2 + 1][j] == 1 {
                            r2 += 1
                        }
                        while c2 + 1 < n && land[i][c2 + 1] == 1 {
                            c2 += 1
                        }
                        result.append([i, j, r2, c2])
                    }
                }
            }
        }

        return result
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun findFarmland(land: Array<IntArray>): Array<IntArray> {
        val m = land.size
        val n = land[0].size
        val result = mutableListOf<IntArray>()

        for (i in 0 until m) {
            for (j in 0 until n) {
                if (land[i][j] == 1) {
                    if ((i == 0 || land[i - 1][j] == 0) && (j == 0 || land[i][j - 1] == 0)) {
                        var r2 = i
                        var c2 = j
                        while (r2 + 1 < m && land[r2 + 1][j] == 1) {
                            r2++
                        }
                        while (c2 + 1 < n && land[i][c2 + 1] == 1) {
                            c2++
                        }
                        result.add(intArrayOf(i, j, r2, c2))
                    }
                }
            }
        }

        return result.toTypedArray()
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  List<List<int>> findFarmland(List<List<int>> land) {
    int m = land.length;
    int n = land[0].length;
    List<List<int>> result = [];

    for (int i = 0; i < m; i++) {
      for (int j = 0; j < n; j++) {
        if (land[i][j] == 1) {
          if ((i == 0 || land[i - 1][j] == 0) && (j == 0 || land[i][j - 1] == 0)) {
            int r2 = i;
            int c2 = j;
            while (r2 + 1 < m && land[r2 + 1][j] == 1) {
              r2++;
            }
            while (c2 + 1 < n && land[i][c2 + 1] == 1) {
              c2++;
            }
            result.add([i, j, r2, c2]);
          }
        }
      }
    }

    return result;
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func findFarmland(land [][]int) [][]int {
    m := len(land)
    n := len(land[0])
    result := make([][]int, 0)

    for i := 0; i < m; i++ {
        for j := 0; j < n; j++ {
            if land[i][j] == 1 {
                if (i == 0 || land[i-1][j] == 0) && (j == 0 || land[i][j-1] == 0) {
                    r2, c2 := i, j
                    for r2+1 < m && land[r2+1][j] == 1 {
                        r2++
                    }
                    for c2+1 < n && land[i][c2+1] == 1 {
                        c2++
                    }
                    result = append(result, []int{i, j, r2, c2})
                }
            }
        }
    }

    return result
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer[][]} land
# @return {Integer[][]}
def find_farmland(land)
    m = land.length
    n = land[0].length
    result = []

    (0...m).each do |i|
        (0...n).each do |j|
            if land[i][j] == 1
                if (i == 0 || land[i - 1][j] == 0) && (j == 0 || land[i][j - 1] == 0)
                    r2 = i
                    c2 = j
                    while r2 + 1 < m && land[r2 + 1][j] == 1
                        r2 += 1
                    end
                    while c2 + 1 < n && land[i][c2 + 1] == 1
                        c2 += 1
                    end
                    result << [i, j, r2, c2]
                end
            end
        end
    end

    result
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def findFarmland(land: Array[Array[Int]]): Array[Array[Int]] = {
        val m = land.length
        val n = land(0).length
        val result = scala.collection.mutable.ArrayBuffer[Array[Int]]()

        for (i <- 0 until m) {
            for (j <- 0 until n) {
                if (land(i)(j) == 1) {
                    if ((i == 0 || land(i - 1)(j) == 0) && (j == 0 || land(i)(j - 1) == 0)) {
                        var r2 = i
                        var c2 = j
                        while (r2 + 1 < m && land(r2 + 1)(j) == 1) {
                            r2 += 1
                        }
                        while (c2 + 1 < n && land(i)(c2 + 1) == 1) {
                            c2 += 1
                        }
                        result += Array(i, j, r2, c2)
                    }
                }
            }
        }

        result.toArray
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn find_farmland(land: Vec<Vec<i32>>) -> Vec<Vec<i32>> {
        let m = land.len();
        let n = land[0].len();
        let mut result = Vec::new();

        for i in 0..m {
            for j in 0..n {
                if land[i][j] == 1 {
                    if (i == 0 || land[i - 1][j] == 0) && (j == 0 || land[i][j - 1] == 0) {
                        let mut r2 = i;
                        let mut c2 = j;
                        while r2 + 1 < m && land[r2 + 1][j] == 1 {
                            r2 += 1;
                        }
                        while c2 + 1 < n && land[i][c2 + 1] == 1 {
                            c2 += 1;
                        }
                        result.push(vec![i as i32, j as i32, r2 as i32, c2 as i32]);
                    }
                }
            }
        }

        result
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (find-farmland land)
  (-> (listof (listof exact-integer?)) (listof (listof exact-integer?)))
  (let* ([m (length land)]
         [n (length (car land))]
         [rows (list->vector (map list->vector land))])
    (let loop-i ([i 0] [acc '()])
      (if (= i m)
          (reverse acc)
          (let loop-j ([j 0] [acc-j acc])
            (if (= j n)
                (loop-i (+ i 1) acc-j)
                (let ([val (vector-ref (vector-ref rows i) j)])
                  (if (and (= val 1)
                           (or (= i 0) (= (vector-ref (vector-ref rows (- i 1)) j) 0))
                           (or (= j 0) (= (vector-ref (vector-ref rows i) (- j 1)) 0)))
                      (let* ([r2 (let loop-r ([curr-i i])
                                   (if (and (< (+ curr-i 1) m)
                                            (= (vector-ref (vector-ref rows (+ curr-i 1)) j) 1))
                                       (loop-r (+ curr-i 1))
                                       curr-i))]
                             [c2 (let loop-c ([curr-j j])
                                   (if (and (< (+ curr-j 1) n)
                                            (= (vector-ref (vector-ref rows i) (+ curr-j 1)) 1))
                                       (loop-c (+ curr-j 1))
                                       curr-j))])
                        (loop-j (+ j 1) (cons (list i j r2 c2) acc-j)))
                      (loop-j (+ j 1) acc-j)))))))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec find_farmland(Land :: [[integer()]]) -> [[integer()]].
find_farmland(Land) ->
    M = length(Land),
    N = length(hd(Land)),
    LandTuple = list_to_tuple([list_to_tuple(Row) || Row <- Land]),
    find_farmland_recursive(LandTuple, M, N, 0, 0, []).

find_farmland_recursive(LandTuple, M, N, I, J, Acc) when I == M ->
    lists:reverse(Acc);
find_farmland_recursive(LandTuple, M, N, I, J, Acc) when J == N ->
    find_farmland_recursive(LandTuple, M, N, I + 1, 0, Acc);
find_farmland_recursive(LandTuple, M, N, I, J, Acc) ->
    Row = element(I + 1, LandTuple),
    Val = element(J + 1, Row),
    TopLeft = (I == 0 orelse element(J + 1, element(I, LandTuple)) == 0) andalso
              (J == 0 orelse element(J, Row) == 0),
    NewAcc = case {Val, TopLeft} of
        {1, true} ->
            R2 = find_r_bottom(LandTuple, M, I, J),
            C2 = find_c_right(LandTuple, N, I, J),
            [[I, J, R2, C2] | Acc];
        _ -> Acc
    end,
    find_farmland_recursive(LandTuple, M, N, I, J + 1, NewAcc).

find_r_bottom(LandTuple, M, I, J) ->
    case I + 1 < M andalso element(J + 1, element(I + 2, LandTuple)) == 1 of
        true -> find_r_bottom(LandTuple, M, I + 1, J);
        false -> I
    end.

find_c_right(LandTuple, N, I, J) ->
    case J + 1 < N andalso element(J + 2, element(I + 1, LandTuple)) == 1 of
        true -> find_c_right(LandTuple, N, I, J + 1);
        false -> J
    end.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec find_farmland(land :: [[integer]]) :: [[integer]]
  def find_farmland(land) do
    m = length(land)
    n = length(hd(land))

    land_map = for {row, r} <- Enum.with_index(land),
                   {val, c} <- Enum.with_index(row),
                   into: %{}, do: {{r, c}, val}

    for r <- 0..(m - 1),
        c <- 0..(n - 1),
        land_map[{r, c}] == 1,
        (r == 0 or land_map[{r - 1, c}] == 0),
        (c == 0 or land_map[{r, c - 1}] == 0) do

      r2 = find_r_bottom(land_map, m, r, c)
      c2 = find_c_right(land_map, n, r, c)
      [r, c, r2, c2]
    end
  end

  defp find_r_bottom(land_map, m, r, c) do
    if r + 1 < m and land_map[{r + 1, c}] == 1 do
      find_r_bottom(land_map, m, r + 1, c)
    else
      r
    end
  end

  defp find_c_right(land_map, n, r, c) do
    if c + 1 < n and land_map[{r, c + 1}] == 1 do
      find_c_right(land_map, n, r, c + 1)
    else
      c
    end
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(m * n), where m and n are the dimensions of the land matrix. We examine each cell once to check if it is a top-left corner, and tracing the boundaries of each farmland rectangle visits only the outer edges of each group at most once.
- **Space Complexity:** O(1) auxiliary space, as the algorithm does not use extra data structures or recursion, and only stores the coordinates for the result list.
