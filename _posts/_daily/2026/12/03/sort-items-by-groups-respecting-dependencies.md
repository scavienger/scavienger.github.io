---
layout: post
title: "Sort Items by Groups Respecting Dependencies"
date: 2026-12-03 09:00:00 +0900
categories: [LeetCode, Hard]
tags: ["Depth-First Search", "Breadth-First Search", "Graph Theory", "Topological Sort", "Directed Acyclic Graph"]
difficulty: Hard
leetcode_url: https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    vector<int> sortItems(int n, int m, vector<int>&\
        \ group, vector<vector<int>>& beforeItems) {\n        int newM = m;\n      \
        \  for (int i = 0; i < n; ++i) {\n            if (group[i] == -1) group[i] =\
        \ newM++;\n        }\n\n        vector<vector<int>> itemAdj(n);\n        vector<int>\
        \ itemInDegree(n, 0);\n        vector<vector<int>> groupAdj(newM);\n       \
        \ vector<int> groupInDegree(newM, 0);\n\n        for (int i = 0; i < n; ++i)\
        \ {\n            for (int prev : beforeItems[i]) {\n                itemAdj[prev].push_back(i);\n\
        \                itemInDegree[i]++;\n                if (group[i] != group[prev])\
        \ {\n                    groupAdj[group[prev]].push_back(group[i]);\n      \
        \              groupInDegree[group[i]]++;\n                }\n            }\n\
        \        }\n\n        vector<int> itemOrder = topoSort(n, itemInDegree, itemAdj);\n\
        \        vector<int> groupOrder = topoSort(newM, groupInDegree, groupAdj);\n\
        \n        if (itemOrder.empty() || groupOrder.empty()) return {};\n\n      \
        \  vector<vector<int>> groupToItems(newM);\n        for (int item : itemOrder)\
        \ {\n            groupToItems[group[item]].push_back(item);\n        }\n\n \
        \       vector<int> result;\n        for (int g : groupOrder) {\n          \
        \  for (int item : groupToItems[g]) {\n                result.push_back(item);\n\
        \            }\n        }\n\n        return result;\n    }\n\nprivate:\n   \
        \ vector<int> topoSort(int count, vector<int>& inDegree, vector<vector<int>>&\
        \ adj) {\n        vector<int> res;\n        queue<int> q;\n        for (int\
        \ i = 0; i < count; ++i) {\n            if (inDegree[i] == 0) q.push(i);\n \
        \       }\n\n        while (!q.empty()) {\n            int u = q.front();\n\
        \            q.pop();\n            res.push_back(u);\n            for (int v\
        \ : adj[u]) {\n                if (--inDegree[v] == 0) q.push(v);\n        \
        \    }\n        }\n        return res.size() == count ? res : vector<int>();\n\
        \    }\n};"
      java: "class Solution {\n    public int[] sortItems(int n, int m, int[] group,\
        \ List<List<Integer>> beforeItems) {\n        int newM = m;\n        for (int\
        \ i = 0; i < n; i++) {\n            if (group[i] == -1) group[i] = newM++;\n\
        \        }\n\n        List<Integer>[] itemAdj = new ArrayList[n];\n        int[]\
        \ itemInDegree = new int[n];\n        for (int i = 0; i < n; i++) itemAdj[i]\
        \ = new ArrayList<>();\n\n        List<Integer>[] groupAdj = new ArrayList[newM];\n\
        \        int[] groupInDegree = new int[newM];\n        for (int i = 0; i < newM;\
        \ i++) groupAdj[i] = new ArrayList<>();\n\n        for (int i = 0; i < n; i++)\
        \ {\n            for (int prev : beforeItems.get(i)) {\n                itemAdj[prev].add(i);\n\
        \                itemInDegree[i]++;\n                if (group[i] != group[prev])\
        \ {\n                    groupAdj[group[prev]].add(group[i]);\n            \
        \        groupInDegree[group[i]]++;\n                }\n            }\n    \
        \    }\n\n        List<Integer> itemOrder = topoSort(n, itemInDegree, itemAdj);\n\
        \        List<Integer> groupOrder = topoSort(newM, groupInDegree, groupAdj);\n\
        \n        if (itemOrder == null || groupOrder == null) return new int[0];\n\n\
        \        List<Integer>[] groupToItems = new ArrayList[newM];\n        for (int\
        \ i = 0; i < newM; i++) groupToItems[i] = new ArrayList<>();\n        for (int\
        \ item : itemOrder) {\n            groupToItems[group[item]].add(item);\n  \
        \      }\n\n        int[] result = new int[n];\n        int idx = 0;\n     \
        \   for (int g : groupOrder) {\n            for (int item : groupToItems[g])\
        \ {\n                result[idx++] = item;\n            }\n        }\n\n   \
        \     return result;\n    }\n\n    private List<Integer> topoSort(int count,\
        \ int[] inDegree, List<Integer>[] adj) {\n        List<Integer> res = new ArrayList<>();\n\
        \        Queue<Integer> q = new LinkedList<>();\n        for (int i = 0; i <\
        \ count; i++) {\n            if (inDegree[i] == 0) q.offer(i);\n        }\n\n\
        \        while (!q.isEmpty()) {\n            int u = q.poll();\n           \
        \ res.add(u);\n            for (int v : adj[u]) {\n                if (--inDegree[v]\
        \ == 0) q.offer(v);\n            }\n        }\n        return res.size() ==\
        \ count ? res : null;\n    }\n}"
      python: "import collections\n\nclass Solution(object):\n    def sortItems(self,\
        \ n, m, group, beforeItems):\n        \"\"\"\n        :type n: int\n       \
        \ :type m: int\n        :type group: List[int]\n        :type beforeItems: List[List[int]]\n\
        \        :rtype: List[int]\n        \"\"\"\n        new_m = m\n        for i\
        \ in range(n):\n            if group[i] == -1:\n                group[i] = new_m\n\
        \                new_m += 1\n\n        item_adj = [[] for _ in range(n)]\n \
        \       item_deg = [0] * n\n        group_adj = [[] for _ in range(new_m)]\n\
        \        group_deg = [0] * new_m\n\n        for i in range(n):\n           \
        \ for prev in beforeItems[i]:\n                item_adj[prev].append(i)\n  \
        \              item_deg[i] += 1\n                if group[i] != group[prev]:\n\
        \                    group_adj[group[prev]].append(group[i])\n             \
        \       group_deg[group[i]] += 1\n\n        def topo_sort(adj, deg, count):\n\
        \            res = []\n            q = collections.deque([i for i in range(count)\
        \ if deg[i] == 0])\n            while q:\n                u = q.popleft()\n\
        \                res.append(u)\n                for v in adj[u]:\n         \
        \           deg[v] -= 1\n                    if deg[v] == 0:\n             \
        \           q.append(v)\n            return res if len(res) == count else []\n\
        \n        item_order = topo_sort(item_adj, item_deg, n)\n        group_order\
        \ = topo_sort(group_adj, group_deg, new_m)\n\n        if not item_order or not\
        \ group_order:\n            return []\n\n        group_to_items = [[] for _\
        \ in range(new_m)]\n        for item in item_order:\n            group_to_items[group[item]].append(item)\n\
        \n        result = []\n        for g in group_order:\n            result.extend(group_to_items[g])\n\
        \n        return result"
      python3: "import collections\n\nclass Solution:\n    def sortItems(self, n: int,\
        \ m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:\n  \
        \      new_m = m\n        for i in range(n):\n            if group[i] == -1:\n\
        \                group[i] = new_m\n                new_m += 1\n\n        item_adj\
        \ = [[] for _ in range(n)]\n        item_deg = [0] * n\n        group_adj =\
        \ [[] for _ in range(new_m)]\n        group_deg = [0] * new_m\n\n        for\
        \ i in range(n):\n            for prev in beforeItems[i]:\n                item_adj[prev].append(i)\n\
        \                item_deg[i] += 1\n                if group[i] != group[prev]:\n\
        \                    group_adj[group[prev]].append(group[i])\n             \
        \       group_deg[group[i]] += 1\n\n        def topo_sort(adj, deg, count):\n\
        \            res = []\n            q = collections.deque([i for i in range(count)\
        \ if deg[i] == 0])\n            while q:\n                u = q.popleft()\n\
        \                res.append(u)\n                for v in adj[u]:\n         \
        \           deg[v] -= 1\n                    if deg[v] == 0:\n             \
        \           q.append(v)\n            return res if len(res) == count else []\n\
        \n        item_order = topo_sort(item_adj, item_deg, n)\n        group_order\
        \ = topo_sort(group_adj, group_deg, new_m)\n\n        if not item_order or not\
        \ group_order:\n            return []\n\n        group_to_items = [[] for _\
        \ in range(new_m)]\n        for item in item_order:\n            group_to_items[group[item]].append(item)\n\
        \n        result = []\n        for g in group_order:\n            result.extend(group_to_items[g])\n\
        \n        return result"
      c: "#include <stdlib.h>\n#include <string.h>\n\nint* topo_sort(int count, int*\
        \ deg, int** adj, int* adj_size, int* return_count) {\n    int* res = (int*)malloc(count\
        \ * sizeof(int));\n    int* queue = (int*)malloc(count * sizeof(int));\n   \
        \ int head = 0, tail = 0;\n    for (int i = 0; i < count; i++) {\n        if\
        \ (deg[i] == 0) queue[tail++] = i;\n    }\n    int visited = 0;\n    while (head\
        \ < tail) {\n        int u = queue[head++];\n        res[visited++] = u;\n \
        \       for (int i = 0; i < adj_size[u]; i++) {\n            int v = adj[u][i];\n\
        \            if (--deg[v] == 0) queue[tail++] = v;\n        }\n    }\n    free(queue);\n\
        \    if (visited == count) {\n        *return_count = count;\n        return\
        \ res;\n    } else {\n        free(res);\n        *return_count = 0;\n     \
        \   return NULL;\n    }\n}\n\nint* sortItems(int n, int m, int* group, int groupSize,\
        \ int** beforeItems, int beforeItemsSize, int* beforeItemsColSize, int* returnSize)\
        \ {\n    int new_m = m;\n    for (int i = 0; i < n; i++) {\n        if (group[i]\
        \ == -1) group[i] = new_m++;\n    }\n\n    int** item_adj = (int**)malloc(n\
        \ * sizeof(int*));\n    int* item_adj_size = (int*)calloc(n, sizeof(int));\n\
        \    int* item_adj_cap = (int*)malloc(n * sizeof(int));\n    for (int i = 0;\
        \ i < n; i++) {\n        item_adj_cap[i] = beforeItemsColSize[i] > 0 ? beforeItemsColSize[i]\
        \ : 1;\n        item_adj[i] = (int*)malloc(item_adj_cap[i] * sizeof(int));\n\
        \        item_adj_size[i] = 0;\n    }\n\n    int* item_deg = (int*)calloc(n,\
        \ sizeof(int));\n    int** group_adj = (int**)malloc(new_m * sizeof(int*));\n\
        \    int* group_adj_size = (int*)calloc(new_m, sizeof(int));\n    int* group_adj_cap\
        \ = (int*)malloc(new_m * sizeof(int));\n    for (int i = 0; i < new_m; i++)\
        \ {\n        group_adj_cap[i] = 4; \n        group_adj[i] = (int*)malloc(group_adj_cap[i]\
        \ * sizeof(int));\n    }\n    int* group_deg = (int*)calloc(new_m, sizeof(int));\n\
        \n    for (int i = 0; i < n; i++) {\n        for (int j = 0; j < beforeItemsColSize[i];\
        \ j++) {\n            int prev = beforeItems[i][j];\n            if (item_adj_size[prev]\
        \ == item_adj_cap[prev]) {\n                item_adj_cap[prev] *= 2;\n     \
        \           item_adj[prev] = (int*)realloc(item_adj[prev], item_adj_cap[prev]\
        \ * sizeof(int));\n            }\n            item_adj[prev][item_adj_size[prev]++]\
        \ = i;\n            item_deg[i]++;\n\n            if (group[i] != group[prev])\
        \ {\n                int g_u = group[prev], g_v = group[i];\n              \
        \  if (group_adj_size[g_u] == group_adj_cap[g_u]) {\n                    group_adj_cap[g_u]\
        \ *= 2;\n                    group_adj[g_u] = (int*)realloc(group_adj[g_u],\
        \ group_adj_cap[g_u] * sizeof(int));\n                }\n                group_adj[g_u][group_adj_size[g_u]++]\
        \ = g_v;\n                group_deg[g_v]++;\n            }\n        }\n    }\n\
        \n    int item_count = 0, group_count = 0;\n    int* item_order = topo_sort(n,\
        \ item_deg, item_adj, item_adj_size, &item_count);\n    int* group_order = topo_sort(new_m,\
        \ group_deg, group_adj, group_adj_size, &group_count);\n\n    if (!item_order\
        \ || !group_order) {\n        for (int i = 0; i < n; i++) free(item_adj[i]);\n\
        \        for (int i = 0; i < new_m; i++) free(group_adj[i]);\n        free(item_adj);\
        \ free(group_adj); free(item_adj_size); free(group_adj_size);\n        free(item_adj_cap);\
        \ free(group_adj_cap); free(item_deg); free(group_deg);\n        if (item_order)\
        \ free(item_order);\n        if (group_order) free(group_order);\n        *returnSize\
        \ = 0;\n        return NULL;\n    }\n\n    int** group_to_items = (int**)malloc(new_m\
        \ * sizeof(int*));\n    int* group_to_items_size = (int*)calloc(new_m, sizeof(int));\n\
        \    int* group_to_items_cap = (int*)malloc(new_m * sizeof(int));\n    for (int\
        \ i = 0; i < new_m; i++) {\n        group_to_items_cap[i] = 4;\n        group_to_items[i]\
        \ = (int*)malloc(group_to_items_cap[i] * sizeof(int));\n    }\n\n    for (int\
        \ i = 0; i < n; i++) {\n        int item = item_order[i];\n        int g = group[item];\n\
        \        if (group_to_items_size[g] == group_to_items_cap[g]) {\n          \
        \  group_to_items_cap[g] *= 2;\n            group_to_items[g] = (int*)realloc(group_to_items[g],\
        \ group_to_items_cap[g] * sizeof(int));\n        }\n        group_to_items[g][group_to_items_size[g]++]\
        \ = item;\n    }\n\n    int* result = (int*)malloc(n * sizeof(int));\n    int\
        \ idx = 0;\n    for (int i = 0; i < new_m; i++) {\n        int g = group_order[i];\n\
        \        for (int j = 0; j < group_to_items_size[g]; j++) {\n            result[idx++]\
        \ = group_to_items[g][j];\n        }\n    }\n\n    for (int i = 0; i < n; i++)\
        \ free(item_adj[i]);\n    for (int i = 0; i < new_m; i++) { free(group_adj[i]);\
        \ free(group_to_items[i]); }\n    free(item_adj); free(group_adj); free(item_adj_size);\
        \ free(group_adj_size);\n    free(item_adj_cap); free(group_adj_cap); free(item_deg);\
        \ free(group_deg);\n    free(item_order); free(group_order); free(group_to_items);\
        \ free(group_to_items_size); free(group_to_items_cap);\n\n    *returnSize =\
        \ n;\n    return result;\n}"
      csharp: "using System;\nusing System.Collections.Generic;\nusing System.Linq;\n\
        \npublic class Solution {\n    public int[] SortItems(int n, int m, int[] group,\
        \ IList<IList<int>> beforeItems) {\n        int newM = m;\n        for (int\
        \ i = 0; i < n; i++) {\n            if (group[i] == -1) {\n                group[i]\
        \ = newM++;\n            }\n        }\n\n        List<int>[] itemAdj = new List<int>[n];\n\
        \        int[] itemDeg = new int[n];\n        for (int i = 0; i < n; i++) itemAdj[i]\
        \ = new List<int>();\n\n        List<int>[] groupAdj = new List<int>[newM];\n\
        \        int[] groupDeg = new int[newM];\n        for (int i = 0; i < newM;\
        \ i++) groupAdj[i] = new List<int>();\n\n        for (int i = 0; i < n; i++)\
        \ {\n            foreach (int prev in beforeItems[i]) {\n                itemAdj[prev].Add(i);\n\
        \                itemDeg[i]++;\n                if (group[i] != group[prev])\
        \ {\n                    groupAdj[group[prev]].Add(group[i]);\n            \
        \        groupDeg[group[i]]++;\n                }\n            }\n        }\n\
        \n        List<int> itemOrder = TopoSort(itemAdj, itemDeg, n);\n        List<int>\
        \ groupOrder = TopoSort(groupAdj, groupDeg, newM);\n\n        if (itemOrder.Count\
        \ == 0 || groupOrder.Count == 0) {\n            return new int[0];\n       \
        \ }\n\n        List<int>[] groupToItems = new List<int>[newM];\n        for\
        \ (int i = 0; i < newM; i++) groupToItems[i] = new List<int>();\n\n        foreach\
        \ (int item in itemOrder) {\n            groupToItems[group[item]].Add(item);\n\
        \        }\n\n        List<int> result = new List<int>();\n        foreach (int\
        \ g in groupOrder) {\n            result.AddRange(groupToItems[g]);\n      \
        \  }\n\n        return result.ToArray();\n    }\n\n    private List<int> TopoSort(List<int>[]\
        \ adj, int[] deg, int count) {\n        List<int> res = new List<int>();\n \
        \       Queue<int> q = new Queue<int>();\n        for (int i = 0; i < count;\
        \ i++) {\n            if (deg[i] == 0) q.Enqueue(i);\n        }\n\n        while\
        \ (q.Count > 0) {\n            int u = q.Dequeue();\n            res.Add(u);\n\
        \            foreach (int v in adj[u]) {\n                if (--deg[v] == 0)\
        \ {\n                    q.Enqueue(v);\n                }\n            }\n \
        \       }\n\n        return res.Count == count ? res : new List<int>();\n  \
        \  }\n}"
      javascript: "/**\n * @param {number} n\n * @param {number} m\n * @param {number[]}\
        \ group\n * @param {number[][]} beforeItems\n * @return {number[]}\n */\nvar\
        \ sortItems = function(n, m, group, beforeItems) {\n    let newM = m;\n    for\
        \ (let i = 0; i < n; i++) {\n        if (group[i] === -1) {\n            group[i]\
        \ = newM++;\n        }\n    }\n\n    const itemAdj = Array.from({ length: n\
        \ }, () => []);\n    const itemDeg = new Int32Array(n);\n    const groupAdj\
        \ = Array.from({ length: newM }, () => []);\n    const groupDeg = new Int32Array(newM);\n\
        \n    for (let i = 0; i < n; i++) {\n        for (const prev of beforeItems[i])\
        \ {\n            itemAdj[prev].push(i);\n            itemDeg[i]++;\n       \
        \     if (group[i] !== group[prev]) {\n                groupAdj[group[prev]].push(group[i]);\n\
        \                groupDeg[group[i]]++;\n            }\n        }\n    }\n\n\
        \    const topoSort = (adj, deg, count) => {\n        const res = [];\n    \
        \    const q = [];\n        for (let i = 0; i < count; i++) {\n            if\
        \ (deg[i] === 0) q.push(i);\n        }\n        let head = 0;\n        while\
        \ (head < q.length) {\n            const u = q[head++];\n            res.push(u);\n\
        \            for (const v of adj[u]) {\n                if (--deg[v] === 0)\
        \ {\n                    q.push(v);\n                }\n            }\n    \
        \    }\n        return res.length === count ? res : [];\n    };\n\n    const\
        \ itemOrder = topoSort(itemAdj, itemDeg, n);\n    const groupOrder = topoSort(groupAdj,\
        \ groupDeg, newM);\n\n    if (itemOrder.length === 0 || groupOrder.length ===\
        \ 0) {\n        return [];\n    }\n\n    const groupToItems = Array.from({ length:\
        \ newM }, () => []);\n    for (const item of itemOrder) {\n        groupToItems[group[item]].push(item);\n\
        \    }\n\n    const result = [];\n    for (const g of groupOrder) {\n      \
        \  for (const item of groupToItems[g]) {\n            result.push(item);\n \
        \       }\n    }\n\n    return result;\n};"
      typescript: "function sortItems(n: number, m: number, group: number[], beforeItems:\
        \ number[][]): number[] {\n    let newM = m;\n    const g = [...group];\n  \
        \  for (let i = 0; i < n; i++) {\n        if (g[i] === -1) {\n            g[i]\
        \ = newM++;\n        }\n    }\n\n    const itemAdj: number[][] = Array.from({\
        \ length: n }, () => []);\n    const itemDeg: number[] = new Array(n).fill(0);\n\
        \    const groupAdj: number[][] = Array.from({ length: newM }, () => []);\n\
        \    const groupDeg: number[] = new Array(newM).fill(0);\n\n    for (let i =\
        \ 0; i < n; i++) {\n        for (const prev of beforeItems[i]) {\n         \
        \   itemAdj[prev].push(i);\n            itemDeg[i]++;\n            if (g[i]\
        \ !== g[prev]) {\n                groupAdj[g[prev]].push(g[i]);\n          \
        \      groupDeg[g[i]]++;\n            }\n        }\n    }\n\n    function topoSort(adj:\
        \ number[][], deg: number[], count: number): number[] {\n        const res:\
        \ number[] = [];\n        const q: number[] = [];\n        for (let i = 0; i\
        \ < count; i++) {\n            if (deg[i] === 0) q.push(i);\n        }\n   \
        \     let head = 0;\n        while (head < q.length) {\n            const u\
        \ = q[head++];\n            res.push(u);\n            for (const v of adj[u])\
        \ {\n                deg[v]--;\n                if (deg[v] === 0) q.push(v);\n\
        \            }\n        }\n        return res.length === count ? res : [];\n\
        \    }\n\n    const itemOrder = topoSort(itemAdj, itemDeg, n);\n    const groupOrder\
        \ = topoSort(groupAdj, groupDeg, newM);\n\n    if (itemOrder.length === 0 ||\
        \ groupOrder.length === 0) {\n        return [];\n    }\n\n    const groupToItems:\
        \ number[][] = Array.from({ length: newM }, () => []);\n    for (const item\
        \ of itemOrder) {\n        groupToItems[g[item]].push(item);\n    }\n\n    const\
        \ result: number[] = [];\n    for (const gid of groupOrder) {\n        for (const\
        \ item of groupToItems[gid]) {\n            result.push(item);\n        }\n\
        \    }\n\n    return result;\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer $n\n     * @param Integer\
        \ $m\n     * @param Integer[] $group\n     * @param Integer[][] $beforeItems\n\
        \     * @return Integer[]\n     */\n    function sortItems($n, $m, $group, $beforeItems)\
        \ {\n        $newM = $m;\n        for ($i = 0; $i < $n; $i++) {\n          \
        \  if ($group[$i] == -1) {\n                $group[$i] = $newM++;\n        \
        \    }\n        }\n\n        $itemAdj = array_fill(0, $n, []);\n        $itemDeg\
        \ = array_fill(0, $n, 0);\n        $groupAdj = array_fill(0, $newM, []);\n \
        \       $groupDeg = array_fill(0, $newM, 0);\n\n        for ($i = 0; $i < $n;\
        \ $i++) {\n            foreach ($beforeItems[$i] as $prev) {\n             \
        \   $itemAdj[$prev][] = $i;\n                $itemDeg[$i]++;\n             \
        \   if ($group[$i] != $group[$prev]) {\n                    $groupAdj[$group[$prev]][]\
        \ = $group[$i];\n                    $groupDeg[$group[$i]]++;\n            \
        \    }\n            }\n        }\n\n        $itemOrder = $this->topoSort($itemAdj,\
        \ $itemDeg, $n);\n        $groupOrder = $this->topoSort($groupAdj, $groupDeg,\
        \ $newM);\n\n        if (empty($itemOrder) || empty($groupOrder)) {\n      \
        \      return [];\n        }\n\n        $groupToItems = array_fill(0, $newM,\
        \ []);\n        foreach ($itemOrder as $item) {\n            $groupToItems[$group[$item]][]\
        \ = $item;\n        }\n\n        $result = [];\n        foreach ($groupOrder\
        \ as $gid) {\n            foreach ($groupToItems[$gid] as $item) {\n       \
        \         $result[] = $item;\n            }\n        }\n\n        return $result;\n\
        \    }\n\n    private function topoSort($adj, $deg, $count) {\n        $res\
        \ = [];\n        $q = new SplQueue();\n        for ($i = 0; $i < $count; $i++)\
        \ {\n            if ($deg[$i] === 0) {\n                $q->enqueue($i);\n \
        \           }\n        }\n        while (!$q->isEmpty()) {\n            $u =\
        \ $q->dequeue();\n            $res[] = $u;\n            foreach ($adj[$u] as\
        \ $v) {\n                $deg[$v]--;\n                if ($deg[$v] === 0) {\n\
        \                    $q->enqueue($v);\n                }\n            }\n  \
        \      }\n        return count($res) === $count ? $res : [];\n    }\n}"
      swift: "class Solution {\n    func sortItems(_ n: Int, _ m: Int, _ group: [Int],\
        \ _ beforeItems: [[Int]]) -> [Int] {\n        var newM = m\n        var g =\
        \ group\n        for i in 0..<n {\n            if g[i] == -1 {\n           \
        \     g[i] = newM\n                newM += 1\n            }\n        }\n\n \
        \       var itemAdj = Array(repeating: [Int](), count: n)\n        var itemDeg\
        \ = Array(repeating: 0, count: n)\n        var groupAdj = Array(repeating: [Int](),\
        \ count: newM)\n        var groupDeg = Array(repeating: 0, count: newM)\n\n\
        \        for i in 0..<n {\n            for prev in beforeItems[i] {\n      \
        \          itemAdj[prev].append(i)\n                itemDeg[i] += 1\n      \
        \          if g[i] != g[prev] {\n                    groupAdj[g[prev]].append(g[i])\n\
        \                    groupDeg[g[i]] += 1\n                }\n            }\n\
        \        }\n\n        func topoSort(_ adj: [[Int]], _ deg: [Int], _ count: Int)\
        \ -> [Int] {\n            var inDegree = deg\n            var queue = [Int]()\n\
        \            for i in 0..<count {\n                if inDegree[i] == 0 { queue.append(i)\
        \ }\n            }\n            var res = [Int]()\n            var head = 0\n\
        \            while head < queue.count {\n                let u = queue[head]\n\
        \                head += 1\n                res.append(u)\n                for\
        \ v in adj[u] {\n                    inDegree[v] -= 1\n                    if\
        \ inDegree[v] == 0 { queue.append(v) }\n                }\n            }\n \
        \           return res.count == count ? res : []\n        }\n\n        let itemOrder\
        \ = topoSort(itemAdj, itemDeg, n)\n        let groupOrder = topoSort(groupAdj,\
        \ groupDeg, newM)\n\n        if itemOrder.isEmpty || groupOrder.isEmpty {\n\
        \            return []\n        }\n\n        var groupToItems = Array(repeating:\
        \ [Int](), count: newM)\n        for item in itemOrder {\n            groupToItems[g[item]].append(item)\n\
        \        }\n\n        var result = [Int]()\n        for gid in groupOrder {\n\
        \            result.append(contentsOf: groupToItems[gid])\n        }\n\n   \
        \     return result\n    }\n}"
      kotlin: "import kotlin.collections.ArrayDeque\n\nclass Solution {\n    fun sortItems(n:\
        \ Int, m: Int, group: IntArray, beforeItems: List<List<Int>>): IntArray {\n\
        \        var newM = m\n        val g = group.copyOf()\n        for (i in 0 until\
        \ n) {\n            if (g[i] == -1) {\n                g[i] = newM++\n     \
        \       }\n        }\n\n        val itemAdj = Array(n) { mutableListOf<Int>()\
        \ }\n        val itemDeg = IntArray(n)\n        val groupAdj = Array(newM) {\
        \ mutableListOf<Int>() }\n        val groupDeg = IntArray(newM)\n\n        for\
        \ (i in 0 until n) {\n            for (prev in beforeItems[i]) {\n         \
        \       itemAdj[prev].add(i)\n                itemDeg[i]++\n               \
        \ if (g[i] != g[prev]) {\n                    groupAdj[g[prev]].add(g[i])\n\
        \                    groupDeg[g[i]]++\n                }\n            }\n  \
        \      }\n\n        fun topoSort(adj: Array<MutableList<Int>>, deg: IntArray,\
        \ count: Int): IntArray {\n            val res = IntArray(count)\n         \
        \   val inDegree = deg.copyOf()\n            val q = ArrayDeque<Int>()\n   \
        \         for (i in 0 until count) {\n                if (inDegree[i] == 0)\
        \ q.addLast(i)\n            }\n            var idx = 0\n            while (q.isNotEmpty())\
        \ {\n                val u = q.removeFirst()\n                res[idx++] = u\n\
        \                for (v in adj[u]) {\n                    inDegree[v]--\n  \
        \                  if (inDegree[v] == 0) q.addLast(v)\n                }\n \
        \           }\n            return if (idx == count) res else intArrayOf()\n\
        \        }\n\n        val itemOrder = topoSort(itemAdj, itemDeg, n)\n      \
        \  val groupOrder = topoSort(groupAdj, groupDeg, newM)\n\n        if (itemOrder.isEmpty()\
        \ || groupOrder.isEmpty()) {\n            return intArrayOf()\n        }\n\n\
        \        val groupToItems = Array(newM) { mutableListOf<Int>() }\n        for\
        \ (item in itemOrder) {\n            groupToItems[g[item]].add(item)\n     \
        \   }\n\n        val result = IntArray(n)\n        var resultIdx = 0\n     \
        \   for (gid in groupOrder) {\n            for (item in groupToItems[gid]) {\n\
        \                result[resultIdx++] = item\n            }\n        }\n\n  \
        \      return result\n    }\n}"
      dart: "import 'dart:collection';\n\nclass Solution {\n  List<int> sortItems(int\
        \ n, int m, List<int> group, List<List<int>> beforeItems) {\n    int newM =\
        \ m;\n    for (int i = 0; i < n; i++) {\n      if (group[i] == -1) {\n     \
        \   group[i] = newM;\n        newM++;\n      }\n    }\n\n    List<List<int>>\
        \ itemAdj = List.generate(n, (_) => []);\n    List<int> itemDeg = List.filled(n,\
        \ 0);\n    List<List<int>> groupAdj = List.generate(newM, (_) => []);\n    List<int>\
        \ groupDeg = List.filled(newM, 0);\n\n    for (int i = 0; i < n; i++) {\n  \
        \    for (int prev in beforeItems[i]) {\n        itemAdj[prev].add(i);\n   \
        \     itemDeg[i]++;\n        if (group[i] != group[prev]) {\n          groupAdj[group[prev]].add(group[i]);\n\
        \          groupDeg[group[i]]++;\n        }\n      }\n    }\n\n    List<int>\
        \ topoSort(List<List<int>> adj, List<int> deg, int count) {\n      List<int>\
        \ res = [];\n      Queue<int> q = Queue<int>();\n      for (int i = 0; i < count;\
        \ i++) {\n        if (deg[i] == 0) q.add(i);\n      }\n      while (q.isNotEmpty)\
        \ {\n        int u = q.removeFirst();\n        res.add(u);\n        for (int\
        \ v in adj[u]) {\n          deg[v]--;\n          if (deg[v] == 0) q.add(v);\n\
        \        }\n      }\n      return res.length == count ? res : [];\n    }\n\n\
        \    List<int> itemOrder = topoSort(itemAdj, itemDeg, n);\n    List<int> groupOrder\
        \ = topoSort(groupAdj, groupDeg, newM);\n\n    if (itemOrder.isEmpty || groupOrder.isEmpty)\
        \ return [];\n\n    List<List<int>> groupToItems = List.generate(newM, (_) =>\
        \ []);\n    for (int item in itemOrder) {\n      groupToItems[group[item]].add(item);\n\
        \    }\n\n    List<int> result = [];\n    for (int g in groupOrder) {\n    \
        \  result.addAll(groupToItems[g]);\n    }\n\n    return result;\n  }\n}"
      go: "func sortItems(n int, m int, group []int, beforeItems [][]int) []int {\n\
        \    newM := m\n    for i := 0; i < n; i++ {\n        if group[i] == -1 {\n\
        \            group[i] = newM\n            newM++\n        }\n    }\n\n    itemAdj\
        \ := make([][]int, n)\n    itemDeg := make([]int, n)\n    groupAdj := make([][]int,\
        \ newM)\n    groupDeg := make([]int, newM)\n\n    for i := 0; i < n; i++ {\n\
        \        for _, prev := range beforeItems[i] {\n            itemAdj[prev] =\
        \ append(itemAdj[prev], i)\n            itemDeg[i]++\n            if group[i]\
        \ != group[prev] {\n                groupAdj[group[prev]] = append(groupAdj[group[prev]],\
        \ group[i])\n                groupDeg[group[i]]++\n            }\n        }\n\
        \    }\n\n    itemOrder := topoSort(itemAdj, itemDeg, n)\n    groupOrder :=\
        \ topoSort(groupAdj, groupDeg, newM)\n\n    if itemOrder == nil || groupOrder\
        \ == nil {\n        return []int{}\n    }\n\n    groupToItems := make([][]int,\
        \ newM)\n    for _, item := range itemOrder {\n        groupToItems[group[item]]\
        \ = append(groupToItems[group[item]], item)\n    }\n\n    result := make([]int,\
        \ 0, n)\n    for _, g := range groupOrder {\n        result = append(result,\
        \ groupToItems[g]...)\n    }\n\n    return result\n}\n\nfunc topoSort(adj [][]int,\
        \ deg []int, count int) []int {\n    res := make([]int, 0, count)\n    q :=\
        \ make([]int, 0)\n    for i := 0; i < count; i++ {\n        if deg[i] == 0 {\n\
        \            q = append(q, i)\n        }\n    }\n    for len(q) > 0 {\n    \
        \    u := q[0]\n        q = q[1:]\n        res = append(res, u)\n        for\
        \ _, v := range adj[u] {\n            deg[v]--\n            if deg[v] == 0 {\n\
        \                q = append(q, v)\n            }\n        }\n    }\n    if len(res)\
        \ == count {\n        return res\n    }\n    return nil\n}"
      ruby: "def sort_items(n, m, group, before_items)\n  new_m = m\n  (0...n).each\
        \ do |i|\n    if group[i] == -1\n      group[i] = new_m\n      new_m += 1\n\
        \    end\n  end\n\n  item_adj = Array.new(n) { [] }\n  item_deg = Array.new(n,\
        \ 0)\n  group_adj = Array.new(new_m) { [] }\n  group_deg = Array.new(new_m,\
        \ 0)\n\n  (0...n).each do |i|\n    before_items[i].each do |prev|\n      item_adj[prev]\
        \ << i\n      item_deg[i] += 1\n      if group[i] != group[prev]\n        group_adj[group[prev]]\
        \ << group[i]\n        group_deg[group[i]] += 1\n      end\n    end\n  end\n\
        \n  topo_sort = lambda do |adj, deg, count|\n    res = []\n    q = []\n    (0...count).each\
        \ { |i| q << i if deg[i] == 0 }\n    until q.empty?\n      u = q.shift\n   \
        \   res << u\n      adj[u].each do |v|\n        deg[v] -= 1\n        q << v\
        \ if deg[v] == 0\n      end\n    end\n    res.length == count ? res : []\n \
        \ end\n\n  item_order = topo_sort.call(item_adj, item_deg, n)\n  group_order\
        \ = topo_sort.call(group_adj, group_deg, new_m)\n\n  return [] if item_order.empty?\
        \ || group_order.empty?\n\n  group_to_items = Array.new(new_m) { [] }\n  item_order.each\
        \ do |item|\n    group_to_items[group[item]] << item\n  end\n\n  result = []\n\
        \  group_order.each do |g|\n    result.concat(group_to_items[g])\n  end\n\n\
        \  result\nend"
      scala: "import scala.collection.mutable\n\nobject Solution {\n  def sortItems(n:\
        \ Int, m: Int, group: Array[Int], beforeItems: List[List[Int]]): Array[Int]\
        \ = {\n    var newM = m\n    for (i <- 0 until n) {\n      if (group(i) == -1)\
        \ {\n        group(i) = newM\n        newM += 1\n      }\n    }\n\n    val itemAdj\
        \ = Array.fill(n)(mutable.ArrayBuffer[Int]())\n    val itemDeg = Array.fill(n)(0)\n\
        \    val groupAdj = Array.fill(newM)(mutable.ArrayBuffer[Int]())\n    val groupDeg\
        \ = Array.fill(newM)(0)\n\n    var i = 0\n    val it = beforeItems.iterator\n\
        \    while (it.hasNext) {\n      val currentDeps = it.next()\n      for (prev\
        \ <- currentDeps) {\n        itemAdj(prev) += i\n        itemDeg(i) += 1\n \
        \       if (group(i) != group(prev)) {\n          groupAdj(group(prev)) += group(i)\n\
        \          groupDeg(group(i)) += 1\n        }\n      }\n      i += 1\n    }\n\
        \n    def topoSort(adj: Array[mutable.ArrayBuffer[Int]], deg: Array[Int], count:\
        \ Int): Array[Int] = {\n      val res = mutable.ArrayBuffer[Int]()\n      val\
        \ q = mutable.Queue[Int]()\n      for (idx <- 0 until count) {\n        if (deg(idx)\
        \ == 0) q.enqueue(idx)\n      }\n      while (q.nonEmpty) {\n        val u =\
        \ q.dequeue()\n        res += u\n        for (v <- adj(u)) {\n          deg(v)\
        \ -= 1\n          if (deg(v) == 0) q.enqueue(v)\n        }\n      }\n      if\
        \ (res.length == count) res.toArray else Array.empty[Int]\n    }\n\n    val\
        \ itemOrder = topoSort(itemAdj, itemDeg, n)\n    val groupOrder = topoSort(groupAdj,\
        \ groupDeg, newM)\n\n    if (itemOrder.isEmpty || groupOrder.isEmpty) return\
        \ Array.empty[Int]\n\n    val groupToItems = Array.fill(newM)(mutable.ArrayBuffer[Int]())\n\
        \    for (item <- itemOrder) {\n      groupToItems(group(item)) += item\n  \
        \  }\n\n    val result = mutable.ArrayBuffer[Int]()\n    for (g <- groupOrder)\
        \ {\n      result ++= groupToItems(g)\n    }\n\n    result.toArray\n  }\n}"
      rust: "use std::collections::VecDeque;\n\nimpl Solution {\n    pub fn sort_items(n:\
        \ i32, m: i32, group: Vec<i32>, before_items: Vec<Vec<i32>>) -> Vec<i32> {\n\
        \        let n_usize = n as usize;\n        let mut group = group;\n       \
        \ let mut new_m = m;\n        for i in 0..n_usize {\n            if group[i]\
        \ == -1 {\n                group[i] = new_m;\n                new_m += 1;\n\
        \            }\n        }\n\n        let new_m_usize = new_m as usize;\n   \
        \     let mut item_adj = vec![vec![]; n_usize];\n        let mut item_deg =\
        \ vec![0; n_usize];\n        let mut group_adj = vec![vec![]; new_m_usize];\n\
        \        let mut group_deg = vec![0; new_m_usize];\n\n        for i in 0..n_usize\
        \ {\n            for &prev in &before_items[i] {\n                let prev_usize\
        \ = prev as usize;\n                item_adj[prev_usize].push(i);\n        \
        \        item_deg[i] += 1;\n                if group[i] != group[prev_usize]\
        \ {\n                    let gi = group[i] as usize;\n                    let\
        \ gp = group[prev_usize] as usize;\n                    group_adj[gp].push(gi);\n\
        \                    group_deg[gi] += 1;\n                }\n            }\n\
        \        }\n\n        let item_order = Self::topo_sort(&item_adj, &mut item_deg,\
        \ n_usize);\n        let group_order = Self::topo_sort(&group_adj, &mut group_deg,\
        \ new_m_usize);\n\n        if item_order.is_empty() || group_order.is_empty()\
        \ {\n            return vec![];\n        }\n\n        let mut group_to_items\
        \ = vec![vec![]; new_m_usize];\n        for &item in &item_order {\n       \
        \     group_to_items[group[item as usize] as usize].push(item);\n        }\n\
        \n        let mut result = Vec::with_capacity(n_usize);\n        for &g in &group_order\
        \ {\n            for &item in &group_to_items[g as usize] {\n              \
        \  result.push(item);\n            }\n        }\n\n        result\n    }\n\n\
        \    fn topo_sort(adj: &Vec<Vec<usize>>, deg: &mut Vec<i32>, count: usize) ->\
        \ Vec<i32> {\n        let mut q = VecDeque::new();\n        for i in 0..count\
        \ {\n            if deg[i] == 0 {\n                q.push_back(i);\n       \
        \     }\n        }\n        let mut res = Vec::new();\n        while let Some(u)\
        \ = q.pop_front() {\n            res.push(u as i32);\n            for &v in\
        \ &adj[u] {\n                deg[v] -= 1;\n                if deg[v] == 0 {\n\
        \                    q.push_back(v);\n                }\n            }\n   \
        \     }\n        if res.len() == count {\n            res\n        } else {\n\
        \            vec![]\n        }\n    }\n}"
      racket: "(define/contract (sort-items n m group beforeItems)\n  (-> exact-integer?\
        \ exact-integer? (listof exact-integer?) (listof (listof exact-integer?)) (listof\
        \ exact-integer?))\n  (let* ([new-m m]\n         [group-vec (list->vector group)])\n\
        \    (for ([i (in-range n)])\n      (when (= (vector-ref group-vec i) -1)\n\
        \        (vector-set! group-vec i new-m)\n        (set! new-m (+ new-m 1))))\n\
        \n    (let ([item-adj (make-vector n '())]\n          [item-deg (make-vector\
        \ n 0)]\n          [group-adj (make-vector new-m '())]\n          [group-deg\
        \ (make-vector new-m 0)])\n      (for ([prev-list (in-list beforeItems)]\n \
        \           [i (in-range n)])\n        (for ([prev (in-list prev-list)])\n \
        \         (let ([gi (vector-ref group-vec i)]\n                [gp (vector-ref\
        \ group-vec prev)])\n            (vector-set! item-adj prev (cons i (vector-ref\
        \ item-adj prev)))\n            (vector-set! item-deg i (+ (vector-ref item-deg\
        \ i) 1))\n            (unless (= gi gp)\n              (vector-set! group-adj\
        \ gp (cons gi (vector-ref group-adj gp)))\n              (vector-set! group-deg\
        \ gi (+ (vector-ref group-deg gi) 1))))))\n\n      (define (topo-sort adj deg\
        \ count)\n        (let ([q (make-vector count)]\n              [head 0]\n  \
        \            [tail 0]\n              [res '()]\n              [visited-count\
        \ 0])\n          (for ([i (in-range count)])\n            (when (= (vector-ref\
        \ deg i) 0)\n              (vector-set! q tail i)\n              (set! tail\
        \ (+ tail 1))))\n          (let loop ()\n            (if (< head tail)\n   \
        \             (let ([u (vector-ref q head)])\n                  (set! head (+\
        \ head 1))\n                  (set! res (cons u res))\n                  (set!\
        \ visited-count (+ visited-count 1))\n                  (for ([v (in-list (vector-ref\
        \ adj u))])\n                    (vector-set! deg v (- (vector-ref deg v) 1))\n\
        \                    (when (= (vector-ref deg v) 0)\n                      (vector-set!\
        \ q tail v)\n                      (set! tail (+ tail 1))))\n              \
        \    (loop))\n                (if (= visited-count count) (reverse res) '())))))\n\
        \n      (let ([item-order (topo-sort item-adj item-deg n)]\n            [group-order\
        \ (topo-sort group-adj group-deg new-m)])\n        (if (or (null? item-order)\
        \ (null? group-order))\n            '()\n            (let ([group-to-items (make-vector\
        \ new-m '())])\n              (for ([item (in-list item-order)])\n         \
        \       (let ([g (vector-ref group-vec item)])\n                  (vector-set!\
        \ group-to-items g (cons item (vector-ref group-to-items g)))))\n          \
        \    (let ([result-acc '()])\n                (for ([g (in-list (reverse group-order))])\n\
        \                  (for ([item (in-list (vector-ref group-to-items g))])\n \
        \                   (set! result-acc (cons item result-acc))))\n           \
        \     result-acc)))))))"
      erlang: "-spec sort_items(N :: integer(), M :: integer(), Group :: [integer()],\
        \ BeforeItems :: [[integer()]]) -> [integer()].\nsort_items(N, M, Group, BeforeItems)\
        \ ->\n    {NewGroupList, NewM} = assign_groups(Group, M, []),\n    GroupArray\
        \ = array:from_list(NewGroupList),\n    ItemAdj = array:new(N, {default, []}),\n\
        \    ItemDeg = array:new(N, {default, 0}),\n    GroupAdj = array:new(NewM, {default,\
        \ []}),\n    GroupDeg = array:new(NewM, {default, 0}),\n    {IAdj, IDeg, GAdj,\
        \ GDeg} = build_graphs(0, BeforeItems, GroupArray, ItemAdj, ItemDeg, GroupAdj,\
        \ GroupDeg),\n    ItemOrder = topo_sort(IAdj, IDeg, N),\n    GroupOrder = topo_sort(GAdj,\
        \ GDeg, NewM),\n    case (length(ItemOrder) == N) and (length(GroupOrder) ==\
        \ NewM) of\n        true ->\n            GroupToItems = group_items(ItemOrder,\
        \ GroupArray, array:new(NewM, {default, []})),\n            assemble_result(GroupOrder,\
        \ GroupToItems, []);\n        false -> []\n    end.\n\nassign_groups([], M,\
        \ Acc) -> {lists:reverse(Acc), M};\nassign_groups([(-1) | T], M, Acc) -> assign_groups(T,\
        \ M + 1, [M | Acc]);\nassign_groups([H | T], M, Acc) -> assign_groups(T, M,\
        \ [H | Acc]).\n\nbuild_graphs(N, [], _GroupArray, ItemAdj, ItemDeg, GroupAdj,\
        \ GroupDeg) ->\n    {ItemAdj, ItemDeg, GroupAdj, GroupDeg};\nbuild_graphs(I,\
        \ [BeforeH | BeforeT], GroupArray, ItemAdj, ItemDeg, GroupAdj, GroupDeg) ->\n\
        \    {NewItemAdj, NewItemDeg, NewGroupAdj, NewGroupDeg} = \n        lists:foldl(fun(Prev,\
        \ {IA, ID, GA, GD}) ->\n            NIA = array:set(Prev, [I | array:get(Prev,\
        \ IA)], IA),\n            NID = array:set(I, array:get(I, ID) + 1, ID),\n  \
        \          GI = array:get(I, GroupArray),\n            GP = array:get(Prev,\
        \ GroupArray),\n            {NGA, NGD} = if GI /= GP ->\n                  \
        \              {array:set(GP, [GI | array:get(GP, GA)], GA),\n             \
        \                    array:set(GI, array:get(GI, GD) + 1, GD)};\n          \
        \                   true -> {GA, GD}\n                         end,\n      \
        \      {NIA, NID, NGA, NGD}\n        end, {ItemAdj, ItemDeg, GroupAdj, GroupDeg},\
        \ BeforeH),\n    build_graphs(I + 1, BeforeT, GroupArray, NewItemAdj, NewItemDeg,\
        \ NewGroupAdj, NewGroupDeg).\n\ntopo_sort(Adj, Deg, Count) ->\n    Q = [Idx\
        \ || Idx <- lists:seq(0, Count-1), array:get(Idx, Deg) == 0],\n    topo_sort_loop(Adj,\
        \ Deg, queue:from_list(Q), [], 0, Count).\n\ntopo_sort_loop(_Adj, _Deg, Q, Res,\
        \ VisitedCount, Count) ->\n    case queue:out(Q) of\n        {{value, U}, Q1}\
        \ ->\n            Edges = array:get(U, Adj),\n            {NewDeg, NewQ} = lists:foldl(fun(V,\
        \ {D, QIn}) ->\n                ND = array:get(V, D) - 1,\n                NQ\
        \ = if ND == 0 -> queue:in(V, QIn); true -> QIn end,\n                {array:set(V,\
        \ ND, D), NQ}\n            end, {Deg, Q1}, Edges),\n            topo_sort_loop(Adj,\
        \ NewDeg, NewQ, [U | Res], VisitedCount + 1, Count);\n        {empty, _} ->\n\
        \            if VisitedCount == Count -> lists:reverse(Res); true -> [] end\n\
        \    end.\n\ngroup_items([], _GroupArray, Acc) -> Acc;\ngroup_items([H | T],\
        \ GroupArray, Acc) ->\n    G = array:get(H, GroupArray),\n    group_items(T,\
        \ GroupArray, array:set(G, [H | array:get(G, Acc)], Acc)).\n\nassemble_result([],\
        \ _GroupToItems, Acc) -> lists:append(lists:reverse(Acc));\nassemble_result([G\
        \ | T], GroupToItems, Acc) ->\n    ItemsInGroup = array:get(G, GroupToItems),\n\
        \    assemble_result(T, GroupToItems, [lists:reverse(ItemsInGroup) | Acc])."
      elixir: "defmodule Solution do\n  @spec sort_items(n :: integer, m :: integer,\
        \ group :: [integer], before_items :: [[integer]]) :: [integer]\n  def sort_items(n,\
        \ m, group, before_items) do\n    {new_group_list, new_m} = Enum.map_reduce(group,\
        \ m, fn g, acc_m ->\n      if g == -1, do: {acc_m, acc_m + 1}, else: {g, acc_m}\n\
        \    end)\n    group_tuple = List.to_tuple(new_group_list)\n\n    {i_adj, i_deg,\
        \ g_adj, g_deg} = before_items\n      |> Enum.with_index()\n      |> Enum.reduce({%{},\
        \ %{}, %{}, %{}}, fn {before_i, i}, acc ->\n        Enum.reduce(before_i, acc,\
        \ fn prev, {ia, id, ga, gd} ->\n          ia_new = Map.update(ia, prev, [i],\
        \ &[i | &1])\n          id_new = Map.update(id, i, 1, &(&1 + 1))\n         \
        \ gi = elem(group_tuple, i)\n          gp = elem(group_tuple, prev)\n      \
        \    {ga_new, gd_new} = if gi != gp do\n            {Map.update(ga, gp, [gi],\
        \ &[gi | &1]), Map.update(gd, gi, 1, &(&1 + 1))}\n          else\n         \
        \   {ga, gd}\n          end\n          {ia_new, id_new, ga_new, gd_new}\n  \
        \      end)\n      end)\n\n    item_order = topo_sort(i_adj, i_deg, n)\n   \
        \ group_order = topo_sort(g_adj, g_deg, new_m)\n\n    if length(item_order)\
        \ == n and length(group_order) == new_m do\n      group_to_items = Enum.reduce(item_order,\
        \ %{}, fn item, acc ->\n        g = elem(group_tuple, item)\n        Map.update(acc,\
        \ g, [item], &[item | &1])\n      end)\n      Enum.flat_map(group_order, fn\
        \ g ->\n        Map.get(group_to_items, g, []) |> Enum.reverse()\n      end)\n\
        \    else\n      []\n    end\n  end\n\n  defp topo_sort(adj, deg, count) do\n\
        \    q = Enum.filter(0..(count - 1), fn i -> Map.get(deg, i, 0) == 0 end)\n\
        \        |> :queue.from_list()\n    topo_sort_loop(adj, deg, q, [], 0, count)\n\
        \  end\n\n  defp topo_sort_loop(adj, deg, q, res, visited_count, count) do\n\
        \    case :queue.out(q) do\n      {{:value, u}, q1} ->\n        edges = Map.get(adj,\
        \ u, [])\n        {new_deg, new_q} = Enum.reduce(edges, {deg, q1}, fn v, {d_acc,\
        \ q_acc} ->\n          nv_deg = Map.get(d_acc, v) - 1\n          {Map.put(d_acc,\
        \ v, nv_deg), if(nv_deg == 0, do: :queue.in(v, q_acc), else: q_acc)}\n     \
        \   end)\n        topo_sort_loop(adj, new_deg, new_q, [u | res], visited_count\
        \ + 1, count)\n      {:empty, _} ->\n        if visited_count == count, do:\
        \ Enum.reverse(res), else: []\n    end\n  end\nend"
    approach: 'The problem can be solved by performing topological sorting at two levels:
      the items level and the groups level. First, assign items without a group (-1)
      to unique new group IDs starting from $m$. Then, construct two directed graphs:
      an item-dependency graph and a group-dependency graph. An edge exists between
      items $u$ and $v$ if $u$ must come before $v$. Similarly, an edge exists between
      groups $G_u$ and $G_v$ if there is a dependency $u \to v$ and they belong to different
      groups. Multiple dependencies between the same groups are handled naturally by
      the in-degree count in Kahn''s algorithm.


      After building the graphs, perform topological sorting on both. If either graph
      contains a cycle, no valid ordering exists, and we return an empty list. The global
      topological order of items ensures that all item-level dependencies are satisfied,
      while the group topological order ensures that group-level constraints are met.
      We then organize the sorted items into buckets based on their group IDs. Finally,
      we concatenate these buckets in the order specified by the sorted group list,
      ensuring that all items belonging to the same group are contiguous and their internal
      relative order is preserved.'
    time_complexity: O(n + e), where $n$ is the number of items and $e$ is the number
      of dependencies in beforeItems. We iterate through the items and their dependencies
      to build graphs, then perform two topological sorts (one on $n$ items and one
      on up to $n+m$ groups), each taking time proportional to the number of nodes and
      edges.
    space_complexity: O(n + e) to store the adjacency lists for items and groups, the
      in-degree arrays, and the final item and group ordering lists.
    elapsed_time: 429.0933482646942
    model: gemini-3-flash-preview
    generated_at: '2026-12-03 23:10:30 '
---

## Problem #1203: Sort Items by Groups Respecting Dependencies

**Difficulty:** Hard

**Topics:** Depth-First Search, Breadth-First Search, Graph Theory, Topological Sort, Directed Acyclic Graph

## Problem Description

<p>There are&nbsp;<code>n</code>&nbsp;items each&nbsp;belonging to zero or one of&nbsp;<code>m</code>&nbsp;groups where <code>group[i]</code>&nbsp;is the group that the <code>i</code>-th item belongs to and it&#39;s equal to <code>-1</code>&nbsp;if the <code>i</code>-th item belongs to no group. The items and the groups are zero indexed. A group can have no item belonging to it.</p>

<p>Return a sorted list of the items such that:</p>

<ul>
	<li>The items that belong to the same group are next to each other in the sorted list.</li>
	<li>There are some&nbsp;relations&nbsp;between these items where&nbsp;<code>beforeItems[i]</code>&nbsp;is a list containing all the items that should come before the&nbsp;<code>i</code>-th item in the sorted array (to the left of the&nbsp;<code>i</code>-th item).</li>
</ul>

<p>Return any solution if there is more than one solution and return an <strong>empty list</strong>&nbsp;if there is no solution.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<p><strong><img alt="" src="https://assets.leetcode.com/uploads/2019/09/11/1359_ex1.png" style="width: 191px; height: 181px;" /></strong></p>

<pre>
<strong>Input:</strong> n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3,6],[],[],[]]
<strong>Output:</strong> [6,3,4,1,5,2,0,7]
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3],[],[4],[]]
<strong>Output:</strong> []
<strong>Explanation:</strong>&nbsp;This is the same as example 1 except that 4 needs to be before 6 in the sorted list.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= m &lt;= n &lt;= 3 * 10<sup>4</sup></code></li>
	<li><code>group.length == beforeItems.length == n</code></li>
	<li><code>-1 &lt;= group[i] &lt;= m - 1</code></li>
	<li><code>0 &lt;= beforeItems[i].length &lt;= n - 1</code></li>
	<li><code>0 &lt;= beforeItems[i][j] &lt;= n - 1</code></li>
	<li><code>i != beforeItems[i][j]</code></li>
	<li><code>beforeItems[i]&nbsp;</code>does not contain&nbsp;duplicates elements.</li>
</ul>


## Hints

1. Think of it as a graph problem.

2. We need to find a topological order on the dependency graph.

3. Build two graphs, one for the groups and another for the items.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The problem can be solved by performing topological sorting at two levels: the items level and the groups level. First, assign items without a group (-1) to unique new group IDs starting from $m$. Then, construct two directed graphs: an item-dependency graph and a group-dependency graph. An edge exists between items $u$ and $v$ if $u$ must come before $v$. Similarly, an edge exists between groups $G_u$ and $G_v$ if there is a dependency $u \to v$ and they belong to different groups. Multiple dependencies between the same groups are handled naturally by the in-degree count in Kahn's algorithm.

After building the graphs, perform topological sorting on both. If either graph contains a cycle, no valid ordering exists, and we return an empty list. The global topological order of items ensures that all item-level dependencies are satisfied, while the group topological order ensures that group-level constraints are met. We then organize the sorted items into buckets based on their group IDs. Finally, we concatenate these buckets in the order specified by the sorted group list, ensuring that all items belonging to the same group are contiguous and their internal relative order is preserved.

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
    vector<int> sortItems(int n, int m, vector<int>& group, vector<vector<int>>& beforeItems) {
        int newM = m;
        for (int i = 0; i < n; ++i) {
            if (group[i] == -1) group[i] = newM++;
        }

        vector<vector<int>> itemAdj(n);
        vector<int> itemInDegree(n, 0);
        vector<vector<int>> groupAdj(newM);
        vector<int> groupInDegree(newM, 0);

        for (int i = 0; i < n; ++i) {
            for (int prev : beforeItems[i]) {
                itemAdj[prev].push_back(i);
                itemInDegree[i]++;
                if (group[i] != group[prev]) {
                    groupAdj[group[prev]].push_back(group[i]);
                    groupInDegree[group[i]]++;
                }
            }
        }

        vector<int> itemOrder = topoSort(n, itemInDegree, itemAdj);
        vector<int> groupOrder = topoSort(newM, groupInDegree, groupAdj);

        if (itemOrder.empty() || groupOrder.empty()) return {};

        vector<vector<int>> groupToItems(newM);
        for (int item : itemOrder) {
            groupToItems[group[item]].push_back(item);
        }

        vector<int> result;
        for (int g : groupOrder) {
            for (int item : groupToItems[g]) {
                result.push_back(item);
            }
        }

        return result;
    }

private:
    vector<int> topoSort(int count, vector<int>& inDegree, vector<vector<int>>& adj) {
        vector<int> res;
        queue<int> q;
        for (int i = 0; i < count; ++i) {
            if (inDegree[i] == 0) q.push(i);
        }

        while (!q.empty()) {
            int u = q.front();
            q.pop();
            res.push_back(u);
            for (int v : adj[u]) {
                if (--inDegree[v] == 0) q.push(v);
            }
        }
        return res.size() == count ? res : vector<int>();
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public int[] sortItems(int n, int m, int[] group, List<List<Integer>> beforeItems) {
        int newM = m;
        for (int i = 0; i < n; i++) {
            if (group[i] == -1) group[i] = newM++;
        }

        List<Integer>[] itemAdj = new ArrayList[n];
        int[] itemInDegree = new int[n];
        for (int i = 0; i < n; i++) itemAdj[i] = new ArrayList<>();

        List<Integer>[] groupAdj = new ArrayList[newM];
        int[] groupInDegree = new int[newM];
        for (int i = 0; i < newM; i++) groupAdj[i] = new ArrayList<>();

        for (int i = 0; i < n; i++) {
            for (int prev : beforeItems.get(i)) {
                itemAdj[prev].add(i);
                itemInDegree[i]++;
                if (group[i] != group[prev]) {
                    groupAdj[group[prev]].add(group[i]);
                    groupInDegree[group[i]]++;
                }
            }
        }

        List<Integer> itemOrder = topoSort(n, itemInDegree, itemAdj);
        List<Integer> groupOrder = topoSort(newM, groupInDegree, groupAdj);

        if (itemOrder == null || groupOrder == null) return new int[0];

        List<Integer>[] groupToItems = new ArrayList[newM];
        for (int i = 0; i < newM; i++) groupToItems[i] = new ArrayList<>();
        for (int item : itemOrder) {
            groupToItems[group[item]].add(item);
        }

        int[] result = new int[n];
        int idx = 0;
        for (int g : groupOrder) {
            for (int item : groupToItems[g]) {
                result[idx++] = item;
            }
        }

        return result;
    }

    private List<Integer> topoSort(int count, int[] inDegree, List<Integer>[] adj) {
        List<Integer> res = new ArrayList<>();
        Queue<Integer> q = new LinkedList<>();
        for (int i = 0; i < count; i++) {
            if (inDegree[i] == 0) q.offer(i);
        }

        while (!q.isEmpty()) {
            int u = q.poll();
            res.add(u);
            for (int v : adj[u]) {
                if (--inDegree[v] == 0) q.offer(v);
            }
        }
        return res.size() == count ? res : null;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
import collections

class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        """
        :type n: int
        :type m: int
        :type group: List[int]
        :type beforeItems: List[List[int]]
        :rtype: List[int]
        """
        new_m = m
        for i in range(n):
            if group[i] == -1:
                group[i] = new_m
                new_m += 1

        item_adj = [[] for _ in range(n)]
        item_deg = [0] * n
        group_adj = [[] for _ in range(new_m)]
        group_deg = [0] * new_m

        for i in range(n):
            for prev in beforeItems[i]:
                item_adj[prev].append(i)
                item_deg[i] += 1
                if group[i] != group[prev]:
                    group_adj[group[prev]].append(group[i])
                    group_deg[group[i]] += 1

        def topo_sort(adj, deg, count):
            res = []
            q = collections.deque([i for i in range(count) if deg[i] == 0])
            while q:
                u = q.popleft()
                res.append(u)
                for v in adj[u]:
                    deg[v] -= 1
                    if deg[v] == 0:
                        q.append(v)
            return res if len(res) == count else []

        item_order = topo_sort(item_adj, item_deg, n)
        group_order = topo_sort(group_adj, group_deg, new_m)

        if not item_order or not group_order:
            return []

        group_to_items = [[] for _ in range(new_m)]
        for item in item_order:
            group_to_items[group[item]].append(item)

        result = []
        for g in group_order:
            result.extend(group_to_items[g])

        return result
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
import collections

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        new_m = m
        for i in range(n):
            if group[i] == -1:
                group[i] = new_m
                new_m += 1

        item_adj = [[] for _ in range(n)]
        item_deg = [0] * n
        group_adj = [[] for _ in range(new_m)]
        group_deg = [0] * new_m

        for i in range(n):
            for prev in beforeItems[i]:
                item_adj[prev].append(i)
                item_deg[i] += 1
                if group[i] != group[prev]:
                    group_adj[group[prev]].append(group[i])
                    group_deg[group[i]] += 1

        def topo_sort(adj, deg, count):
            res = []
            q = collections.deque([i for i in range(count) if deg[i] == 0])
            while q:
                u = q.popleft()
                res.append(u)
                for v in adj[u]:
                    deg[v] -= 1
                    if deg[v] == 0:
                        q.append(v)
            return res if len(res) == count else []

        item_order = topo_sort(item_adj, item_deg, n)
        group_order = topo_sort(group_adj, group_deg, new_m)

        if not item_order or not group_order:
            return []

        group_to_items = [[] for _ in range(new_m)]
        for item in item_order:
            group_to_items[group[item]].append(item)

        result = []
        for g in group_order:
            result.extend(group_to_items[g])

        return result
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
#include <stdlib.h>
#include <string.h>

int* topo_sort(int count, int* deg, int** adj, int* adj_size, int* return_count) {
    int* res = (int*)malloc(count * sizeof(int));
    int* queue = (int*)malloc(count * sizeof(int));
    int head = 0, tail = 0;
    for (int i = 0; i < count; i++) {
        if (deg[i] == 0) queue[tail++] = i;
    }
    int visited = 0;
    while (head < tail) {
        int u = queue[head++];
        res[visited++] = u;
        for (int i = 0; i < adj_size[u]; i++) {
            int v = adj[u][i];
            if (--deg[v] == 0) queue[tail++] = v;
        }
    }
    free(queue);
    if (visited == count) {
        *return_count = count;
        return res;
    } else {
        free(res);
        *return_count = 0;
        return NULL;
    }
}

int* sortItems(int n, int m, int* group, int groupSize, int** beforeItems, int beforeItemsSize, int* beforeItemsColSize, int* returnSize) {
    int new_m = m;
    for (int i = 0; i < n; i++) {
        if (group[i] == -1) group[i] = new_m++;
    }

    int** item_adj = (int**)malloc(n * sizeof(int*));
    int* item_adj_size = (int*)calloc(n, sizeof(int));
    int* item_adj_cap = (int*)malloc(n * sizeof(int));
    for (int i = 0; i < n; i++) {
        item_adj_cap[i] = beforeItemsColSize[i] > 0 ? beforeItemsColSize[i] : 1;
        item_adj[i] = (int*)malloc(item_adj_cap[i] * sizeof(int));
        item_adj_size[i] = 0;
    }

    int* item_deg = (int*)calloc(n, sizeof(int));
    int** group_adj = (int**)malloc(new_m * sizeof(int*));
    int* group_adj_size = (int*)calloc(new_m, sizeof(int));
    int* group_adj_cap = (int*)malloc(new_m * sizeof(int));
    for (int i = 0; i < new_m; i++) {
        group_adj_cap[i] = 4; 
        group_adj[i] = (int*)malloc(group_adj_cap[i] * sizeof(int));
    }
    int* group_deg = (int*)calloc(new_m, sizeof(int));

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < beforeItemsColSize[i]; j++) {
            int prev = beforeItems[i][j];
            if (item_adj_size[prev] == item_adj_cap[prev]) {
                item_adj_cap[prev] *= 2;
                item_adj[prev] = (int*)realloc(item_adj[prev], item_adj_cap[prev] * sizeof(int));
            }
            item_adj[prev][item_adj_size[prev]++] = i;
            item_deg[i]++;

            if (group[i] != group[prev]) {
                int g_u = group[prev], g_v = group[i];
                if (group_adj_size[g_u] == group_adj_cap[g_u]) {
                    group_adj_cap[g_u] *= 2;
                    group_adj[g_u] = (int*)realloc(group_adj[g_u], group_adj_cap[g_u] * sizeof(int));
                }
                group_adj[g_u][group_adj_size[g_u]++] = g_v;
                group_deg[g_v]++;
            }
        }
    }

    int item_count = 0, group_count = 0;
    int* item_order = topo_sort(n, item_deg, item_adj, item_adj_size, &item_count);
    int* group_order = topo_sort(new_m, group_deg, group_adj, group_adj_size, &group_count);

    if (!item_order || !group_order) {
        for (int i = 0; i < n; i++) free(item_adj[i]);
        for (int i = 0; i < new_m; i++) free(group_adj[i]);
        free(item_adj); free(group_adj); free(item_adj_size); free(group_adj_size);
        free(item_adj_cap); free(group_adj_cap); free(item_deg); free(group_deg);
        if (item_order) free(item_order);
        if (group_order) free(group_order);
        *returnSize = 0;
        return NULL;
    }

    int** group_to_items = (int**)malloc(new_m * sizeof(int*));
    int* group_to_items_size = (int*)calloc(new_m, sizeof(int));
    int* group_to_items_cap = (int*)malloc(new_m * sizeof(int));
    for (int i = 0; i < new_m; i++) {
        group_to_items_cap[i] = 4;
        group_to_items[i] = (int*)malloc(group_to_items_cap[i] * sizeof(int));
    }

    for (int i = 0; i < n; i++) {
        int item = item_order[i];
        int g = group[item];
        if (group_to_items_size[g] == group_to_items_cap[g]) {
            group_to_items_cap[g] *= 2;
            group_to_items[g] = (int*)realloc(group_to_items[g], group_to_items_cap[g] * sizeof(int));
        }
        group_to_items[g][group_to_items_size[g]++] = item;
    }

    int* result = (int*)malloc(n * sizeof(int));
    int idx = 0;
    for (int i = 0; i < new_m; i++) {
        int g = group_order[i];
        for (int j = 0; j < group_to_items_size[g]; j++) {
            result[idx++] = group_to_items[g][j];
        }
    }

    for (int i = 0; i < n; i++) free(item_adj[i]);
    for (int i = 0; i < new_m; i++) { free(group_adj[i]); free(group_to_items[i]); }
    free(item_adj); free(group_adj); free(item_adj_size); free(group_adj_size);
    free(item_adj_cap); free(group_adj_cap); free(item_deg); free(group_deg);
    free(item_order); free(group_order); free(group_to_items); free(group_to_items_size); free(group_to_items_cap);

    *returnSize = n;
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
using System.Linq;

public class Solution {
    public int[] SortItems(int n, int m, int[] group, IList<IList<int>> beforeItems) {
        int newM = m;
        for (int i = 0; i < n; i++) {
            if (group[i] == -1) {
                group[i] = newM++;
            }
        }

        List<int>[] itemAdj = new List<int>[n];
        int[] itemDeg = new int[n];
        for (int i = 0; i < n; i++) itemAdj[i] = new List<int>();

        List<int>[] groupAdj = new List<int>[newM];
        int[] groupDeg = new int[newM];
        for (int i = 0; i < newM; i++) groupAdj[i] = new List<int>();

        for (int i = 0; i < n; i++) {
            foreach (int prev in beforeItems[i]) {
                itemAdj[prev].Add(i);
                itemDeg[i]++;
                if (group[i] != group[prev]) {
                    groupAdj[group[prev]].Add(group[i]);
                    groupDeg[group[i]]++;
                }
            }
        }

        List<int> itemOrder = TopoSort(itemAdj, itemDeg, n);
        List<int> groupOrder = TopoSort(groupAdj, groupDeg, newM);

        if (itemOrder.Count == 0 || groupOrder.Count == 0) {
            return new int[0];
        }

        List<int>[] groupToItems = new List<int>[newM];
        for (int i = 0; i < newM; i++) groupToItems[i] = new List<int>();

        foreach (int item in itemOrder) {
            groupToItems[group[item]].Add(item);
        }

        List<int> result = new List<int>();
        foreach (int g in groupOrder) {
            result.AddRange(groupToItems[g]);
        }

        return result.ToArray();
    }

    private List<int> TopoSort(List<int>[] adj, int[] deg, int count) {
        List<int> res = new List<int>();
        Queue<int> q = new Queue<int>();
        for (int i = 0; i < count; i++) {
            if (deg[i] == 0) q.Enqueue(i);
        }

        while (q.Count > 0) {
            int u = q.Dequeue();
            res.Add(u);
            foreach (int v in adj[u]) {
                if (--deg[v] == 0) {
                    q.Enqueue(v);
                }
            }
        }

        return res.Count == count ? res : new List<int>();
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
 * @param {number} m
 * @param {number[]} group
 * @param {number[][]} beforeItems
 * @return {number[]}
 */
var sortItems = function(n, m, group, beforeItems) {
    let newM = m;
    for (let i = 0; i < n; i++) {
        if (group[i] === -1) {
            group[i] = newM++;
        }
    }

    const itemAdj = Array.from({ length: n }, () => []);
    const itemDeg = new Int32Array(n);
    const groupAdj = Array.from({ length: newM }, () => []);
    const groupDeg = new Int32Array(newM);

    for (let i = 0; i < n; i++) {
        for (const prev of beforeItems[i]) {
            itemAdj[prev].push(i);
            itemDeg[i]++;
            if (group[i] !== group[prev]) {
                groupAdj[group[prev]].push(group[i]);
                groupDeg[group[i]]++;
            }
        }
    }

    const topoSort = (adj, deg, count) => {
        const res = [];
        const q = [];
        for (let i = 0; i < count; i++) {
            if (deg[i] === 0) q.push(i);
        }
        let head = 0;
        while (head < q.length) {
            const u = q[head++];
            res.push(u);
            for (const v of adj[u]) {
                if (--deg[v] === 0) {
                    q.push(v);
                }
            }
        }
        return res.length === count ? res : [];
    };

    const itemOrder = topoSort(itemAdj, itemDeg, n);
    const groupOrder = topoSort(groupAdj, groupDeg, newM);

    if (itemOrder.length === 0 || groupOrder.length === 0) {
        return [];
    }

    const groupToItems = Array.from({ length: newM }, () => []);
    for (const item of itemOrder) {
        groupToItems[group[item]].push(item);
    }

    const result = [];
    for (const g of groupOrder) {
        for (const item of groupToItems[g]) {
            result.push(item);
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
function sortItems(n: number, m: number, group: number[], beforeItems: number[][]): number[] {
    let newM = m;
    const g = [...group];
    for (let i = 0; i < n; i++) {
        if (g[i] === -1) {
            g[i] = newM++;
        }
    }

    const itemAdj: number[][] = Array.from({ length: n }, () => []);
    const itemDeg: number[] = new Array(n).fill(0);
    const groupAdj: number[][] = Array.from({ length: newM }, () => []);
    const groupDeg: number[] = new Array(newM).fill(0);

    for (let i = 0; i < n; i++) {
        for (const prev of beforeItems[i]) {
            itemAdj[prev].push(i);
            itemDeg[i]++;
            if (g[i] !== g[prev]) {
                groupAdj[g[prev]].push(g[i]);
                groupDeg[g[i]]++;
            }
        }
    }

    function topoSort(adj: number[][], deg: number[], count: number): number[] {
        const res: number[] = [];
        const q: number[] = [];
        for (let i = 0; i < count; i++) {
            if (deg[i] === 0) q.push(i);
        }
        let head = 0;
        while (head < q.length) {
            const u = q[head++];
            res.push(u);
            for (const v of adj[u]) {
                deg[v]--;
                if (deg[v] === 0) q.push(v);
            }
        }
        return res.length === count ? res : [];
    }

    const itemOrder = topoSort(itemAdj, itemDeg, n);
    const groupOrder = topoSort(groupAdj, groupDeg, newM);

    if (itemOrder.length === 0 || groupOrder.length === 0) {
        return [];
    }

    const groupToItems: number[][] = Array.from({ length: newM }, () => []);
    for (const item of itemOrder) {
        groupToItems[g[item]].push(item);
    }

    const result: number[] = [];
    for (const gid of groupOrder) {
        for (const item of groupToItems[gid]) {
            result.push(item);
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
     * @param Integer $n
     * @param Integer $m
     * @param Integer[] $group
     * @param Integer[][] $beforeItems
     * @return Integer[]
     */
    function sortItems($n, $m, $group, $beforeItems) {
        $newM = $m;
        for ($i = 0; $i < $n; $i++) {
            if ($group[$i] == -1) {
                $group[$i] = $newM++;
            }
        }

        $itemAdj = array_fill(0, $n, []);
        $itemDeg = array_fill(0, $n, 0);
        $groupAdj = array_fill(0, $newM, []);
        $groupDeg = array_fill(0, $newM, 0);

        for ($i = 0; $i < $n; $i++) {
            foreach ($beforeItems[$i] as $prev) {
                $itemAdj[$prev][] = $i;
                $itemDeg[$i]++;
                if ($group[$i] != $group[$prev]) {
                    $groupAdj[$group[$prev]][] = $group[$i];
                    $groupDeg[$group[$i]]++;
                }
            }
        }

        $itemOrder = $this->topoSort($itemAdj, $itemDeg, $n);
        $groupOrder = $this->topoSort($groupAdj, $groupDeg, $newM);

        if (empty($itemOrder) || empty($groupOrder)) {
            return [];
        }

        $groupToItems = array_fill(0, $newM, []);
        foreach ($itemOrder as $item) {
            $groupToItems[$group[$item]][] = $item;
        }

        $result = [];
        foreach ($groupOrder as $gid) {
            foreach ($groupToItems[$gid] as $item) {
                $result[] = $item;
            }
        }

        return $result;
    }

    private function topoSort($adj, $deg, $count) {
        $res = [];
        $q = new SplQueue();
        for ($i = 0; $i < $count; $i++) {
            if ($deg[$i] === 0) {
                $q->enqueue($i);
            }
        }
        while (!$q->isEmpty()) {
            $u = $q->dequeue();
            $res[] = $u;
            foreach ($adj[$u] as $v) {
                $deg[$v]--;
                if ($deg[$v] === 0) {
                    $q->enqueue($v);
                }
            }
        }
        return count($res) === $count ? $res : [];
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func sortItems(_ n: Int, _ m: Int, _ group: [Int], _ beforeItems: [[Int]]) -> [Int] {
        var newM = m
        var g = group
        for i in 0..<n {
            if g[i] == -1 {
                g[i] = newM
                newM += 1
            }
        }

        var itemAdj = Array(repeating: [Int](), count: n)
        var itemDeg = Array(repeating: 0, count: n)
        var groupAdj = Array(repeating: [Int](), count: newM)
        var groupDeg = Array(repeating: 0, count: newM)

        for i in 0..<n {
            for prev in beforeItems[i] {
                itemAdj[prev].append(i)
                itemDeg[i] += 1
                if g[i] != g[prev] {
                    groupAdj[g[prev]].append(g[i])
                    groupDeg[g[i]] += 1
                }
            }
        }

        func topoSort(_ adj: [[Int]], _ deg: [Int], _ count: Int) -> [Int] {
            var inDegree = deg
            var queue = [Int]()
            for i in 0..<count {
                if inDegree[i] == 0 { queue.append(i) }
            }
            var res = [Int]()
            var head = 0
            while head < queue.count {
                let u = queue[head]
                head += 1
                res.append(u)
                for v in adj[u] {
                    inDegree[v] -= 1
                    if inDegree[v] == 0 { queue.append(v) }
                }
            }
            return res.count == count ? res : []
        }

        let itemOrder = topoSort(itemAdj, itemDeg, n)
        let groupOrder = topoSort(groupAdj, groupDeg, newM)

        if itemOrder.isEmpty || groupOrder.isEmpty {
            return []
        }

        var groupToItems = Array(repeating: [Int](), count: newM)
        for item in itemOrder {
            groupToItems[g[item]].append(item)
        }

        var result = [Int]()
        for gid in groupOrder {
            result.append(contentsOf: groupToItems[gid])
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
import kotlin.collections.ArrayDeque

class Solution {
    fun sortItems(n: Int, m: Int, group: IntArray, beforeItems: List<List<Int>>): IntArray {
        var newM = m
        val g = group.copyOf()
        for (i in 0 until n) {
            if (g[i] == -1) {
                g[i] = newM++
            }
        }

        val itemAdj = Array(n) { mutableListOf<Int>() }
        val itemDeg = IntArray(n)
        val groupAdj = Array(newM) { mutableListOf<Int>() }
        val groupDeg = IntArray(newM)

        for (i in 0 until n) {
            for (prev in beforeItems[i]) {
                itemAdj[prev].add(i)
                itemDeg[i]++
                if (g[i] != g[prev]) {
                    groupAdj[g[prev]].add(g[i])
                    groupDeg[g[i]]++
                }
            }
        }

        fun topoSort(adj: Array<MutableList<Int>>, deg: IntArray, count: Int): IntArray {
            val res = IntArray(count)
            val inDegree = deg.copyOf()
            val q = ArrayDeque<Int>()
            for (i in 0 until count) {
                if (inDegree[i] == 0) q.addLast(i)
            }
            var idx = 0
            while (q.isNotEmpty()) {
                val u = q.removeFirst()
                res[idx++] = u
                for (v in adj[u]) {
                    inDegree[v]--
                    if (inDegree[v] == 0) q.addLast(v)
                }
            }
            return if (idx == count) res else intArrayOf()
        }

        val itemOrder = topoSort(itemAdj, itemDeg, n)
        val groupOrder = topoSort(groupAdj, groupDeg, newM)

        if (itemOrder.isEmpty() || groupOrder.isEmpty()) {
            return intArrayOf()
        }

        val groupToItems = Array(newM) { mutableListOf<Int>() }
        for (item in itemOrder) {
            groupToItems[g[item]].add(item)
        }

        val result = IntArray(n)
        var resultIdx = 0
        for (gid in groupOrder) {
            for (item in groupToItems[gid]) {
                result[resultIdx++] = item
            }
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
import 'dart:collection';

class Solution {
  List<int> sortItems(int n, int m, List<int> group, List<List<int>> beforeItems) {
    int newM = m;
    for (int i = 0; i < n; i++) {
      if (group[i] == -1) {
        group[i] = newM;
        newM++;
      }
    }

    List<List<int>> itemAdj = List.generate(n, (_) => []);
    List<int> itemDeg = List.filled(n, 0);
    List<List<int>> groupAdj = List.generate(newM, (_) => []);
    List<int> groupDeg = List.filled(newM, 0);

    for (int i = 0; i < n; i++) {
      for (int prev in beforeItems[i]) {
        itemAdj[prev].add(i);
        itemDeg[i]++;
        if (group[i] != group[prev]) {
          groupAdj[group[prev]].add(group[i]);
          groupDeg[group[i]]++;
        }
      }
    }

    List<int> topoSort(List<List<int>> adj, List<int> deg, int count) {
      List<int> res = [];
      Queue<int> q = Queue<int>();
      for (int i = 0; i < count; i++) {
        if (deg[i] == 0) q.add(i);
      }
      while (q.isNotEmpty) {
        int u = q.removeFirst();
        res.add(u);
        for (int v in adj[u]) {
          deg[v]--;
          if (deg[v] == 0) q.add(v);
        }
      }
      return res.length == count ? res : [];
    }

    List<int> itemOrder = topoSort(itemAdj, itemDeg, n);
    List<int> groupOrder = topoSort(groupAdj, groupDeg, newM);

    if (itemOrder.isEmpty || groupOrder.isEmpty) return [];

    List<List<int>> groupToItems = List.generate(newM, (_) => []);
    for (int item in itemOrder) {
      groupToItems[group[item]].add(item);
    }

    List<int> result = [];
    for (int g in groupOrder) {
      result.addAll(groupToItems[g]);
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
func sortItems(n int, m int, group []int, beforeItems [][]int) []int {
    newM := m
    for i := 0; i < n; i++ {
        if group[i] == -1 {
            group[i] = newM
            newM++
        }
    }

    itemAdj := make([][]int, n)
    itemDeg := make([]int, n)
    groupAdj := make([][]int, newM)
    groupDeg := make([]int, newM)

    for i := 0; i < n; i++ {
        for _, prev := range beforeItems[i] {
            itemAdj[prev] = append(itemAdj[prev], i)
            itemDeg[i]++
            if group[i] != group[prev] {
                groupAdj[group[prev]] = append(groupAdj[group[prev]], group[i])
                groupDeg[group[i]]++
            }
        }
    }

    itemOrder := topoSort(itemAdj, itemDeg, n)
    groupOrder := topoSort(groupAdj, groupDeg, newM)

    if itemOrder == nil || groupOrder == nil {
        return []int{}
    }

    groupToItems := make([][]int, newM)
    for _, item := range itemOrder {
        groupToItems[group[item]] = append(groupToItems[group[item]], item)
    }

    result := make([]int, 0, n)
    for _, g := range groupOrder {
        result = append(result, groupToItems[g]...)
    }

    return result
}

func topoSort(adj [][]int, deg []int, count int) []int {
    res := make([]int, 0, count)
    q := make([]int, 0)
    for i := 0; i < count; i++ {
        if deg[i] == 0 {
            q = append(q, i)
        }
    }
    for len(q) > 0 {
        u := q[0]
        q = q[1:]
        res = append(res, u)
        for _, v := range adj[u] {
            deg[v]--
            if deg[v] == 0 {
                q = append(q, v)
            }
        }
    }
    if len(res) == count {
        return res
    }
    return nil
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
def sort_items(n, m, group, before_items)
  new_m = m
  (0...n).each do |i|
    if group[i] == -1
      group[i] = new_m
      new_m += 1
    end
  end

  item_adj = Array.new(n) { [] }
  item_deg = Array.new(n, 0)
  group_adj = Array.new(new_m) { [] }
  group_deg = Array.new(new_m, 0)

  (0...n).each do |i|
    before_items[i].each do |prev|
      item_adj[prev] << i
      item_deg[i] += 1
      if group[i] != group[prev]
        group_adj[group[prev]] << group[i]
        group_deg[group[i]] += 1
      end
    end
  end

  topo_sort = lambda do |adj, deg, count|
    res = []
    q = []
    (0...count).each { |i| q << i if deg[i] == 0 }
    until q.empty?
      u = q.shift
      res << u
      adj[u].each do |v|
        deg[v] -= 1
        q << v if deg[v] == 0
      end
    end
    res.length == count ? res : []
  end

  item_order = topo_sort.call(item_adj, item_deg, n)
  group_order = topo_sort.call(group_adj, group_deg, new_m)

  return [] if item_order.empty? || group_order.empty?

  group_to_items = Array.new(new_m) { [] }
  item_order.each do |item|
    group_to_items[group[item]] << item
  end

  result = []
  group_order.each do |g|
    result.concat(group_to_items[g])
  end

  result
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
import scala.collection.mutable

object Solution {
  def sortItems(n: Int, m: Int, group: Array[Int], beforeItems: List[List[Int]]): Array[Int] = {
    var newM = m
    for (i <- 0 until n) {
      if (group(i) == -1) {
        group(i) = newM
        newM += 1
      }
    }

    val itemAdj = Array.fill(n)(mutable.ArrayBuffer[Int]())
    val itemDeg = Array.fill(n)(0)
    val groupAdj = Array.fill(newM)(mutable.ArrayBuffer[Int]())
    val groupDeg = Array.fill(newM)(0)

    var i = 0
    val it = beforeItems.iterator
    while (it.hasNext) {
      val currentDeps = it.next()
      for (prev <- currentDeps) {
        itemAdj(prev) += i
        itemDeg(i) += 1
        if (group(i) != group(prev)) {
          groupAdj(group(prev)) += group(i)
          groupDeg(group(i)) += 1
        }
      }
      i += 1
    }

    def topoSort(adj: Array[mutable.ArrayBuffer[Int]], deg: Array[Int], count: Int): Array[Int] = {
      val res = mutable.ArrayBuffer[Int]()
      val q = mutable.Queue[Int]()
      for (idx <- 0 until count) {
        if (deg(idx) == 0) q.enqueue(idx)
      }
      while (q.nonEmpty) {
        val u = q.dequeue()
        res += u
        for (v <- adj(u)) {
          deg(v) -= 1
          if (deg(v) == 0) q.enqueue(v)
        }
      }
      if (res.length == count) res.toArray else Array.empty[Int]
    }

    val itemOrder = topoSort(itemAdj, itemDeg, n)
    val groupOrder = topoSort(groupAdj, groupDeg, newM)

    if (itemOrder.isEmpty || groupOrder.isEmpty) return Array.empty[Int]

    val groupToItems = Array.fill(newM)(mutable.ArrayBuffer[Int]())
    for (item <- itemOrder) {
      groupToItems(group(item)) += item
    }

    val result = mutable.ArrayBuffer[Int]()
    for (g <- groupOrder) {
      result ++= groupToItems(g)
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
use std::collections::VecDeque;

impl Solution {
    pub fn sort_items(n: i32, m: i32, group: Vec<i32>, before_items: Vec<Vec<i32>>) -> Vec<i32> {
        let n_usize = n as usize;
        let mut group = group;
        let mut new_m = m;
        for i in 0..n_usize {
            if group[i] == -1 {
                group[i] = new_m;
                new_m += 1;
            }
        }

        let new_m_usize = new_m as usize;
        let mut item_adj = vec![vec![]; n_usize];
        let mut item_deg = vec![0; n_usize];
        let mut group_adj = vec![vec![]; new_m_usize];
        let mut group_deg = vec![0; new_m_usize];

        for i in 0..n_usize {
            for &prev in &before_items[i] {
                let prev_usize = prev as usize;
                item_adj[prev_usize].push(i);
                item_deg[i] += 1;
                if group[i] != group[prev_usize] {
                    let gi = group[i] as usize;
                    let gp = group[prev_usize] as usize;
                    group_adj[gp].push(gi);
                    group_deg[gi] += 1;
                }
            }
        }

        let item_order = Self::topo_sort(&item_adj, &mut item_deg, n_usize);
        let group_order = Self::topo_sort(&group_adj, &mut group_deg, new_m_usize);

        if item_order.is_empty() || group_order.is_empty() {
            return vec![];
        }

        let mut group_to_items = vec![vec![]; new_m_usize];
        for &item in &item_order {
            group_to_items[group[item as usize] as usize].push(item);
        }

        let mut result = Vec::with_capacity(n_usize);
        for &g in &group_order {
            for &item in &group_to_items[g as usize] {
                result.push(item);
            }
        }

        result
    }

    fn topo_sort(adj: &Vec<Vec<usize>>, deg: &mut Vec<i32>, count: usize) -> Vec<i32> {
        let mut q = VecDeque::new();
        for i in 0..count {
            if deg[i] == 0 {
                q.push_back(i);
            }
        }
        let mut res = Vec::new();
        while let Some(u) = q.pop_front() {
            res.push(u as i32);
            for &v in &adj[u] {
                deg[v] -= 1;
                if deg[v] == 0 {
                    q.push_back(v);
                }
            }
        }
        if res.len() == count {
            res
        } else {
            vec![]
        }
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (sort-items n m group beforeItems)
  (-> exact-integer? exact-integer? (listof exact-integer?) (listof (listof exact-integer?)) (listof exact-integer?))
  (let* ([new-m m]
         [group-vec (list->vector group)])
    (for ([i (in-range n)])
      (when (= (vector-ref group-vec i) -1)
        (vector-set! group-vec i new-m)
        (set! new-m (+ new-m 1))))

    (let ([item-adj (make-vector n '())]
          [item-deg (make-vector n 0)]
          [group-adj (make-vector new-m '())]
          [group-deg (make-vector new-m 0)])
      (for ([prev-list (in-list beforeItems)]
            [i (in-range n)])
        (for ([prev (in-list prev-list)])
          (let ([gi (vector-ref group-vec i)]
                [gp (vector-ref group-vec prev)])
            (vector-set! item-adj prev (cons i (vector-ref item-adj prev)))
            (vector-set! item-deg i (+ (vector-ref item-deg i) 1))
            (unless (= gi gp)
              (vector-set! group-adj gp (cons gi (vector-ref group-adj gp)))
              (vector-set! group-deg gi (+ (vector-ref group-deg gi) 1))))))

      (define (topo-sort adj deg count)
        (let ([q (make-vector count)]
              [head 0]
              [tail 0]
              [res '()]
              [visited-count 0])
          (for ([i (in-range count)])
            (when (= (vector-ref deg i) 0)
              (vector-set! q tail i)
              (set! tail (+ tail 1))))
          (let loop ()
            (if (< head tail)
                (let ([u (vector-ref q head)])
                  (set! head (+ head 1))
                  (set! res (cons u res))
                  (set! visited-count (+ visited-count 1))
                  (for ([v (in-list (vector-ref adj u))])
                    (vector-set! deg v (- (vector-ref deg v) 1))
                    (when (= (vector-ref deg v) 0)
                      (vector-set! q tail v)
                      (set! tail (+ tail 1))))
                  (loop))
                (if (= visited-count count) (reverse res) '())))))

      (let ([item-order (topo-sort item-adj item-deg n)]
            [group-order (topo-sort group-adj group-deg new-m)])
        (if (or (null? item-order) (null? group-order))
            '()
            (let ([group-to-items (make-vector new-m '())])
              (for ([item (in-list item-order)])
                (let ([g (vector-ref group-vec item)])
                  (vector-set! group-to-items g (cons item (vector-ref group-to-items g)))))
              (let ([result-acc '()])
                (for ([g (in-list (reverse group-order))])
                  (for ([item (in-list (vector-ref group-to-items g))])
                    (set! result-acc (cons item result-acc))))
                result-acc)))))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec sort_items(N :: integer(), M :: integer(), Group :: [integer()], BeforeItems :: [[integer()]]) -> [integer()].
sort_items(N, M, Group, BeforeItems) ->
    {NewGroupList, NewM} = assign_groups(Group, M, []),
    GroupArray = array:from_list(NewGroupList),
    ItemAdj = array:new(N, {default, []}),
    ItemDeg = array:new(N, {default, 0}),
    GroupAdj = array:new(NewM, {default, []}),
    GroupDeg = array:new(NewM, {default, 0}),
    {IAdj, IDeg, GAdj, GDeg} = build_graphs(0, BeforeItems, GroupArray, ItemAdj, ItemDeg, GroupAdj, GroupDeg),
    ItemOrder = topo_sort(IAdj, IDeg, N),
    GroupOrder = topo_sort(GAdj, GDeg, NewM),
    case (length(ItemOrder) == N) and (length(GroupOrder) == NewM) of
        true ->
            GroupToItems = group_items(ItemOrder, GroupArray, array:new(NewM, {default, []})),
            assemble_result(GroupOrder, GroupToItems, []);
        false -> []
    end.

assign_groups([], M, Acc) -> {lists:reverse(Acc), M};
assign_groups([(-1) | T], M, Acc) -> assign_groups(T, M + 1, [M | Acc]);
assign_groups([H | T], M, Acc) -> assign_groups(T, M, [H | Acc]).

build_graphs(N, [], _GroupArray, ItemAdj, ItemDeg, GroupAdj, GroupDeg) ->
    {ItemAdj, ItemDeg, GroupAdj, GroupDeg};
build_graphs(I, [BeforeH | BeforeT], GroupArray, ItemAdj, ItemDeg, GroupAdj, GroupDeg) ->
    {NewItemAdj, NewItemDeg, NewGroupAdj, NewGroupDeg} = 
        lists:foldl(fun(Prev, {IA, ID, GA, GD}) ->
            NIA = array:set(Prev, [I | array:get(Prev, IA)], IA),
            NID = array:set(I, array:get(I, ID) + 1, ID),
            GI = array:get(I, GroupArray),
            GP = array:get(Prev, GroupArray),
            {NGA, NGD} = if GI /= GP ->
                                {array:set(GP, [GI | array:get(GP, GA)], GA),
                                 array:set(GI, array:get(GI, GD) + 1, GD)};
                             true -> {GA, GD}
                         end,
            {NIA, NID, NGA, NGD}
        end, {ItemAdj, ItemDeg, GroupAdj, GroupDeg}, BeforeH),
    build_graphs(I + 1, BeforeT, GroupArray, NewItemAdj, NewItemDeg, NewGroupAdj, NewGroupDeg).

topo_sort(Adj, Deg, Count) ->
    Q = [Idx || Idx <- lists:seq(0, Count-1), array:get(Idx, Deg) == 0],
    topo_sort_loop(Adj, Deg, queue:from_list(Q), [], 0, Count).

topo_sort_loop(_Adj, _Deg, Q, Res, VisitedCount, Count) ->
    case queue:out(Q) of
        {{value, U}, Q1} ->
            Edges = array:get(U, Adj),
            {NewDeg, NewQ} = lists:foldl(fun(V, {D, QIn}) ->
                ND = array:get(V, D) - 1,
                NQ = if ND == 0 -> queue:in(V, QIn); true -> QIn end,
                {array:set(V, ND, D), NQ}
            end, {Deg, Q1}, Edges),
            topo_sort_loop(Adj, NewDeg, NewQ, [U | Res], VisitedCount + 1, Count);
        {empty, _} ->
            if VisitedCount == Count -> lists:reverse(Res); true -> [] end
    end.

group_items([], _GroupArray, Acc) -> Acc;
group_items([H | T], GroupArray, Acc) ->
    G = array:get(H, GroupArray),
    group_items(T, GroupArray, array:set(G, [H | array:get(G, Acc)], Acc)).

assemble_result([], _GroupToItems, Acc) -> lists:append(lists:reverse(Acc));
assemble_result([G | T], GroupToItems, Acc) ->
    ItemsInGroup = array:get(G, GroupToItems),
    assemble_result(T, GroupToItems, [lists:reverse(ItemsInGroup) | Acc]).
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec sort_items(n :: integer, m :: integer, group :: [integer], before_items :: [[integer]]) :: [integer]
  def sort_items(n, m, group, before_items) do
    {new_group_list, new_m} = Enum.map_reduce(group, m, fn g, acc_m ->
      if g == -1, do: {acc_m, acc_m + 1}, else: {g, acc_m}
    end)
    group_tuple = List.to_tuple(new_group_list)

    {i_adj, i_deg, g_adj, g_deg} = before_items
      |> Enum.with_index()
      |> Enum.reduce({%{}, %{}, %{}, %{}}, fn {before_i, i}, acc ->
        Enum.reduce(before_i, acc, fn prev, {ia, id, ga, gd} ->
          ia_new = Map.update(ia, prev, [i], &[i | &1])
          id_new = Map.update(id, i, 1, &(&1 + 1))
          gi = elem(group_tuple, i)
          gp = elem(group_tuple, prev)
          {ga_new, gd_new} = if gi != gp do
            {Map.update(ga, gp, [gi], &[gi | &1]), Map.update(gd, gi, 1, &(&1 + 1))}
          else
            {ga, gd}
          end
          {ia_new, id_new, ga_new, gd_new}
        end)
      end)

    item_order = topo_sort(i_adj, i_deg, n)
    group_order = topo_sort(g_adj, g_deg, new_m)

    if length(item_order) == n and length(group_order) == new_m do
      group_to_items = Enum.reduce(item_order, %{}, fn item, acc ->
        g = elem(group_tuple, item)
        Map.update(acc, g, [item], &[item | &1])
      end)
      Enum.flat_map(group_order, fn g ->
        Map.get(group_to_items, g, []) |> Enum.reverse()
      end)
    else
      []
    end
  end

  defp topo_sort(adj, deg, count) do
    q = Enum.filter(0..(count - 1), fn i -> Map.get(deg, i, 0) == 0 end)
        |> :queue.from_list()
    topo_sort_loop(adj, deg, q, [], 0, count)
  end

  defp topo_sort_loop(adj, deg, q, res, visited_count, count) do
    case :queue.out(q) do
      {{:value, u}, q1} ->
        edges = Map.get(adj, u, [])
        {new_deg, new_q} = Enum.reduce(edges, {deg, q1}, fn v, {d_acc, q_acc} ->
          nv_deg = Map.get(d_acc, v) - 1
          {Map.put(d_acc, v, nv_deg), if(nv_deg == 0, do: :queue.in(v, q_acc), else: q_acc)}
        end)
        topo_sort_loop(adj, new_deg, new_q, [u | res], visited_count + 1, count)
      {:empty, _} ->
        if visited_count == count, do: Enum.reverse(res), else: []
    end
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(n + e), where $n$ is the number of items and $e$ is the number of dependencies in beforeItems. We iterate through the items and their dependencies to build graphs, then perform two topological sorts (one on $n$ items and one on up to $n+m$ groups), each taking time proportional to the number of nodes and edges.
- **Space Complexity:** O(n + e) to store the adjacency lists for items and groups, the in-degree arrays, and the final item and group ordering lists.
