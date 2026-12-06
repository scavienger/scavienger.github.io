---
layout: post
title: "Valid Arrangement of Pairs"
date: 2026-12-06 09:00:00 +0900
categories: [LeetCode, Hard]
tags: ["Array", "Depth-First Search", "Graph Theory", "Eulerian Circuit", "Eulerian Path", "Semi-Eulerian Graph"]
difficulty: Hard
leetcode_url: https://leetcode.com/problems/valid-arrangement-of-pairs/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    vector<vector<int>> validArrangement(vector<vector<int>>&\
        \ pairs) {\n        unordered_map<int, vector<int>> adj;\n        unordered_map<int,\
        \ int> inDegree, outDegree;\n\n        for (const auto& pair : pairs) {\n  \
        \          adj[pair[0]].push_back(pair[1]);\n            outDegree[pair[0]]++;\n\
        \            inDegree[pair[1]]++;\n        }\n\n        int startNode = pairs[0][0];\n\
        \        for (const auto& [node, out] : outDegree) {\n            if (out -\
        \ inDegree[node] == 1) {\n                startNode = node;\n              \
        \  break;\n            }\n        }\n\n        vector<int> path;\n        vector<int>\
        \ stk = {startNode};\n\n        while (!stk.empty()) {\n            int curr\
        \ = stk.back();\n            if (!adj[curr].empty()) {\n                int\
        \ nextNode = adj[curr].back();\n                adj[curr].pop_back();\n    \
        \            stk.push_back(nextNode);\n            } else {\n              \
        \  path.push_back(curr);\n                stk.pop_back();\n            }\n \
        \       }\n\n        reverse(path.begin(), path.end());\n\n        vector<vector<int>>\
        \ result;\n        result.reserve(pairs.size());\n        for (int i = 0; i\
        \ < (int)path.size() - 1; ++i) {\n            result.push_back({path[i], path[i\
        \ + 1]});\n        }\n\n        return result;\n    }\n};"
      java: "class Solution {\n    public int[][] validArrangement(int[][] pairs) {\n\
        \        Map<Integer, Deque<Integer>> adj = new HashMap<>();\n        Map<Integer,\
        \ Integer> inDegree = new HashMap<>();\n        Map<Integer, Integer> outDegree\
        \ = new HashMap<>();\n\n        for (int[] pair : pairs) {\n            adj.computeIfAbsent(pair[0],\
        \ k -> new ArrayDeque<>()).add(pair[1]);\n            outDegree.put(pair[0],\
        \ outDegree.getOrDefault(pair[0], 0) + 1);\n            inDegree.put(pair[1],\
        \ inDegree.getOrDefault(pair[1], 0) + 1);\n        }\n\n        int startNode\
        \ = pairs[0][0];\n        for (int node : outDegree.keySet()) {\n          \
        \  if (outDegree.get(node) - inDegree.getOrDefault(node, 0) == 1) {\n      \
        \          startNode = node;\n                break;\n            }\n      \
        \  }\n\n        List<Integer> path = new ArrayList<>();\n        Deque<Integer>\
        \ stack = new ArrayDeque<>();\n        stack.push(startNode);\n\n        while\
        \ (!stack.isEmpty()) {\n            int curr = stack.peek();\n            Deque<Integer>\
        \ neighbors = adj.get(curr);\n            if (neighbors != null && !neighbors.isEmpty())\
        \ {\n                stack.push(neighbors.pollFirst());\n            } else\
        \ {\n                path.add(stack.pop());\n            }\n        }\n\n  \
        \      Collections.reverse(path);\n\n        int[][] result = new int[pairs.length][2];\n\
        \        for (int i = 0; i < path.size() - 1; i++) {\n            result[i][0]\
        \ = path.get(i);\n            result[i][1] = path.get(i + 1);\n        }\n\n\
        \        return result;\n    }\n}"
      python: "class Solution(object):\n    def validArrangement(self, pairs):\n   \
        \     \"\"\"\n        :type pairs: List[List[int]]\n        :rtype: List[List[int]]\n\
        \        \"\"\"\n        from collections import defaultdict\n\n        adj\
        \ = defaultdict(list)\n        in_degree = defaultdict(int)\n        out_degree\
        \ = defaultdict(int)\n\n        for u, v in pairs:\n            adj[u].append(v)\n\
        \            out_degree[u] += 1\n            in_degree[v] += 1\n\n        start_node\
        \ = pairs[0][0]\n        for node in out_degree:\n            if out_degree[node]\
        \ - in_degree[node] == 1:\n                start_node = node\n             \
        \   break\n\n        path = []\n        stack = [start_node]\n\n        while\
        \ stack:\n            curr = stack[-1]\n            if adj[curr]:\n        \
        \        stack.append(adj[curr].pop())\n            else:\n                path.append(stack.pop())\n\
        \n        path.reverse()\n        return [[path[i], path[i + 1]] for i in range(len(path)\
        \ - 1)]"
      python3: "class Solution:\n    def validArrangement(self, pairs: list[list[int]])\
        \ -> list[list[int]]:\n        from collections import defaultdict\n\n     \
        \   adj = defaultdict(list)\n        in_degree = defaultdict(int)\n        out_degree\
        \ = defaultdict(int)\n\n        for u, v in pairs:\n            adj[u].append(v)\n\
        \            out_degree[u] += 1\n            in_degree[v] += 1\n\n        start_node\
        \ = pairs[0][0]\n        for node in out_degree:\n            if out_degree[node]\
        \ - in_degree[node] == 1:\n                start_node = node\n             \
        \   break\n\n        path = []\n        stack = [start_node]\n\n        while\
        \ stack:\n            curr = stack[-1]\n            if adj[curr]:\n        \
        \        stack.append(adj[curr].pop())\n            else:\n                path.append(stack.pop())\n\
        \n        path.reverse()\n        return [[path[i], path[i + 1]] for i in range(len(path)\
        \ - 1)]"
      c: "/**\n * Return an array of arrays of size *returnSize.\n * The sizes of the\
        \ arrays are returned as *returnColumnSizes array.\n * Note: Both returned array\
        \ and *columnSizes array must be malloced, assume caller calls free().\n */\n\
        #include <stdlib.h>\n#include <string.h>\n\nstatic int compareInts(const void*\
        \ a, const void* b) {\n    int x = *(const int*)a;\n    int y = *(const int*)b;\n\
        \    if (x < y) return -1;\n    if (x > y) return 1;\n    return 0;\n}\n\nstatic\
        \ int findIndex(int val, const int* arr, int size) {\n    int left = 0, right\
        \ = size - 1;\n    while (left <= right) {\n        int mid = left + (right\
        \ - left) / 2;\n        if (arr[mid] == val) return mid;\n        if (arr[mid]\
        \ < val) left = mid + 1;\n        else right = mid - 1;\n    }\n    return -1;\n\
        }\n\nint** validArrangement(int** pairs, int pairsSize, int* pairsColSize, int*\
        \ returnSize, int** returnColumnSizes) {\n    int totalCoords = pairsSize *\
        \ 2;\n    int* coords = (int*)malloc(totalCoords * sizeof(int));\n    for (int\
        \ i = 0; i < pairsSize; i++) {\n        coords[2 * i] = pairs[i][0];\n     \
        \   coords[2 * i + 1] = pairs[i][1];\n    }\n\n    qsort(coords, totalCoords,\
        \ sizeof(int), compareInts);\n\n    int numUnique = 0;\n    for (int i = 0;\
        \ i < totalCoords; i++) {\n        if (i == 0 || coords[i] != coords[i - 1])\
        \ {\n            coords[numUnique++] = coords[i];\n        }\n    }\n\n    int*\
        \ inDegree = (int*)calloc(numUnique, sizeof(int));\n    int* outDegree = (int*)calloc(numUnique,\
        \ sizeof(int));\n    int* head = (int*)calloc(numUnique + 1, sizeof(int));\n\
        \n    for (int i = 0; i < pairsSize; i++) {\n        int u = findIndex(pairs[i][0],\
        \ coords, numUnique);\n        int v = findIndex(pairs[i][1], coords, numUnique);\n\
        \        outDegree[u]++;\n        inDegree[v]++;\n        head[u + 1]++;\n \
        \   }\n\n    for (int i = 0; i < numUnique; i++) {\n        head[i + 1] += head[i];\n\
        \    }\n\n    int* curPos = (int*)malloc(numUnique * sizeof(int));\n    memcpy(curPos,\
        \ head, numUnique * sizeof(int));\n\n    int* edgeTo = (int*)malloc(pairsSize\
        \ * sizeof(int));\n    for (int i = 0; i < pairsSize; i++) {\n        int u\
        \ = findIndex(pairs[i][0], coords, numUnique);\n        int v = findIndex(pairs[i][1],\
        \ coords, numUnique);\n        edgeTo[curPos[u]++] = v;\n    }\n\n    int startNode\
        \ = findIndex(pairs[0][0], coords, numUnique);\n    for (int i = 0; i < numUnique;\
        \ i++) {\n        if (outDegree[i] - inDegree[i] == 1) {\n            startNode\
        \ = i;\n            break;\n        }\n    }\n\n    int* edgePtr = (int*)malloc(numUnique\
        \ * sizeof(int));\n    memcpy(edgePtr, head, numUnique * sizeof(int));\n\n \
        \   int* stack = (int*)malloc((pairsSize + 1) * sizeof(int));\n    int stackTop\
        \ = 0;\n    stack[stackTop++] = startNode;\n\n    int* path = (int*)malloc((pairsSize\
        \ + 1) * sizeof(int));\n    int pathLen = 0;\n\n    while (stackTop > 0) {\n\
        \        int curr = stack[stackTop - 1];\n        if (edgePtr[curr] < head[curr\
        \ + 1]) {\n            stack[stackTop++] = edgeTo[edgePtr[curr]++];\n      \
        \  } else {\n            path[pathLen++] = stack[--stackTop];\n        }\n \
        \   }\n\n    *returnSize = pairsSize;\n    *returnColumnSizes = (int*)malloc(pairsSize\
        \ * sizeof(int));\n    int** result = (int**)malloc(pairsSize * sizeof(int*));\n\
        \n    for (int i = 0; i < pairsSize; i++) {\n        (*returnColumnSizes)[i]\
        \ = 2;\n        result[i] = (int*)malloc(2 * sizeof(int));\n        result[i][0]\
        \ = coords[path[pathLen - 1 - i]];\n        result[i][1] = coords[path[pathLen\
        \ - 2 - i]];\n    }\n\n    free(coords);\n    free(inDegree);\n    free(outDegree);\n\
        \    free(head);\n    free(curPos);\n    free(edgeTo);\n    free(edgePtr);\n\
        \    free(stack);\n    free(path);\n\n    return result;\n}"
      csharp: "using System;\nusing System.Collections.Generic;\n\npublic class Solution\
        \ {\n    public int[][] ValidArrangement(int[][] pairs) {\n        var adj =\
        \ new Dictionary<int, Stack<int>>();\n        var inDegree = new Dictionary<int,\
        \ int>();\n        var outDegree = new Dictionary<int, int>();\n\n        foreach\
        \ (var pair in pairs) {\n            int u = pair[0];\n            int v = pair[1];\n\
        \            if (!adj.ContainsKey(u)) {\n                adj[u] = new Stack<int>();\n\
        \            }\n            adj[u].Push(v);\n\n            outDegree[u] = outDegree.GetValueOrDefault(u,\
        \ 0) + 1;\n            inDegree[v] = inDegree.GetValueOrDefault(v, 0) + 1;\n\
        \        }\n\n        int startNode = pairs[0][0];\n        foreach (var kvp\
        \ in outDegree) {\n            int node = kvp.Key;\n            int outDeg =\
        \ kvp.Value;\n            int inDeg = inDegree.GetValueOrDefault(node, 0);\n\
        \            if (outDeg - inDeg == 1) {\n                startNode = node;\n\
        \                break;\n            }\n        }\n\n        var path = new\
        \ List<int>();\n        var stack = new Stack<int>();\n        stack.Push(startNode);\n\
        \n        while (stack.Count > 0) {\n            int curr = stack.Peek();\n\
        \            if (adj.TryGetValue(curr, out var neighbors) && neighbors.Count\
        \ > 0) {\n                stack.Push(neighbors.Pop());\n            } else {\n\
        \                path.Add(stack.Pop());\n            }\n        }\n\n      \
        \  path.Reverse();\n        int n = pairs.Length;\n        int[][] result =\
        \ new int[n][];\n        for (int i = 0; i < n; i++) {\n            result[i]\
        \ = new int[] { path[i], path[i + 1] };\n        }\n\n        return result;\n\
        \    }\n}"
      javascript: "/**\n * @param {number[][]} pairs\n * @return {number[][]}\n */\n\
        var validArrangement = function(pairs) {\n    const adj = new Map();\n    const\
        \ inDegree = new Map();\n    const outDegree = new Map();\n\n    for (let i\
        \ = 0; i < pairs.length; i++) {\n        const u = pairs[i][0];\n        const\
        \ v = pairs[i][1];\n        if (!adj.has(u)) adj.set(u, []);\n        adj.get(u).push(v);\n\
        \        outDegree.set(u, (outDegree.get(u) || 0) + 1);\n        inDegree.set(v,\
        \ (inDegree.get(v) || 0) + 1);\n    }\n\n    let startNode = pairs[0][0];\n\
        \    for (const [node, outDeg] of outDegree.entries()) {\n        const inDeg\
        \ = inDegree.get(node) || 0;\n        if (outDeg - inDeg === 1) {\n        \
        \    startNode = node;\n            break;\n        }\n    }\n\n    const path\
        \ = [];\n    const stack = [startNode];\n\n    while (stack.length > 0) {\n\
        \        const curr = stack[stack.length - 1];\n        const neighbors = adj.get(curr);\n\
        \        if (neighbors && neighbors.length > 0) {\n            stack.push(neighbors.pop());\n\
        \        } else {\n            path.push(stack.pop());\n        }\n    }\n\n\
        \    path.reverse();\n    const result = new Array(pairs.length);\n    for (let\
        \ i = 0; i < path.length - 1; i++) {\n        result[i] = [path[i], path[i +\
        \ 1]];\n    }\n\n    return result;\n};"
      typescript: "function validArrangement(pairs: number[][]): number[][] {\n    const\
        \ adj = new Map<number, number[]>();\n    const inDegree = new Map<number, number>();\n\
        \    const outDegree = new Map<number, number>();\n\n    for (const [u, v] of\
        \ pairs) {\n        let neighbors = adj.get(u);\n        if (!neighbors) {\n\
        \            neighbors = [];\n            adj.set(u, neighbors);\n        }\n\
        \        neighbors.push(v);\n        outDegree.set(u, (outDegree.get(u) || 0)\
        \ + 1);\n        inDegree.set(v, (inDegree.get(v) || 0) + 1);\n    }\n\n   \
        \ let startNode = pairs[0][0];\n    for (const [node, outDeg] of outDegree.entries())\
        \ {\n        const inDeg = inDegree.get(node) || 0;\n        if (outDeg - inDeg\
        \ === 1) {\n            startNode = node;\n            break;\n        }\n \
        \   }\n\n    const path: number[] = [];\n    const stack: number[] = [startNode];\n\
        \n    while (stack.length > 0) {\n        const curr = stack[stack.length -\
        \ 1];\n        const neighbors = adj.get(curr);\n        if (neighbors && neighbors.length\
        \ > 0) {\n            stack.push(neighbors.pop()!);\n        } else {\n    \
        \        path.push(stack.pop()!);\n        }\n    }\n\n    path.reverse();\n\
        \    const result: number[][] = [];\n    for (let i = 0; i < path.length - 1;\
        \ i++) {\n        result.push([path[i], path[i + 1]]);\n    }\n    return result;\n\
        };"
      php: "class Solution {\n\n    /**\n     * @param Integer[][] $pairs\n     * @return\
        \ Integer[][]\n     */\n    function validArrangement($pairs) {\n        $adj\
        \ = [];\n        $inDegree = [];\n        $outDegree = [];\n\n        foreach\
        \ ($pairs as $pair) {\n            $u = $pair[0];\n            $v = $pair[1];\n\
        \            $adj[$u][] = $v;\n            $outDegree[$u] = ($outDegree[$u]\
        \ ?? 0) + 1;\n            $inDegree[$v] = ($inDegree[$v] ?? 0) + 1;\n      \
        \  }\n\n        $startNode = $pairs[0][0];\n        foreach ($outDegree as $node\
        \ => $outDeg) {\n            $inDeg = $inDegree[$node] ?? 0;\n            if\
        \ ($outDeg - $inDeg === 1) {\n                $startNode = $node;\n        \
        \        break;\n            }\n        }\n\n        $path = [];\n        $stack\
        \ = [$startNode];\n\n        while (!empty($stack)) {\n            $curr = end($stack);\n\
        \            if (!empty($adj[$curr])) {\n                $stack[] = array_pop($adj[$curr]);\n\
        \            } else {\n                $path[] = array_pop($stack);\n      \
        \      }\n        }\n\n        $path = array_reverse($path);\n        $result\
        \ = [];\n        $len = count($path);\n        for ($i = 0; $i < $len - 1; $i++)\
        \ {\n            $result[] = [$path[$i], $path[$i + 1]];\n        }\n      \
        \  return $result;\n    }\n}"
      swift: "class Solution {\n    func validArrangement(_ pairs: [[Int]]) -> [[Int]]\
        \ {\n        var adj = [Int: [Int]]()\n        var inDegree = [Int: Int]()\n\
        \        var outDegree = [Int: Int]()\n\n        for pair in pairs {\n     \
        \       let u = pair[0]\n            let v = pair[1]\n            adj[u, default:\
        \ []].append(v)\n            outDegree[u, default: 0] += 1\n            inDegree[v,\
        \ default: 0] += 1\n        }\n\n        var startNode = pairs[0][0]\n     \
        \   for (node, out) in outDegree {\n            let `in` = inDegree[node, default:\
        \ 0]\n            if out - `in` == 1 {\n                startNode = node\n \
        \               break\n            }\n        }\n\n        var path = [Int]()\n\
        \        var stack = [startNode]\n\n        while !stack.isEmpty {\n       \
        \     let curr = stack.last!\n            if var neighbors = adj[curr], !neighbors.isEmpty\
        \ {\n                let nextNode = neighbors.removeLast()\n               \
        \ adj[curr] = neighbors\n                stack.append(nextNode)\n          \
        \  } else {\n                path.append(stack.removeLast())\n            }\n\
        \        }\n\n        path.reverse()\n        var result = [[Int]]()\n     \
        \   result.reserveCapacity(path.count - 1)\n        for i in 0..<(path.count\
        \ - 1) {\n            result.append([path[i], path[i + 1]])\n        }\n   \
        \     return result\n    }\n}"
      kotlin: "class Solution {\n    fun validArrangement(pairs: Array<IntArray>): Array<IntArray>\
        \ {\n        val adj = HashMap<Int, ArrayDeque<Int>>()\n        val inDegree\
        \ = HashMap<Int, Int>()\n        val outDegree = HashMap<Int, Int>()\n\n   \
        \     for (pair in pairs) {\n            val u = pair[0]\n            val v\
        \ = pair[1]\n            adj.computeIfAbsent(u) { ArrayDeque() }.add(v)\n  \
        \          outDegree[u] = outDegree.getOrDefault(u, 0) + 1\n            inDegree[v]\
        \ = inDegree.getOrDefault(v, 0) + 1\n        }\n\n        var startNode = pairs[0][0]\n\
        \        for ((node, out) in outDegree) {\n            val `in` = inDegree.getOrDefault(node,\
        \ 0)\n            if (out - `in` == 1) {\n                startNode = node\n\
        \                break\n            }\n        }\n\n        val path = ArrayList<Int>()\n\
        \        val stack = ArrayDeque<Int>()\n        stack.addLast(startNode)\n\n\
        \        while (stack.isNotEmpty()) {\n            val curr = stack.last()\n\
        \            val neighbors = adj[curr]\n            if (neighbors != null &&\
        \ neighbors.isNotEmpty()) {\n                stack.addLast(neighbors.removeLast())\n\
        \            } else {\n                path.add(stack.removeLast())\n      \
        \      }\n        }\n\n        path.reverse()\n        val result = Array(path.size\
        \ - 1) { IntArray(2) }\n        for (i in 0 until path.size - 1) {\n       \
        \     result[i][0] = path[i]\n            result[i][1] = path[i + 1]\n     \
        \   }\n        return result\n    }\n}"
      dart: "class Solution {\n  List<List<int>> validArrangement(List<List<int>> pairs)\
        \ {\n    Map<int, List<int>> adj = {};\n    Map<int, int> inDegree = {};\n \
        \   Map<int, int> outDegree = {};\n\n    for (var pair in pairs) {\n      int\
        \ u = pair[0];\n      int v = pair[1];\n      adj.putIfAbsent(u, () => []).add(v);\n\
        \      outDegree[u] = (outDegree[u] ?? 0) + 1;\n      inDegree[v] = (inDegree[v]\
        \ ?? 0) + 1;\n    }\n\n    int startNode = pairs[0][0];\n    for (var node in\
        \ outDegree.keys) {\n      if ((outDegree[node] ?? 0) - (inDegree[node] ?? 0)\
        \ == 1) {\n        startNode = node;\n        break;\n      }\n    }\n\n   \
        \ List<int> path = [];\n    List<int> stack = [startNode];\n\n    while (stack.isNotEmpty)\
        \ {\n      int curr = stack.last;\n      List<int>? neighbors = adj[curr];\n\
        \      if (neighbors != null && neighbors.isNotEmpty) {\n        stack.add(neighbors.removeLast());\n\
        \      } else {\n        path.add(stack.removeLast());\n      }\n    }\n\n \
        \   List<List<int>> result = [];\n    for (int i = path.length - 1; i > 0; i--)\
        \ {\n      result.add([path[i], path[i - 1]]);\n    }\n\n    return result;\n\
        \  }\n}"
      go: "func validArrangement(pairs [][]int) [][]int {\n    adj := make(map[int][]int)\n\
        \    inDegree := make(map[int]int)\n    outDegree := make(map[int]int)\n\n \
        \   for _, pair := range pairs {\n        u, v := pair[0], pair[1]\n       \
        \ adj[u] = append(adj[u], v)\n        outDegree[u]++\n        inDegree[v]++\n\
        \    }\n\n    startNode := pairs[0][0]\n    for node, outDeg := range outDegree\
        \ {\n        if outDeg - inDegree[node] == 1 {\n            startNode = node\n\
        \            break\n        }\n    }\n\n    stack := []int{startNode}\n    path\
        \ := make([]int, 0, len(pairs)+1)\n\n    for len(stack) > 0 {\n        curr\
        \ := stack[len(stack)-1]\n        neighbors := adj[curr]\n        if len(neighbors)\
        \ > 0 {\n            stack = append(stack, neighbors[len(neighbors)-1])\n  \
        \          adj[curr] = neighbors[:len(neighbors)-1]\n        } else {\n    \
        \        path = append(path, curr)\n            stack = stack[:len(stack)-1]\n\
        \        }\n    }\n\n    n := len(path)\n    result := make([][]int, n-1)\n\
        \    for i := 0; i < n-1; i++ {\n        result[i] = []int{path[n-1-i], path[n-2-i]}\n\
        \    }\n    return result\n}"
      ruby: "# @param {Integer[][]} pairs\n# @return {Integer[][]}\ndef valid_arrangement(pairs)\n\
        \  adj = Hash.new { |h, k| h[k] = [] }\n  in_degree = Hash.new(0)\n  out_degree\
        \ = Hash.new(0)\n\n  pairs.each do |u, v|\n    adj[u] << v\n    out_degree[u]\
        \ += 1\n    in_degree[v] += 1\n  end\n\n  start_node = pairs[0][0]\n  out_degree.each_key\
        \ do |node|\n    if out_degree[node] - in_degree[node] == 1\n      start_node\
        \ = node\n      break\n    end\n  end\n\n  stack = [start_node]\n  path = []\n\
        \n  until stack.empty?\n    curr = stack.last\n    if adj.key?(curr) && !adj[curr].empty?\n\
        \      stack << adj[curr].pop\n    else\n      path << stack.pop\n    end\n\
        \  end\n\n  path.reverse!\n  (0...path.length - 1).map { |i| [path[i], path[i\
        \ + 1]] }\nend"
      scala: "import scala.collection.mutable\n\nobject Solution {\n    def validArrangement(pairs:\
        \ Array[Array[Int]]): Array[Array[Int]] = {\n        val adj = mutable.Map[Int,\
        \ mutable.ArrayBuffer[Int]]()\n        val inDegree = mutable.Map[Int, Int]().withDefaultValue(0)\n\
        \        val outDegree = mutable.Map[Int, Int]().withDefaultValue(0)\n\n   \
        \     for (pair <- pairs) {\n            val u = pair(0)\n            val v\
        \ = pair(1)\n            adj.getOrElseUpdate(u, mutable.ArrayBuffer[Int]()).append(v)\n\
        \            outDegree(u) += 1\n            inDegree(v) += 1\n        }\n\n\
        \        var startNode = pairs(0)(0)\n        for ((node, outDeg) <- outDegree)\
        \ {\n            if (outDeg - inDegree(node) == 1) {\n                startNode\
        \ = node\n            }\n        }\n\n        val stack = mutable.ArrayBuffer[Int](startNode)\n\
        \        val path = mutable.ArrayBuffer[Int]()\n\n        while (stack.nonEmpty)\
        \ {\n            val curr = stack.last\n            adj.get(curr) match {\n\
        \                case Some(neighbors) if neighbors.nonEmpty =>\n           \
        \         stack.append(neighbors.remove(neighbors.length - 1))\n           \
        \     case _ =>\n                    path.append(stack.remove(stack.length -\
        \ 1))\n            }\n        }\n\n        val n = path.length\n        val\
        \ result = new Array[Array[Int]](n - 1)\n        for (i <- 0 until n - 1) {\n\
        \            result(i) = Array(path(n - 1 - i), path(n - 2 - i))\n        }\n\
        \        result\n    }\n}"
      rust: "use std::collections::HashMap;\n\nimpl Solution {\n    pub fn valid_arrangement(pairs:\
        \ Vec<Vec<i32>>) -> Vec<Vec<i32>> {\n        let n = pairs.len();\n        let\
        \ mut adj: HashMap<i32, Vec<i32>> = HashMap::with_capacity(n);\n        let\
        \ mut in_degree: HashMap<i32, i32> = HashMap::with_capacity(n);\n        let\
        \ mut out_degree: HashMap<i32, i32> = HashMap::with_capacity(n);\n\n       \
        \ for pair in &pairs {\n            let u = pair[0];\n            let v = pair[1];\n\
        \            adj.entry(u).or_default().push(v);\n            *out_degree.entry(u).or_default()\
        \ += 1;\n            *in_degree.entry(v).or_default() += 1;\n        }\n\n \
        \       let mut start_node = pairs[0][0];\n        for (&node, &out_d) in &out_degree\
        \ {\n            let in_d = in_degree.get(&node).copied().unwrap_or(0);\n  \
        \          if out_d - in_d == 1 {\n                start_node = node;\n    \
        \            break;\n            }\n        }\n\n        let mut stack = vec![start_node];\n\
        \        let mut path = Vec::with_capacity(n + 1);\n\n        while let Some(&curr)\
        \ = stack.last() {\n            if let Some(neighbors) = adj.get_mut(&curr)\
        \ {\n                if let Some(next) = neighbors.pop() {\n               \
        \     stack.push(next);\n                    continue;\n                }\n\
        \            }\n            path.push(stack.pop().unwrap());\n        }\n\n\
        \        path.reverse();\n\n        let mut result = Vec::with_capacity(n);\n\
        \        for i in 0..path.len() - 1 {\n            result.push(vec![path[i],\
        \ path[i + 1]]);\n        }\n        result\n    }\n}"
      racket: "(define/contract (valid-arrangement pairs)\n  (-> (listof (listof exact-integer?))\
        \ (listof (listof exact-integer?)))\n  (define adj (make-hash))\n  (define in-deg\
        \ (make-hash))\n  (define out-deg (make-hash))\n\n  (for ([p (in-list pairs)])\n\
        \    (define u (car p))\n    (define v (cadr p))\n    (hash-set! adj u (cons\
        \ v (hash-ref adj u '())))\n    (hash-set! out-deg u (add1 (hash-ref out-deg\
        \ u 0)))\n    (hash-set! in-deg v (add1 (hash-ref in-deg v 0))))\n\n  (define\
        \ start-node (caar pairs))\n  (for ([(u out-c) (in-hash out-deg)])\n    (when\
        \ (= (- out-c (hash-ref in-deg u 0)) 1)\n      (set! start-node u)))\n\n  (define\
        \ stack (list start-node))\n  (define path '())\n\n  (let loop ()\n    (when\
        \ (pair? stack)\n      (define curr (car stack))\n      (define neighbors (hash-ref\
        \ adj curr '()))\n      (if (pair? neighbors)\n          (begin\n          \
        \  (hash-set! adj curr (cdr neighbors))\n            (set! stack (cons (car\
        \ neighbors) stack))\n            (loop))\n          (begin\n            (set!\
        \ stack (cdr stack))\n            (set! path (cons curr path))\n           \
        \ (loop)))))\n\n  (let to-pairs ([lst path] [acc '()])\n    (if (or (null? lst)\
        \ (null? (cdr lst)))\n        (reverse acc)\n        (to-pairs (cdr lst) (cons\
        \ (list (car lst) (cadr lst)) acc)))))"
      erlang: "-spec valid_arrangement(Pairs :: [[integer()]]) -> [[integer()]].\nvalid_arrangement(Pairs)\
        \ ->\n    {Adj, InDeg, OutDeg} = lists:foldl(\n        fun([U, V], {A, In, Out})\
        \ ->\n            A1 = maps:update_with(U, fun(List) -> [V | List] end, [V],\
        \ A),\n            Out1 = maps:update_with(U, fun(C) -> C + 1 end, 1, Out),\n\
        \            In1 = maps:update_with(V, fun(C) -> C + 1 end, 1, In),\n      \
        \      {A1, In1, Out1}\n        end,\n        {#{}, #{}, #{}},\n        Pairs\n\
        \    ),\n    [[FirstU, _] | _] = Pairs,\n    StartNode = maps:fold(\n      \
        \  fun(U, OutC, Acc) ->\n            InC = maps:get(U, InDeg, 0),\n        \
        \    case OutC - InC of\n                1 -> U;\n                _ -> Acc\n\
        \            end\n        end,\n        FirstU,\n        OutDeg\n    ),\n  \
        \  Path = euler([StartNode], Adj, []),\n    to_pairs(Path, []).\n\neuler([],\
        \ _Adj, Path) ->\n    Path;\neuler([Curr | RestStack], Adj, Path) ->\n    case\
        \ maps:get(Curr, Adj, []) of\n        [Next | RestAdj] ->\n            euler([Next,\
        \ Curr | RestStack], maps:put(Curr, RestAdj, Adj), Path);\n        [] ->\n \
        \           euler(RestStack, Adj, [Curr | Path])\n    end.\n\nto_pairs([U, V\
        \ | Rest], Acc) ->\n    to_pairs([V | Rest], [[U, V] | Acc]);\nto_pairs([_],\
        \ Acc) ->\n    lists:reverse(Acc);\nto_pairs([], Acc) ->\n    lists:reverse(Acc)."
      elixir: "defmodule Solution do\n  @spec valid_arrangement(pairs :: [[integer]])\
        \ :: [[integer]]\n  def valid_arrangement(pairs) do\n    {adj, in_deg, out_deg}\
        \ = \n      Enum.reduce(pairs, {%{}, %{}, %{}}, fn [u, v], {adj_acc, in_acc,\
        \ out_acc} ->\n        {\n          Map.update(adj_acc, u, [v], &[v | &1]),\n\
        \          Map.update(in_acc, v, 1, &(&1 + 1)),\n          Map.update(out_acc,\
        \ u, 1, &(&1 + 1))\n        }\n      end)\n\n    [[first_u, _] | _] = pairs\n\
        \n    start_node =\n      Enum.reduce(out_deg, first_u, fn {u, out_c}, acc ->\n\
        \        in_c = Map.get(in_deg, u, 0)\n        if out_c - in_c == 1, do: u,\
        \ else: acc\n      end)\n\n    path = euler([start_node], adj, [])\n    to_pairs(path,\
        \ [])\n  end\n\n  defp euler([], _adj, path), do: path\n\n  defp euler([curr\
        \ | rest_stack] = stack, adj, path) do\n    case Map.get(adj, curr, []) do\n\
        \      [next | rest_adj] ->\n        euler([next | stack], Map.put(adj, curr,\
        \ rest_adj), path)\n\n      [] ->\n        euler(rest_stack, adj, [curr | path])\n\
        \    end\n  end\n\n  defp to_pairs([u, v | rest], acc) do\n    to_pairs([v |\
        \ rest], [[u, v] | acc])\n  end\n\n  defp to_pairs([_], acc), do: Enum.reverse(acc)\n\
        \  defp to_pairs([], acc), do: Enum.reverse(acc)\nend"
    approach: 'This problem can be modeled as finding an Eulerian path in a directed
      graph, where each pair [start, end] represents a directed edge from the vertex
      start to the vertex end. By Eulerian path properties, if every vertex has an equal
      in-degree and out-degree, any vertex with outgoing edges can serve as the starting
      point of an Eulerian circuit. Otherwise, exactly one vertex will have an out-degree
      that exceeds its in-degree by one (the unique start of the Eulerian path), and
      another vertex will have an in-degree that exceeds its out-degree by one (the
      end of the Eulerian path).


      To construct the path, we compute the in-degrees and out-degrees for all vertices
      while building the adjacency list. After identifying the appropriate starting
      node, we execute Hierholzer''s algorithm iteratively using a stack to prevent
      recursion depth issues. At each step, we traverse along available outgoing edges
      until reaching a node with no remaining unused edges. We then backtrack by popping
      from the stack into our path list. Reversing the collected node sequence gives
      the full Eulerian path, from which we can extract adjacent vertices to form the
      required sequence of pairs.'
    time_complexity: O(V + E) where E is the number of pairs and V is the number of
      unique vertices (bounded by 2E). Constructing the graph, finding the start node,
      and traversing all edges via Hierholzer's algorithm each run in linear time with
      respect to the number of edges.
    space_complexity: O(V + E) auxiliary space used to store the adjacency list, degree
      tracking hash maps, the traversal stack, and the resulting Eulerian path.
    elapsed_time: 117.29949522018433
    model: gemini-3.8-flash
    generated_at: '2026-12-06 05:09:06 '
---

## Problem #2097: Valid Arrangement of Pairs

**Difficulty:** Hard

**Topics:** Array, Depth-First Search, Graph Theory, Eulerian Circuit, Eulerian Path, Semi-Eulerian Graph

## Problem Description

<p>You are given a <strong>0-indexed</strong> 2D integer array <code>pairs</code> where <code>pairs[i] = [start<sub>i</sub>, end<sub>i</sub>]</code>. An arrangement of <code>pairs</code> is <strong>valid</strong> if for every index <code>i</code> where <code>1 &lt;= i &lt; pairs.length</code>, we have <code>end<sub>i-1</sub> == start<sub>i</sub></code>.</p>

<p>Return <em><strong>any</strong> valid arrangement of </em><code>pairs</code>.</p>

<p><strong>Note:</strong> The inputs will be generated such that there exists a valid arrangement of <code>pairs</code>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> pairs = [[5,1],[4,5],[11,9],[9,4]]
<strong>Output:</strong> [[11,9],[9,4],[4,5],[5,1]]
<strong>Explanation:
</strong>This is a valid arrangement since end<sub>i-1</sub> always equals start<sub>i</sub>.
end<sub>0</sub> = 9 == 9 = start<sub>1</sub> 
end<sub>1</sub> = 4 == 4 = start<sub>2</sub>
end<sub>2</sub> = 5 == 5 = start<sub>3</sub>
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> pairs = [[1,3],[3,2],[2,1]]
<strong>Output:</strong> [[1,3],[3,2],[2,1]]
<strong>Explanation:</strong>
This is a valid arrangement since end<sub>i-1</sub> always equals start<sub>i</sub>.
end<sub>0</sub> = 3 == 3 = start<sub>1</sub>
end<sub>1</sub> = 2 == 2 = start<sub>2</sub>
The arrangements [[2,1],[1,3],[3,2]] and [[3,2],[2,1],[1,3]] are also valid.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> pairs = [[1,2],[1,3],[2,1]]
<strong>Output:</strong> [[1,2],[2,1],[1,3]]
<strong>Explanation:</strong>
This is a valid arrangement since end<sub>i-1</sub> always equals start<sub>i</sub>.
end<sub>0</sub> = 2 == 2 = start<sub>1</sub>
end<sub>1</sub> = 1 == 1 = start<sub>2</sub>
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= pairs.length &lt;= 10<sup>5</sup></code></li>
	<li><code>pairs[i].length == 2</code></li>
	<li><code>0 &lt;= start<sub>i</sub>, end<sub>i</sub> &lt;= 10<sup>9</sup></code></li>
	<li><code>start<sub>i</sub> != end<sub>i</sub></code></li>
	<li>No two pairs are exactly the same.</li>
	<li>There <strong>exists</strong> a valid arrangement of <code>pairs</code>.</li>
</ul>


## Hints

1. Could you convert this into a graph problem?

2. Consider the pairs as edges and each number as a node.

3. We have to find an Eulerian path of this graph. Hierholzer’s algorithm can be used.

## ✨ AI-Generated Solution (gemini-3.8-flash)

### Approach

This problem can be modeled as finding an Eulerian path in a directed graph, where each pair [start, end] represents a directed edge from the vertex start to the vertex end. By Eulerian path properties, if every vertex has an equal in-degree and out-degree, any vertex with outgoing edges can serve as the starting point of an Eulerian circuit. Otherwise, exactly one vertex will have an out-degree that exceeds its in-degree by one (the unique start of the Eulerian path), and another vertex will have an in-degree that exceeds its out-degree by one (the end of the Eulerian path).

To construct the path, we compute the in-degrees and out-degrees for all vertices while building the adjacency list. After identifying the appropriate starting node, we execute Hierholzer's algorithm iteratively using a stack to prevent recursion depth issues. At each step, we traverse along available outgoing edges until reaching a node with no remaining unused edges. We then backtrack by popping from the stack into our path list. Reversing the collected node sequence gives the full Eulerian path, from which we can extract adjacent vertices to form the required sequence of pairs.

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
    vector<vector<int>> validArrangement(vector<vector<int>>& pairs) {
        unordered_map<int, vector<int>> adj;
        unordered_map<int, int> inDegree, outDegree;

        for (const auto& pair : pairs) {
            adj[pair[0]].push_back(pair[1]);
            outDegree[pair[0]]++;
            inDegree[pair[1]]++;
        }

        int startNode = pairs[0][0];
        for (const auto& [node, out] : outDegree) {
            if (out - inDegree[node] == 1) {
                startNode = node;
                break;
            }
        }

        vector<int> path;
        vector<int> stk = {startNode};

        while (!stk.empty()) {
            int curr = stk.back();
            if (!adj[curr].empty()) {
                int nextNode = adj[curr].back();
                adj[curr].pop_back();
                stk.push_back(nextNode);
            } else {
                path.push_back(curr);
                stk.pop_back();
            }
        }

        reverse(path.begin(), path.end());

        vector<vector<int>> result;
        result.reserve(pairs.size());
        for (int i = 0; i < (int)path.size() - 1; ++i) {
            result.push_back({path[i], path[i + 1]});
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
    public int[][] validArrangement(int[][] pairs) {
        Map<Integer, Deque<Integer>> adj = new HashMap<>();
        Map<Integer, Integer> inDegree = new HashMap<>();
        Map<Integer, Integer> outDegree = new HashMap<>();

        for (int[] pair : pairs) {
            adj.computeIfAbsent(pair[0], k -> new ArrayDeque<>()).add(pair[1]);
            outDegree.put(pair[0], outDegree.getOrDefault(pair[0], 0) + 1);
            inDegree.put(pair[1], inDegree.getOrDefault(pair[1], 0) + 1);
        }

        int startNode = pairs[0][0];
        for (int node : outDegree.keySet()) {
            if (outDegree.get(node) - inDegree.getOrDefault(node, 0) == 1) {
                startNode = node;
                break;
            }
        }

        List<Integer> path = new ArrayList<>();
        Deque<Integer> stack = new ArrayDeque<>();
        stack.push(startNode);

        while (!stack.isEmpty()) {
            int curr = stack.peek();
            Deque<Integer> neighbors = adj.get(curr);
            if (neighbors != null && !neighbors.isEmpty()) {
                stack.push(neighbors.pollFirst());
            } else {
                path.add(stack.pop());
            }
        }

        Collections.reverse(path);

        int[][] result = new int[pairs.length][2];
        for (int i = 0; i < path.size() - 1; i++) {
            result[i][0] = path.get(i);
            result[i][1] = path.get(i + 1);
        }

        return result;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def validArrangement(self, pairs):
        """
        :type pairs: List[List[int]]
        :rtype: List[List[int]]
        """
        from collections import defaultdict

        adj = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)

        for u, v in pairs:
            adj[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1

        start_node = pairs[0][0]
        for node in out_degree:
            if out_degree[node] - in_degree[node] == 1:
                start_node = node
                break

        path = []
        stack = [start_node]

        while stack:
            curr = stack[-1]
            if adj[curr]:
                stack.append(adj[curr].pop())
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        from collections import defaultdict

        adj = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)

        for u, v in pairs:
            adj[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1

        start_node = pairs[0][0]
        for node in out_degree:
            if out_degree[node] - in_degree[node] == 1:
                start_node = node
                break

        path = []
        stack = [start_node]

        while stack:
            curr = stack[-1]
            if adj[curr]:
                stack.append(adj[curr].pop())
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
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
#include <stdlib.h>
#include <string.h>

static int compareInts(const void* a, const void* b) {
    int x = *(const int*)a;
    int y = *(const int*)b;
    if (x < y) return -1;
    if (x > y) return 1;
    return 0;
}

static int findIndex(int val, const int* arr, int size) {
    int left = 0, right = size - 1;
    while (left <= right) {
        int mid = left + (right - left) / 2;
        if (arr[mid] == val) return mid;
        if (arr[mid] < val) left = mid + 1;
        else right = mid - 1;
    }
    return -1;
}

int** validArrangement(int** pairs, int pairsSize, int* pairsColSize, int* returnSize, int** returnColumnSizes) {
    int totalCoords = pairsSize * 2;
    int* coords = (int*)malloc(totalCoords * sizeof(int));
    for (int i = 0; i < pairsSize; i++) {
        coords[2 * i] = pairs[i][0];
        coords[2 * i + 1] = pairs[i][1];
    }

    qsort(coords, totalCoords, sizeof(int), compareInts);

    int numUnique = 0;
    for (int i = 0; i < totalCoords; i++) {
        if (i == 0 || coords[i] != coords[i - 1]) {
            coords[numUnique++] = coords[i];
        }
    }

    int* inDegree = (int*)calloc(numUnique, sizeof(int));
    int* outDegree = (int*)calloc(numUnique, sizeof(int));
    int* head = (int*)calloc(numUnique + 1, sizeof(int));

    for (int i = 0; i < pairsSize; i++) {
        int u = findIndex(pairs[i][0], coords, numUnique);
        int v = findIndex(pairs[i][1], coords, numUnique);
        outDegree[u]++;
        inDegree[v]++;
        head[u + 1]++;
    }

    for (int i = 0; i < numUnique; i++) {
        head[i + 1] += head[i];
    }

    int* curPos = (int*)malloc(numUnique * sizeof(int));
    memcpy(curPos, head, numUnique * sizeof(int));

    int* edgeTo = (int*)malloc(pairsSize * sizeof(int));
    for (int i = 0; i < pairsSize; i++) {
        int u = findIndex(pairs[i][0], coords, numUnique);
        int v = findIndex(pairs[i][1], coords, numUnique);
        edgeTo[curPos[u]++] = v;
    }

    int startNode = findIndex(pairs[0][0], coords, numUnique);
    for (int i = 0; i < numUnique; i++) {
        if (outDegree[i] - inDegree[i] == 1) {
            startNode = i;
            break;
        }
    }

    int* edgePtr = (int*)malloc(numUnique * sizeof(int));
    memcpy(edgePtr, head, numUnique * sizeof(int));

    int* stack = (int*)malloc((pairsSize + 1) * sizeof(int));
    int stackTop = 0;
    stack[stackTop++] = startNode;

    int* path = (int*)malloc((pairsSize + 1) * sizeof(int));
    int pathLen = 0;

    while (stackTop > 0) {
        int curr = stack[stackTop - 1];
        if (edgePtr[curr] < head[curr + 1]) {
            stack[stackTop++] = edgeTo[edgePtr[curr]++];
        } else {
            path[pathLen++] = stack[--stackTop];
        }
    }

    *returnSize = pairsSize;
    *returnColumnSizes = (int*)malloc(pairsSize * sizeof(int));
    int** result = (int**)malloc(pairsSize * sizeof(int*));

    for (int i = 0; i < pairsSize; i++) {
        (*returnColumnSizes)[i] = 2;
        result[i] = (int*)malloc(2 * sizeof(int));
        result[i][0] = coords[path[pathLen - 1 - i]];
        result[i][1] = coords[path[pathLen - 2 - i]];
    }

    free(coords);
    free(inDegree);
    free(outDegree);
    free(head);
    free(curPos);
    free(edgeTo);
    free(edgePtr);
    free(stack);
    free(path);

    return result;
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
    public int[][] ValidArrangement(int[][] pairs) {
        var adj = new Dictionary<int, Stack<int>>();
        var inDegree = new Dictionary<int, int>();
        var outDegree = new Dictionary<int, int>();

        foreach (var pair in pairs) {
            int u = pair[0];
            int v = pair[1];
            if (!adj.ContainsKey(u)) {
                adj[u] = new Stack<int>();
            }
            adj[u].Push(v);

            outDegree[u] = outDegree.GetValueOrDefault(u, 0) + 1;
            inDegree[v] = inDegree.GetValueOrDefault(v, 0) + 1;
        }

        int startNode = pairs[0][0];
        foreach (var kvp in outDegree) {
            int node = kvp.Key;
            int outDeg = kvp.Value;
            int inDeg = inDegree.GetValueOrDefault(node, 0);
            if (outDeg - inDeg == 1) {
                startNode = node;
                break;
            }
        }

        var path = new List<int>();
        var stack = new Stack<int>();
        stack.Push(startNode);

        while (stack.Count > 0) {
            int curr = stack.Peek();
            if (adj.TryGetValue(curr, out var neighbors) && neighbors.Count > 0) {
                stack.Push(neighbors.Pop());
            } else {
                path.Add(stack.Pop());
            }
        }

        path.Reverse();
        int n = pairs.Length;
        int[][] result = new int[n][];
        for (int i = 0; i < n; i++) {
            result[i] = new int[] { path[i], path[i + 1] };
        }

        return result;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
/**
 * @param {number[][]} pairs
 * @return {number[][]}
 */
var validArrangement = function(pairs) {
    const adj = new Map();
    const inDegree = new Map();
    const outDegree = new Map();

    for (let i = 0; i < pairs.length; i++) {
        const u = pairs[i][0];
        const v = pairs[i][1];
        if (!adj.has(u)) adj.set(u, []);
        adj.get(u).push(v);
        outDegree.set(u, (outDegree.get(u) || 0) + 1);
        inDegree.set(v, (inDegree.get(v) || 0) + 1);
    }

    let startNode = pairs[0][0];
    for (const [node, outDeg] of outDegree.entries()) {
        const inDeg = inDegree.get(node) || 0;
        if (outDeg - inDeg === 1) {
            startNode = node;
            break;
        }
    }

    const path = [];
    const stack = [startNode];

    while (stack.length > 0) {
        const curr = stack[stack.length - 1];
        const neighbors = adj.get(curr);
        if (neighbors && neighbors.length > 0) {
            stack.push(neighbors.pop());
        } else {
            path.push(stack.pop());
        }
    }

    path.reverse();
    const result = new Array(pairs.length);
    for (let i = 0; i < path.length - 1; i++) {
        result[i] = [path[i], path[i + 1]];
    }

    return result;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function validArrangement(pairs: number[][]): number[][] {
    const adj = new Map<number, number[]>();
    const inDegree = new Map<number, number>();
    const outDegree = new Map<number, number>();

    for (const [u, v] of pairs) {
        let neighbors = adj.get(u);
        if (!neighbors) {
            neighbors = [];
            adj.set(u, neighbors);
        }
        neighbors.push(v);
        outDegree.set(u, (outDegree.get(u) || 0) + 1);
        inDegree.set(v, (inDegree.get(v) || 0) + 1);
    }

    let startNode = pairs[0][0];
    for (const [node, outDeg] of outDegree.entries()) {
        const inDeg = inDegree.get(node) || 0;
        if (outDeg - inDeg === 1) {
            startNode = node;
            break;
        }
    }

    const path: number[] = [];
    const stack: number[] = [startNode];

    while (stack.length > 0) {
        const curr = stack[stack.length - 1];
        const neighbors = adj.get(curr);
        if (neighbors && neighbors.length > 0) {
            stack.push(neighbors.pop()!);
        } else {
            path.push(stack.pop()!);
        }
    }

    path.reverse();
    const result: number[][] = [];
    for (let i = 0; i < path.length - 1; i++) {
        result.push([path[i], path[i + 1]]);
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
     * @param Integer[][] $pairs
     * @return Integer[][]
     */
    function validArrangement($pairs) {
        $adj = [];
        $inDegree = [];
        $outDegree = [];

        foreach ($pairs as $pair) {
            $u = $pair[0];
            $v = $pair[1];
            $adj[$u][] = $v;
            $outDegree[$u] = ($outDegree[$u] ?? 0) + 1;
            $inDegree[$v] = ($inDegree[$v] ?? 0) + 1;
        }

        $startNode = $pairs[0][0];
        foreach ($outDegree as $node => $outDeg) {
            $inDeg = $inDegree[$node] ?? 0;
            if ($outDeg - $inDeg === 1) {
                $startNode = $node;
                break;
            }
        }

        $path = [];
        $stack = [$startNode];

        while (!empty($stack)) {
            $curr = end($stack);
            if (!empty($adj[$curr])) {
                $stack[] = array_pop($adj[$curr]);
            } else {
                $path[] = array_pop($stack);
            }
        }

        $path = array_reverse($path);
        $result = [];
        $len = count($path);
        for ($i = 0; $i < $len - 1; $i++) {
            $result[] = [$path[$i], $path[$i + 1]];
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
    func validArrangement(_ pairs: [[Int]]) -> [[Int]] {
        var adj = [Int: [Int]]()
        var inDegree = [Int: Int]()
        var outDegree = [Int: Int]()

        for pair in pairs {
            let u = pair[0]
            let v = pair[1]
            adj[u, default: []].append(v)
            outDegree[u, default: 0] += 1
            inDegree[v, default: 0] += 1
        }

        var startNode = pairs[0][0]
        for (node, out) in outDegree {
            let `in` = inDegree[node, default: 0]
            if out - `in` == 1 {
                startNode = node
                break
            }
        }

        var path = [Int]()
        var stack = [startNode]

        while !stack.isEmpty {
            let curr = stack.last!
            if var neighbors = adj[curr], !neighbors.isEmpty {
                let nextNode = neighbors.removeLast()
                adj[curr] = neighbors
                stack.append(nextNode)
            } else {
                path.append(stack.removeLast())
            }
        }

        path.reverse()
        var result = [[Int]]()
        result.reserveCapacity(path.count - 1)
        for i in 0..<(path.count - 1) {
            result.append([path[i], path[i + 1]])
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
    fun validArrangement(pairs: Array<IntArray>): Array<IntArray> {
        val adj = HashMap<Int, ArrayDeque<Int>>()
        val inDegree = HashMap<Int, Int>()
        val outDegree = HashMap<Int, Int>()

        for (pair in pairs) {
            val u = pair[0]
            val v = pair[1]
            adj.computeIfAbsent(u) { ArrayDeque() }.add(v)
            outDegree[u] = outDegree.getOrDefault(u, 0) + 1
            inDegree[v] = inDegree.getOrDefault(v, 0) + 1
        }

        var startNode = pairs[0][0]
        for ((node, out) in outDegree) {
            val `in` = inDegree.getOrDefault(node, 0)
            if (out - `in` == 1) {
                startNode = node
                break
            }
        }

        val path = ArrayList<Int>()
        val stack = ArrayDeque<Int>()
        stack.addLast(startNode)

        while (stack.isNotEmpty()) {
            val curr = stack.last()
            val neighbors = adj[curr]
            if (neighbors != null && neighbors.isNotEmpty()) {
                stack.addLast(neighbors.removeLast())
            } else {
                path.add(stack.removeLast())
            }
        }

        path.reverse()
        val result = Array(path.size - 1) { IntArray(2) }
        for (i in 0 until path.size - 1) {
            result[i][0] = path[i]
            result[i][1] = path[i + 1]
        }
        return result
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  List<List<int>> validArrangement(List<List<int>> pairs) {
    Map<int, List<int>> adj = {};
    Map<int, int> inDegree = {};
    Map<int, int> outDegree = {};

    for (var pair in pairs) {
      int u = pair[0];
      int v = pair[1];
      adj.putIfAbsent(u, () => []).add(v);
      outDegree[u] = (outDegree[u] ?? 0) + 1;
      inDegree[v] = (inDegree[v] ?? 0) + 1;
    }

    int startNode = pairs[0][0];
    for (var node in outDegree.keys) {
      if ((outDegree[node] ?? 0) - (inDegree[node] ?? 0) == 1) {
        startNode = node;
        break;
      }
    }

    List<int> path = [];
    List<int> stack = [startNode];

    while (stack.isNotEmpty) {
      int curr = stack.last;
      List<int>? neighbors = adj[curr];
      if (neighbors != null && neighbors.isNotEmpty) {
        stack.add(neighbors.removeLast());
      } else {
        path.add(stack.removeLast());
      }
    }

    List<List<int>> result = [];
    for (int i = path.length - 1; i > 0; i--) {
      result.add([path[i], path[i - 1]]);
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
func validArrangement(pairs [][]int) [][]int {
    adj := make(map[int][]int)
    inDegree := make(map[int]int)
    outDegree := make(map[int]int)

    for _, pair := range pairs {
        u, v := pair[0], pair[1]
        adj[u] = append(adj[u], v)
        outDegree[u]++
        inDegree[v]++
    }

    startNode := pairs[0][0]
    for node, outDeg := range outDegree {
        if outDeg - inDegree[node] == 1 {
            startNode = node
            break
        }
    }

    stack := []int{startNode}
    path := make([]int, 0, len(pairs)+1)

    for len(stack) > 0 {
        curr := stack[len(stack)-1]
        neighbors := adj[curr]
        if len(neighbors) > 0 {
            stack = append(stack, neighbors[len(neighbors)-1])
            adj[curr] = neighbors[:len(neighbors)-1]
        } else {
            path = append(path, curr)
            stack = stack[:len(stack)-1]
        }
    }

    n := len(path)
    result := make([][]int, n-1)
    for i := 0; i < n-1; i++ {
        result[i] = []int{path[n-1-i], path[n-2-i]}
    }
    return result
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer[][]} pairs
# @return {Integer[][]}
def valid_arrangement(pairs)
  adj = Hash.new { |h, k| h[k] = [] }
  in_degree = Hash.new(0)
  out_degree = Hash.new(0)

  pairs.each do |u, v|
    adj[u] << v
    out_degree[u] += 1
    in_degree[v] += 1
  end

  start_node = pairs[0][0]
  out_degree.each_key do |node|
    if out_degree[node] - in_degree[node] == 1
      start_node = node
      break
    end
  end

  stack = [start_node]
  path = []

  until stack.empty?
    curr = stack.last
    if adj.key?(curr) && !adj[curr].empty?
      stack << adj[curr].pop
    else
      path << stack.pop
    end
  end

  path.reverse!
  (0...path.length - 1).map { |i| [path[i], path[i + 1]] }
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
import scala.collection.mutable

object Solution {
    def validArrangement(pairs: Array[Array[Int]]): Array[Array[Int]] = {
        val adj = mutable.Map[Int, mutable.ArrayBuffer[Int]]()
        val inDegree = mutable.Map[Int, Int]().withDefaultValue(0)
        val outDegree = mutable.Map[Int, Int]().withDefaultValue(0)

        for (pair <- pairs) {
            val u = pair(0)
            val v = pair(1)
            adj.getOrElseUpdate(u, mutable.ArrayBuffer[Int]()).append(v)
            outDegree(u) += 1
            inDegree(v) += 1
        }

        var startNode = pairs(0)(0)
        for ((node, outDeg) <- outDegree) {
            if (outDeg - inDegree(node) == 1) {
                startNode = node
            }
        }

        val stack = mutable.ArrayBuffer[Int](startNode)
        val path = mutable.ArrayBuffer[Int]()

        while (stack.nonEmpty) {
            val curr = stack.last
            adj.get(curr) match {
                case Some(neighbors) if neighbors.nonEmpty =>
                    stack.append(neighbors.remove(neighbors.length - 1))
                case _ =>
                    path.append(stack.remove(stack.length - 1))
            }
        }

        val n = path.length
        val result = new Array[Array[Int]](n - 1)
        for (i <- 0 until n - 1) {
            result(i) = Array(path(n - 1 - i), path(n - 2 - i))
        }
        result
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
use std::collections::HashMap;

impl Solution {
    pub fn valid_arrangement(pairs: Vec<Vec<i32>>) -> Vec<Vec<i32>> {
        let n = pairs.len();
        let mut adj: HashMap<i32, Vec<i32>> = HashMap::with_capacity(n);
        let mut in_degree: HashMap<i32, i32> = HashMap::with_capacity(n);
        let mut out_degree: HashMap<i32, i32> = HashMap::with_capacity(n);

        for pair in &pairs {
            let u = pair[0];
            let v = pair[1];
            adj.entry(u).or_default().push(v);
            *out_degree.entry(u).or_default() += 1;
            *in_degree.entry(v).or_default() += 1;
        }

        let mut start_node = pairs[0][0];
        for (&node, &out_d) in &out_degree {
            let in_d = in_degree.get(&node).copied().unwrap_or(0);
            if out_d - in_d == 1 {
                start_node = node;
                break;
            }
        }

        let mut stack = vec![start_node];
        let mut path = Vec::with_capacity(n + 1);

        while let Some(&curr) = stack.last() {
            if let Some(neighbors) = adj.get_mut(&curr) {
                if let Some(next) = neighbors.pop() {
                    stack.push(next);
                    continue;
                }
            }
            path.push(stack.pop().unwrap());
        }

        path.reverse();

        let mut result = Vec::with_capacity(n);
        for i in 0..path.len() - 1 {
            result.push(vec![path[i], path[i + 1]]);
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
(define/contract (valid-arrangement pairs)
  (-> (listof (listof exact-integer?)) (listof (listof exact-integer?)))
  (define adj (make-hash))
  (define in-deg (make-hash))
  (define out-deg (make-hash))

  (for ([p (in-list pairs)])
    (define u (car p))
    (define v (cadr p))
    (hash-set! adj u (cons v (hash-ref adj u '())))
    (hash-set! out-deg u (add1 (hash-ref out-deg u 0)))
    (hash-set! in-deg v (add1 (hash-ref in-deg v 0))))

  (define start-node (caar pairs))
  (for ([(u out-c) (in-hash out-deg)])
    (when (= (- out-c (hash-ref in-deg u 0)) 1)
      (set! start-node u)))

  (define stack (list start-node))
  (define path '())

  (let loop ()
    (when (pair? stack)
      (define curr (car stack))
      (define neighbors (hash-ref adj curr '()))
      (if (pair? neighbors)
          (begin
            (hash-set! adj curr (cdr neighbors))
            (set! stack (cons (car neighbors) stack))
            (loop))
          (begin
            (set! stack (cdr stack))
            (set! path (cons curr path))
            (loop)))))

  (let to-pairs ([lst path] [acc '()])
    (if (or (null? lst) (null? (cdr lst)))
        (reverse acc)
        (to-pairs (cdr lst) (cons (list (car lst) (cadr lst)) acc)))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec valid_arrangement(Pairs :: [[integer()]]) -> [[integer()]].
valid_arrangement(Pairs) ->
    {Adj, InDeg, OutDeg} = lists:foldl(
        fun([U, V], {A, In, Out}) ->
            A1 = maps:update_with(U, fun(List) -> [V | List] end, [V], A),
            Out1 = maps:update_with(U, fun(C) -> C + 1 end, 1, Out),
            In1 = maps:update_with(V, fun(C) -> C + 1 end, 1, In),
            {A1, In1, Out1}
        end,
        {#{}, #{}, #{}},
        Pairs
    ),
    [[FirstU, _] | _] = Pairs,
    StartNode = maps:fold(
        fun(U, OutC, Acc) ->
            InC = maps:get(U, InDeg, 0),
            case OutC - InC of
                1 -> U;
                _ -> Acc
            end
        end,
        FirstU,
        OutDeg
    ),
    Path = euler([StartNode], Adj, []),
    to_pairs(Path, []).

euler([], _Adj, Path) ->
    Path;
euler([Curr | RestStack], Adj, Path) ->
    case maps:get(Curr, Adj, []) of
        [Next | RestAdj] ->
            euler([Next, Curr | RestStack], maps:put(Curr, RestAdj, Adj), Path);
        [] ->
            euler(RestStack, Adj, [Curr | Path])
    end.

to_pairs([U, V | Rest], Acc) ->
    to_pairs([V | Rest], [[U, V] | Acc]);
to_pairs([_], Acc) ->
    lists:reverse(Acc);
to_pairs([], Acc) ->
    lists:reverse(Acc).
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec valid_arrangement(pairs :: [[integer]]) :: [[integer]]
  def valid_arrangement(pairs) do
    {adj, in_deg, out_deg} = 
      Enum.reduce(pairs, {%{}, %{}, %{}}, fn [u, v], {adj_acc, in_acc, out_acc} ->
        {
          Map.update(adj_acc, u, [v], &[v | &1]),
          Map.update(in_acc, v, 1, &(&1 + 1)),
          Map.update(out_acc, u, 1, &(&1 + 1))
        }
      end)

    [[first_u, _] | _] = pairs

    start_node =
      Enum.reduce(out_deg, first_u, fn {u, out_c}, acc ->
        in_c = Map.get(in_deg, u, 0)
        if out_c - in_c == 1, do: u, else: acc
      end)

    path = euler([start_node], adj, [])
    to_pairs(path, [])
  end

  defp euler([], _adj, path), do: path

  defp euler([curr | rest_stack] = stack, adj, path) do
    case Map.get(adj, curr, []) do
      [next | rest_adj] ->
        euler([next | stack], Map.put(adj, curr, rest_adj), path)

      [] ->
        euler(rest_stack, adj, [curr | path])
    end
  end

  defp to_pairs([u, v | rest], acc) do
    to_pairs([v | rest], [[u, v] | acc])
  end

  defp to_pairs([_], acc), do: Enum.reverse(acc)
  defp to_pairs([], acc), do: Enum.reverse(acc)
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(V + E) where E is the number of pairs and V is the number of unique vertices (bounded by 2E). Constructing the graph, finding the start node, and traversing all edges via Hierholzer's algorithm each run in linear time with respect to the number of edges.
- **Space Complexity:** O(V + E) auxiliary space used to store the adjacency list, degree tracking hash maps, the traversal stack, and the resulting Eulerian path.
