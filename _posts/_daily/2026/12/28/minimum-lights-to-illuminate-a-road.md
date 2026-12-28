---
layout: post
title: "Minimum Lights to Illuminate a Road"
date: 2026-12-28 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["Array", "Prefix Sum"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    int minLights(vector<int>& lights) {\n  \
        \      int n = lights.size();\n        vector<int> diff(n + 1, 0);\n       \
        \ for (int i = 0; i < n; ++i) {\n            if (lights[i] > 0) {\n        \
        \        int v = lights[i];\n                int start = max(0, i - v);\n  \
        \              int end = min(n - 1, i + v);\n                diff[start]++;\n\
        \                diff[end + 1]--;\n            }\n        }\n\n        vector<bool>\
        \ is_visible(n, false);\n        int current = 0;\n        for (int i = 0; i\
        \ < n; ++i) {\n            current += diff[i];\n            if (current > 0)\
        \ {\n                is_visible[i] = true;\n            }\n        }\n\n   \
        \     int additional_bulbs = 0;\n        int i = 0;\n        while (i < n) {\n\
        \            if (!is_visible[i]) {\n                additional_bulbs++;\n  \
        \              i += 3;\n            } else {\n                i++;\n       \
        \     }\n        }\n\n        return additional_bulbs;\n    }\n};"
      java: "class Solution {\n    public int minLights(int[] lights) {\n        int\
        \ n = lights.length;\n        int[] diff = new int[n + 1];\n        for (int\
        \ i = 0; i < n; i++) {\n            if (lights[i] > 0) {\n                int\
        \ v = lights[i];\n                int start = Math.max(0, i - v);\n        \
        \        int end = Math.min(n - 1, i + v);\n                diff[start]++;\n\
        \                diff[end + 1]--;\n            }\n        }\n\n        boolean[]\
        \ isVisible = new boolean[n];\n        int current = 0;\n        for (int i\
        \ = 0; i < n; i++) {\n            current += diff[i];\n            if (current\
        \ > 0) {\n                isVisible[i] = true;\n            }\n        }\n\n\
        \        int additionalBulbs = 0;\n        int i = 0;\n        while (i < n)\
        \ {\n            if (!isVisible[i]) {\n                additionalBulbs++;\n\
        \                i += 3;\n            } else {\n                i++;\n     \
        \       }\n        }\n\n        return additionalBulbs;\n    }\n}"
      python: "class Solution(object):\n    def minLights(self, lights):\n        \"\
        \"\"\n        :type lights: List[int]\n        :rtype: int\n        \"\"\"\n\
        \        n = len(lights)\n        diff = [0] * (n + 1)\n        for i, v in\
        \ enumerate(lights):\n            if v > 0:\n                start = max(0,\
        \ i - v)\n                end = min(n - 1, i + v)\n                diff[start]\
        \ += 1\n                diff[end + 1] -= 1\n\n        is_visible = [False] *\
        \ n\n        current = 0\n        for i in range(n):\n            current +=\
        \ diff[i]\n            if current > 0:\n                is_visible[i] = True\n\
        \n        additional_bulbs = 0\n        i = 0\n        while i < n:\n      \
        \      if not is_visible[i]:\n                additional_bulbs += 1\n      \
        \          i += 3\n            else:\n                i += 1\n\n        return\
        \ additional_bulbs"
      python3: "class Solution:\n    def minLights(self, lights: list[int]) -> int:\n\
        \        n = len(lights)\n        diff = [0] * (n + 1)\n        for i, v in\
        \ enumerate(lights):\n            if v > 0:\n                start = max(0,\
        \ i - v)\n                end = min(n - 1, i + v)\n                diff[start]\
        \ += 1\n                diff[end + 1] -= 1\n\n        is_visible = [False] *\
        \ n\n        current = 0\n        for i in range(n):\n            current +=\
        \ diff[i]\n            if current > 0:\n                is_visible[i] = True\n\
        \n        additional_bulbs = 0\n        i = 0\n        while i < n:\n      \
        \      if not is_visible[i]:\n                additional_bulbs += 1\n      \
        \          i += 3\n            else:\n                i += 1\n\n        return\
        \ additional_bulbs"
      c: "int minLights(int* lights, int lightsSize) {\n    int* diff = (int*)calloc(lightsSize\
        \ + 1, sizeof(int));\n    for (int i = 0; i < lightsSize; i++) {\n        if\
        \ (lights[i] > 0) {\n            int v = lights[i];\n            int start =\
        \ (i - v > 0) ? (i - v) : 0;\n            int end = (i + v < lightsSize - 1)\
        \ ? (i + v) : (lightsSize - 1);\n            diff[start]++;\n            diff[end\
        \ + 1]--;\n        }\n    }\n\n    char* is_visible = (char*)malloc(lightsSize\
        \ * sizeof(char));\n    int current = 0;\n    for (int i = 0; i < lightsSize;\
        \ i++) {\n        current += diff[i];\n        is_visible[i] = (current > 0)\
        \ ? 1 : 0;\n    }\n\n    int additional_bulbs = 0;\n    int i = 0;\n    while\
        \ (i < lightsSize) {\n        if (!is_visible[i]) {\n            additional_bulbs++;\n\
        \            i += 3;\n        } else {\n            i++;\n        }\n    }\n\
        \n    free(diff);\n    free(is_visible);\n    return additional_bulbs;\n}"
      csharp: "public class Solution {\n    public int MinLights(int[] lights) {\n \
        \       int n = lights.Length;\n        int[] diff = new int[n + 1];\n     \
        \   for (int i = 0; i < n; i++) {\n            int v = lights[i];\n        \
        \    if (v > 0) {\n                int start = Math.Max(0, i - v);\n       \
        \         int end = Math.Min(n - 1, i + v);\n                diff[start]++;\n\
        \                diff[end + 1]--;\n            }\n        }\n\n        bool[]\
        \ isVisible = new bool[n];\n        int current = 0;\n        for (int i = 0;\
        \ i < n; i++) {\n            current += diff[i];\n            if (current >\
        \ 0) {\n                isVisible[i] = true;\n            }\n        }\n\n \
        \       int additionalBulbs = 0;\n        int k = 0;\n        while (k < n)\
        \ {\n            if (!isVisible[k]) {\n                additionalBulbs++;\n\
        \                k += 3;\n            } else {\n                k++;\n     \
        \       }\n        }\n\n        return additionalBulbs;\n    }\n}"
      javascript: "/**\n * @param {number[]} lights\n * @return {number}\n */\nvar minLights\
        \ = function(lights) {\n    var n = lights.length;\n    var diff = new Array(n\
        \ + 1).fill(0);\n    for (var i = 0; i < n; i++) {\n        var v = lights[i];\n\
        \        if (v > 0) {\n            var start = Math.max(0, i - v);\n       \
        \     var end = Math.min(n - 1, i + v);\n            diff[start]++;\n      \
        \      diff[end + 1]--;\n        }\n    }\n\n    var isVisible = new Array(n).fill(false);\n\
        \    var current = 0;\n    for (var i = 0; i < n; i++) {\n        current +=\
        \ diff[i];\n        if (current > 0) {\n            isVisible[i] = true;\n \
        \       }\n    }\n\n    var additionalBulbs = 0;\n    var k = 0;\n    while\
        \ (k < n) {\n        if (!isVisible[k]) {\n            additionalBulbs++;\n\
        \            k += 3;\n        } else {\n            k++;\n        }\n    }\n\
        \n    return additionalBulbs;\n};"
      typescript: "function minLights(lights: number[]): number {\n    const n = lights.length;\n\
        \    const diff = new Int32Array(n + 1);\n    for (let i = 0; i < n; i++) {\n\
        \        const v = lights[i];\n        if (v > 0) {\n            const start\
        \ = Math.max(0, i - v);\n            const end = Math.min(n - 1, i + v);\n \
        \           diff[start]++;\n            diff[end + 1]--;\n        }\n    }\n\
        \n    const isVisible = new Array(n).fill(false);\n    let current = 0;\n  \
        \  for (let i = 0; i < n; i++) {\n        current += diff[i];\n        if (current\
        \ > 0) {\n            isVisible[i] = true;\n        }\n    }\n\n    let additionalBulbs\
        \ = 0;\n    let k = 0;\n    while (k < n) {\n        if (!isVisible[k]) {\n\
        \            additionalBulbs++;\n            k += 3;\n        } else {\n   \
        \         k++;\n        }\n    }\n\n    return additionalBulbs;\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer[] $lights\n     * @return\
        \ Integer\n     */\n    function minLights($lights) {\n        $n = count($lights);\n\
        \        $diff = array_fill(0, $n + 1, 0);\n        for ($i = 0; $i < $n; $i++)\
        \ {\n            $v = $lights[$i];\n            if ($v > 0) {\n            \
        \    $start = max(0, $i - $v);\n                $end = min($n - 1, $i + $v);\n\
        \                $diff[$start]++;\n                $diff[$end + 1]--;\n    \
        \        }\n        }\n\n        $isVisible = array_fill(0, $n, false);\n  \
        \      $current = 0;\n        for ($i = 0; $i < $n; $i++) {\n            $current\
        \ += $diff[$i];\n            if ($current > 0) {\n                $isVisible[$i]\
        \ = true;\n            }\n        }\n\n        $additionalBulbs = 0;\n     \
        \   $k = 0;\n        while ($k < $n) {\n            if (!$isVisible[$k]) {\n\
        \                $additionalBulbs++;\n                $k += 3;\n           \
        \ } else {\n                $k++;\n            }\n        }\n\n        return\
        \ $additionalBulbs;\n    }\n}"
      swift: "class Solution {\n    func minLights(_ lights: [Int]) -> Int {\n     \
        \   let n = lights.count\n        var diff = [Int](repeating: 0, count: n +\
        \ 1)\n        for (i, v) in lights.enumerated() {\n            if v > 0 {\n\
        \                let start = max(0, i - v)\n                let end = min(n\
        \ - 1, i + v)\n                diff[start] += 1\n                diff[end +\
        \ 1] -= 1\n            }\n        }\n\n        var isVisible = [Bool](repeating:\
        \ false, count: n)\n        var current = 0\n        for i in 0..<n {\n    \
        \        current += diff[i]\n            if current > 0 {\n                isVisible[i]\
        \ = true\n            }\n        }\n\n        var additionalBulbs = 0\n    \
        \    var k = 0\n        while k < n {\n            if !isVisible[k] {\n    \
        \            additionalBulbs += 1\n                k += 3\n            } else\
        \ {\n                k += 1\n            }\n        }\n\n        return additionalBulbs\n\
        \    }\n}"
      kotlin: "class Solution {\n    fun minLights(lights: IntArray): Int {\n      \
        \  val n = lights.size\n        val diff = IntArray(n + 1)\n        for (i in\
        \ lights.indices) {\n            val v = lights[i]\n            if (v > 0) {\n\
        \                val start = if (i - v > 0) i - v else 0\n                val\
        \ end = if (i + v < n - 1) i + v else n - 1\n                diff[start] +=\
        \ 1\n                diff[end + 1] -= 1\n            }\n        }\n\n      \
        \  val isVisible = BooleanArray(n)\n        var current = 0\n        for (i\
        \ in 0 until n) {\n            current += diff[i]\n            if (current >\
        \ 0) {\n                isVisible[i] = true\n            }\n        }\n\n  \
        \      var additionalBulbs = 0\n        var i = 0\n        while (i < n) {\n\
        \            if (!isVisible[i]) {\n                additionalBulbs += 1\n  \
        \              i += 3\n            } else {\n                i += 1\n      \
        \      }\n        }\n\n        return additionalBulbs\n    }\n}"
      dart: "class Solution {\n  int minLights(List<int> lights) {\n    int n = lights.length;\n\
        \    List<int> diff = List.filled(n + 1, 0);\n    for (int i = 0; i < n; i++)\
        \ {\n      int v = lights[i];\n      if (v > 0) {\n        int start = (i -\
        \ v > 0) ? i - v : 0;\n        int end = (i + v < n - 1) ? i + v : n - 1;\n\
        \        diff[start] += 1;\n        diff[end + 1] -= 1;\n      }\n    }\n\n\
        \    List<bool> isVisible = List.filled(n, false);\n    int current = 0;\n \
        \   for (int i = 0; i < n; i++) {\n      current += diff[i];\n      if (current\
        \ > 0) {\n        isVisible[i] = true;\n      }\n    }\n\n    int additionalBulbs\
        \ = 0;\n    int i = 0;\n    while (i < n) {\n      if (!isVisible[i]) {\n  \
        \      additionalBulbs += 1;\n        i += 3;\n      } else {\n        i +=\
        \ 1;\n      }\n    }\n\n    return additionalBulbs;\n  }\n}"
      go: "func minLights(lights []int) int {\n    n := len(lights)\n    diff := make([]int,\
        \ n+1)\n    for i, v := range lights {\n        if v > 0 {\n            start\
        \ := i - v\n            if start < 0 {\n                start = 0\n        \
        \    }\n            end := i + v\n            if end > n-1 {\n             \
        \   end = n - 1\n            }\n            diff[start]++\n            diff[end+1]--\n\
        \        }\n    }\n\n    isVisible := make([]bool, n)\n    current := 0\n  \
        \  for i := 0; i < n; i++ {\n        current += diff[i]\n        if current\
        \ > 0 {\n            isVisible[i] = true\n        }\n    }\n\n    additionalBulbs\
        \ := 0\n    i := 0\n    for i < n {\n        if !isVisible[i] {\n          \
        \  additionalBulbs++\n            i += 3\n        } else {\n            i++\n\
        \        }\n    }\n\n    return additionalBulbs\n}"
      ruby: "# @param {Integer[]} lights\n# @return {Integer}\ndef min_lights(lights)\n\
        \    n = lights.length\n    diff = Array.new(n + 1, 0)\n    lights.each_with_index\
        \ do |v, i|\n        if v > 0\n            start_idx = [0, i - v].max\n    \
        \        end_idx = [n - 1, i + v].min\n            diff[start_idx] += 1\n  \
        \          diff[end_idx + 1] -= 1\n        end\n    end\n\n    is_visible =\
        \ Array.new(n, false)\n    current = 0\n    (0...n).each do |i|\n        current\
        \ += diff[i]\n        is_visible[i] = true if current > 0\n    end\n\n    additional_bulbs\
        \ = 0\n    i = 0\n    while i < n\n        if !is_visible[i]\n            additional_bulbs\
        \ += 1\n            i += 3\n        else\n            i += 1\n        end\n\
        \    end\n\n    additional_bulbs\nend"
      scala: "object Solution {\n    def minLights(lights: Array[Int]): Int = {\n  \
        \      val n = lights.length\n        val diff = new Array[Int](n + 1)\n   \
        \     for (i <- 0 until n) {\n            val v = lights(i)\n            if\
        \ (v > 0) {\n                val start = Math.max(0, i - v)\n              \
        \  val end = Math.min(n - 1, i + v)\n                diff(start) += 1\n    \
        \            diff(end + 1) -= 1\n            }\n        }\n\n        val isVisible\
        \ = new Array[Boolean](n)\n        var current = 0\n        for (i <- 0 until\
        \ n) {\n            current += diff(i)\n            if (current > 0) {\n   \
        \             isVisible(i) = true\n            }\n        }\n\n        var additionalBulbs\
        \ = 0\n        var i = 0\n        while (i < n) {\n            if (!isVisible(i))\
        \ {\n                additionalBulbs += 1\n                i += 3\n        \
        \    } else {\n                i += 1\n            }\n        }\n\n        additionalBulbs\n\
        \    }\n}"
      rust: "impl Solution {\n    pub fn min_lights(lights: Vec<i32>) -> i32 {\n   \
        \     let n = lights.len();\n        let mut diff = vec![0i32; n + 1];\n\n \
        \       for (i, &v) in lights.iter().enumerate() {\n            if v > 0 {\n\
        \                let start = (i as i32 - v).max(0) as usize;\n             \
        \   let end = (i as i32 + v).min(n as i32 - 1) as usize;\n                diff[start]\
        \ += 1;\n                diff[end + 1] -= 1;\n            }\n        }\n\n \
        \       let mut is_visible = vec![false; n];\n        let mut current = 0;\n\
        \        for i in 0..n {\n            current += diff[i];\n            if current\
        \ > 0 {\n                is_visible[i] = true;\n            }\n        }\n\n\
        \        let mut additional_bulbs = 0;\n        let mut i = 0;\n        while\
        \ i < n {\n            if !is_visible[i] {\n                additional_bulbs\
        \ += 1;\n                i += 3;\n            } else {\n                i +=\
        \ 1;\n            }\n        }\n\n        additional_bulbs\n    }\n}"
      racket: "(define/contract (min-lights lights)\n  (-> (listof exact-integer?) exact-integer?)\n\
        \  (let* ([n (length lights)]\n         [diff (make-vector (+ n 1) 0)])\n  \
        \  (for ([v (in-list lights)]\n          [i (in-naturals)])\n      (when (>\
        \ v 0)\n        (let ([start (max 0 (- i v))]\n              [end (min (- n\
        \ 1) (+ i v))])\n          (vector-set! diff start (+ (vector-ref diff start)\
        \ 1))\n          (vector-set! diff (+ end 1) (- (vector-ref diff (+ end 1))\
        \ 1)))))\n    (let ([is-visible (make-vector n #f)])\n      (for/fold ([current\
        \ 0])\n                ([i (in-range n)])\n        (let ([next-current (+ current\
        \ (vector-ref diff i))])\n          (vector-set! is-visible i (> next-current\
        \ 0))\n          next-current))\n      (let loop ([i 0] [count 0])\n       \
        \ (if (>= i n)\n            count\n            (if (not (vector-ref is-visible\
        \ i))\n                (loop (+ i 3) (+ count 1))\n                (loop (+\
        \ i 1) count)))))))"
      erlang: "-spec min_lights(Lights :: [integer()]) -> integer().\nmin_lights(Lights)\
        \ ->\n  N = length(Lights),\n  Diff0 = array:new(N + 1, {default, 0}),\n  DiffFinal\
        \ = fill_diff(Lights, 0, N, Diff0),\n  VisTuple = compute_vis(0, N, DiffFinal,\
        \ 0, []),\n  count_bulbs(0, N, VisTuple, 0).\n\nfill_diff([], _I, _N, D) ->\
        \ D;\nfill_diff([V | Rest], I, N, D) ->\n  if\n    V > 0 ->\n      Start = max(0,\
        \ I - V),\n      End = min(N - 1, I + V),\n      D1 = array:set(Start, array:get(Start,\
        \ D) + 1, D),\n      D2 = array:set(End + 1, array:get(End + 1, D1) - 1, D1),\n\
        \      fill_diff(Rest, I + 1, N, D2);\n    true ->\n      fill_diff(Rest, I\
        \ + 1, N, D)\n  end.\n\ncompute_vis(I, N, _Diff, _Current, Acc) when I == N\
        \ ->\n  list_to_tuple(lists:reverse(Acc));\ncompute_vis(I, N, Diff, Current,\
        \ Acc) ->\n  NextCurrent = Current + array:get(I, Diff),\n  compute_vis(I +\
        \ 1, N, Diff, NextCurrent, [NextCurrent > 0 | Acc]).\n\ncount_bulbs(I, N, VisTuple,\
        \ Count) when I < N ->\n  case element(I + 1, VisTuple) of\n    false -> count_bulbs(I\
        \ + 3, N, VisTuple, Count + 1);\n    true -> count_bulbs(I + 1, N, VisTuple,\
        \ Count)\n  end;\ncount_bulbs(_I, _N, _VisTuple, Count) ->\n  Count."
      elixir: "defmodule Solution do\n  @spec min_lights(lights :: [integer]) :: integer\n\
        \  def min_lights(lights) do\n    n = length(lights)\n\n    diff = Enum.with_index(lights)\n\
        \    |> Enum.reduce(%{}, fn {v, i}, acc ->\n      if v > 0 do\n        start_idx\
        \ = max(0, i - v)\n        end_idx = min(n - 1, i + v)\n        acc\n      \
        \  |> Map.update(start_idx, 1, &(&1 + 1))\n        |> Map.update(end_idx + 1,\
        \ -1, &(&1 - 1))\n      else\n        acc\n      end\n    end)\n\n    {is_visible_list,\
        \ _} = Enum.reduce(0..(n - 1), {[], 0}, fn i, {acc, current} ->\n      new_current\
        \ = current + Map.get(diff, i, 0)\n      {[new_current > 0 | acc], new_current}\n\
        \    end)\n\n    vis_tuple = is_visible_list |> Enum.reverse() |> List.to_tuple()\n\
        \n    greedy(0, n, vis_tuple, 0)\n  end\n\n  defp greedy(i, n, _vis_tuple, count)\
        \ when i >= n, do: count\n  defp greedy(i, n, vis_tuple, count) do\n    if elem(vis_tuple,\
        \ i) do\n      greedy(i + 1, n, vis_tuple, count)\n    else\n      greedy(i\
        \ + 3, n, vis_tuple, count + 1)\n    end\n  end\nend"
    approach: 'To solve this problem efficiently, we first identify all positions on
      the road that are already illuminated by the existing working bulbs. For each
      position $i$ where $lights[i] > 0$, the bulb covers a range $[max(0, i - v), min(n
      - 1, i + v)]$. We can use a difference array (or prefix sum array) to mark these
      ranges in $O(n)$ time. By calculating the prefix sums of this difference array,
      we determine the visibility status for every coordinate on the road; if the prefix
      sum at index $i$ is greater than zero, position $i$ is visible.


      After determining the initial visibility, we use a greedy strategy to place additional
      bulbs. We scan the road from left to right. When we encounter the first invisible
      position $i$, we must install an additional bulb. To cover $i$ while extending
      the coverage as far to the right as possible, we place the new bulb at position
      $i + 1$. This bulb illuminates positions $i, i+1$, and $i+2$ (clamped to the road
      boundaries). We then increment our count and skip ahead to the next possible invisible
      position after $i+2$, continuing this process until all positions are visible.'
    time_complexity: O(n), where n is the length of the road. We perform one pass to
      populate the difference array, another pass to calculate visibility status using
      prefix sums, and a final pass to greedily place additional bulbs.
    space_complexity: O(n) to store the visibility status and the difference array for
      the n positions on the road.
    elapsed_time: 119.00416994094849
    model: gemini-3-flash-preview
    generated_at: 2026-12-28 04:07:44 UTC
---

## Problem #3964: Minimum Lights to Illuminate a Road

**Difficulty:** Medium

**Topics:** Array, Prefix Sum

## Problem Description

<p>You are given an integer array <code>lights</code> of length <code>n</code>, representing positions 0 through <code>n - 1</code> on a road.</p>

<p>For each position <code>i</code>:</p>

<ul>
	<li>If <code>lights[i] = v</code>, where <code>v &gt; 0</code>, there is a working bulb at position <code>i</code> that <strong>illuminates</strong> every position from <code>max(0, i - v)</code> to <code>min(n - 1, i + v)</code>, inclusive.</li>
	<li>If <code>lights[i] = 0</code>, there is no working bulb at position <code>i</code>.</li>
</ul>

<p>A position is <strong>visible</strong> if it is illuminated by <strong>at least</strong> one working bulb.</p>

<p>You may install <strong>additional</strong> bulbs at <strong>any</strong> positions. Each additional bulb installed at position <code>j</code> <strong>illuminates</strong> positions from <code>max(0, j - 1)</code> to <code>min(n - 1, j + 1)</code>, inclusive.</p>

<p>Return the minimum number of additional bulbs required to make <strong>every</strong> position on the road visible.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">lights = [0,0,0,0]</span></p>

<p><strong>Output:</strong> <span class="example-io">2</span></p>

<p><strong>Explanation:</strong></p>

<p>One optimal placement is:</p>

<ul>
	<li>Install an additional bulb at position 1, illuminating positions <code>[0, 1, 2]</code>.</li>
	<li>Install an additional bulb at position 3, illuminating positions <code>[2, 3]</code>.</li>
</ul>

<p>Therefore, the minimum number of additional bulbs required is 2.</p>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">lights = [0,0,0,2,0]</span></p>

<p><strong>Output:</strong> <span class="example-io">1</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li>Since <code>lights[3] = 2</code>, the working bulb at position 3 illuminates positions <code>[1, 2, 3, 4]</code>.</li>
	<li>Installing an additional bulb at position 1 illuminates positions <code>[0, 1, 2]</code>, making every position visible.</li>
	<li>Therefore, the minimum number of additional bulbs required is 1.</li>
</ul>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= n == lights.length &lt;= 10<sup>5</sup></code></li>
	<li><code>0 &lt;= lights[i] &lt;= n</code></li>
</ul>


## Hints

1. First mark all positions already visible from the existing working bulbs.

2. Then scan the road from left to right. Whenever you find the first invisible position `i`, install a new bulb as far right as possible while still covering `i`.

3. Since each additional bulb covers distance 1, the best position is usually `i + 1`, unless it goes out of bounds. After placing it, skip all positions it covers.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

To solve this problem efficiently, we first identify all positions on the road that are already illuminated by the existing working bulbs. For each position $i$ where $lights[i] > 0$, the bulb covers a range $[max(0, i - v), min(n - 1, i + v)]$. We can use a difference array (or prefix sum array) to mark these ranges in $O(n)$ time. By calculating the prefix sums of this difference array, we determine the visibility status for every coordinate on the road; if the prefix sum at index $i$ is greater than zero, position $i$ is visible.

After determining the initial visibility, we use a greedy strategy to place additional bulbs. We scan the road from left to right. When we encounter the first invisible position $i$, we must install an additional bulb. To cover $i$ while extending the coverage as far to the right as possible, we place the new bulb at position $i + 1$. This bulb illuminates positions $i, i+1$, and $i+2$ (clamped to the road boundaries). We then increment our count and skip ahead to the next possible invisible position after $i+2$, continuing this process until all positions are visible.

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
    int minLights(vector<int>& lights) {
        int n = lights.size();
        vector<int> diff(n + 1, 0);
        for (int i = 0; i < n; ++i) {
            if (lights[i] > 0) {
                int v = lights[i];
                int start = max(0, i - v);
                int end = min(n - 1, i + v);
                diff[start]++;
                diff[end + 1]--;
            }
        }

        vector<bool> is_visible(n, false);
        int current = 0;
        for (int i = 0; i < n; ++i) {
            current += diff[i];
            if (current > 0) {
                is_visible[i] = true;
            }
        }

        int additional_bulbs = 0;
        int i = 0;
        while (i < n) {
            if (!is_visible[i]) {
                additional_bulbs++;
                i += 3;
            } else {
                i++;
            }
        }

        return additional_bulbs;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public int minLights(int[] lights) {
        int n = lights.length;
        int[] diff = new int[n + 1];
        for (int i = 0; i < n; i++) {
            if (lights[i] > 0) {
                int v = lights[i];
                int start = Math.max(0, i - v);
                int end = Math.min(n - 1, i + v);
                diff[start]++;
                diff[end + 1]--;
            }
        }

        boolean[] isVisible = new boolean[n];
        int current = 0;
        for (int i = 0; i < n; i++) {
            current += diff[i];
            if (current > 0) {
                isVisible[i] = true;
            }
        }

        int additionalBulbs = 0;
        int i = 0;
        while (i < n) {
            if (!isVisible[i]) {
                additionalBulbs++;
                i += 3;
            } else {
                i++;
            }
        }

        return additionalBulbs;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                start = max(0, i - v)
                end = min(n - 1, i + v)
                diff[start] += 1
                diff[end + 1] -= 1

        is_visible = [False] * n
        current = 0
        for i in range(n):
            current += diff[i]
            if current > 0:
                is_visible[i] = True

        additional_bulbs = 0
        i = 0
        while i < n:
            if not is_visible[i]:
                additional_bulbs += 1
                i += 3
            else:
                i += 1

        return additional_bulbs
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                start = max(0, i - v)
                end = min(n - 1, i + v)
                diff[start] += 1
                diff[end + 1] -= 1

        is_visible = [False] * n
        current = 0
        for i in range(n):
            current += diff[i]
            if current > 0:
                is_visible[i] = True

        additional_bulbs = 0
        i = 0
        while i < n:
            if not is_visible[i]:
                additional_bulbs += 1
                i += 3
            else:
                i += 1

        return additional_bulbs
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
int minLights(int* lights, int lightsSize) {
    int* diff = (int*)calloc(lightsSize + 1, sizeof(int));
    for (int i = 0; i < lightsSize; i++) {
        if (lights[i] > 0) {
            int v = lights[i];
            int start = (i - v > 0) ? (i - v) : 0;
            int end = (i + v < lightsSize - 1) ? (i + v) : (lightsSize - 1);
            diff[start]++;
            diff[end + 1]--;
        }
    }

    char* is_visible = (char*)malloc(lightsSize * sizeof(char));
    int current = 0;
    for (int i = 0; i < lightsSize; i++) {
        current += diff[i];
        is_visible[i] = (current > 0) ? 1 : 0;
    }

    int additional_bulbs = 0;
    int i = 0;
    while (i < lightsSize) {
        if (!is_visible[i]) {
            additional_bulbs++;
            i += 3;
        } else {
            i++;
        }
    }

    free(diff);
    free(is_visible);
    return additional_bulbs;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public int MinLights(int[] lights) {
        int n = lights.Length;
        int[] diff = new int[n + 1];
        for (int i = 0; i < n; i++) {
            int v = lights[i];
            if (v > 0) {
                int start = Math.Max(0, i - v);
                int end = Math.Min(n - 1, i + v);
                diff[start]++;
                diff[end + 1]--;
            }
        }

        bool[] isVisible = new bool[n];
        int current = 0;
        for (int i = 0; i < n; i++) {
            current += diff[i];
            if (current > 0) {
                isVisible[i] = true;
            }
        }

        int additionalBulbs = 0;
        int k = 0;
        while (k < n) {
            if (!isVisible[k]) {
                additionalBulbs++;
                k += 3;
            } else {
                k++;
            }
        }

        return additionalBulbs;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
/**
 * @param {number[]} lights
 * @return {number}
 */
var minLights = function(lights) {
    var n = lights.length;
    var diff = new Array(n + 1).fill(0);
    for (var i = 0; i < n; i++) {
        var v = lights[i];
        if (v > 0) {
            var start = Math.max(0, i - v);
            var end = Math.min(n - 1, i + v);
            diff[start]++;
            diff[end + 1]--;
        }
    }

    var isVisible = new Array(n).fill(false);
    var current = 0;
    for (var i = 0; i < n; i++) {
        current += diff[i];
        if (current > 0) {
            isVisible[i] = true;
        }
    }

    var additionalBulbs = 0;
    var k = 0;
    while (k < n) {
        if (!isVisible[k]) {
            additionalBulbs++;
            k += 3;
        } else {
            k++;
        }
    }

    return additionalBulbs;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function minLights(lights: number[]): number {
    const n = lights.length;
    const diff = new Int32Array(n + 1);
    for (let i = 0; i < n; i++) {
        const v = lights[i];
        if (v > 0) {
            const start = Math.max(0, i - v);
            const end = Math.min(n - 1, i + v);
            diff[start]++;
            diff[end + 1]--;
        }
    }

    const isVisible = new Array(n).fill(false);
    let current = 0;
    for (let i = 0; i < n; i++) {
        current += diff[i];
        if (current > 0) {
            isVisible[i] = true;
        }
    }

    let additionalBulbs = 0;
    let k = 0;
    while (k < n) {
        if (!isVisible[k]) {
            additionalBulbs++;
            k += 3;
        } else {
            k++;
        }
    }

    return additionalBulbs;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
class Solution {

    /**
     * @param Integer[] $lights
     * @return Integer
     */
    function minLights($lights) {
        $n = count($lights);
        $diff = array_fill(0, $n + 1, 0);
        for ($i = 0; $i < $n; $i++) {
            $v = $lights[$i];
            if ($v > 0) {
                $start = max(0, $i - $v);
                $end = min($n - 1, $i + $v);
                $diff[$start]++;
                $diff[$end + 1]--;
            }
        }

        $isVisible = array_fill(0, $n, false);
        $current = 0;
        for ($i = 0; $i < $n; $i++) {
            $current += $diff[$i];
            if ($current > 0) {
                $isVisible[$i] = true;
            }
        }

        $additionalBulbs = 0;
        $k = 0;
        while ($k < $n) {
            if (!$isVisible[$k]) {
                $additionalBulbs++;
                $k += 3;
            } else {
                $k++;
            }
        }

        return $additionalBulbs;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func minLights(_ lights: [Int]) -> Int {
        let n = lights.count
        var diff = [Int](repeating: 0, count: n + 1)
        for (i, v) in lights.enumerated() {
            if v > 0 {
                let start = max(0, i - v)
                let end = min(n - 1, i + v)
                diff[start] += 1
                diff[end + 1] -= 1
            }
        }

        var isVisible = [Bool](repeating: false, count: n)
        var current = 0
        for i in 0..<n {
            current += diff[i]
            if current > 0 {
                isVisible[i] = true
            }
        }

        var additionalBulbs = 0
        var k = 0
        while k < n {
            if !isVisible[k] {
                additionalBulbs += 1
                k += 3
            } else {
                k += 1
            }
        }

        return additionalBulbs
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun minLights(lights: IntArray): Int {
        val n = lights.size
        val diff = IntArray(n + 1)
        for (i in lights.indices) {
            val v = lights[i]
            if (v > 0) {
                val start = if (i - v > 0) i - v else 0
                val end = if (i + v < n - 1) i + v else n - 1
                diff[start] += 1
                diff[end + 1] -= 1
            }
        }

        val isVisible = BooleanArray(n)
        var current = 0
        for (i in 0 until n) {
            current += diff[i]
            if (current > 0) {
                isVisible[i] = true
            }
        }

        var additionalBulbs = 0
        var i = 0
        while (i < n) {
            if (!isVisible[i]) {
                additionalBulbs += 1
                i += 3
            } else {
                i += 1
            }
        }

        return additionalBulbs
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  int minLights(List<int> lights) {
    int n = lights.length;
    List<int> diff = List.filled(n + 1, 0);
    for (int i = 0; i < n; i++) {
      int v = lights[i];
      if (v > 0) {
        int start = (i - v > 0) ? i - v : 0;
        int end = (i + v < n - 1) ? i + v : n - 1;
        diff[start] += 1;
        diff[end + 1] -= 1;
      }
    }

    List<bool> isVisible = List.filled(n, false);
    int current = 0;
    for (int i = 0; i < n; i++) {
      current += diff[i];
      if (current > 0) {
        isVisible[i] = true;
      }
    }

    int additionalBulbs = 0;
    int i = 0;
    while (i < n) {
      if (!isVisible[i]) {
        additionalBulbs += 1;
        i += 3;
      } else {
        i += 1;
      }
    }

    return additionalBulbs;
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func minLights(lights []int) int {
    n := len(lights)
    diff := make([]int, n+1)
    for i, v := range lights {
        if v > 0 {
            start := i - v
            if start < 0 {
                start = 0
            }
            end := i + v
            if end > n-1 {
                end = n - 1
            }
            diff[start]++
            diff[end+1]--
        }
    }

    isVisible := make([]bool, n)
    current := 0
    for i := 0; i < n; i++ {
        current += diff[i]
        if current > 0 {
            isVisible[i] = true
        }
    }

    additionalBulbs := 0
    i := 0
    for i < n {
        if !isVisible[i] {
            additionalBulbs++
            i += 3
        } else {
            i++
        }
    }

    return additionalBulbs
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer[]} lights
# @return {Integer}
def min_lights(lights)
    n = lights.length
    diff = Array.new(n + 1, 0)
    lights.each_with_index do |v, i|
        if v > 0
            start_idx = [0, i - v].max
            end_idx = [n - 1, i + v].min
            diff[start_idx] += 1
            diff[end_idx + 1] -= 1
        end
    end

    is_visible = Array.new(n, false)
    current = 0
    (0...n).each do |i|
        current += diff[i]
        is_visible[i] = true if current > 0
    end

    additional_bulbs = 0
    i = 0
    while i < n
        if !is_visible[i]
            additional_bulbs += 1
            i += 3
        else
            i += 1
        end
    end

    additional_bulbs
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def minLights(lights: Array[Int]): Int = {
        val n = lights.length
        val diff = new Array[Int](n + 1)
        for (i <- 0 until n) {
            val v = lights(i)
            if (v > 0) {
                val start = Math.max(0, i - v)
                val end = Math.min(n - 1, i + v)
                diff(start) += 1
                diff(end + 1) -= 1
            }
        }

        val isVisible = new Array[Boolean](n)
        var current = 0
        for (i <- 0 until n) {
            current += diff(i)
            if (current > 0) {
                isVisible(i) = true
            }
        }

        var additionalBulbs = 0
        var i = 0
        while (i < n) {
            if (!isVisible(i)) {
                additionalBulbs += 1
                i += 3
            } else {
                i += 1
            }
        }

        additionalBulbs
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn min_lights(lights: Vec<i32>) -> i32 {
        let n = lights.len();
        let mut diff = vec![0i32; n + 1];

        for (i, &v) in lights.iter().enumerate() {
            if v > 0 {
                let start = (i as i32 - v).max(0) as usize;
                let end = (i as i32 + v).min(n as i32 - 1) as usize;
                diff[start] += 1;
                diff[end + 1] -= 1;
            }
        }

        let mut is_visible = vec![false; n];
        let mut current = 0;
        for i in 0..n {
            current += diff[i];
            if current > 0 {
                is_visible[i] = true;
            }
        }

        let mut additional_bulbs = 0;
        let mut i = 0;
        while i < n {
            if !is_visible[i] {
                additional_bulbs += 1;
                i += 3;
            } else {
                i += 1;
            }
        }

        additional_bulbs
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (min-lights lights)
  (-> (listof exact-integer?) exact-integer?)
  (let* ([n (length lights)]
         [diff (make-vector (+ n 1) 0)])
    (for ([v (in-list lights)]
          [i (in-naturals)])
      (when (> v 0)
        (let ([start (max 0 (- i v))]
              [end (min (- n 1) (+ i v))])
          (vector-set! diff start (+ (vector-ref diff start) 1))
          (vector-set! diff (+ end 1) (- (vector-ref diff (+ end 1)) 1)))))
    (let ([is-visible (make-vector n #f)])
      (for/fold ([current 0])
                ([i (in-range n)])
        (let ([next-current (+ current (vector-ref diff i))])
          (vector-set! is-visible i (> next-current 0))
          next-current))
      (let loop ([i 0] [count 0])
        (if (>= i n)
            count
            (if (not (vector-ref is-visible i))
                (loop (+ i 3) (+ count 1))
                (loop (+ i 1) count)))))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec min_lights(Lights :: [integer()]) -> integer().
min_lights(Lights) ->
  N = length(Lights),
  Diff0 = array:new(N + 1, {default, 0}),
  DiffFinal = fill_diff(Lights, 0, N, Diff0),
  VisTuple = compute_vis(0, N, DiffFinal, 0, []),
  count_bulbs(0, N, VisTuple, 0).

fill_diff([], _I, _N, D) -> D;
fill_diff([V | Rest], I, N, D) ->
  if
    V > 0 ->
      Start = max(0, I - V),
      End = min(N - 1, I + V),
      D1 = array:set(Start, array:get(Start, D) + 1, D),
      D2 = array:set(End + 1, array:get(End + 1, D1) - 1, D1),
      fill_diff(Rest, I + 1, N, D2);
    true ->
      fill_diff(Rest, I + 1, N, D)
  end.

compute_vis(I, N, _Diff, _Current, Acc) when I == N ->
  list_to_tuple(lists:reverse(Acc));
compute_vis(I, N, Diff, Current, Acc) ->
  NextCurrent = Current + array:get(I, Diff),
  compute_vis(I + 1, N, Diff, NextCurrent, [NextCurrent > 0 | Acc]).

count_bulbs(I, N, VisTuple, Count) when I < N ->
  case element(I + 1, VisTuple) of
    false -> count_bulbs(I + 3, N, VisTuple, Count + 1);
    true -> count_bulbs(I + 1, N, VisTuple, Count)
  end;
count_bulbs(_I, _N, _VisTuple, Count) ->
  Count.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec min_lights(lights :: [integer]) :: integer
  def min_lights(lights) do
    n = length(lights)

    diff = Enum.with_index(lights)
    |> Enum.reduce(%{}, fn {v, i}, acc ->
      if v > 0 do
        start_idx = max(0, i - v)
        end_idx = min(n - 1, i + v)
        acc
        |> Map.update(start_idx, 1, &(&1 + 1))
        |> Map.update(end_idx + 1, -1, &(&1 - 1))
      else
        acc
      end
    end)

    {is_visible_list, _} = Enum.reduce(0..(n - 1), {[], 0}, fn i, {acc, current} ->
      new_current = current + Map.get(diff, i, 0)
      {[new_current > 0 | acc], new_current}
    end)

    vis_tuple = is_visible_list |> Enum.reverse() |> List.to_tuple()

    greedy(0, n, vis_tuple, 0)
  end

  defp greedy(i, n, _vis_tuple, count) when i >= n, do: count
  defp greedy(i, n, vis_tuple, count) do
    if elem(vis_tuple, i) do
      greedy(i + 1, n, vis_tuple, count)
    else
      greedy(i + 3, n, vis_tuple, count + 1)
    end
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(n), where n is the length of the road. We perform one pass to populate the difference array, another pass to calculate visibility status using prefix sums, and a final pass to greedily place additional bulbs.
- **Space Complexity:** O(n) to store the visibility status and the difference array for the n positions on the road.
