---
layout: post
title: "Smallest String With Swaps"
date: 2026-12-02 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["Array", "Hash Table", "String", "Depth-First Search", "Breadth-First Search", "Union-Find", "Sorting"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/smallest-string-with-swaps/
ai_solutions:
  - solutions:
      cpp: "class Solution {\n    int findParent(vector<int>& parent, int x) {\n   \
        \     if (parent[x] != x) {\n            parent[x] = findParent(parent, parent[x]);\n\
        \        }\n        return parent[x];\n    }\n\npublic:\n    string smallestStringWithSwaps(string\
        \ s, vector<vector<int>>& pairs) {\n        int n = s.size();\n        vector<int>\
        \ parent(n), rank(n, 0);\n        for (int i = 0; i < n; ++i) {\n          \
        \  parent[i] = i;\n        }\n        for (const auto& p : pairs) {\n      \
        \      int ra = findParent(parent, p[0]);\n            int rb = findParent(parent,\
        \ p[1]);\n            if (ra != rb) {\n                if (rank[ra] < rank[rb])\
        \ {\n                    swap(ra, rb);\n                }\n                parent[rb]\
        \ = ra;\n                if (rank[ra] == rank[rb]) {\n                    rank[ra]++;\n\
        \                }\n            }\n        }\n        vector<vector<int>> groups(n);\n\
        \        for (int i = 0; i < n; ++i) {\n            groups[findParent(parent,\
        \ i)].push_back(i);\n        }\n        string res = s;\n        for (int r\
        \ = 0; r < n; ++r) {\n            if (groups[r].size() <= 1) {\n           \
        \     continue;\n            }\n            string chars;\n            chars.reserve(groups[r].size());\n\
        \            for (int idx : groups[r]) {\n                chars.push_back(s[idx]);\n\
        \            }\n            sort(chars.begin(), chars.end());\n            for\
        \ (size_t k = 0; k < groups[r].size(); ++k) {\n                res[groups[r][k]]\
        \ = chars[k];\n            }\n        }\n        return res;\n    }\n};"
      java: "class Solution {\n    private int find(int[] parent, int x) {\n       \
        \ while (parent[x] != x) {\n            parent[x] = parent[parent[x]];\n   \
        \         x = parent[x];\n        }\n        return x;\n    }\n\n    public\
        \ String smallestStringWithSwaps(String s, List<List<Integer>> pairs) {\n  \
        \      int n = s.length();\n        int[] parent = new int[n];\n        int[]\
        \ rank = new int[n];\n        for (int i = 0; i < n; i++) {\n            parent[i]\
        \ = i;\n        }\n        for (List<Integer> p : pairs) {\n            int\
        \ ra = find(parent, p.get(0));\n            int rb = find(parent, p.get(1));\n\
        \            if (ra != rb) {\n                if (rank[ra] < rank[rb]) {\n \
        \                   parent[ra] = rb;\n                } else if (rank[ra] >\
        \ rank[rb]) {\n                    parent[rb] = ra;\n                } else\
        \ {\n                    parent[rb] = ra;\n                    rank[ra]++;\n\
        \                }\n            }\n        }\n        Map<Integer, List<Integer>>\
        \ groups = new HashMap<>();\n        for (int i = 0; i < n; i++) {\n       \
        \     int root = find(parent, i);\n            groups.computeIfAbsent(root,\
        \ k -> new ArrayList<>()).add(i);\n        }\n        char[] res = s.toCharArray();\n\
        \        for (List<Integer> indices : groups.values()) {\n            if (indices.size()\
        \ <= 1) {\n                continue;\n            }\n            char[] chars\
        \ = new char[indices.size()];\n            for (int i = 0; i < indices.size();\
        \ i++) {\n                chars[i] = res[indices.get(i)];\n            }\n \
        \           Arrays.sort(chars);\n            for (int i = 0; i < indices.size();\
        \ i++) {\n                res[indices.get(i)] = chars[i];\n            }\n \
        \       }\n        return new String(res);\n    }\n}"
      python: "class Solution(object):\n    def smallestStringWithSwaps(self, s, pairs):\n\
        \        \"\"\"\n        :type s: str\n        :type pairs: List[List[int]]\n\
        \        :rtype: str\n        \"\"\"\n        n = len(s)\n        parent = list(range(n))\n\
        \        rank = [0] * n\n\n        def find(x):\n            while parent[x]\
        \ != x:\n                parent[x] = parent[parent[x]]\n                x =\
        \ parent[x]\n            return x\n\n        for a, b in pairs:\n          \
        \  ra, rb = find(a), find(b)\n            if ra != rb:\n                if rank[ra]\
        \ < rank[rb]:\n                    parent[ra] = rb\n                elif rank[ra]\
        \ > rank[rb]:\n                    parent[rb] = ra\n                else:\n\
        \                    parent[rb] = ra\n                    rank[ra] += 1\n\n\
        \        groups = {}\n        for i in range(n):\n            root = find(i)\n\
        \            if root not in groups:\n                groups[root] = []\n   \
        \         groups[root].append(i)\n\n        res = list(s)\n        for indices\
        \ in groups.values():\n            if len(indices) > 1:\n                chars\
        \ = sorted(s[idx] for idx in indices)\n                for idx, ch in zip(indices,\
        \ chars):\n                    res[idx] = ch\n\n        return \"\".join(res)"
      python3: "class Solution:\n    def smallestStringWithSwaps(self, s: str, pairs:\
        \ list[list[int]]) -> str:\n        n = len(s)\n        parent = list(range(n))\n\
        \        rank = [0] * n\n\n        def find(x: int) -> int:\n            while\
        \ parent[x] != x:\n                parent[x] = parent[parent[x]]\n         \
        \       x = parent[x]\n            return x\n\n        for a, b in pairs:\n\
        \            ra, rb = find(a), find(b)\n            if ra != rb:\n         \
        \       if rank[ra] < rank[rb]:\n                    parent[ra] = rb\n     \
        \           elif rank[ra] > rank[rb]:\n                    parent[rb] = ra\n\
        \                else:\n                    parent[rb] = ra\n              \
        \      rank[ra] += 1\n\n        groups: dict[int, list[int]] = {}\n        for\
        \ i in range(n):\n            root = find(i)\n            if root in groups:\n\
        \                groups[root].append(i)\n            else:\n               \
        \ groups[root] = [i]\n\n        res = list(s)\n        for indices in groups.values():\n\
        \            if len(indices) > 1:\n                chars = sorted(s[idx] for\
        \ idx in indices)\n                for idx, ch in zip(indices, chars):\n   \
        \                 res[idx] = ch\n\n        return \"\".join(res)"
      c: "#include <stdlib.h>\n#include <string.h>\n\nstatic int findRoot(int* parent,\
        \ int x) {\n    while (parent[x] != x) {\n        parent[x] = parent[parent[x]];\n\
        \        x = parent[x];\n    }\n    return x;\n}\n\nstatic int cmpChar(const\
        \ void* a, const void* b) {\n    return (*(const char*)a) - (*(const char*)b);\n\
        }\n\nchar* smallestStringWithSwaps(char* s, int** pairs, int pairsSize, int*\
        \ pairsColSize) {\n    (void)pairsColSize;\n    int n = (int)strlen(s);\n  \
        \  char* res = (char*)malloc((size_t)(n + 1) * sizeof(char));\n    memcpy(res,\
        \ s, (size_t)(n + 1));\n    if (n <= 1 || pairsSize == 0) {\n        return\
        \ res;\n    }\n\n    int* parent = (int*)malloc((size_t)n * sizeof(int));\n\
        \    int* rank = (int*)calloc((size_t)n, sizeof(int));\n    for (int i = 0;\
        \ i < n; i++) {\n        parent[i] = i;\n    }\n\n    for (int i = 0; i < pairsSize;\
        \ i++) {\n        int ra = findRoot(parent, pairs[i][0]);\n        int rb =\
        \ findRoot(parent, pairs[i][1]);\n        if (ra != rb) {\n            if (rank[ra]\
        \ < rank[rb]) {\n                parent[ra] = rb;\n            } else if (rank[ra]\
        \ > rank[rb]) {\n                parent[rb] = ra;\n            } else {\n  \
        \              parent[rb] = ra;\n                rank[ra]++;\n            }\n\
        \        }\n    }\n\n    int* roots = (int*)malloc((size_t)n * sizeof(int));\n\
        \    int* counts = (int*)calloc((size_t)n, sizeof(int));\n    for (int i = 0;\
        \ i < n; i++) {\n        int r = findRoot(parent, i);\n        roots[i] = r;\n\
        \        counts[r]++;\n    }\n\n    int* offsets = (int*)malloc((size_t)(n +\
        \ 1) * sizeof(int));\n    offsets[0] = 0;\n    for (int i = 0; i < n; i++) {\n\
        \        offsets[i + 1] = offsets[i] + counts[i];\n    }\n\n    int* pos = (int*)malloc((size_t)n\
        \ * sizeof(int));\n    memcpy(pos, offsets, (size_t)n * sizeof(int));\n    int*\
        \ flatIndices = (int*)malloc((size_t)n * sizeof(int));\n    char* flatChars\
        \ = (char*)malloc((size_t)n * sizeof(char));\n\n    for (int i = 0; i < n; i++)\
        \ {\n        int r = roots[i];\n        int p = pos[r]++;\n        flatIndices[p]\
        \ = i;\n        flatChars[p] = s[i];\n    }\n\n    for (int r = 0; r < n; r++)\
        \ {\n        int cnt = counts[r];\n        if (cnt > 1) {\n            int start\
        \ = offsets[r];\n            qsort(flatChars + start, (size_t)cnt, sizeof(char),\
        \ cmpChar);\n            for (int k = 0; k < cnt; k++) {\n                res[flatIndices[start\
        \ + k]] = flatChars[start + k];\n            }\n        }\n    }\n\n    free(parent);\n\
        \    free(rank);\n    free(roots);\n    free(counts);\n    free(offsets);\n\
        \    free(pos);\n    free(flatIndices);\n    free(flatChars);\n\n    return\
        \ res;\n}"
      csharp: "using System;\nusing System.Collections.Generic;\n\npublic class Solution\
        \ {\n    public string SmallestStringWithSwaps(string s, IList<IList<int>> pairs)\
        \ {\n        int n = s.Length;\n        int[] parent = new int[n];\n       \
        \ int[] rank = new int[n];\n        for (int i = 0; i < n; i++) {\n        \
        \    parent[i] = i;\n        }\n\n        int Find(int x) {\n            while\
        \ (parent[x] != x) {\n                parent[x] = parent[parent[x]];\n     \
        \           x = parent[x];\n            }\n            return x;\n        }\n\
        \n        foreach (var pair in pairs) {\n            int ra = Find(pair[0]);\n\
        \            int rb = Find(pair[1]);\n            if (ra != rb) {\n        \
        \        if (rank[ra] < rank[rb]) {\n                    parent[ra] = rb;\n\
        \                } else if (rank[ra] > rank[rb]) {\n                    parent[rb]\
        \ = ra;\n                } else {\n                    parent[rb] = ra;\n  \
        \                  rank[ra]++;\n                }\n            }\n        }\n\
        \n        Dictionary<int, List<int>> groups = new Dictionary<int, List<int>>();\n\
        \        for (int i = 0; i < n; i++) {\n            int root = Find(i);\n  \
        \          if (!groups.TryGetValue(root, out var list)) {\n                list\
        \ = new List<int>();\n                groups[root] = list;\n            }\n\
        \            list.Add(i);\n        }\n\n        char[] res = s.ToCharArray();\n\
        \        foreach (var indices in groups.Values) {\n            if (indices.Count\
        \ > 1) {\n                char[] chars = new char[indices.Count];\n        \
        \        for (int i = 0; i < indices.Count; i++) {\n                    chars[i]\
        \ = s[indices[i]];\n                }\n                Array.Sort(chars);\n\
        \                for (int i = 0; i < indices.Count; i++) {\n               \
        \     res[indices[i]] = chars[i];\n                }\n            }\n      \
        \  }\n\n        return new string(res);\n    }\n}"
      javascript: "/**\n * @param {string} s\n * @param {number[][]} pairs\n * @return\
        \ {string}\n */\nvar smallestStringWithSwaps = function(s, pairs) {\n    const\
        \ n = s.length;\n    const parent = new Int32Array(n);\n    const rank = new\
        \ Int32Array(n);\n    for (let i = 0; i < n; i++) {\n        parent[i] = i;\n\
        \    }\n\n    const find = (x) => {\n        while (parent[x] !== x) {\n   \
        \         parent[x] = parent[parent[x]];\n            x = parent[x];\n     \
        \   }\n        return x;\n    };\n\n    for (let i = 0; i < pairs.length; i++)\
        \ {\n        const ra = find(pairs[i][0]);\n        const rb = find(pairs[i][1]);\n\
        \        if (ra !== rb) {\n            if (rank[ra] < rank[rb]) {\n        \
        \        parent[ra] = rb;\n            } else if (rank[ra] > rank[rb]) {\n \
        \               parent[rb] = ra;\n            } else {\n                parent[rb]\
        \ = ra;\n                rank[ra]++;\n            }\n        }\n    }\n\n  \
        \  const groups = new Map();\n    for (let i = 0; i < n; i++) {\n        const\
        \ root = find(i);\n        let list = groups.get(root);\n        if (list ===\
        \ undefined) {\n            list = [];\n            groups.set(root, list);\n\
        \        }\n        list.push(i);\n    }\n\n    const res = s.split('');\n \
        \   for (const indices of groups.values()) {\n        if (indices.length > 1)\
        \ {\n            const chars = new Array(indices.length);\n            for (let\
        \ i = 0; i < indices.length; i++) {\n                chars[i] = s[indices[i]];\n\
        \            }\n            chars.sort();\n            for (let i = 0; i < indices.length;\
        \ i++) {\n                res[indices[i]] = chars[i];\n            }\n     \
        \   }\n    }\n\n    return res.join('');\n};"
      typescript: "function smallestStringWithSwaps(s: string, pairs: number[][]): string\
        \ {\n    const n = s.length;\n    const parent = new Int32Array(n);\n    const\
        \ rank = new Int32Array(n);\n    for (let i = 0; i < n; i++) {\n        parent[i]\
        \ = i;\n    }\n\n    const find = (x: number): number => {\n        while (parent[x]\
        \ !== x) {\n            parent[x] = parent[parent[x]];\n            x = parent[x];\n\
        \        }\n        return x;\n    };\n\n    for (let i = 0; i < pairs.length;\
        \ i++) {\n        const ra = find(pairs[i][0]);\n        const rb = find(pairs[i][1]);\n\
        \        if (ra !== rb) {\n            if (rank[ra] < rank[rb]) {\n        \
        \        parent[ra] = rb;\n            } else if (rank[ra] > rank[rb]) {\n \
        \               parent[rb] = ra;\n            } else {\n                parent[rb]\
        \ = ra;\n                rank[ra]++;\n            }\n        }\n    }\n\n  \
        \  const groups = new Map<number, number[]>();\n    for (let i = 0; i < n; i++)\
        \ {\n        const root = find(i);\n        let list = groups.get(root);\n \
        \       if (list === undefined) {\n            list = [];\n            groups.set(root,\
        \ list);\n        }\n        list.push(i);\n    }\n\n    const res = s.split('');\n\
        \    for (const indices of groups.values()) {\n        if (indices.length >\
        \ 1) {\n            const chars = new Array<string>(indices.length);\n     \
        \       for (let i = 0; i < indices.length; i++) {\n                chars[i]\
        \ = s[indices[i]];\n            }\n            chars.sort();\n            for\
        \ (let i = 0; i < indices.length; i++) {\n                res[indices[i]] =\
        \ chars[i];\n            }\n        }\n    }\n\n    return res.join('');\n};"
      php: "class Solution {\n\n    /**\n     * @param String $s\n     * @param Integer[][]\
        \ $pairs\n     * @return String\n     */\n    function smallestStringWithSwaps($s,\
        \ $pairs) {\n        $n = strlen($s);\n        $parent = range(0, $n - 1);\n\
        \        $rank = array_fill(0, $n, 0);\n\n        $find = function($x) use (&$parent)\
        \ {\n            while ($parent[$x] !== $x) {\n                $parent[$x] =\
        \ $parent[$parent[$x]];\n                $x = $parent[$x];\n            }\n\
        \            return $x;\n        };\n\n        foreach ($pairs as $pair) {\n\
        \            $ra = $find($pair[0]);\n            $rb = $find($pair[1]);\n  \
        \          if ($ra !== $rb) {\n                if ($rank[$ra] < $rank[$rb])\
        \ {\n                    $parent[$ra] = $rb;\n                } elseif ($rank[$ra]\
        \ > $rank[$rb]) {\n                    $parent[$rb] = $ra;\n               \
        \ } else {\n                    $parent[$rb] = $ra;\n                    $rank[$ra]++;\n\
        \                }\n            }\n        }\n\n        $groups = [];\n    \
        \    for ($i = 0; $i < $n; $i++) {\n            $root = $find($i);\n       \
        \     $groups[$root][] = $i;\n        }\n\n        $res = $s;\n        foreach\
        \ ($groups as $indices) {\n            $cnt = count($indices);\n           \
        \ if ($cnt > 1) {\n                $chars = [];\n                foreach ($indices\
        \ as $idx) {\n                    $chars[] = $s[$idx];\n                }\n\
        \                sort($chars);\n                for ($i = 0; $i < $cnt; $i++)\
        \ {\n                    $res[$indices[$i]] = $chars[$i];\n                }\n\
        \            }\n        }\n\n        return $res;\n    }\n}"
      swift: "class Solution {\n    func smallestStringWithSwaps(_ s: String, _ pairs:\
        \ [[Int]]) -> String {\n        let charsArray = Array(s)\n        let n = charsArray.count\n\
        \        var parent = Array(0..<n)\n        var rank = [Int](repeating: 0, count:\
        \ n)\n\n        func find(_ start: Int) -> Int {\n            var x = start\n\
        \            while parent[x] != x {\n                parent[x] = parent[parent[x]]\n\
        \                x = parent[x]\n            }\n            return x\n      \
        \  }\n\n        for pair in pairs {\n            let ra = find(pair[0])\n  \
        \          let rb = find(pair[1])\n            if ra != rb {\n             \
        \   if rank[ra] < rank[rb] {\n                    parent[ra] = rb\n        \
        \        } else if rank[ra] > rank[rb] {\n                    parent[rb] = ra\n\
        \                } else {\n                    parent[rb] = ra\n           \
        \         rank[ra] += 1\n                }\n            }\n        }\n\n   \
        \     var groups = [Int: [Int]]()\n        for i in 0..<n {\n            let\
        \ root = find(i)\n            groups[root, default: []].append(i)\n        }\n\
        \n        var res = charsArray\n        for indices in groups.values {\n   \
        \         if indices.count > 1 {\n                var componentChars = indices.map\
        \ { charsArray[$0] }\n                componentChars.sort()\n              \
        \  for (i, idx) in indices.enumerated() {\n                    res[idx] = componentChars[i]\n\
        \                }\n            }\n        }\n\n        return String(res)\n\
        \    }\n}"
      kotlin: "class Solution {\n    fun smallestStringWithSwaps(s: String, pairs: List<List<Int>>):\
        \ String {\n        val n = s.length\n        val parent = IntArray(n) { it\
        \ }\n        val rank = IntArray(n)\n\n        fun find(i: Int): Int {\n   \
        \         var x = i\n            while (parent[x] != x) {\n                parent[x]\
        \ = parent[parent[x]]\n                x = parent[x]\n            }\n      \
        \      return x\n        }\n\n        for (pair in pairs) {\n            val\
        \ ra = find(pair[0])\n            val rb = find(pair[1])\n            if (ra\
        \ != rb) {\n                if (rank[ra] < rank[rb]) {\n                   \
        \ parent[ra] = rb\n                } else if (rank[ra] > rank[rb]) {\n     \
        \               parent[rb] = ra\n                } else {\n                \
        \    parent[rb] = ra\n                    rank[ra]++\n                }\n  \
        \          }\n        }\n\n        val groups = HashMap<Int, MutableList<Int>>()\n\
        \        for (i in 0 until n) {\n            val root = find(i)\n          \
        \  groups.getOrPut(root) { ArrayList() }.add(i)\n        }\n\n        val res\
        \ = s.toCharArray()\n        for (indices in groups.values) {\n            if\
        \ (indices.size > 1) {\n                val chars = CharArray(indices.size)\
        \ { s[indices[it]] }\n                chars.sort()\n                for (j in\
        \ indices.indices) {\n                    res[indices[j]] = chars[j]\n     \
        \           }\n            }\n        }\n\n        return String(res)\n    }\n\
        }"
      dart: "class Solution {\n  String smallestStringWithSwaps(String s, List<List<int>>\
        \ pairs) {\n    final n = s.length;\n    final parent = List<int>.generate(n,\
        \ (i) => i);\n    final rank = List<int>.filled(n, 0);\n\n    int find(int x)\
        \ {\n      while (parent[x] != x) {\n        parent[x] = parent[parent[x]];\n\
        \        x = parent[x];\n      }\n      return x;\n    }\n\n    for (final pair\
        \ in pairs) {\n      final ra = find(pair[0]);\n      final rb = find(pair[1]);\n\
        \      if (ra != rb) {\n        if (rank[ra] < rank[rb]) {\n          parent[ra]\
        \ = rb;\n        } else if (rank[ra] > rank[rb]) {\n          parent[rb] = ra;\n\
        \        } else {\n          parent[rb] = ra;\n          rank[ra]++;\n     \
        \   }\n      }\n    }\n\n    final groups = <int, List<int>>{};\n    for (var\
        \ i = 0; i < n; i++) {\n      final root = find(i);\n      (groups[root] ??=\
        \ <int>[]).add(i);\n    }\n\n    final codeUnits = List<int>.from(s.codeUnits);\n\
        \    for (final indices in groups.values) {\n      if (indices.length > 1) {\n\
        \        final chars = <int>[for (final idx in indices) codeUnits[idx]];\n \
        \       chars.sort();\n        for (var j = 0; j < indices.length; j++) {\n\
        \          codeUnits[indices[j]] = chars[j];\n        }\n      }\n    }\n\n\
        \    return String.fromCharCodes(codeUnits);\n  }\n}"
      go: "import \"sort\"\n\nfunc smallestStringWithSwaps(s string, pairs [][]int)\
        \ string {\n\tn := len(s)\n\tparent := make([]int, n)\n\trank := make([]int,\
        \ n)\n\tfor i := 0; i < n; i++ {\n\t\tparent[i] = i\n\t}\n\n\tfind := func(x\
        \ int) int {\n\t\tfor parent[x] != x {\n\t\t\tparent[x] = parent[parent[x]]\n\
        \t\t\tx = parent[x]\n\t\t}\n\t\treturn x\n\t}\n\n\tfor _, pair := range pairs\
        \ {\n\t\tra, rb := find(pair[0]), find(pair[1])\n\t\tif ra != rb {\n\t\t\tif\
        \ rank[ra] < rank[rb] {\n\t\t\t\tparent[ra] = rb\n\t\t\t} else if rank[ra] >\
        \ rank[rb] {\n\t\t\t\tparent[rb] = ra\n\t\t\t} else {\n\t\t\t\tparent[rb] =\
        \ ra\n\t\t\t\trank[ra]++\n\t\t\t}\n\t\t}\n\t}\n\n\tgroups := make(map[int][]int)\n\
        \tfor i := 0; i < n; i++ {\n\t\troot := find(i)\n\t\tgroups[root] = append(groups[root],\
        \ i)\n\t}\n\n\tres := []byte(s)\n\tfor _, indices := range groups {\n\t\tif\
        \ len(indices) > 1 {\n\t\t\tchars := make([]byte, len(indices))\n\t\t\tfor j,\
        \ idx := range indices {\n\t\t\t\tchars[j] = s[idx]\n\t\t\t}\n\t\t\tsort.Slice(chars,\
        \ func(i, j int) bool {\n\t\t\t\treturn chars[i] < chars[j]\n\t\t\t})\n\t\t\t\
        for j, idx := range indices {\n\t\t\t\tres[idx] = chars[j]\n\t\t\t}\n\t\t}\n\
        \t}\n\n\treturn string(res)\n}"
      ruby: "# @param {String} s\n# @param {Integer[][]} pairs\n# @return {String}\n\
        def smallest_string_with_swaps(s, pairs)\n  n = s.length\n  parent = (0...n).to_a\n\
        \  rank = Array.new(n, 0)\n\n  find = lambda do |x|\n    while parent[x] !=\
        \ x\n      parent[x] = parent[parent[x]]\n      x = parent[x]\n    end\n   \
        \ x\n  end\n\n  pairs.each do |a, b|\n    ra = find.call(a)\n    rb = find.call(b)\n\
        \    if ra != rb\n      if rank[ra] < rank[rb]\n        parent[ra] = rb\n  \
        \    elsif rank[ra] > rank[rb]\n        parent[rb] = ra\n      else\n      \
        \  parent[rb] = ra\n        rank[ra] += 1\n      end\n    end\n  end\n\n  groups\
        \ = Hash.new { |h, k| h[k] = [] }\n  n.times do |i|\n    groups[find.call(i)]\
        \ << i\n  end\n\n  res = s.bytes\n  groups.each_value do |indices|\n    if indices.length\
        \ > 1\n      chars = indices.map { |idx| res[idx] }.sort\n      indices.each_with_index\
        \ do |idx, j|\n        res[idx] = chars[j]\n      end\n    end\n  end\n\n  res.pack('C*')\n\
        end"
      scala: "import scala.collection.mutable\n\nobject Solution {\n    def smallestStringWithSwaps(s:\
        \ String, pairs: List[List[Int]]): String = {\n        val n = s.length\n  \
        \      val parent = Array.tabulate(n)(identity)\n        val rank = new Array[Int](n)\n\
        \n        def find(i: Int): Int = {\n            var x = i\n            while\
        \ (parent(x) != x) {\n                parent(x) = parent(parent(x))\n      \
        \          x = parent(x)\n            }\n            x\n        }\n\n      \
        \  for (pair <- pairs) {\n            val ra = find(pair.head)\n           \
        \ val rb = find(pair.tail.head)\n            if (ra != rb) {\n             \
        \   if (rank(ra) < rank(rb)) {\n                    parent(ra) = rb\n      \
        \          } else if (rank(ra) > rank(rb)) {\n                    parent(rb)\
        \ = ra\n                } else {\n                    parent(rb) = ra\n    \
        \                rank(ra) += 1\n                }\n            }\n        }\n\
        \n        val groups = mutable.HashMap.empty[Int, mutable.ArrayBuffer[Int]]\n\
        \        var i = 0\n        while (i < n) {\n            val root = find(i)\n\
        \            groups.getOrElseUpdate(root, mutable.ArrayBuffer.empty[Int]) +=\
        \ i\n            i += 1\n        }\n\n        val res = s.toCharArray\n    \
        \    for (indices <- groups.values) {\n            if (indices.length > 1) {\n\
        \                val m = indices.length\n                val chars = new Array[Char](m)\n\
        \                var j = 0\n                while (j < m) {\n              \
        \      chars(j) = s.charAt(indices(j))\n                    j += 1\n       \
        \         }\n                java.util.Arrays.sort(chars)\n                j\
        \ = 0\n                while (j < m) {\n                    res(indices(j))\
        \ = chars(j)\n                    j += 1\n                }\n            }\n\
        \        }\n\n        new String(res)\n    }\n}"
      rust: "use std::collections::HashMap;\n\nimpl Solution {\n    pub fn smallest_string_with_swaps(s:\
        \ String, pairs: Vec<Vec<i32>>) -> String {\n        let n = s.len();\n    \
        \    let mut parent: Vec<usize> = (0..n).collect();\n        let mut rank: Vec<u32>\
        \ = vec![0; n];\n\n        fn find(mut x: usize, parent: &mut [usize]) -> usize\
        \ {\n            while parent[x] != x {\n                parent[x] = parent[parent[x]];\n\
        \                x = parent[x];\n            }\n            x\n        }\n\n\
        \        for pair in pairs {\n            let a = pair[0] as usize;\n      \
        \      let b = pair[1] as usize;\n            let ra = find(a, &mut parent);\n\
        \            let rb = find(b, &mut parent);\n            if ra != rb {\n   \
        \             if rank[ra] < rank[rb] {\n                    parent[ra] = rb;\n\
        \                } else if rank[ra] > rank[rb] {\n                    parent[rb]\
        \ = ra;\n                } else {\n                    parent[rb] = ra;\n  \
        \                  rank[ra] += 1;\n                }\n            }\n      \
        \  }\n\n        let mut groups: HashMap<usize, Vec<usize>> = HashMap::new();\n\
        \        for i in 0..n {\n            let root = find(i, &mut parent);\n   \
        \         groups.entry(root).or_default().push(i);\n        }\n\n        let\
        \ bytes = s.as_bytes();\n        let mut res = bytes.to_vec();\n        for\
        \ indices in groups.into_values() {\n            if indices.len() > 1 {\n  \
        \              let mut chars: Vec<u8> = indices.iter().map(|&idx| bytes[idx]).collect();\n\
        \                chars.sort_unstable();\n                for (idx, ch) in indices.into_iter().zip(chars)\
        \ {\n                    res[idx] = ch;\n                }\n            }\n\
        \        }\n\n        String::from_utf8(res).unwrap()\n    }\n}"
      racket: "(define/contract (smallest-string-with-swaps s pairs)\n  (-> string?\
        \ (listof (listof exact-integer?)) string?)\n  (let* ([n (string-length s)]\n\
        \         [parent (build-vector n values)]\n         [rank (make-vector n 0)])\n\
        \    (define (find x)\n      (let loop ([curr x])\n        (let ([p (vector-ref\
        \ parent curr)])\n          (if (= p curr)\n              curr\n           \
        \   (let ([gp (vector-ref parent p)])\n                (vector-set! parent curr\
        \ gp)\n                (loop gp))))))\n    (for ([pair (in-list pairs)])\n \
        \     (let* ([a (car pair)]\n             [b (cadr pair)]\n             [ra\
        \ (find a)]\n             [rb (find b)])\n        (unless (= ra rb)\n      \
        \    (let ([rka (vector-ref rank ra)]\n                [rkb (vector-ref rank\
        \ rb)])\n            (cond\n              [(< rka rkb) (vector-set! parent ra\
        \ rb)]\n              [(> rka rkb) (vector-set! parent rb ra)]\n           \
        \   [else\n               (vector-set! parent rb ra)\n               (vector-set!\
        \ rank ra (+ rka 1))])))))\n    (let ([groups (make-hash)])\n      (for ([i\
        \ (in-range (- n 1) -1 -1)])\n        (let ([root (find i)])\n          (hash-set!\
        \ groups root (cons i (hash-ref groups root '())))))\n      (let ([res (string-copy\
        \ s)])\n        (for ([indices (in-hash-values groups)])\n          (when (pair?\
        \ (cdr indices))\n            (let ([chars (sort (map (lambda (idx) (string-ref\
        \ s idx)) indices) char<?)])\n              (for ([idx (in-list indices)]\n\
        \                    [ch (in-list chars)])\n                (string-set! res\
        \ idx ch)))))\n        res))))"
      erlang: "-spec smallest_string_with_swaps(S :: unicode:unicode_binary(), Pairs\
        \ :: [[integer()]]) -> unicode:unicode_binary().\nsmallest_string_with_swaps(S,\
        \ Pairs) ->\n    N = byte_size(S),\n    Parent0 = array:from_list(lists:seq(0,\
        \ N - 1)),\n    Rank0 = array:new(N, {default, 0}),\n    {Parent1, _} = lists:foldl(\n\
        \        fun([A, B], {P, R}) ->\n            {RA, P1} = dsu_find(A, P),\n  \
        \          {RB, P2} = dsu_find(B, P1),\n            if\n                RA =:=\
        \ RB ->\n                    {P2, R};\n                true ->\n           \
        \         RKA = array:get(RA, R),\n                    RKB = array:get(RB, R),\n\
        \                    if\n                        RKA < RKB ->\n            \
        \                {array:set(RA, RB, P2), R};\n                        RKA >\
        \ RKB ->\n                            {array:set(RB, RA, P2), R};\n        \
        \                true ->\n                            {array:set(RB, RA, P2),\
        \ array:set(RA, RKA + 1, R)}\n                    end\n            end\n   \
        \     end,\n        {Parent0, Rank0},\n        Pairs\n    ),\n    {Groups, _}\
        \ = group_indices(N - 1, Parent1, #{}),\n    Updates = maps:fold(\n        fun(_Root,\
        \ Indices, Acc) ->\n            case Indices of\n                [Single] ->\n\
        \                    [{Single, binary:at(S, Single)} | Acc];\n             \
        \   _ ->\n                    Chars = lists:sort([binary:at(S, Idx) || Idx <-\
        \ Indices]),\n                    lists:zip(Indices, Chars) ++ Acc\n       \
        \     end\n        end,\n        [],\n        Groups\n    ),\n    SortedUpdates\
        \ = lists:keysort(1, Updates),\n    list_to_binary([Ch || {_Idx, Ch} <- SortedUpdates]).\n\
        \ndsu_find(X, Parent) ->\n    PX = array:get(X, Parent),\n    if\n        PX\
        \ =:= X ->\n            {X, Parent};\n        true ->\n            {Root, Parent1}\
        \ = dsu_find(PX, Parent),\n            {Root, array:set(X, Root, Parent1)}\n\
        \    end.\n\ngroup_indices(I, Parent, Groups) when I < 0 ->\n    {Groups, Parent};\n\
        group_indices(I, Parent, Groups) ->\n    {Root, Parent1} = dsu_find(I, Parent),\n\
        \    Existing = maps:get(Root, Groups, []),\n    group_indices(I - 1, Parent1,\
        \ maps:put(Root, [I | Existing], Groups))."
      elixir: "defmodule Solution do\n  @spec smallest_string_with_swaps(s :: String.t,\
        \ pairs :: [[integer]]) :: String.t\n  def smallest_string_with_swaps(s, pairs)\
        \ do\n    n = byte_size(s)\n    parent0 = :array.from_list(Enum.to_list(0..(n\
        \ - 1)))\n    rank0 = :array.new(n, default: 0)\n\n    {parent1, _rank1} =\n\
        \      Enum.reduce(pairs, {parent0, rank0}, fn [a, b], {p, r} ->\n        {ra,\
        \ p1} = dsu_find(a, p)\n        {rb, p2} = dsu_find(b, p1)\n\n        if ra\
        \ == rb do\n          {p2, r}\n        else\n          rka = :array.get(ra,\
        \ r)\n          rkb = :array.get(rb, r)\n\n          cond do\n            rka\
        \ < rkb -> {:array.set(ra, rb, p2), r}\n            rka > rkb -> {:array.set(rb,\
        \ ra, p2), r}\n            true -> {:array.set(rb, ra, p2), :array.set(ra, rka\
        \ + 1, r)}\n          end\n        end\n      end)\n\n    {groups, _parent2}\
        \ = group_indices(n - 1, parent1, %{})\n\n    updates =\n      Enum.reduce(groups,\
        \ [], fn {_root, indices}, acc ->\n        case indices do\n          [single]\
        \ ->\n            [{single, :binary.at(s, single)} | acc]\n\n          _ ->\n\
        \            chars = indices |> Enum.map(&:binary.at(s, &1)) |> Enum.sort()\n\
        \            Enum.zip(indices, chars) ++ acc\n        end\n      end)\n\n  \
        \  updates\n    |> List.keysort(0)\n    |> Enum.map(&elem(&1, 1))\n    |> :erlang.list_to_binary()\n\
        \  end\n\n  defp dsu_find(x, parent) do\n    px = :array.get(x, parent)\n\n\
        \    if px == x do\n      {x, parent}\n    else\n      {root, parent1} = dsu_find(px,\
        \ parent)\n      {root, :array.set(x, root, parent1)}\n    end\n  end\n\n  defp\
        \ group_indices(i, parent, groups) when i < 0, do: {groups, parent}\n\n  defp\
        \ group_indices(i, parent, groups) do\n    {root, parent1} = dsu_find(i, parent)\n\
        \    existing = Map.get(groups, root, [])\n    group_indices(i - 1, parent1,\
        \ Map.put(groups, root, [i | existing]))\n  end\nend"
    approach: 'We can model the string indices as vertices in an undirected graph where
      each given swap pair represents an edge between two indices. Because we are allowed
      to apply swaps any number of times, any set of indices belonging to the same connected
      component can have their characters arbitrarily permuted among themselves. Therefore,
      to obtain the lexicographically smallest overall string, each connected component
      of indices should independently hold its corresponding characters arranged in
      ascending alphabetical order.


      To implement this efficiently, we use a Disjoint Set Union (DSU) data structure
      with path compression and union by rank to group connected indices from all given
      pairs. After processing all pairs, we iterate through the string from index 0
      to n - 1, grouping indices (which naturally accumulate in sorted ascending order)
      by their root parent in the DSU. For each component, we extract its characters,
      sort them alphabetically (or use a 26-bucket frequency count), and place the sorted
      characters back into the component''s sorted indices to construct the optimal
      result string.'
    time_complexity: O((N + M) * alpha(N) + N log N) where N is the length of the string
      s, M is the number of pairs, and alpha is the inverse Ackermann function. Building
      the connected components via DSU takes O((N + M) * alpha(N)) time, while grouping
      indices and sorting characters across all disjoint components takes at most O(N
      log N) time overall (or O(N) if using counting sort on the 26 lowercase letters).
    space_complexity: O(N) auxiliary space to store the DSU parent and rank arrays,
      as well as the lists grouping indices and characters for each connected component.
    elapsed_time: 96.67444515228271
    model: gemini-4-carbon-low
    generated_at: 2026-12-14 08:16:34 UTC
---

## Problem #1202: Smallest String With Swaps

**Difficulty:** Medium

**Topics:** Array, Hash Table, String, Depth-First Search, Breadth-First Search, Union-Find, Sorting

## Problem Description

<p>You are given a string <code>s</code>, and an array of pairs of indices in the string&nbsp;<code>pairs</code>&nbsp;where&nbsp;<code>pairs[i] =&nbsp;[a, b]</code>&nbsp;indicates 2 indices(0-indexed) of the string.</p>

<p>You can&nbsp;swap the characters at any pair of indices in the given&nbsp;<code>pairs</code>&nbsp;<strong>any number of times</strong>.</p>

<p>Return the&nbsp;lexicographically smallest string that <code>s</code>&nbsp;can be changed to after using the swaps.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;dcab&quot;, pairs = [[0,3],[1,2]]
<strong>Output:</strong> &quot;bacd&quot;
<strong>Explaination:</strong> 
Swap s[0] and s[3], s = &quot;bcad&quot;
Swap s[1] and s[2], s = &quot;bacd&quot;
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;dcab&quot;, pairs = [[0,3],[1,2],[0,2]]
<strong>Output:</strong> &quot;abcd&quot;
<strong>Explaination: </strong>
Swap s[0] and s[3], s = &quot;bcad&quot;
Swap s[0] and s[2], s = &quot;acbd&quot;
Swap s[1] and s[2], s = &quot;abcd&quot;</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;cba&quot;, pairs = [[0,1],[1,2]]
<strong>Output:</strong> &quot;abc&quot;
<strong>Explaination: </strong>
Swap s[0] and s[1], s = &quot;bca&quot;
Swap s[1] and s[2], s = &quot;bac&quot;
Swap s[0] and s[1], s = &quot;abc&quot;
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length &lt;= 10^5</code></li>
	<li><code>0 &lt;= pairs.length &lt;= 10^5</code></li>
	<li><code>0 &lt;= pairs[i][0], pairs[i][1] &lt;&nbsp;s.length</code></li>
	<li><code>s</code>&nbsp;only contains lower case English letters.</li>
</ul>


## Hints

1. Think of it as a graph problem.

2. Consider the pairs as connected nodes in the graph, what can you do with a connected component of indices ?

3. We can sort each connected component alone to get the lexicographically minimum string.

## ✨ AI-Generated Solution (gemini-4-carbon-low)

### Approach

We can model the string indices as vertices in an undirected graph where each given swap pair represents an edge between two indices. Because we are allowed to apply swaps any number of times, any set of indices belonging to the same connected component can have their characters arbitrarily permuted among themselves. Therefore, to obtain the lexicographically smallest overall string, each connected component of indices should independently hold its corresponding characters arranged in ascending alphabetical order.

To implement this efficiently, we use a Disjoint Set Union (DSU) data structure with path compression and union by rank to group connected indices from all given pairs. After processing all pairs, we iterate through the string from index 0 to n - 1, grouping indices (which naturally accumulate in sorted ascending order) by their root parent in the DSU. For each component, we extract its characters, sort them alphabetically (or use a 26-bucket frequency count), and place the sorted characters back into the component's sorted indices to construct the optimal result string.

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
    int findParent(vector<int>& parent, int x) {
        if (parent[x] != x) {
            parent[x] = findParent(parent, parent[x]);
        }
        return parent[x];
    }

public:
    string smallestStringWithSwaps(string s, vector<vector<int>>& pairs) {
        int n = s.size();
        vector<int> parent(n), rank(n, 0);
        for (int i = 0; i < n; ++i) {
            parent[i] = i;
        }
        for (const auto& p : pairs) {
            int ra = findParent(parent, p[0]);
            int rb = findParent(parent, p[1]);
            if (ra != rb) {
                if (rank[ra] < rank[rb]) {
                    swap(ra, rb);
                }
                parent[rb] = ra;
                if (rank[ra] == rank[rb]) {
                    rank[ra]++;
                }
            }
        }
        vector<vector<int>> groups(n);
        for (int i = 0; i < n; ++i) {
            groups[findParent(parent, i)].push_back(i);
        }
        string res = s;
        for (int r = 0; r < n; ++r) {
            if (groups[r].size() <= 1) {
                continue;
            }
            string chars;
            chars.reserve(groups[r].size());
            for (int idx : groups[r]) {
                chars.push_back(s[idx]);
            }
            sort(chars.begin(), chars.end());
            for (size_t k = 0; k < groups[r].size(); ++k) {
                res[groups[r][k]] = chars[k];
            }
        }
        return res;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    private int find(int[] parent, int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public String smallestStringWithSwaps(String s, List<List<Integer>> pairs) {
        int n = s.length();
        int[] parent = new int[n];
        int[] rank = new int[n];
        for (int i = 0; i < n; i++) {
            parent[i] = i;
        }
        for (List<Integer> p : pairs) {
            int ra = find(parent, p.get(0));
            int rb = find(parent, p.get(1));
            if (ra != rb) {
                if (rank[ra] < rank[rb]) {
                    parent[ra] = rb;
                } else if (rank[ra] > rank[rb]) {
                    parent[rb] = ra;
                } else {
                    parent[rb] = ra;
                    rank[ra]++;
                }
            }
        }
        Map<Integer, List<Integer>> groups = new HashMap<>();
        for (int i = 0; i < n; i++) {
            int root = find(parent, i);
            groups.computeIfAbsent(root, k -> new ArrayList<>()).add(i);
        }
        char[] res = s.toCharArray();
        for (List<Integer> indices : groups.values()) {
            if (indices.size() <= 1) {
                continue;
            }
            char[] chars = new char[indices.size()];
            for (int i = 0; i < indices.size(); i++) {
                chars[i] = res[indices.get(i)];
            }
            Arrays.sort(chars);
            for (int i = 0; i < indices.size(); i++) {
                res[indices.get(i)] = chars[i];
            }
        }
        return new String(res);
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                if rank[ra] < rank[rb]:
                    parent[ra] = rb
                elif rank[ra] > rank[rb]:
                    parent[rb] = ra
                else:
                    parent[rb] = ra
                    rank[ra] += 1

        groups = {}
        for i in range(n):
            root = find(i)
            if root not in groups:
                groups[root] = []
            groups[root].append(i)

        res = list(s)
        for indices in groups.values():
            if len(indices) > 1:
                chars = sorted(s[idx] for idx in indices)
                for idx, ch in zip(indices, chars):
                    res[idx] = ch

        return "".join(res)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                if rank[ra] < rank[rb]:
                    parent[ra] = rb
                elif rank[ra] > rank[rb]:
                    parent[rb] = ra
                else:
                    parent[rb] = ra
                    rank[ra] += 1

        groups: dict[int, list[int]] = {}
        for i in range(n):
            root = find(i)
            if root in groups:
                groups[root].append(i)
            else:
                groups[root] = [i]

        res = list(s)
        for indices in groups.values():
            if len(indices) > 1:
                chars = sorted(s[idx] for idx in indices)
                for idx, ch in zip(indices, chars):
                    res[idx] = ch

        return "".join(res)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
#include <stdlib.h>
#include <string.h>

static int findRoot(int* parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

static int cmpChar(const void* a, const void* b) {
    return (*(const char*)a) - (*(const char*)b);
}

char* smallestStringWithSwaps(char* s, int** pairs, int pairsSize, int* pairsColSize) {
    (void)pairsColSize;
    int n = (int)strlen(s);
    char* res = (char*)malloc((size_t)(n + 1) * sizeof(char));
    memcpy(res, s, (size_t)(n + 1));
    if (n <= 1 || pairsSize == 0) {
        return res;
    }

    int* parent = (int*)malloc((size_t)n * sizeof(int));
    int* rank = (int*)calloc((size_t)n, sizeof(int));
    for (int i = 0; i < n; i++) {
        parent[i] = i;
    }

    for (int i = 0; i < pairsSize; i++) {
        int ra = findRoot(parent, pairs[i][0]);
        int rb = findRoot(parent, pairs[i][1]);
        if (ra != rb) {
            if (rank[ra] < rank[rb]) {
                parent[ra] = rb;
            } else if (rank[ra] > rank[rb]) {
                parent[rb] = ra;
            } else {
                parent[rb] = ra;
                rank[ra]++;
            }
        }
    }

    int* roots = (int*)malloc((size_t)n * sizeof(int));
    int* counts = (int*)calloc((size_t)n, sizeof(int));
    for (int i = 0; i < n; i++) {
        int r = findRoot(parent, i);
        roots[i] = r;
        counts[r]++;
    }

    int* offsets = (int*)malloc((size_t)(n + 1) * sizeof(int));
    offsets[0] = 0;
    for (int i = 0; i < n; i++) {
        offsets[i + 1] = offsets[i] + counts[i];
    }

    int* pos = (int*)malloc((size_t)n * sizeof(int));
    memcpy(pos, offsets, (size_t)n * sizeof(int));
    int* flatIndices = (int*)malloc((size_t)n * sizeof(int));
    char* flatChars = (char*)malloc((size_t)n * sizeof(char));

    for (int i = 0; i < n; i++) {
        int r = roots[i];
        int p = pos[r]++;
        flatIndices[p] = i;
        flatChars[p] = s[i];
    }

    for (int r = 0; r < n; r++) {
        int cnt = counts[r];
        if (cnt > 1) {
            int start = offsets[r];
            qsort(flatChars + start, (size_t)cnt, sizeof(char), cmpChar);
            for (int k = 0; k < cnt; k++) {
                res[flatIndices[start + k]] = flatChars[start + k];
            }
        }
    }

    free(parent);
    free(rank);
    free(roots);
    free(counts);
    free(offsets);
    free(pos);
    free(flatIndices);
    free(flatChars);

    return res;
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
    public string SmallestStringWithSwaps(string s, IList<IList<int>> pairs) {
        int n = s.Length;
        int[] parent = new int[n];
        int[] rank = new int[n];
        for (int i = 0; i < n; i++) {
            parent[i] = i;
        }

        int Find(int x) {
            while (parent[x] != x) {
                parent[x] = parent[parent[x]];
                x = parent[x];
            }
            return x;
        }

        foreach (var pair in pairs) {
            int ra = Find(pair[0]);
            int rb = Find(pair[1]);
            if (ra != rb) {
                if (rank[ra] < rank[rb]) {
                    parent[ra] = rb;
                } else if (rank[ra] > rank[rb]) {
                    parent[rb] = ra;
                } else {
                    parent[rb] = ra;
                    rank[ra]++;
                }
            }
        }

        Dictionary<int, List<int>> groups = new Dictionary<int, List<int>>();
        for (int i = 0; i < n; i++) {
            int root = Find(i);
            if (!groups.TryGetValue(root, out var list)) {
                list = new List<int>();
                groups[root] = list;
            }
            list.Add(i);
        }

        char[] res = s.ToCharArray();
        foreach (var indices in groups.Values) {
            if (indices.Count > 1) {
                char[] chars = new char[indices.Count];
                for (int i = 0; i < indices.Count; i++) {
                    chars[i] = s[indices[i]];
                }
                Array.Sort(chars);
                for (int i = 0; i < indices.Count; i++) {
                    res[indices[i]] = chars[i];
                }
            }
        }

        return new string(res);
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
/**
 * @param {string} s
 * @param {number[][]} pairs
 * @return {string}
 */
var smallestStringWithSwaps = function(s, pairs) {
    const n = s.length;
    const parent = new Int32Array(n);
    const rank = new Int32Array(n);
    for (let i = 0; i < n; i++) {
        parent[i] = i;
    }

    const find = (x) => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };

    for (let i = 0; i < pairs.length; i++) {
        const ra = find(pairs[i][0]);
        const rb = find(pairs[i][1]);
        if (ra !== rb) {
            if (rank[ra] < rank[rb]) {
                parent[ra] = rb;
            } else if (rank[ra] > rank[rb]) {
                parent[rb] = ra;
            } else {
                parent[rb] = ra;
                rank[ra]++;
            }
        }
    }

    const groups = new Map();
    for (let i = 0; i < n; i++) {
        const root = find(i);
        let list = groups.get(root);
        if (list === undefined) {
            list = [];
            groups.set(root, list);
        }
        list.push(i);
    }

    const res = s.split('');
    for (const indices of groups.values()) {
        if (indices.length > 1) {
            const chars = new Array(indices.length);
            for (let i = 0; i < indices.length; i++) {
                chars[i] = s[indices[i]];
            }
            chars.sort();
            for (let i = 0; i < indices.length; i++) {
                res[indices[i]] = chars[i];
            }
        }
    }

    return res.join('');
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function smallestStringWithSwaps(s: string, pairs: number[][]): string {
    const n = s.length;
    const parent = new Int32Array(n);
    const rank = new Int32Array(n);
    for (let i = 0; i < n; i++) {
        parent[i] = i;
    }

    const find = (x: number): number => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };

    for (let i = 0; i < pairs.length; i++) {
        const ra = find(pairs[i][0]);
        const rb = find(pairs[i][1]);
        if (ra !== rb) {
            if (rank[ra] < rank[rb]) {
                parent[ra] = rb;
            } else if (rank[ra] > rank[rb]) {
                parent[rb] = ra;
            } else {
                parent[rb] = ra;
                rank[ra]++;
            }
        }
    }

    const groups = new Map<number, number[]>();
    for (let i = 0; i < n; i++) {
        const root = find(i);
        let list = groups.get(root);
        if (list === undefined) {
            list = [];
            groups.set(root, list);
        }
        list.push(i);
    }

    const res = s.split('');
    for (const indices of groups.values()) {
        if (indices.length > 1) {
            const chars = new Array<string>(indices.length);
            for (let i = 0; i < indices.length; i++) {
                chars[i] = s[indices[i]];
            }
            chars.sort();
            for (let i = 0; i < indices.length; i++) {
                res[indices[i]] = chars[i];
            }
        }
    }

    return res.join('');
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
class Solution {

    /**
     * @param String $s
     * @param Integer[][] $pairs
     * @return String
     */
    function smallestStringWithSwaps($s, $pairs) {
        $n = strlen($s);
        $parent = range(0, $n - 1);
        $rank = array_fill(0, $n, 0);

        $find = function($x) use (&$parent) {
            while ($parent[$x] !== $x) {
                $parent[$x] = $parent[$parent[$x]];
                $x = $parent[$x];
            }
            return $x;
        };

        foreach ($pairs as $pair) {
            $ra = $find($pair[0]);
            $rb = $find($pair[1]);
            if ($ra !== $rb) {
                if ($rank[$ra] < $rank[$rb]) {
                    $parent[$ra] = $rb;
                } elseif ($rank[$ra] > $rank[$rb]) {
                    $parent[$rb] = $ra;
                } else {
                    $parent[$rb] = $ra;
                    $rank[$ra]++;
                }
            }
        }

        $groups = [];
        for ($i = 0; $i < $n; $i++) {
            $root = $find($i);
            $groups[$root][] = $i;
        }

        $res = $s;
        foreach ($groups as $indices) {
            $cnt = count($indices);
            if ($cnt > 1) {
                $chars = [];
                foreach ($indices as $idx) {
                    $chars[] = $s[$idx];
                }
                sort($chars);
                for ($i = 0; $i < $cnt; $i++) {
                    $res[$indices[$i]] = $chars[$i];
                }
            }
        }

        return $res;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func smallestStringWithSwaps(_ s: String, _ pairs: [[Int]]) -> String {
        let charsArray = Array(s)
        let n = charsArray.count
        var parent = Array(0..<n)
        var rank = [Int](repeating: 0, count: n)

        func find(_ start: Int) -> Int {
            var x = start
            while parent[x] != x {
                parent[x] = parent[parent[x]]
                x = parent[x]
            }
            return x
        }

        for pair in pairs {
            let ra = find(pair[0])
            let rb = find(pair[1])
            if ra != rb {
                if rank[ra] < rank[rb] {
                    parent[ra] = rb
                } else if rank[ra] > rank[rb] {
                    parent[rb] = ra
                } else {
                    parent[rb] = ra
                    rank[ra] += 1
                }
            }
        }

        var groups = [Int: [Int]]()
        for i in 0..<n {
            let root = find(i)
            groups[root, default: []].append(i)
        }

        var res = charsArray
        for indices in groups.values {
            if indices.count > 1 {
                var componentChars = indices.map { charsArray[$0] }
                componentChars.sort()
                for (i, idx) in indices.enumerated() {
                    res[idx] = componentChars[i]
                }
            }
        }

        return String(res)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun smallestStringWithSwaps(s: String, pairs: List<List<Int>>): String {
        val n = s.length
        val parent = IntArray(n) { it }
        val rank = IntArray(n)

        fun find(i: Int): Int {
            var x = i
            while (parent[x] != x) {
                parent[x] = parent[parent[x]]
                x = parent[x]
            }
            return x
        }

        for (pair in pairs) {
            val ra = find(pair[0])
            val rb = find(pair[1])
            if (ra != rb) {
                if (rank[ra] < rank[rb]) {
                    parent[ra] = rb
                } else if (rank[ra] > rank[rb]) {
                    parent[rb] = ra
                } else {
                    parent[rb] = ra
                    rank[ra]++
                }
            }
        }

        val groups = HashMap<Int, MutableList<Int>>()
        for (i in 0 until n) {
            val root = find(i)
            groups.getOrPut(root) { ArrayList() }.add(i)
        }

        val res = s.toCharArray()
        for (indices in groups.values) {
            if (indices.size > 1) {
                val chars = CharArray(indices.size) { s[indices[it]] }
                chars.sort()
                for (j in indices.indices) {
                    res[indices[j]] = chars[j]
                }
            }
        }

        return String(res)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  String smallestStringWithSwaps(String s, List<List<int>> pairs) {
    final n = s.length;
    final parent = List<int>.generate(n, (i) => i);
    final rank = List<int>.filled(n, 0);

    int find(int x) {
      while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
      }
      return x;
    }

    for (final pair in pairs) {
      final ra = find(pair[0]);
      final rb = find(pair[1]);
      if (ra != rb) {
        if (rank[ra] < rank[rb]) {
          parent[ra] = rb;
        } else if (rank[ra] > rank[rb]) {
          parent[rb] = ra;
        } else {
          parent[rb] = ra;
          rank[ra]++;
        }
      }
    }

    final groups = <int, List<int>>{};
    for (var i = 0; i < n; i++) {
      final root = find(i);
      (groups[root] ??= <int>[]).add(i);
    }

    final codeUnits = List<int>.from(s.codeUnits);
    for (final indices in groups.values) {
      if (indices.length > 1) {
        final chars = <int>[for (final idx in indices) codeUnits[idx]];
        chars.sort();
        for (var j = 0; j < indices.length; j++) {
          codeUnits[indices[j]] = chars[j];
        }
      }
    }

    return String.fromCharCodes(codeUnits);
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
import "sort"

func smallestStringWithSwaps(s string, pairs [][]int) string {
	n := len(s)
	parent := make([]int, n)
	rank := make([]int, n)
	for i := 0; i < n; i++ {
		parent[i] = i
	}

	find := func(x int) int {
		for parent[x] != x {
			parent[x] = parent[parent[x]]
			x = parent[x]
		}
		return x
	}

	for _, pair := range pairs {
		ra, rb := find(pair[0]), find(pair[1])
		if ra != rb {
			if rank[ra] < rank[rb] {
				parent[ra] = rb
			} else if rank[ra] > rank[rb] {
				parent[rb] = ra
			} else {
				parent[rb] = ra
				rank[ra]++
			}
		}
	}

	groups := make(map[int][]int)
	for i := 0; i < n; i++ {
		root := find(i)
		groups[root] = append(groups[root], i)
	}

	res := []byte(s)
	for _, indices := range groups {
		if len(indices) > 1 {
			chars := make([]byte, len(indices))
			for j, idx := range indices {
				chars[j] = s[idx]
			}
			sort.Slice(chars, func(i, j int) bool {
				return chars[i] < chars[j]
			})
			for j, idx := range indices {
				res[idx] = chars[j]
			}
		}
	}

	return string(res)
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {String} s
# @param {Integer[][]} pairs
# @return {String}
def smallest_string_with_swaps(s, pairs)
  n = s.length
  parent = (0...n).to_a
  rank = Array.new(n, 0)

  find = lambda do |x|
    while parent[x] != x
      parent[x] = parent[parent[x]]
      x = parent[x]
    end
    x
  end

  pairs.each do |a, b|
    ra = find.call(a)
    rb = find.call(b)
    if ra != rb
      if rank[ra] < rank[rb]
        parent[ra] = rb
      elsif rank[ra] > rank[rb]
        parent[rb] = ra
      else
        parent[rb] = ra
        rank[ra] += 1
      end
    end
  end

  groups = Hash.new { |h, k| h[k] = [] }
  n.times do |i|
    groups[find.call(i)] << i
  end

  res = s.bytes
  groups.each_value do |indices|
    if indices.length > 1
      chars = indices.map { |idx| res[idx] }.sort
      indices.each_with_index do |idx, j|
        res[idx] = chars[j]
      end
    end
  end

  res.pack('C*')
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
import scala.collection.mutable

object Solution {
    def smallestStringWithSwaps(s: String, pairs: List[List[Int]]): String = {
        val n = s.length
        val parent = Array.tabulate(n)(identity)
        val rank = new Array[Int](n)

        def find(i: Int): Int = {
            var x = i
            while (parent(x) != x) {
                parent(x) = parent(parent(x))
                x = parent(x)
            }
            x
        }

        for (pair <- pairs) {
            val ra = find(pair.head)
            val rb = find(pair.tail.head)
            if (ra != rb) {
                if (rank(ra) < rank(rb)) {
                    parent(ra) = rb
                } else if (rank(ra) > rank(rb)) {
                    parent(rb) = ra
                } else {
                    parent(rb) = ra
                    rank(ra) += 1
                }
            }
        }

        val groups = mutable.HashMap.empty[Int, mutable.ArrayBuffer[Int]]
        var i = 0
        while (i < n) {
            val root = find(i)
            groups.getOrElseUpdate(root, mutable.ArrayBuffer.empty[Int]) += i
            i += 1
        }

        val res = s.toCharArray
        for (indices <- groups.values) {
            if (indices.length > 1) {
                val m = indices.length
                val chars = new Array[Char](m)
                var j = 0
                while (j < m) {
                    chars(j) = s.charAt(indices(j))
                    j += 1
                }
                java.util.Arrays.sort(chars)
                j = 0
                while (j < m) {
                    res(indices(j)) = chars(j)
                    j += 1
                }
            }
        }

        new String(res)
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
    pub fn smallest_string_with_swaps(s: String, pairs: Vec<Vec<i32>>) -> String {
        let n = s.len();
        let mut parent: Vec<usize> = (0..n).collect();
        let mut rank: Vec<u32> = vec![0; n];

        fn find(mut x: usize, parent: &mut [usize]) -> usize {
            while parent[x] != x {
                parent[x] = parent[parent[x]];
                x = parent[x];
            }
            x
        }

        for pair in pairs {
            let a = pair[0] as usize;
            let b = pair[1] as usize;
            let ra = find(a, &mut parent);
            let rb = find(b, &mut parent);
            if ra != rb {
                if rank[ra] < rank[rb] {
                    parent[ra] = rb;
                } else if rank[ra] > rank[rb] {
                    parent[rb] = ra;
                } else {
                    parent[rb] = ra;
                    rank[ra] += 1;
                }
            }
        }

        let mut groups: HashMap<usize, Vec<usize>> = HashMap::new();
        for i in 0..n {
            let root = find(i, &mut parent);
            groups.entry(root).or_default().push(i);
        }

        let bytes = s.as_bytes();
        let mut res = bytes.to_vec();
        for indices in groups.into_values() {
            if indices.len() > 1 {
                let mut chars: Vec<u8> = indices.iter().map(|&idx| bytes[idx]).collect();
                chars.sort_unstable();
                for (idx, ch) in indices.into_iter().zip(chars) {
                    res[idx] = ch;
                }
            }
        }

        String::from_utf8(res).unwrap()
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (smallest-string-with-swaps s pairs)
  (-> string? (listof (listof exact-integer?)) string?)
  (let* ([n (string-length s)]
         [parent (build-vector n values)]
         [rank (make-vector n 0)])
    (define (find x)
      (let loop ([curr x])
        (let ([p (vector-ref parent curr)])
          (if (= p curr)
              curr
              (let ([gp (vector-ref parent p)])
                (vector-set! parent curr gp)
                (loop gp))))))
    (for ([pair (in-list pairs)])
      (let* ([a (car pair)]
             [b (cadr pair)]
             [ra (find a)]
             [rb (find b)])
        (unless (= ra rb)
          (let ([rka (vector-ref rank ra)]
                [rkb (vector-ref rank rb)])
            (cond
              [(< rka rkb) (vector-set! parent ra rb)]
              [(> rka rkb) (vector-set! parent rb ra)]
              [else
               (vector-set! parent rb ra)
               (vector-set! rank ra (+ rka 1))])))))
    (let ([groups (make-hash)])
      (for ([i (in-range (- n 1) -1 -1)])
        (let ([root (find i)])
          (hash-set! groups root (cons i (hash-ref groups root '())))))
      (let ([res (string-copy s)])
        (for ([indices (in-hash-values groups)])
          (when (pair? (cdr indices))
            (let ([chars (sort (map (lambda (idx) (string-ref s idx)) indices) char<?)])
              (for ([idx (in-list indices)]
                    [ch (in-list chars)])
                (string-set! res idx ch)))))
        res))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec smallest_string_with_swaps(S :: unicode:unicode_binary(), Pairs :: [[integer()]]) -> unicode:unicode_binary().
smallest_string_with_swaps(S, Pairs) ->
    N = byte_size(S),
    Parent0 = array:from_list(lists:seq(0, N - 1)),
    Rank0 = array:new(N, {default, 0}),
    {Parent1, _} = lists:foldl(
        fun([A, B], {P, R}) ->
            {RA, P1} = dsu_find(A, P),
            {RB, P2} = dsu_find(B, P1),
            if
                RA =:= RB ->
                    {P2, R};
                true ->
                    RKA = array:get(RA, R),
                    RKB = array:get(RB, R),
                    if
                        RKA < RKB ->
                            {array:set(RA, RB, P2), R};
                        RKA > RKB ->
                            {array:set(RB, RA, P2), R};
                        true ->
                            {array:set(RB, RA, P2), array:set(RA, RKA + 1, R)}
                    end
            end
        end,
        {Parent0, Rank0},
        Pairs
    ),
    {Groups, _} = group_indices(N - 1, Parent1, #{}),
    Updates = maps:fold(
        fun(_Root, Indices, Acc) ->
            case Indices of
                [Single] ->
                    [{Single, binary:at(S, Single)} | Acc];
                _ ->
                    Chars = lists:sort([binary:at(S, Idx) || Idx <- Indices]),
                    lists:zip(Indices, Chars) ++ Acc
            end
        end,
        [],
        Groups
    ),
    SortedUpdates = lists:keysort(1, Updates),
    list_to_binary([Ch || {_Idx, Ch} <- SortedUpdates]).

dsu_find(X, Parent) ->
    PX = array:get(X, Parent),
    if
        PX =:= X ->
            {X, Parent};
        true ->
            {Root, Parent1} = dsu_find(PX, Parent),
            {Root, array:set(X, Root, Parent1)}
    end.

group_indices(I, Parent, Groups) when I < 0 ->
    {Groups, Parent};
group_indices(I, Parent, Groups) ->
    {Root, Parent1} = dsu_find(I, Parent),
    Existing = maps:get(Root, Groups, []),
    group_indices(I - 1, Parent1, maps:put(Root, [I | Existing], Groups)).
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec smallest_string_with_swaps(s :: String.t, pairs :: [[integer]]) :: String.t
  def smallest_string_with_swaps(s, pairs) do
    n = byte_size(s)
    parent0 = :array.from_list(Enum.to_list(0..(n - 1)))
    rank0 = :array.new(n, default: 0)

    {parent1, _rank1} =
      Enum.reduce(pairs, {parent0, rank0}, fn [a, b], {p, r} ->
        {ra, p1} = dsu_find(a, p)
        {rb, p2} = dsu_find(b, p1)

        if ra == rb do
          {p2, r}
        else
          rka = :array.get(ra, r)
          rkb = :array.get(rb, r)

          cond do
            rka < rkb -> {:array.set(ra, rb, p2), r}
            rka > rkb -> {:array.set(rb, ra, p2), r}
            true -> {:array.set(rb, ra, p2), :array.set(ra, rka + 1, r)}
          end
        end
      end)

    {groups, _parent2} = group_indices(n - 1, parent1, %{})

    updates =
      Enum.reduce(groups, [], fn {_root, indices}, acc ->
        case indices do
          [single] ->
            [{single, :binary.at(s, single)} | acc]

          _ ->
            chars = indices |> Enum.map(&:binary.at(s, &1)) |> Enum.sort()
            Enum.zip(indices, chars) ++ acc
        end
      end)

    updates
    |> List.keysort(0)
    |> Enum.map(&elem(&1, 1))
    |> :erlang.list_to_binary()
  end

  defp dsu_find(x, parent) do
    px = :array.get(x, parent)

    if px == x do
      {x, parent}
    else
      {root, parent1} = dsu_find(px, parent)
      {root, :array.set(x, root, parent1)}
    end
  end

  defp group_indices(i, parent, groups) when i < 0, do: {groups, parent}

  defp group_indices(i, parent, groups) do
    {root, parent1} = dsu_find(i, parent)
    existing = Map.get(groups, root, [])
    group_indices(i - 1, parent1, Map.put(groups, root, [i | existing]))
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O((N + M) * alpha(N) + N log N) where N is the length of the string s, M is the number of pairs, and alpha is the inverse Ackermann function. Building the connected components via DSU takes O((N + M) * alpha(N)) time, while grouping indices and sorting characters across all disjoint components takes at most O(N log N) time overall (or O(N) if using counting sort on the 26 lowercase letters).
- **Space Complexity:** O(N) auxiliary space to store the DSU parent and rank arrays, as well as the lists grouping indices and characters for each connected component.
