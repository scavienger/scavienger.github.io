---
layout: post
title: "Process Restricted Friend Requests"
date: 2026-11-29 09:00:00 +0900
categories: [LeetCode, Hard]
tags: ["Union-Find", "Graph Theory"]
difficulty: Hard
leetcode_url: https://leetcode.com/problems/process-restricted-friend-requests/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    vector<bool> friendRequests(int n, vector<vector<int>>&\
        \ restrictions, vector<vector<int>>& requests) {\n        vector<int> parent(n);\n\
        \        for (int i = 0; i < n; ++i) parent[i] = i;\n\n        auto find = [&](auto&\
        \ self, int i) -> int {\n            if (parent[i] == i) return i;\n       \
        \     return parent[i] = self(self, parent[i]);\n        };\n\n        vector<bool>\
        \ result;\n        result.reserve(requests.size());\n\n        for (const auto&\
        \ req : requests) {\n            int rootU = find(find, req[0]);\n         \
        \   int rootV = find(find, req[1]);\n\n            if (rootU == rootV) {\n \
        \               result.push_back(true);\n            } else {\n            \
        \    bool possible = true;\n                for (const auto& res : restrictions)\
        \ {\n                    int rootX = find(find, res[0]);\n                 \
        \   int rootY = find(find, res[1]);\n                    if ((rootX == rootU\
        \ && rootY == rootV) || (rootX == rootV && rootY == rootU)) {\n            \
        \            possible = false;\n                        break;\n           \
        \         }\n                }\n\n                if (possible) {\n        \
        \            parent[rootU] = rootV;\n                    result.push_back(true);\n\
        \                } else {\n                    result.push_back(false);\n  \
        \              }\n            }\n        }\n\n        return result;\n    }\n\
        };"
      java: "class Solution {\n    public boolean[] friendRequests(int n, int[][] restrictions,\
        \ int[][] requests) {\n        int[] parent = new int[n];\n        for (int\
        \ i = 0; i < n; i++) {\n            parent[i] = i;\n        }\n\n        boolean[]\
        \ result = new boolean[requests.length];\n        for (int i = 0; i < requests.length;\
        \ i++) {\n            int rootU = find(parent, requests[i][0]);\n          \
        \  int rootV = find(parent, requests[i][1]);\n\n            if (rootU == rootV)\
        \ {\n                result[i] = true;\n            } else {\n             \
        \   boolean possible = true;\n                for (int[] res : restrictions)\
        \ {\n                    int rootX = find(parent, res[0]);\n               \
        \     int rootY = find(parent, res[1]);\n                    if ((rootX == rootU\
        \ && rootY == rootV) || (rootX == rootV && rootY == rootU)) {\n            \
        \            possible = false;\n                        break;\n           \
        \         }\n                }\n\n                if (possible) {\n        \
        \            parent[rootU] = rootV;\n                    result[i] = true;\n\
        \                } else {\n                    result[i] = false;\n        \
        \        }\n            }\n        }\n        return result;\n    }\n\n    private\
        \ int find(int[] parent, int i) {\n        while (parent[i] != i) {\n      \
        \      parent[i] = parent[parent[i]];\n            i = parent[i];\n        }\n\
        \        return i;\n    }\n}"
      python: "class Solution(object):\n    def friendRequests(self, n, restrictions,\
        \ requests):\n        \"\"\"\n        :type n: int\n        :type restrictions:\
        \ List[List[int]]\n        :type requests: List[List[int]]\n        :rtype:\
        \ List[bool]\n        \"\"\"\n        parent = list(range(n))\n\n        def\
        \ find(i):\n            root = i\n            while parent[root] != root:\n\
        \                root = parent[root]\n            while parent[i] != root:\n\
        \                nxt = parent[i]\n                parent[i] = root\n       \
        \         i = nxt\n            return root\n\n        ans = []\n        for\
        \ u, v in requests:\n            root_u = find(u)\n            root_v = find(v)\n\
        \n            if root_u == root_v:\n                ans.append(True)\n     \
        \       else:\n                possible = True\n                for x, y in\
        \ restrictions:\n                    root_x = find(x)\n                    root_y\
        \ = find(y)\n                    if (root_x == root_u and root_y == root_v)\
        \ or (root_x == root_v and root_y == root_u):\n                        possible\
        \ = False\n                        break\n\n                if possible:\n \
        \                   parent[root_u] = root_v\n                    ans.append(True)\n\
        \                else:\n                    ans.append(False)\n\n        return\
        \ ans"
      python3: "class Solution:\n    def friendRequests(self, n: int, restrictions:\
        \ list[list[int]], requests: list[list[int]]) -> list[bool]:\n        parent\
        \ = list(range(n))\n\n        def find(i):\n            root = i\n         \
        \   while parent[root] != root:\n                root = parent[root]\n     \
        \       while parent[i] != root:\n                nxt = parent[i]\n        \
        \        parent[i] = root\n                i = nxt\n            return root\n\
        \n        ans = []\n        for u, v in requests:\n            root_u = find(u)\n\
        \            root_v = find(v)\n\n            if root_u == root_v:\n        \
        \        ans.append(True)\n            else:\n                possible = True\n\
        \                for x, y in restrictions:\n                    root_x = find(x)\n\
        \                    root_y = find(y)\n                    if (root_x == root_u\
        \ and root_y == root_v) or (root_x == root_v and root_y == root_u):\n      \
        \                  possible = False\n                        break\n\n     \
        \           if possible:\n                    parent[root_u] = root_v\n    \
        \                ans.append(True)\n                else:\n                 \
        \   ans.append(False)\n\n        return ans"
      c: "#include <stdlib.h>\n#include <stdbool.h>\n\nint find(int* parent, int i)\
        \ {\n    if (parent[i] == i) return i;\n    return parent[i] = find(parent,\
        \ parent[i]);\n}\n\n/**\n * Note: The returned array must be malloced, assume\
        \ caller calls free().\n */\nbool* friendRequests(int n, int** restrictions,\
        \ int restrictionsSize, int* restrictionsColSize, int** requests, int requestsSize,\
        \ int* requestsColSize, int* returnSize) {\n    int* parent = (int*)malloc(n\
        \ * sizeof(int));\n    for (int i = 0; i < n; i++) {\n        parent[i] = i;\n\
        \    }\n\n    bool* ans = (bool*)malloc(requestsSize * sizeof(bool));\n    *returnSize\
        \ = requestsSize;\n\n    for (int i = 0; i < requestsSize; i++) {\n        int\
        \ u = requests[i][0];\n        int v = requests[i][1];\n        int root_u =\
        \ find(parent, u);\n        int root_v = find(parent, v);\n\n        if (root_u\
        \ == root_v) {\n            ans[i] = true;\n        } else {\n            bool\
        \ possible = true;\n            for (int j = 0; j < restrictionsSize; j++) {\n\
        \                int root_x = find(parent, restrictions[j][0]);\n          \
        \      int root_y = find(parent, restrictions[j][1]);\n                if ((root_x\
        \ == root_u && root_y == root_v) || (root_x == root_v && root_y == root_u))\
        \ {\n                    possible = false;\n                    break;\n   \
        \             }\n            }\n\n            if (possible) {\n            \
        \    parent[root_u] = root_v;\n                ans[i] = true;\n            }\
        \ else {\n                ans[i] = false;\n            }\n        }\n    }\n\
        \n    free(parent);\n    return ans;\n}"
      csharp: "public class Solution {\n    private int Find(int[] parent, int i) {\n\
        \        if (parent[i] == i) return i;\n        return parent[i] = Find(parent,\
        \ parent[i]);\n    }\n\n    public bool[] FriendRequests(int n, int[][] restrictions,\
        \ int[][] requests) {\n        int[] parent = new int[n];\n        for (int\
        \ i = 0; i < n; i++) {\n            parent[i] = i;\n        }\n\n        bool[]\
        \ ans = new bool[requests.Length];\n        for (int i = 0; i < requests.Length;\
        \ i++) {\n            int u = requests[i][0];\n            int v = requests[i][1];\n\
        \            int root_u = Find(parent, u);\n            int root_v = Find(parent,\
        \ v);\n\n            if (root_u == root_v) {\n                ans[i] = true;\n\
        \            } else {\n                bool possible = true;\n             \
        \   for (int j = 0; j < restrictions.Length; j++) {\n                    int\
        \ root_x = Find(parent, restrictions[j][0]);\n                    int root_y\
        \ = Find(parent, restrictions[j][1]);\n                    if ((root_x == root_u\
        \ && root_y == root_v) || (root_x == root_v && root_y == root_u)) {\n      \
        \                  possible = false;\n                        break;\n     \
        \               }\n                }\n\n                if (possible) {\n  \
        \                  parent[root_u] = root_v;\n                    ans[i] = true;\n\
        \                } else {\n                    ans[i] = false;\n           \
        \     }\n            }\n        }\n\n        return ans;\n    }\n}"
      javascript: "/**\n * @param {number} n\n * @param {number[][]} restrictions\n\
        \ * @param {number[][]} requests\n * @return {boolean[]}\n */\nvar friendRequests\
        \ = function(n, restrictions, requests) {\n    let parent = Array.from({ length:\
        \ n }, (_, i) => i);\n\n    function find(i) {\n        if (parent[i] === i)\
        \ return i;\n        parent[i] = find(parent[i]);\n        return parent[i];\n\
        \    }\n\n    let ans = [];\n    for (let i = 0; i < requests.length; i++) {\n\
        \        let u = requests[i][0];\n        let v = requests[i][1];\n        let\
        \ root_u = find(u);\n        let root_v = find(v);\n\n        if (root_u ===\
        \ root_v) {\n            ans.push(true);\n        } else {\n            let\
        \ possible = true;\n            for (let j = 0; j < restrictions.length; j++)\
        \ {\n                let root_x = find(restrictions[j][0]);\n              \
        \  let root_y = find(restrictions[j][1]);\n                if ((root_x === root_u\
        \ && root_y === root_v) || (root_x === root_v && root_y === root_u)) {\n   \
        \                 possible = false;\n                    break;\n          \
        \      }\n            }\n\n            if (possible) {\n                parent[root_u]\
        \ = root_v;\n                ans.push(true);\n            } else {\n       \
        \         ans.push(false);\n            }\n        }\n    }\n\n    return ans;\n\
        };"
      typescript: "function friendRequests(n: number, restrictions: number[][], requests:\
        \ number[][]): boolean[] {\n    const parent: number[] = Array.from({ length:\
        \ n }, (_, i) => i);\n\n    const find = (i: number): number => {\n        let\
        \ root = i;\n        while (parent[root] !== root) {\n            root = parent[root];\n\
        \        }\n        while (parent[i] !== root) {\n            let next = parent[i];\n\
        \            parent[i] = root;\n            i = next;\n        }\n        return\
        \ root;\n    };\n\n    const ans: boolean[] = [];\n    for (const [u, v] of\
        \ requests) {\n        const rootU = find(u);\n        const rootV = find(v);\n\
        \n        if (rootU === rootV) {\n            ans.push(true);\n        } else\
        \ {\n            let possible = true;\n            for (const [x, y] of restrictions)\
        \ {\n                const rootX = find(x);\n                const rootY = find(y);\n\
        \                if ((rootX === rootU && rootY === rootV) || (rootX === rootV\
        \ && rootY === rootU)) {\n                    possible = false;\n          \
        \          break;\n                }\n            }\n\n            if (possible)\
        \ {\n                parent[rootU] = rootV;\n                ans.push(true);\n\
        \            } else {\n                ans.push(false);\n            }\n   \
        \     }\n    }\n    return ans;\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer $n\n     * @param Integer[][]\
        \ $restrictions\n     * @param Integer[][] $requests\n     * @return Boolean[]\n\
        \     */\n    function friendRequests($n, $restrictions, $requests) {\n    \
        \    $parent = range(0, $n - 1);\n\n        $find = function($i) use (&$parent)\
        \ {\n            $root = $i;\n            while ($parent[$root] !== $root) {\n\
        \                $root = $parent[$root];\n            }\n            while ($parent[$i]\
        \ !== $root) {\n                $next = $parent[$i];\n                $parent[$i]\
        \ = $root;\n                $i = $next;\n            }\n            return $root;\n\
        \        };\n\n        $ans = [];\n        foreach ($requests as $request) {\n\
        \            $u = $request[0];\n            $v = $request[1];\n            $rootU\
        \ = $find($u);\n            $rootV = $find($v);\n\n            if ($rootU ===\
        \ $rootV) {\n                $ans[] = true;\n            } else {\n        \
        \        $possible = true;\n                foreach ($restrictions as $restriction)\
        \ {\n                    $rootX = $find($restriction[0]);\n                \
        \    $rootY = $find($restriction[1]);\n                    if (($rootX === $rootU\
        \ && $rootY === $rootV) || ($rootX === $rootV && rootY === $rootU)) {\n    \
        \                    $possible = false;\n                        break;\n  \
        \                  }\n                }\n\n                if ($possible) {\n\
        \                    $parent[$rootU] = $rootV;\n                    $ans[] =\
        \ true;\n                } else {\n                    $ans[] = false;\n   \
        \             }\n            }\n        }\n        return $ans;\n    }\n}"
      swift: "class Solution {\n    func friendRequests(_ n: Int, _ restrictions: [[Int]],\
        \ _ requests: [[Int]]) -> [Bool] {\n        var parent = Array(0..<n)\n\n  \
        \      func find(_ i: Int) -> Int {\n            var root = i\n            while\
        \ parent[root] != root {\n                root = parent[root]\n            }\n\
        \            var curr = i\n            while parent[curr] != root {\n      \
        \          let next = parent[curr]\n                parent[curr] = root\n  \
        \              curr = next\n            }\n            return root\n       \
        \ }\n\n        var ans = [Bool]()\n        for request in requests {\n     \
        \       let u = request[0]\n            let v = request[1]\n            let\
        \ rootU = find(u)\n            let rootV = find(v)\n\n            if rootU ==\
        \ rootV {\n                ans.append(true)\n            } else {\n        \
        \        var possible = true\n                for restriction in restrictions\
        \ {\n                    let rootX = find(restriction[0])\n                \
        \    let rootY = find(restriction[1])\n                    if (rootX == rootU\
        \ && rootY == rootV) || (rootX == rootV && rootY == rootU) {\n             \
        \           possible = false\n                        break\n              \
        \      }\n                }\n\n                if possible {\n             \
        \       parent[rootU] = rootV\n                    ans.append(true)\n      \
        \          } else {\n                    ans.append(false)\n               \
        \ }\n            }\n        }\n        return ans\n    }\n}"
      kotlin: "class Solution {\n    fun friendRequests(n: Int, restrictions: Array<IntArray>,\
        \ requests: Array<IntArray>): BooleanArray {\n        val parent = IntArray(n)\
        \ { it }\n\n        fun find(i: Int): Int {\n            var root = i\n    \
        \        while (parent[root] != root) {\n                root = parent[root]\n\
        \            }\n            var curr = i\n            while (parent[curr] !=\
        \ root) {\n                val next = parent[curr]\n                parent[curr]\
        \ = root\n                curr = next\n            }\n            return root\n\
        \        }\n\n        val ans = BooleanArray(requests.size)\n        for (i\
        \ in requests.indices) {\n            val u = requests[i][0]\n            val\
        \ v = requests[i][1]\n            val rootU = find(u)\n            val rootV\
        \ = find(v)\n\n            if (rootU == rootV) {\n                ans[i] = true\n\
        \            } else {\n                var possible = true\n               \
        \ for (restriction in restrictions) {\n                    val rootX = find(restriction[0])\n\
        \                    val rootY = find(restriction[1])\n                    if\
        \ ((rootX == rootU && rootY == rootV) || (rootX == rootV && rootY == rootU))\
        \ {\n                        possible = false\n                        break\n\
        \                    }\n                }\n\n                if (possible) {\n\
        \                    parent[rootU] = rootV\n                    ans[i] = true\n\
        \                } else {\n                    ans[i] = false\n            \
        \    }\n            }\n        }\n        return ans\n    }\n}"
      dart: "class Solution {\n  List<bool> friendRequests(int n, List<List<int>> restrictions,\
        \ List<List<int>> requests) {\n    List<int> parent = List<int>.generate(n,\
        \ (i) => i);\n\n    int find(int i) {\n      int root = i;\n      while (parent[root]\
        \ != root) {\n        root = parent[root];\n      }\n      int curr = i;\n \
        \     while (parent[curr] != root) {\n        int next = parent[curr];\n   \
        \     parent[curr] = root;\n        curr = next;\n      }\n      return root;\n\
        \    }\n\n    List<bool> ans = [];\n    for (var request in requests) {\n  \
        \    int u = request[0];\n      int v = request[1];\n\n      int rootU = find(u);\n\
        \      int rootV = find(v);\n\n      if (rootU == rootV) {\n        ans.add(true);\n\
        \      } else {\n        bool possible = true;\n        for (var restriction\
        \ in restrictions) {\n          int rootX = find(restriction[0]);\n        \
        \  int rootY = find(restriction[1]);\n          if ((rootX == rootU && rootY\
        \ == rootV) || (rootX == rootV && rootY == rootU)) {\n            possible =\
        \ false;\n            break;\n          }\n        }\n\n        if (possible)\
        \ {\n          parent[rootU] = rootV;\n          ans.add(true);\n        } else\
        \ {\n          ans.add(false);\n        }\n      }\n    }\n\n    return ans;\n\
        \  }\n}"
      go: "func friendRequests(n int, restrictions [][]int, requests [][]int) []bool\
        \ {\n\tparent := make([]int, n)\n\tfor i := range parent {\n\t\tparent[i] =\
        \ i\n\t}\n\n\tfind := func(i int) int {\n\t\troot := i\n\t\tfor parent[root]\
        \ != root {\n\t\t\troot = parent[root]\n\t\t}\n\t\tcurr := i\n\t\tfor parent[curr]\
        \ != root {\n\t\t\tnext := parent[curr]\n\t\t\tparent[curr] = root\n\t\t\tcurr\
        \ = next\n\t\t}\n\t\treturn root\n\t}\n\n\tans := make([]bool, len(requests))\n\
        \tfor i, req := range requests {\n\t\tu, v := req[0], req[1]\n\t\trootU := find(u)\n\
        \t\trootV := find(v)\n\n\t\tif rootU == rootV {\n\t\t\tans[i] = true\n\t\t}\
        \ else {\n\t\t\tpossible := true\n\t\t\tfor _, res := range restrictions {\n\
        \t\t\t\trootX := find(res[0])\n\t\t\t\trootY := find(res[1])\n\t\t\t\tif (rootX\
        \ == rootU && rootY == rootV) || (rootX == rootV && rootY == rootU) {\n\t\t\t\
        \t\tpossible = false\n\t\t\t\t\tbreak\n\t\t\t\t}\n\t\t\t}\n\n\t\t\tif possible\
        \ {\n\t\t\t\tparent[rootU] = rootV\n\t\t\t\tans[i] = true\n\t\t\t} else {\n\t\
        \t\t\tans[i] = false\n\t\t\t}\n\t\t}\n\t}\n\n\treturn ans\n}"
      ruby: "# @param {Integer} n\n# @param {Integer[][]} restrictions\n# @param {Integer[][]}\
        \ requests\n# @return {Boolean[]}\ndef friend_requests(n, restrictions, requests)\n\
        \  parent = Array.new(n) { |i| i }\n\n  find = lambda do |i|\n    root = i\n\
        \    while parent[root] != root\n      root = parent[root]\n    end\n    curr\
        \ = i\n    while parent[curr] != root\n      nxt = parent[curr]\n      parent[curr]\
        \ = root\n      curr = nxt\n    end\n    root\n  end\n\n  ans = []\n  requests.each\
        \ do |u, v|\n    root_u = find.call(u)\n    root_v = find.call(v)\n\n    if\
        \ root_u == root_v\n      ans << true\n    else\n      possible = true\n   \
        \   restrictions.each do |x, y|\n        root_x = find.call(x)\n        root_y\
        \ = find.call(y)\n        if (root_x == root_u && root_y == root_v) || (root_x\
        \ == root_v && root_y == root_u)\n          possible = false\n          break\n\
        \        end\n      end\n\n      if possible\n        parent[root_u] = root_v\n\
        \        ans << true\n      else\n        ans << false\n      end\n    end\n\
        \  end\n\n  ans\nend"
      scala: "object Solution {\n  def friendRequests(n: Int, restrictions: Array[Array[Int]],\
        \ requests: Array[Array[Int]]): Array[Boolean] = {\n    val parent = Array.tabulate(n)(i\
        \ => i)\n\n    def find(i: Int): Int = {\n      var root = i\n      while (parent(root)\
        \ != root) {\n        root = parent(root)\n      }\n      var curr = i\n   \
        \   while (parent(curr) != root) {\n        val next = parent(curr)\n      \
        \  parent(curr) = root\n        curr = next\n      }\n      root\n    }\n\n\
        \    val ans = new Array[Boolean](requests.length)\n    for (i <- requests.indices)\
        \ {\n      val u = requests(i)(0)\n      val v = requests(i)(1)\n      val rootU\
        \ = find(u)\n      val rootV = find(v)\n\n      if (rootU == rootV) {\n    \
        \    ans(i) = true\n      } else {\n        var possible = true\n        var\
        \ j = 0\n        while (j < restrictions.length && possible) {\n          val\
        \ rootX = find(restrictions(j)(0))\n          val rootY = find(restrictions(j)(1))\n\
        \          if ((rootX == rootU && rootY == rootV) || (rootX == rootV && rootY\
        \ == rootU)) {\n            possible = false\n          }\n          j += 1\n\
        \        }\n\n        if (possible) {\n          parent(rootU) = rootV\n   \
        \       ans(i) = true\n        } else {\n          ans(i) = false\n        }\n\
        \      }\n    }\n    ans\n  }\n}"
      rust: "impl Solution {\n    pub fn friend_requests(n: i32, restrictions: Vec<Vec<i32>>,\
        \ requests: Vec<Vec<i32>>) -> Vec<bool> {\n        let mut parent: Vec<i32>\
        \ = (0..n).collect();\n        let mut ans = Vec::with_capacity(requests.len());\n\
        \n        for req in requests {\n            let u = req[0] as usize;\n    \
        \        let v = req[1] as usize;\n\n            let root_u = Self::find(&mut\
        \ parent, u);\n            let root_v = Self::find(&mut parent, v);\n\n    \
        \        if root_u == root_v {\n                ans.push(true);\n          \
        \  } else {\n                let mut possible = true;\n                for res\
        \ in &restrictions {\n                    let root_x = Self::find(&mut parent,\
        \ res[0] as usize);\n                    let root_y = Self::find(&mut parent,\
        \ res[1] as usize);\n                    if (root_x == root_u && root_y == root_v)\
        \ || (root_x == root_v && root_y == root_u) {\n                        possible\
        \ = false;\n                        break;\n                    }\n        \
        \        }\n\n                if possible {\n                    parent[root_u]\
        \ = root_v as i32;\n                    ans.push(true);\n                } else\
        \ {\n                    ans.push(false);\n                }\n            }\n\
        \        }\n        ans\n    }\n\n    fn find(parent: &mut Vec<i32>, i: usize)\
        \ -> usize {\n        let mut root = i;\n        while parent[root] != root\
        \ as i32 {\n            root = parent[root] as usize;\n        }\n        let\
        \ mut curr = i;\n        while parent[curr] != root as i32 {\n            let\
        \ next = parent[curr] as usize;\n            parent[curr] = root as i32;\n \
        \           curr = next;\n        }\n        root\n    }\n}"
      racket: "(define/contract (friend-requests n restrictions requests)\n  (-> exact-integer?\
        \ (listof (listof exact-integer?)) (listof (listof exact-integer?)) (listof\
        \ boolean?))\n  (let ([parent (make-vector n)])\n    (for ([i (in-range n)])\n\
        \      (vector-set! parent i i))\n    (define (find i)\n      (let ([p (vector-ref\
        \ parent i)])\n        (if (= p i)\n            i\n            (let ([root (find\
        \ p)])\n              (vector-set! parent i root)\n              root))))\n\
        \    (for/list ([req (in-list requests)])\n      (let* ([u (car req)]\n    \
        \         [v (cadr req)]\n             [root-u (find u)]\n             [root-v\
        \ (find v)])\n        (if (= root-u root-v)\n            #t\n            (let\
        \ ([possible\n                   (for/and ([res (in-list restrictions)])\n \
        \                    (let* ([x (car res)]\n                            [y (cadr\
        \ res)]\n                            [root-x (find x)]\n                   \
        \         [root-y (find y)])\n                       (not (or (and (= root-x\
        \ root-u) (= root-y root-v))\n                                (and (= root-x\
        \ root-v) (= root-y root-u))))))])\n              (if possible\n           \
        \       (begin\n                    (vector-set! parent root-u root-v)\n   \
        \                 #t)\n                  #f)))))))"
      erlang: "-spec friend_requests(N :: integer(), Restrictions :: [[integer()]],\
        \ Requests :: [[integer()]]) -> [boolean()].\nfriend_requests(N, Restrictions,\
        \ Requests) ->\n    Parent = maps:from_list([{I, I} || I <- lists:seq(0, N -\
        \ 1)]),\n    solve_requests(Parent, Restrictions, Requests, []).\n\nsolve_requests(_Parent,\
        \ _Restrictions, [], Acc) ->\n    lists:reverse(Acc);\nsolve_requests(Parent,\
        \ Restrictions, [[U, V] | RestRequests], Acc) ->\n    {RootU, Parent1} = find(Parent,\
        \ U),\n    {RootV, Parent2} = find(Parent1, V),\n    case RootU =:= RootV of\n\
        \        true ->\n            solve_requests(Parent2, Restrictions, RestRequests,\
        \ [true | Acc]);\n        false ->\n            {Possible, Parent3} = check_restrictions(Parent2,\
        \ Restrictions, RootU, RootV),\n            case Possible of\n             \
        \   true ->\n                    solve_requests(maps:put(RootU, RootV, Parent3),\
        \ Restrictions, RestRequests, [true | Acc]);\n                false ->\n   \
        \                 solve_requests(Parent3, Restrictions, RestRequests, [false\
        \ | Acc])\n            end\n    end.\n\nfind(Parent, I) ->\n    P = maps:get(I,\
        \ Parent),\n    if\n        P == I -> {I, Parent};\n        true ->\n      \
        \      {Root, UpdatedParent} = find(Parent, P),\n            {Root, maps:put(I,\
        \ Root, UpdatedParent)}\n    end.\n\ncheck_restrictions(Parent, [], _RootU,\
        \ _RootV) ->\n    {true, Parent};\ncheck_restrictions(Parent, [[X, Y] | Rest],\
        \ RootU, RootV) ->\n    {RootX, Parent1} = find(Parent, X),\n    {RootY, Parent2}\
        \ = find(Parent1, Y),\n    case (RootX =:= RootU andalso RootY =:= RootV) orelse\
        \ (RootX =:= RootV andalso RootY =:= RootU) of\n        true -> {false, Parent2};\n\
        \        false -> check_restrictions(Parent2, Rest, RootU, RootV)\n    end."
      elixir: "defmodule Solution do\n  @spec friend_requests(n :: integer, restrictions\
        \ :: [[integer]], requests :: [[integer]]) :: [boolean]\n  def friend_requests(n,\
        \ restrictions, requests) do\n    parent = Map.new(0..(n - 1), fn i -> {i, i}\
        \ end)\n    solve_requests(parent, restrictions, requests, [])\n  end\n\n  defp\
        \ solve_requests(_parent, _restrictions, [], acc), do: Enum.reverse(acc)\n \
        \ defp solve_requests(parent, restrictions, [[u, v] | rest_req], acc) do\n \
        \   {ru, parent} = find(parent, u)\n    {rv, parent} = find(parent, v)\n   \
        \ if ru == rv do\n      solve_requests(parent, restrictions, rest_req, [true\
        \ | acc])\n    else\n      {possible, parent} = check_restrictions(parent, restrictions,\
        \ ru, rv)\n      if possible do\n        solve_requests(Map.put(parent, ru,\
        \ rv), restrictions, rest_req, [true | acc])\n      else\n        solve_requests(parent,\
        \ restrictions, rest_req, [false | acc])\n      end\n    end\n  end\n\n  defp\
        \ find(parent, i) do\n    p = Map.get(parent, i)\n    if p == i do\n      {i,\
        \ parent}\n    else\n      {root, updated_parent} = find(parent, p)\n      {root,\
        \ Map.put(updated_parent, i, root)}\n    end\n  end\n\n  defp check_restrictions(parent,\
        \ [], _ru, _rv), do: {true, parent}\n  defp check_restrictions(parent, [[x,\
        \ y] | rest], ru, rv) do\n    {rx, parent} = find(parent, x)\n    {ry, parent}\
        \ = find(parent, y)\n    if (rx == ru and ry == rv) or (rx == rv and ry == ru)\
        \ do\n      {false, parent}\n    else\n      check_restrictions(parent, rest,\
        \ ru, rv)\n    end\n  end\nend"
    approach: 'The problem is addressed by representing the network of friends using
      a Disjoint Set Union (DSU) data structure, which effectively tracks connected
      components of people. For each friend request between persons $u$ and $v$, the
      algorithm first identifies their current respective component roots. If both persons
      already belong to the same component, the request is successful by default. If
      they are in different components, we tentatively evaluate if merging these components
      would violate any of the specified restrictions.


      To ensure no restriction is violated, the algorithm iterates through the list
      of restrictions for every merge candidate. For each restriction $[x, y]$, we find
      the current roots of $x$ and $y$. If the pair of roots $\{root(x), root(y)\}$
      is identical to the pair $\{root(u), root(v)\}$, it means merging the components
      of $u$ and $v$ would indirectly connect $x$ and $y$, which is prohibited. If no
      such conflict exists across all restrictions, the components are merged using
      the DSU union operation, and the request is marked as true; otherwise, it is marked
      as false.'
    time_complexity: O(Q * R * alpha(n)) where $Q$ is the number of requests, $R$ is
      the number of restrictions, and $alpha(n)$ is the inverse Ackermann function.
      For each of the $Q$ requests, the algorithm iterates through $R$ restrictions,
      performing DSU find operations to determine component membership. Since $alpha(n)$
      is near-constant for all practical values of $n$ (where $n \le 1000$), the total
      time complexity is efficiently bounded by approximately $1,000 \times 1,000$ operations.
    space_complexity: O(n + Q) where $n$ is the number of people and $Q$ is the number
      of friend requests. The algorithm uses a parent array of size $n$ to maintain
      component connectivity in the DSU and a boolean result array of size $Q$ to store
      the success status of each request. The input restrictions are processed directly
      and do not require additional scaling auxiliary space.
    elapsed_time: 247.7045078277588
    model: gemini-3-flash-preview
    generated_at: '2026-11-29 04:57:52 '
---

## Problem #2076: Process Restricted Friend Requests

**Difficulty:** Hard

**Topics:** Union-Find, Graph Theory

## Problem Description

<p>You are given an integer <code>n</code> indicating the number of people in a network. Each person is labeled from <code>0</code> to <code>n - 1</code>.</p>

<p>You are also given a <strong>0-indexed</strong> 2D integer array <code>restrictions</code>, where <code>restrictions[i] = [x<sub>i</sub>, y<sub>i</sub>]</code> means that person <code>x<sub>i</sub></code> and person <code>y<sub>i</sub></code> <strong>cannot </strong>become <strong>friends</strong>,<strong> </strong>either <strong>directly</strong> or <strong>indirectly</strong> through other people.</p>

<p>Initially, no one is friends with each other. You are given a list of friend requests as a <strong>0-indexed</strong> 2D integer array <code>requests</code>, where <code>requests[j] = [u<sub>j</sub>, v<sub>j</sub>]</code> is a friend request between person <code>u<sub>j</sub></code> and person <code>v<sub>j</sub></code>.</p>

<p>A friend request is <strong>successful </strong>if <code>u<sub>j</sub></code> and <code>v<sub>j</sub></code> can be <strong>friends</strong>. Each friend request is processed in the given order (i.e., <code>requests[j]</code> occurs before <code>requests[j + 1]</code>), and upon a successful request, <code>u<sub>j</sub></code> and <code>v<sub>j</sub></code> <strong>become direct friends</strong> for all future friend requests.</p>

<p>Return <em>a <strong>boolean array</strong> </em><code>result</code>,<em> where each </em><code>result[j]</code><em> is </em><code>true</code><em> if the </em><code>j<sup>th</sup></code><em> friend request is <strong>successful</strong> or </em><code>false</code><em> if it is not</em>.</p>

<p><strong>Note:</strong> If <code>u<sub>j</sub></code> and <code>v<sub>j</sub></code> are already direct friends, the request is still <strong>successful</strong>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> n = 3, restrictions = [[0,1]], requests = [[0,2],[2,1]]
<strong>Output:</strong> [true,false]
<strong>Explanation:
</strong>Request 0: Person 0 and person 2 can be friends, so they become direct friends. 
Request 1: Person 2 and person 1 cannot be friends since person 0 and person 1 would be indirect friends (1--2--0).
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> n = 3, restrictions = [[0,1]], requests = [[1,2],[0,2]]
<strong>Output:</strong> [true,false]
<strong>Explanation:
</strong>Request 0: Person 1 and person 2 can be friends, so they become direct friends.
Request 1: Person 0 and person 2 cannot be friends since person 0 and person 1 would be indirect friends (0--2--1).
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> n = 5, restrictions = [[0,1],[1,2],[2,3]], requests = [[0,4],[1,2],[3,1],[3,4]]
<strong>Output:</strong> [true,false,true,false]
<strong>Explanation:
</strong>Request 0: Person 0 and person 4 can be friends, so they become direct friends.
Request 1: Person 1 and person 2 cannot be friends since they are directly restricted.
Request 2: Person 3 and person 1 can be friends, so they become direct friends.
Request 3: Person 3 and person 4 cannot be friends since person 0 and person 1 would be indirect friends (0--4--3--1).
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>2 &lt;= n &lt;= 1000</code></li>
	<li><code>0 &lt;= restrictions.length &lt;= 1000</code></li>
	<li><code>restrictions[i].length == 2</code></li>
	<li><code>0 &lt;= x<sub>i</sub>, y<sub>i</sub> &lt;= n - 1</code></li>
	<li><code>x<sub>i</sub> != y<sub>i</sub></code></li>
	<li><code>1 &lt;= requests.length &lt;= 1000</code></li>
	<li><code>requests[j].length == 2</code></li>
	<li><code>0 &lt;= u<sub>j</sub>, v<sub>j</sub> &lt;= n - 1</code></li>
	<li><code>u<sub>j</sub> != v<sub>j</sub></code></li>
</ul>


## Hints

1. For each request, we could loop through all restrictions. Can you think of doing a check-in close to O(1)?

2. Could you use Union Find?

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The problem is addressed by representing the network of friends using a Disjoint Set Union (DSU) data structure, which effectively tracks connected components of people. For each friend request between persons $u$ and $v$, the algorithm first identifies their current respective component roots. If both persons already belong to the same component, the request is successful by default. If they are in different components, we tentatively evaluate if merging these components would violate any of the specified restrictions.

To ensure no restriction is violated, the algorithm iterates through the list of restrictions for every merge candidate. For each restriction $[x, y]$, we find the current roots of $x$ and $y$. If the pair of roots $\{root(x), root(y)\}$ is identical to the pair $\{root(u), root(v)\}$, it means merging the components of $u$ and $v$ would indirectly connect $x$ and $y$, which is prohibited. If no such conflict exists across all restrictions, the components are merged using the DSU union operation, and the request is marked as true; otherwise, it is marked as false.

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
    vector<bool> friendRequests(int n, vector<vector<int>>& restrictions, vector<vector<int>>& requests) {
        vector<int> parent(n);
        for (int i = 0; i < n; ++i) parent[i] = i;

        auto find = [&](auto& self, int i) -> int {
            if (parent[i] == i) return i;
            return parent[i] = self(self, parent[i]);
        };

        vector<bool> result;
        result.reserve(requests.size());

        for (const auto& req : requests) {
            int rootU = find(find, req[0]);
            int rootV = find(find, req[1]);

            if (rootU == rootV) {
                result.push_back(true);
            } else {
                bool possible = true;
                for (const auto& res : restrictions) {
                    int rootX = find(find, res[0]);
                    int rootY = find(find, res[1]);
                    if ((rootX == rootU && rootY == rootV) || (rootX == rootV && rootY == rootU)) {
                        possible = false;
                        break;
                    }
                }

                if (possible) {
                    parent[rootU] = rootV;
                    result.push_back(true);
                } else {
                    result.push_back(false);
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
    public boolean[] friendRequests(int n, int[][] restrictions, int[][] requests) {
        int[] parent = new int[n];
        for (int i = 0; i < n; i++) {
            parent[i] = i;
        }

        boolean[] result = new boolean[requests.length];
        for (int i = 0; i < requests.length; i++) {
            int rootU = find(parent, requests[i][0]);
            int rootV = find(parent, requests[i][1]);

            if (rootU == rootV) {
                result[i] = true;
            } else {
                boolean possible = true;
                for (int[] res : restrictions) {
                    int rootX = find(parent, res[0]);
                    int rootY = find(parent, res[1]);
                    if ((rootX == rootU && rootY == rootV) || (rootX == rootV && rootY == rootU)) {
                        possible = false;
                        break;
                    }
                }

                if (possible) {
                    parent[rootU] = rootV;
                    result[i] = true;
                } else {
                    result[i] = false;
                }
            }
        }
        return result;
    }

    private int find(int[] parent, int i) {
        while (parent[i] != i) {
            parent[i] = parent[parent[i]];
            i = parent[i];
        }
        return i;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        """
        :type n: int
        :type restrictions: List[List[int]]
        :type requests: List[List[int]]
        :rtype: List[bool]
        """
        parent = list(range(n))

        def find(i):
            root = i
            while parent[root] != root:
                root = parent[root]
            while parent[i] != root:
                nxt = parent[i]
                parent[i] = root
                i = nxt
            return root

        ans = []
        for u, v in requests:
            root_u = find(u)
            root_v = find(v)

            if root_u == root_v:
                ans.append(True)
            else:
                possible = True
                for x, y in restrictions:
                    root_x = find(x)
                    root_y = find(y)
                    if (root_x == root_u and root_y == root_v) or (root_x == root_v and root_y == root_u):
                        possible = False
                        break

                if possible:
                    parent[root_u] = root_v
                    ans.append(True)
                else:
                    ans.append(False)

        return ans
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))

        def find(i):
            root = i
            while parent[root] != root:
                root = parent[root]
            while parent[i] != root:
                nxt = parent[i]
                parent[i] = root
                i = nxt
            return root

        ans = []
        for u, v in requests:
            root_u = find(u)
            root_v = find(v)

            if root_u == root_v:
                ans.append(True)
            else:
                possible = True
                for x, y in restrictions:
                    root_x = find(x)
                    root_y = find(y)
                    if (root_x == root_u and root_y == root_v) or (root_x == root_v and root_y == root_u):
                        possible = False
                        break

                if possible:
                    parent[root_u] = root_v
                    ans.append(True)
                else:
                    ans.append(False)

        return ans
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
#include <stdlib.h>
#include <stdbool.h>

int find(int* parent, int i) {
    if (parent[i] == i) return i;
    return parent[i] = find(parent, parent[i]);
}

/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
bool* friendRequests(int n, int** restrictions, int restrictionsSize, int* restrictionsColSize, int** requests, int requestsSize, int* requestsColSize, int* returnSize) {
    int* parent = (int*)malloc(n * sizeof(int));
    for (int i = 0; i < n; i++) {
        parent[i] = i;
    }

    bool* ans = (bool*)malloc(requestsSize * sizeof(bool));
    *returnSize = requestsSize;

    for (int i = 0; i < requestsSize; i++) {
        int u = requests[i][0];
        int v = requests[i][1];
        int root_u = find(parent, u);
        int root_v = find(parent, v);

        if (root_u == root_v) {
            ans[i] = true;
        } else {
            bool possible = true;
            for (int j = 0; j < restrictionsSize; j++) {
                int root_x = find(parent, restrictions[j][0]);
                int root_y = find(parent, restrictions[j][1]);
                if ((root_x == root_u && root_y == root_v) || (root_x == root_v && root_y == root_u)) {
                    possible = false;
                    break;
                }
            }

            if (possible) {
                parent[root_u] = root_v;
                ans[i] = true;
            } else {
                ans[i] = false;
            }
        }
    }

    free(parent);
    return ans;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    private int Find(int[] parent, int i) {
        if (parent[i] == i) return i;
        return parent[i] = Find(parent, parent[i]);
    }

    public bool[] FriendRequests(int n, int[][] restrictions, int[][] requests) {
        int[] parent = new int[n];
        for (int i = 0; i < n; i++) {
            parent[i] = i;
        }

        bool[] ans = new bool[requests.Length];
        for (int i = 0; i < requests.Length; i++) {
            int u = requests[i][0];
            int v = requests[i][1];
            int root_u = Find(parent, u);
            int root_v = Find(parent, v);

            if (root_u == root_v) {
                ans[i] = true;
            } else {
                bool possible = true;
                for (int j = 0; j < restrictions.Length; j++) {
                    int root_x = Find(parent, restrictions[j][0]);
                    int root_y = Find(parent, restrictions[j][1]);
                    if ((root_x == root_u && root_y == root_v) || (root_x == root_v && root_y == root_u)) {
                        possible = false;
                        break;
                    }
                }

                if (possible) {
                    parent[root_u] = root_v;
                    ans[i] = true;
                } else {
                    ans[i] = false;
                }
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
 * @param {number} n
 * @param {number[][]} restrictions
 * @param {number[][]} requests
 * @return {boolean[]}
 */
var friendRequests = function(n, restrictions, requests) {
    let parent = Array.from({ length: n }, (_, i) => i);

    function find(i) {
        if (parent[i] === i) return i;
        parent[i] = find(parent[i]);
        return parent[i];
    }

    let ans = [];
    for (let i = 0; i < requests.length; i++) {
        let u = requests[i][0];
        let v = requests[i][1];
        let root_u = find(u);
        let root_v = find(v);

        if (root_u === root_v) {
            ans.push(true);
        } else {
            let possible = true;
            for (let j = 0; j < restrictions.length; j++) {
                let root_x = find(restrictions[j][0]);
                let root_y = find(restrictions[j][1]);
                if ((root_x === root_u && root_y === root_v) || (root_x === root_v && root_y === root_u)) {
                    possible = false;
                    break;
                }
            }

            if (possible) {
                parent[root_u] = root_v;
                ans.push(true);
            } else {
                ans.push(false);
            }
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
function friendRequests(n: number, restrictions: number[][], requests: number[][]): boolean[] {
    const parent: number[] = Array.from({ length: n }, (_, i) => i);

    const find = (i: number): number => {
        let root = i;
        while (parent[root] !== root) {
            root = parent[root];
        }
        while (parent[i] !== root) {
            let next = parent[i];
            parent[i] = root;
            i = next;
        }
        return root;
    };

    const ans: boolean[] = [];
    for (const [u, v] of requests) {
        const rootU = find(u);
        const rootV = find(v);

        if (rootU === rootV) {
            ans.push(true);
        } else {
            let possible = true;
            for (const [x, y] of restrictions) {
                const rootX = find(x);
                const rootY = find(y);
                if ((rootX === rootU && rootY === rootV) || (rootX === rootV && rootY === rootU)) {
                    possible = false;
                    break;
                }
            }

            if (possible) {
                parent[rootU] = rootV;
                ans.push(true);
            } else {
                ans.push(false);
            }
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
     * @param Integer $n
     * @param Integer[][] $restrictions
     * @param Integer[][] $requests
     * @return Boolean[]
     */
    function friendRequests($n, $restrictions, $requests) {
        $parent = range(0, $n - 1);

        $find = function($i) use (&$parent) {
            $root = $i;
            while ($parent[$root] !== $root) {
                $root = $parent[$root];
            }
            while ($parent[$i] !== $root) {
                $next = $parent[$i];
                $parent[$i] = $root;
                $i = $next;
            }
            return $root;
        };

        $ans = [];
        foreach ($requests as $request) {
            $u = $request[0];
            $v = $request[1];
            $rootU = $find($u);
            $rootV = $find($v);

            if ($rootU === $rootV) {
                $ans[] = true;
            } else {
                $possible = true;
                foreach ($restrictions as $restriction) {
                    $rootX = $find($restriction[0]);
                    $rootY = $find($restriction[1]);
                    if (($rootX === $rootU && $rootY === $rootV) || ($rootX === $rootV && rootY === $rootU)) {
                        $possible = false;
                        break;
                    }
                }

                if ($possible) {
                    $parent[$rootU] = $rootV;
                    $ans[] = true;
                } else {
                    $ans[] = false;
                }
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
    func friendRequests(_ n: Int, _ restrictions: [[Int]], _ requests: [[Int]]) -> [Bool] {
        var parent = Array(0..<n)

        func find(_ i: Int) -> Int {
            var root = i
            while parent[root] != root {
                root = parent[root]
            }
            var curr = i
            while parent[curr] != root {
                let next = parent[curr]
                parent[curr] = root
                curr = next
            }
            return root
        }

        var ans = [Bool]()
        for request in requests {
            let u = request[0]
            let v = request[1]
            let rootU = find(u)
            let rootV = find(v)

            if rootU == rootV {
                ans.append(true)
            } else {
                var possible = true
                for restriction in restrictions {
                    let rootX = find(restriction[0])
                    let rootY = find(restriction[1])
                    if (rootX == rootU && rootY == rootV) || (rootX == rootV && rootY == rootU) {
                        possible = false
                        break
                    }
                }

                if possible {
                    parent[rootU] = rootV
                    ans.append(true)
                } else {
                    ans.append(false)
                }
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
    fun friendRequests(n: Int, restrictions: Array<IntArray>, requests: Array<IntArray>): BooleanArray {
        val parent = IntArray(n) { it }

        fun find(i: Int): Int {
            var root = i
            while (parent[root] != root) {
                root = parent[root]
            }
            var curr = i
            while (parent[curr] != root) {
                val next = parent[curr]
                parent[curr] = root
                curr = next
            }
            return root
        }

        val ans = BooleanArray(requests.size)
        for (i in requests.indices) {
            val u = requests[i][0]
            val v = requests[i][1]
            val rootU = find(u)
            val rootV = find(v)

            if (rootU == rootV) {
                ans[i] = true
            } else {
                var possible = true
                for (restriction in restrictions) {
                    val rootX = find(restriction[0])
                    val rootY = find(restriction[1])
                    if ((rootX == rootU && rootY == rootV) || (rootX == rootV && rootY == rootU)) {
                        possible = false
                        break
                    }
                }

                if (possible) {
                    parent[rootU] = rootV
                    ans[i] = true
                } else {
                    ans[i] = false
                }
            }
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
  List<bool> friendRequests(int n, List<List<int>> restrictions, List<List<int>> requests) {
    List<int> parent = List<int>.generate(n, (i) => i);

    int find(int i) {
      int root = i;
      while (parent[root] != root) {
        root = parent[root];
      }
      int curr = i;
      while (parent[curr] != root) {
        int next = parent[curr];
        parent[curr] = root;
        curr = next;
      }
      return root;
    }

    List<bool> ans = [];
    for (var request in requests) {
      int u = request[0];
      int v = request[1];

      int rootU = find(u);
      int rootV = find(v);

      if (rootU == rootV) {
        ans.add(true);
      } else {
        bool possible = true;
        for (var restriction in restrictions) {
          int rootX = find(restriction[0]);
          int rootY = find(restriction[1]);
          if ((rootX == rootU && rootY == rootV) || (rootX == rootV && rootY == rootU)) {
            possible = false;
            break;
          }
        }

        if (possible) {
          parent[rootU] = rootV;
          ans.add(true);
        } else {
          ans.add(false);
        }
      }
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
func friendRequests(n int, restrictions [][]int, requests [][]int) []bool {
	parent := make([]int, n)
	for i := range parent {
		parent[i] = i
	}

	find := func(i int) int {
		root := i
		for parent[root] != root {
			root = parent[root]
		}
		curr := i
		for parent[curr] != root {
			next := parent[curr]
			parent[curr] = root
			curr = next
		}
		return root
	}

	ans := make([]bool, len(requests))
	for i, req := range requests {
		u, v := req[0], req[1]
		rootU := find(u)
		rootV := find(v)

		if rootU == rootV {
			ans[i] = true
		} else {
			possible := true
			for _, res := range restrictions {
				rootX := find(res[0])
				rootY := find(res[1])
				if (rootX == rootU && rootY == rootV) || (rootX == rootV && rootY == rootU) {
					possible = false
					break
				}
			}

			if possible {
				parent[rootU] = rootV
				ans[i] = true
			} else {
				ans[i] = false
			}
		}
	}

	return ans
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer} n
# @param {Integer[][]} restrictions
# @param {Integer[][]} requests
# @return {Boolean[]}
def friend_requests(n, restrictions, requests)
  parent = Array.new(n) { |i| i }

  find = lambda do |i|
    root = i
    while parent[root] != root
      root = parent[root]
    end
    curr = i
    while parent[curr] != root
      nxt = parent[curr]
      parent[curr] = root
      curr = nxt
    end
    root
  end

  ans = []
  requests.each do |u, v|
    root_u = find.call(u)
    root_v = find.call(v)

    if root_u == root_v
      ans << true
    else
      possible = true
      restrictions.each do |x, y|
        root_x = find.call(x)
        root_y = find.call(y)
        if (root_x == root_u && root_y == root_v) || (root_x == root_v && root_y == root_u)
          possible = false
          break
        end
      end

      if possible
        parent[root_u] = root_v
        ans << true
      else
        ans << false
      end
    end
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
  def friendRequests(n: Int, restrictions: Array[Array[Int]], requests: Array[Array[Int]]): Array[Boolean] = {
    val parent = Array.tabulate(n)(i => i)

    def find(i: Int): Int = {
      var root = i
      while (parent(root) != root) {
        root = parent(root)
      }
      var curr = i
      while (parent(curr) != root) {
        val next = parent(curr)
        parent(curr) = root
        curr = next
      }
      root
    }

    val ans = new Array[Boolean](requests.length)
    for (i <- requests.indices) {
      val u = requests(i)(0)
      val v = requests(i)(1)
      val rootU = find(u)
      val rootV = find(v)

      if (rootU == rootV) {
        ans(i) = true
      } else {
        var possible = true
        var j = 0
        while (j < restrictions.length && possible) {
          val rootX = find(restrictions(j)(0))
          val rootY = find(restrictions(j)(1))
          if ((rootX == rootU && rootY == rootV) || (rootX == rootV && rootY == rootU)) {
            possible = false
          }
          j += 1
        }

        if (possible) {
          parent(rootU) = rootV
          ans(i) = true
        } else {
          ans(i) = false
        }
      }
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
    pub fn friend_requests(n: i32, restrictions: Vec<Vec<i32>>, requests: Vec<Vec<i32>>) -> Vec<bool> {
        let mut parent: Vec<i32> = (0..n).collect();
        let mut ans = Vec::with_capacity(requests.len());

        for req in requests {
            let u = req[0] as usize;
            let v = req[1] as usize;

            let root_u = Self::find(&mut parent, u);
            let root_v = Self::find(&mut parent, v);

            if root_u == root_v {
                ans.push(true);
            } else {
                let mut possible = true;
                for res in &restrictions {
                    let root_x = Self::find(&mut parent, res[0] as usize);
                    let root_y = Self::find(&mut parent, res[1] as usize);
                    if (root_x == root_u && root_y == root_v) || (root_x == root_v && root_y == root_u) {
                        possible = false;
                        break;
                    }
                }

                if possible {
                    parent[root_u] = root_v as i32;
                    ans.push(true);
                } else {
                    ans.push(false);
                }
            }
        }
        ans
    }

    fn find(parent: &mut Vec<i32>, i: usize) -> usize {
        let mut root = i;
        while parent[root] != root as i32 {
            root = parent[root] as usize;
        }
        let mut curr = i;
        while parent[curr] != root as i32 {
            let next = parent[curr] as usize;
            parent[curr] = root as i32;
            curr = next;
        }
        root
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (friend-requests n restrictions requests)
  (-> exact-integer? (listof (listof exact-integer?)) (listof (listof exact-integer?)) (listof boolean?))
  (let ([parent (make-vector n)])
    (for ([i (in-range n)])
      (vector-set! parent i i))
    (define (find i)
      (let ([p (vector-ref parent i)])
        (if (= p i)
            i
            (let ([root (find p)])
              (vector-set! parent i root)
              root))))
    (for/list ([req (in-list requests)])
      (let* ([u (car req)]
             [v (cadr req)]
             [root-u (find u)]
             [root-v (find v)])
        (if (= root-u root-v)
            #t
            (let ([possible
                   (for/and ([res (in-list restrictions)])
                     (let* ([x (car res)]
                            [y (cadr res)]
                            [root-x (find x)]
                            [root-y (find y)])
                       (not (or (and (= root-x root-u) (= root-y root-v))
                                (and (= root-x root-v) (= root-y root-u))))))])
              (if possible
                  (begin
                    (vector-set! parent root-u root-v)
                    #t)
                  #f)))))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec friend_requests(N :: integer(), Restrictions :: [[integer()]], Requests :: [[integer()]]) -> [boolean()].
friend_requests(N, Restrictions, Requests) ->
    Parent = maps:from_list([{I, I} || I <- lists:seq(0, N - 1)]),
    solve_requests(Parent, Restrictions, Requests, []).

solve_requests(_Parent, _Restrictions, [], Acc) ->
    lists:reverse(Acc);
solve_requests(Parent, Restrictions, [[U, V] | RestRequests], Acc) ->
    {RootU, Parent1} = find(Parent, U),
    {RootV, Parent2} = find(Parent1, V),
    case RootU =:= RootV of
        true ->
            solve_requests(Parent2, Restrictions, RestRequests, [true | Acc]);
        false ->
            {Possible, Parent3} = check_restrictions(Parent2, Restrictions, RootU, RootV),
            case Possible of
                true ->
                    solve_requests(maps:put(RootU, RootV, Parent3), Restrictions, RestRequests, [true | Acc]);
                false ->
                    solve_requests(Parent3, Restrictions, RestRequests, [false | Acc])
            end
    end.

find(Parent, I) ->
    P = maps:get(I, Parent),
    if
        P == I -> {I, Parent};
        true ->
            {Root, UpdatedParent} = find(Parent, P),
            {Root, maps:put(I, Root, UpdatedParent)}
    end.

check_restrictions(Parent, [], _RootU, _RootV) ->
    {true, Parent};
check_restrictions(Parent, [[X, Y] | Rest], RootU, RootV) ->
    {RootX, Parent1} = find(Parent, X),
    {RootY, Parent2} = find(Parent1, Y),
    case (RootX =:= RootU andalso RootY =:= RootV) orelse (RootX =:= RootV andalso RootY =:= RootU) of
        true -> {false, Parent2};
        false -> check_restrictions(Parent2, Rest, RootU, RootV)
    end.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec friend_requests(n :: integer, restrictions :: [[integer]], requests :: [[integer]]) :: [boolean]
  def friend_requests(n, restrictions, requests) do
    parent = Map.new(0..(n - 1), fn i -> {i, i} end)
    solve_requests(parent, restrictions, requests, [])
  end

  defp solve_requests(_parent, _restrictions, [], acc), do: Enum.reverse(acc)
  defp solve_requests(parent, restrictions, [[u, v] | rest_req], acc) do
    {ru, parent} = find(parent, u)
    {rv, parent} = find(parent, v)
    if ru == rv do
      solve_requests(parent, restrictions, rest_req, [true | acc])
    else
      {possible, parent} = check_restrictions(parent, restrictions, ru, rv)
      if possible do
        solve_requests(Map.put(parent, ru, rv), restrictions, rest_req, [true | acc])
      else
        solve_requests(parent, restrictions, rest_req, [false | acc])
      end
    end
  end

  defp find(parent, i) do
    p = Map.get(parent, i)
    if p == i do
      {i, parent}
    else
      {root, updated_parent} = find(parent, p)
      {root, Map.put(updated_parent, i, root)}
    end
  end

  defp check_restrictions(parent, [], _ru, _rv), do: {true, parent}
  defp check_restrictions(parent, [[x, y] | rest], ru, rv) do
    {rx, parent} = find(parent, x)
    {ry, parent} = find(parent, y)
    if (rx == ru and ry == rv) or (rx == rv and ry == ru) do
      {false, parent}
    else
      check_restrictions(parent, rest, ru, rv)
    end
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(Q * R * alpha(n)) where $Q$ is the number of requests, $R$ is the number of restrictions, and $alpha(n)$ is the inverse Ackermann function. For each of the $Q$ requests, the algorithm iterates through $R$ restrictions, performing DSU find operations to determine component membership. Since $alpha(n)$ is near-constant for all practical values of $n$ (where $n \le 1000$), the total time complexity is efficiently bounded by approximately $1,000 \times 1,000$ operations.
- **Space Complexity:** O(n + Q) where $n$ is the number of people and $Q$ is the number of friend requests. The algorithm uses a parent array of size $n$ to maintain component connectivity in the DSU and a boolean result array of size $Q$ to store the success status of each request. The input restrictions are processed directly and do not require additional scaling auxiliary space.
