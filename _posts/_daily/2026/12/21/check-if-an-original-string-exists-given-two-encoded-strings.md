---
layout: post
title: "Check if an Original String Exists Given Two Encoded Strings"
date: 2026-12-21 09:00:00 +0900
categories: [LeetCode, Hard]
tags: ["String", "Dynamic Programming"]
difficulty: Hard
leetcode_url: https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/
ai_solutions:
  - solutions:
      cpp: "class Solution {\n    bool memo[41][41][2000];\n    bool visited[41][41][2000];\n\
        \n    bool dfs(const string& s1, const string& s2, int i, int j, int diff) {\n\
        \        if (i == s1.length() && j == s2.length()) {\n            return diff\
        \ == 0;\n        }\n        if (visited[i][j][diff + 1000]) {\n            return\
        \ memo[i][j][diff + 1000];\n        }\n\n        bool res = false;\n       \
        \ if (diff > 0) {\n            if (j < s2.length()) {\n                if (isdigit(s2[j]))\
        \ {\n                    int val = 0;\n                    for (int k = j; k\
        \ < s2.length() && k < j + 3 && isdigit(s2[k]); ++k) {\n                   \
        \     val = val * 10 + (s2[k] - '0');\n                        if (dfs(s1, s2,\
        \ i, k + 1, diff - val)) {\n                            res = true;\n      \
        \                      break;\n                        }\n                 \
        \   }\n                } else {\n                    res = dfs(s1, s2, i, j\
        \ + 1, diff - 1);\n                }\n            }\n        } else if (diff\
        \ < 0) {\n            if (i < s1.length()) {\n                if (isdigit(s1[i]))\
        \ {\n                    int val = 0;\n                    for (int k = i; k\
        \ < s1.length() && k < i + 3 && isdigit(s1[k]); ++k) {\n                   \
        \     val = val * 10 + (s1[k] - '0');\n                        if (dfs(s1, s2,\
        \ k + 1, j, diff + val)) {\n                            res = true;\n      \
        \                      break;\n                        }\n                 \
        \   }\n                } else {\n                    res = dfs(s1, s2, i + 1,\
        \ j, diff + 1);\n                }\n            }\n        } else {\n      \
        \      if (i < s1.length() && isdigit(s1[i])) {\n                int val = 0;\n\
        \                for (int k = i; k < s1.length() && k < i + 3 && isdigit(s1[k]);\
        \ ++k) {\n                    val = val * 10 + (s1[k] - '0');\n            \
        \        if (dfs(s1, s2, k + 1, j, diff + val)) {\n                        res\
        \ = true;\n                        break;\n                    }\n         \
        \       }\n            } else if (j < s2.length() && isdigit(s2[j])) {\n   \
        \             int val = 0;\n                for (int k = j; k < s2.length()\
        \ && k < j + 3 && isdigit(s2[k]); ++k) {\n                    val = val * 10\
        \ + (s2[k] - '0');\n                    if (dfs(s1, s2, i, k + 1, diff - val))\
        \ {\n                        res = true;\n                        break;\n \
        \                   }\n                }\n            } else if (i < s1.length()\
        \ && j < s2.length() && s1[i] == s2[j]) {\n                res = dfs(s1, s2,\
        \ i + 1, j + 1, 0);\n            }\n        }\n\n        visited[i][j][diff\
        \ + 1000] = true;\n        return memo[i][j][diff + 1000] = res;\n    }\n\n\
        public:\n    bool possiblyEquals(string s1, string s2) {\n        memset(visited,\
        \ 0, sizeof(visited));\n        return dfs(s1, s2, 0, 0, 0);\n    }\n};"
      java: "class Solution {\n    private Boolean[][][] memo;\n\n    public boolean\
        \ possiblyEquals(String s1, String s2) {\n        memo = new Boolean[s1.length()\
        \ + 1][s2.length() + 1][2000];\n        return dfs(s1, s2, 0, 0, 0);\n    }\n\
        \n    private boolean dfs(String s1, String s2, int i, int j, int diff) {\n\
        \        if (i == s1.length() && j == s2.length()) {\n            return diff\
        \ == 0;\n        }\n        if (memo[i][j][diff + 1000] != null) {\n       \
        \     return memo[i][j][diff + 1000];\n        }\n\n        boolean res = false;\n\
        \        if (diff > 0) {\n            if (j < s2.length()) {\n             \
        \   if (Character.isDigit(s2.charAt(j))) {\n                    int val = 0;\n\
        \                    for (int k = j; k < s2.length() && k < j + 3 && Character.isDigit(s2.charAt(k));\
        \ ++k) {\n                        val = val * 10 + (s2.charAt(k) - '0');\n \
        \                       if (dfs(s1, s2, i, k + 1, diff - val)) {\n         \
        \                   res = true;\n                            break;\n      \
        \                  }\n                    }\n                } else {\n    \
        \                res = dfs(s1, s2, i, j + 1, diff - 1);\n                }\n\
        \            }\n        } else if (diff < 0) {\n            if (i < s1.length())\
        \ {\n                if (Character.isDigit(s1.charAt(i))) {\n              \
        \      int val = 0;\n                    for (int k = i; k < s1.length() &&\
        \ k < i + 3 && Character.isDigit(s1.charAt(k)); ++k) {\n                   \
        \     val = val * 10 + (s1.charAt(k) - '0');\n                        if (dfs(s1,\
        \ s2, k + 1, j, diff + val)) {\n                            res = true;\n  \
        \                          break;\n                        }\n             \
        \       }\n                } else {\n                    res = dfs(s1, s2, i\
        \ + 1, j, diff + 1);\n                }\n            }\n        } else {\n \
        \           if (i < s1.length() && Character.isDigit(s1.charAt(i))) {\n    \
        \            int val = 0;\n                for (int k = i; k < s1.length() &&\
        \ k < i + 3 && Character.isDigit(s1.charAt(k)); ++k) {\n                   \
        \ val = val * 10 + (s1.charAt(k) - '0');\n                    if (dfs(s1, s2,\
        \ k + 1, j, diff + val)) {\n                        res = true;\n          \
        \              break;\n                    }\n                }\n          \
        \  } else if (j < s2.length() && Character.isDigit(s2.charAt(j))) {\n      \
        \          int val = 0;\n                for (int k = j; k < s2.length() &&\
        \ k < j + 3 && Character.isDigit(s2.charAt(k)); ++k) {\n                   \
        \ val = val * 10 + (s2.charAt(k) - '0');\n                    if (dfs(s1, s2,\
        \ i, k + 1, diff - val)) {\n                        res = true;\n          \
        \              break;\n                    }\n                }\n          \
        \  } else if (i < s1.length() && j < s2.length() && s1.charAt(i) == s2.charAt(j))\
        \ {\n                res = dfs(s1, s2, i + 1, j + 1, 0);\n            }\n  \
        \      }\n\n        return memo[i][j][diff + 1000] = res;\n    }\n}"
      python: "class Solution(object):\n    def possiblyEquals(self, s1, s2):\n    \
        \    \"\"\"\n        :type s1: str\n        :type s2: str\n        :rtype: bool\n\
        \        \"\"\"\n        memo = {}\n\n        def dfs(i, j, diff):\n       \
        \     if i == len(s1) and j == len(s2):\n                return diff == 0\n\
        \            state = (i, j, diff)\n            if state in memo:\n         \
        \       return memo[state]\n\n            res = False\n            if diff >\
        \ 0:\n                if j < len(s2):\n                    if s2[j].isdigit():\n\
        \                        val = 0\n                        for k in range(j,\
        \ min(len(s2), j + 3)):\n                            if not s2[k].isdigit():\n\
        \                                break\n                            val = val\
        \ * 10 + int(s2[k])\n                            if dfs(i, k + 1, diff - val):\n\
        \                                res = True\n                              \
        \  break\n                    else:\n                        res = dfs(i, j\
        \ + 1, diff - 1)\n            elif diff < 0:\n                if i < len(s1):\n\
        \                    if s1[i].isdigit():\n                        val = 0\n\
        \                        for k in range(i, min(len(s1), i + 3)):\n         \
        \                   if not s1[k].isdigit():\n                              \
        \  break\n                            val = val * 10 + int(s1[k])\n        \
        \                    if dfs(k + 1, j, diff + val):\n                       \
        \         res = True\n                                break\n              \
        \      else:\n                        res = dfs(i + 1, j, diff + 1)\n      \
        \      else:\n                if i < len(s1) and s1[i].isdigit():\n        \
        \            val = 0\n                    for k in range(i, min(len(s1), i +\
        \ 3)):\n                        if not s1[k].isdigit():\n                  \
        \          break\n                        val = val * 10 + int(s1[k])\n    \
        \                    if dfs(k + 1, j, diff + val):\n                       \
        \     res = True\n                            break\n                elif j\
        \ < len(s2) and s2[j].isdigit():\n                    val = 0\n            \
        \        for k in range(j, min(len(s2), j + 3)):\n                        if\
        \ not s2[k].isdigit():\n                            break\n                \
        \        val = val * 10 + int(s2[k])\n                        if dfs(i, k +\
        \ 1, diff - val):\n                            res = True\n                \
        \            break\n                elif i < len(s1) and j < len(s2) and s1[i]\
        \ == s2[j]:\n                    res = dfs(i + 1, j + 1, 0)\n\n            memo[state]\
        \ = res\n            return res\n\n        return dfs(0, 0, 0)"
      python3: "class Solution:\n    def possiblyEquals(self, s1: str, s2: str) -> bool:\n\
        \        memo = {}\n\n        def dfs(i, j, diff):\n            if i == len(s1)\
        \ and j == len(s2):\n                return diff == 0\n            state = (i,\
        \ j, diff)\n            if state in memo:\n                return memo[state]\n\
        \n            res = False\n            if diff > 0:\n                if j <\
        \ len(s2):\n                    if s2[j].isdigit():\n                      \
        \  val = 0\n                        for k in range(j, min(len(s2), j + 3)):\n\
        \                            if not s2[k].isdigit():\n                     \
        \           break\n                            val = val * 10 + int(s2[k])\n\
        \                            if dfs(i, k + 1, diff - val):\n               \
        \                 res = True\n                                break\n      \
        \              else:\n                        res = dfs(i, j + 1, diff - 1)\n\
        \            elif diff < 0:\n                if i < len(s1):\n             \
        \       if s1[i].isdigit():\n                        val = 0\n             \
        \           for k in range(i, min(len(s1), i + 3)):\n                      \
        \      if not s1[k].isdigit():\n                                break\n    \
        \                        val = val * 10 + int(s1[k])\n                     \
        \       if dfs(k + 1, j, diff + val):\n                                res =\
        \ True\n                                break\n                    else:\n \
        \                       res = dfs(i + 1, j, diff + 1)\n            else:\n \
        \               if i < len(s1) and s1[i].isdigit():\n                    val\
        \ = 0\n                    for k in range(i, min(len(s1), i + 3)):\n       \
        \                 if not s1[k].isdigit():\n                            break\n\
        \                        val = val * 10 + int(s1[k])\n                     \
        \   if dfs(k + 1, j, diff + val):\n                            res = True\n\
        \                            break\n                elif j < len(s2) and s2[j].isdigit():\n\
        \                    val = 0\n                    for k in range(j, min(len(s2),\
        \ j + 3)):\n                        if not s2[k].isdigit():\n              \
        \              break\n                        val = val * 10 + int(s2[k])\n\
        \                        if dfs(i, k + 1, diff - val):\n                   \
        \         res = True\n                            break\n                elif\
        \ i < len(s1) and j < len(s2) and s1[i] == s2[j]:\n                    res =\
        \ dfs(i + 1, j + 1, 0)\n\n            memo[state] = res\n            return\
        \ res\n\n        return dfs(0, 0, 0)"
      c: "#include <stdbool.h>\n#include <string.h>\n#include <ctype.h>\n\nstatic char\
        \ visited[41][41][2001];\n\nstatic bool dfs(const char* s1, const char* s2,\
        \ int len1, int len2, int i, int j, int diff) {\n    if (i == len1 && j == len2)\
        \ {\n        return diff == 0;\n    }\n    if (visited[i][j][diff + 1000]) {\n\
        \        return false;\n    }\n    visited[i][j][diff + 1000] = 1;\n\n    if\
        \ (diff > 0) {\n        if (j < len2) {\n            if (isdigit((unsigned char)s2[j]))\
        \ {\n                int val = 0;\n                int limit = j + 3 < len2\
        \ ? j + 3 : len2;\n                for (int k = j; k < limit; ++k) {\n     \
        \               if (!isdigit((unsigned char)s2[k])) break;\n               \
        \     val = val * 10 + (s2[k] - '0');\n                    if (dfs(s1, s2, len1,\
        \ len2, i, k + 1, diff - val)) return true;\n                }\n           \
        \ } else {\n                if (dfs(s1, s2, len1, len2, i, j + 1, diff - 1))\
        \ return true;\n            }\n        }\n    } else if (diff < 0) {\n     \
        \   if (i < len1) {\n            if (isdigit((unsigned char)s1[i])) {\n    \
        \            int val = 0;\n                int limit = i + 3 < len1 ? i + 3\
        \ : len1;\n                for (int k = i; k < limit; ++k) {\n             \
        \       if (!isdigit((unsigned char)s1[k])) break;\n                    val\
        \ = val * 10 + (s1[k] - '0');\n                    if (dfs(s1, s2, len1, len2,\
        \ k + 1, j, diff + val)) return true;\n                }\n            } else\
        \ {\n                if (dfs(s1, s2, len1, len2, i + 1, j, diff + 1)) return\
        \ true;\n            }\n        }\n    } else {\n        if (i < len1 && isdigit((unsigned\
        \ char)s1[i])) {\n            int val = 0;\n            int limit = i + 3 <\
        \ len1 ? i + 3 : len1;\n            for (int k = i; k < limit; ++k) {\n    \
        \            if (!isdigit((unsigned char)s1[k])) break;\n                val\
        \ = val * 10 + (s1[k] - '0');\n                if (dfs(s1, s2, len1, len2, k\
        \ + 1, j, diff + val)) return true;\n            }\n        } else if (j < len2\
        \ && isdigit((unsigned char)s2[j])) {\n            int val = 0;\n          \
        \  int limit = j + 3 < len2 ? j + 3 : len2;\n            for (int k = j; k <\
        \ limit; ++k) {\n                if (!isdigit((unsigned char)s2[k])) break;\n\
        \                val = val * 10 + (s2[k] - '0');\n                if (dfs(s1,\
        \ s2, len1, len2, i, k + 1, diff - val)) return true;\n            }\n     \
        \   } else if (i < len1 && j < len2 && s1[i] == s2[j]) {\n            if (dfs(s1,\
        \ s2, len1, len2, i + 1, j + 1, 0)) return true;\n        }\n    }\n\n    return\
        \ false;\n}\n\nbool possiblyEquals(char* s1, char* s2) {\n    int len1 = strlen(s1);\n\
        \    int len2 = strlen(s2);\n    memset(visited, 0, sizeof(visited));\n    return\
        \ dfs(s1, s2, len1, len2, 0, 0, 0);\n}"
      csharp: "using System;\n\npublic class Solution {\n    private bool[,,] visited;\n\
        \n    public bool PossiblyEquals(string s1, string s2) {\n        visited =\
        \ new bool[s1.Length + 1, s2.Length + 1, 2001];\n        return Dfs(s1, s2,\
        \ 0, 0, 0);\n    }\n\n    private bool Dfs(string s1, string s2, int i, int\
        \ j, int diff) {\n        if (i == s1.Length && j == s2.Length) {\n        \
        \    return diff == 0;\n        }\n        if (visited[i, j, diff + 1000]) {\n\
        \            return false;\n        }\n        visited[i, j, diff + 1000] =\
        \ true;\n\n        if (diff > 0) {\n            if (j < s2.Length) {\n     \
        \           if (char.IsDigit(s2[j])) {\n                    int val = 0;\n \
        \                   int limit = Math.Min(s2.Length, j + 3);\n              \
        \      for (int k = j; k < limit; ++k) {\n                        if (!char.IsDigit(s2[k]))\
        \ break;\n                        val = val * 10 + (s2[k] - '0');\n        \
        \                if (Dfs(s1, s2, i, k + 1, diff - val)) return true;\n     \
        \               }\n                } else {\n                    if (Dfs(s1,\
        \ s2, i, j + 1, diff - 1)) return true;\n                }\n            }\n\
        \        } else if (diff < 0) {\n            if (i < s1.Length) {\n        \
        \        if (char.IsDigit(s1[i])) {\n                    int val = 0;\n    \
        \                int limit = Math.Min(s1.Length, i + 3);\n                 \
        \   for (int k = i; k < limit; ++k) {\n                        if (!char.IsDigit(s1[k]))\
        \ break;\n                        val = val * 10 + (s1[k] - '0');\n        \
        \                if (Dfs(s1, s2, k + 1, j, diff + val)) return true;\n     \
        \               }\n                } else {\n                    if (Dfs(s1,\
        \ s2, i + 1, j, diff + 1)) return true;\n                }\n            }\n\
        \        } else {\n            if (i < s1.Length && char.IsDigit(s1[i])) {\n\
        \                int val = 0;\n                int limit = Math.Min(s1.Length,\
        \ i + 3);\n                for (int k = i; k < limit; ++k) {\n             \
        \       if (!char.IsDigit(s1[k])) break;\n                    val = val * 10\
        \ + (s1[k] - '0');\n                    if (Dfs(s1, s2, k + 1, j, diff + val))\
        \ return true;\n                }\n            } else if (j < s2.Length && char.IsDigit(s2[j]))\
        \ {\n                int val = 0;\n                int limit = Math.Min(s2.Length,\
        \ j + 3);\n                for (int k = j; k < limit; ++k) {\n             \
        \       if (!char.IsDigit(s2[k])) break;\n                    val = val * 10\
        \ + (s2[k] - '0');\n                    if (Dfs(s1, s2, i, k + 1, diff - val))\
        \ return true;\n                }\n            } else if (i < s1.Length && j\
        \ < s2.Length && s1[i] == s2[j]) {\n                if (Dfs(s1, s2, i + 1, j\
        \ + 1, 0)) return true;\n            }\n        }\n\n        return false;\n\
        \    }\n}"
      javascript: "/**\n * @param {string} s1\n * @param {string} s2\n * @return {boolean}\n\
        \ */\nvar possiblyEquals = function(s1, s2) {\n    const memo = new Set();\n\
        \n    const dfs = (i, j, diff) => {\n        if (i === s1.length && j === s2.length)\
        \ {\n            return diff === 0;\n        }\n        const key = `${i},${j},${diff}`;\n\
        \        if (memo.has(key)) {\n            return false;\n        }\n      \
        \  memo.add(key);\n\n        if (diff > 0) {\n            if (j < s2.length)\
        \ {\n                if (s2[j] >= '0' && s2[j] <= '9') {\n                 \
        \   let val = 0;\n                    const limit = Math.min(s2.length, j +\
        \ 3);\n                    for (let k = j; k < limit; ++k) {\n             \
        \           if (!(s2[k] >= '0' && s2[k] <= '9')) break;\n                  \
        \      val = val * 10 + Number(s2[k]);\n                        if (dfs(i, k\
        \ + 1, diff - val)) return true;\n                    }\n                } else\
        \ {\n                    if (dfs(i, j + 1, diff - 1)) return true;\n       \
        \         }\n            }\n        } else if (diff < 0) {\n            if (i\
        \ < s1.length) {\n                if (s1[i] >= '0' && s1[i] <= '9') {\n    \
        \                let val = 0;\n                    const limit = Math.min(s1.length,\
        \ i + 3);\n                    for (let k = i; k < limit; ++k) {\n         \
        \               if (!(s1[k] >= '0' && s1[k] <= '9')) break;\n              \
        \          val = val * 10 + Number(s1[k]);\n                        if (dfs(k\
        \ + 1, j, diff + val)) return true;\n                    }\n               \
        \ } else {\n                    if (dfs(i + 1, j, diff + 1)) return true;\n\
        \                }\n            }\n        } else {\n            if (i < s1.length\
        \ && s1[i] >= '0' && s1[i] <= '9') {\n                let val = 0;\n       \
        \         const limit = Math.min(s1.length, i + 3);\n                for (let\
        \ k = i; k < limit; ++k) {\n                    if (!(s1[k] >= '0' && s1[k]\
        \ <= '9')) break;\n                    val = val * 10 + Number(s1[k]);\n   \
        \                 if (dfs(k + 1, j, diff + val)) return true;\n            \
        \    }\n            } else if (j < s2.length && s2[j] >= '0' && s2[j] <= '9')\
        \ {\n                let val = 0;\n                const limit = Math.min(s2.length,\
        \ j + 3);\n                for (let k = j; k < limit; ++k) {\n             \
        \       if (!(s2[k] >= '0' && s2[k] <= '9')) break;\n                    val\
        \ = val * 10 + Number(s2[k]);\n                    if (dfs(i, k + 1, diff -\
        \ val)) return true;\n                }\n            } else if (i < s1.length\
        \ && j < s2.length && s1[i] === s2[j]) {\n                if (dfs(i + 1, j +\
        \ 1, 0)) return true;\n            }\n        }\n\n        return false;\n \
        \   };\n\n    return dfs(0, 0, 0);\n};"
      typescript: '// Generation failed for TypeScript

        // Reason: Parsing failed'
      php: '// Generation failed for PHP

        // Reason: Parsing failed'
      swift: '// Generation failed for Swift

        // Reason: Parsing failed'
      kotlin: '// Generation failed for Kotlin

        // Reason: Parsing failed'
      dart: "class Solution {\n  bool possiblyEquals(String s1, String s2) {\n    Map<int,\
        \ bool> memo = {};\n\n    bool dfs(int i, int j, int diff) {\n      int key\
        \ = (i << 17) | (j << 11) | (diff + 1000);\n      if (memo.containsKey(key))\
        \ return memo[key]!;\n\n      if (i == s1.length && j == s2.length) {\n    \
        \    return diff == 0;\n      }\n\n      bool res = false;\n      if (diff >\
        \ 0) {\n        if (j < s2.length) {\n          int code = s2.codeUnitAt(j);\n\
        \          if (code >= 48 && code <= 57) {\n            int valNum = 0;\n  \
        \          for (int k = j; k < s2.length && k < j + 3; k++) {\n            \
        \  int nextCode = s2.codeUnitAt(k);\n              if (nextCode >= 48 && nextCode\
        \ <= 57) {\n                valNum = valNum * 10 + (nextCode - 48);\n      \
        \          if (dfs(i, k + 1, diff - valNum)) {\n                  res = true;\n\
        \                  break;\n                }\n              } else {\n     \
        \           break;\n              }\n            }\n          } else {\n   \
        \         res = dfs(i, j + 1, diff - 1);\n          }\n        }\n      } else\
        \ if (diff < 0) {\n        if (i < s1.length) {\n          int code = s1.codeUnitAt(i);\n\
        \          if (code >= 48 && code <= 57) {\n            int valNum = 0;\n  \
        \          for (int k = i; k < s1.length && k < i + 3; k++) {\n            \
        \  int nextCode = s1.codeUnitAt(k);\n              if (nextCode >= 48 && nextCode\
        \ <= 57) {\n                valNum = valNum * 10 + (nextCode - 48);\n      \
        \          if (dfs(k + 1, j, diff + valNum)) {\n                  res = true;\n\
        \                  break;\n                }\n              } else {\n     \
        \           break;\n              }\n            }\n          } else {\n   \
        \         res = dfs(i + 1, j, diff + 1);\n          }\n        }\n      } else\
        \ {\n        if (i < s1.length && s1.codeUnitAt(i) >= 48 && s1.codeUnitAt(i)\
        \ <= 57) {\n          int valNum = 0;\n          for (int k = i; k < s1.length\
        \ && k < i + 3; k++) {\n            int nextCode = s1.codeUnitAt(k);\n     \
        \       if (nextCode >= 48 && nextCode <= 57) {\n              valNum = valNum\
        \ * 10 + (nextCode - 48);\n              if (dfs(k + 1, j, diff + valNum)) {\n\
        \                res = true;\n                break;\n              }\n    \
        \        } else {\n              break;\n            }\n          }\n      \
        \  } else if (j < s2.length && s2.codeUnitAt(j) >= 48 && s2.codeUnitAt(j) <=\
        \ 57) {\n          int valNum = 0;\n          for (int k = j; k < s2.length\
        \ && k < j + 3; k++) {\n            int nextCode = s2.codeUnitAt(k);\n     \
        \       if (nextCode >= 48 && nextCode <= 57) {\n              valNum = valNum\
        \ * 10 + (nextCode - 48);\n              if (dfs(i, k + 1, diff - valNum)) {\n\
        \                res = true;\n                break;\n              }\n    \
        \        } else {\n              break;\n            }\n          }\n      \
        \  } else if (i < s1.length && j < s2.length && s1[i] == s2[j]) {\n        \
        \  res = dfs(i + 1, j + 1, 0);\n        }\n      }\n\n      return memo[key]\
        \ = res;\n    }\n\n    return dfs(0, 0, 0);\n  }\n}"
      go: "func possiblyEquals(s1 string, s2 string) bool {\n\tn1, n2 := len(s1), len(s2)\n\
        \tmemo := make([]int8, (n1+1)*(n2+1)*2001)\n\n\tvar dfs func(int, int, int)\
        \ bool\n\tdfs = func(i, j, diff int) bool {\n\t\tif i == n1 && j == n2 {\n\t\
        \t\treturn diff == 0\n\t\t}\n\n\t\tidx := (i*(n2+1)+j)*2001 + diff + 1000\n\t\
        \tif memo[idx] != 0 {\n\t\t\treturn memo[idx] == 1\n\t\t}\n\n\t\tres := false\n\
        \t\tif diff > 0 {\n\t\t\tif j < n2 {\n\t\t\t\tif s2[j] >= '0' && s2[j] <= '9'\
        \ {\n\t\t\t\t\tvalNum := 0\n\t\t\t\t\tfor k := j; k < n2 && k < j+3 && s2[k]\
        \ >= '0' && s2[k] <= '9'; k++ {\n\t\t\t\t\t\tvalNum = valNum*10 + int(s2[k]-'0')\n\
        \t\t\t\t\t\tif dfs(i, k+1, diff-valNum) {\n\t\t\t\t\t\t\tres = true\n\t\t\t\t\
        \t\t\tbreak\n\t\t\t\t\t\t}\n\t\t\t\t\t}\n\t\t\t\t} else {\n\t\t\t\t\tres = dfs(i,\
        \ j+1, diff-1)\n\t\t\t\t}\n\t\t\t}\n\t\t} else if diff < 0 {\n\t\t\tif i < n1\
        \ {\n\t\t\t\tif s1[i] >= '0' && s1[i] <= '9' {\n\t\t\t\t\tvalNum := 0\n\t\t\t\
        \t\tfor k := i; k < n1 && k < i+3 && s1[k] >= '0' && s1[k] <= '9'; k++ {\n\t\
        \t\t\t\t\tvalNum = valNum*10 + int(s1[k]-'0')\n\t\t\t\t\t\tif dfs(k+1, j, diff+valNum)\
        \ {\n\t\t\t\t\t\t\tres = true\n\t\t\t\t\t\t\tbreak\n\t\t\t\t\t\t}\n\t\t\t\t\t\
        }\n\t\t\t\t} else {\n\t\t\t\t\tres = dfs(i+1, j, diff+1)\n\t\t\t\t}\n\t\t\t\
        }\n\t\t} else {\n\t\t\tif i < n1 && s1[i] >= '0' && s1[i] <= '9' {\n\t\t\t\t\
        valNum := 0\n\t\t\t\tfor k := i; k < n1 && k < i+3 && s1[k] >= '0' && s1[k]\
        \ <= '9'; k++ {\n\t\t\t\t\tvalNum = valNum*10 + int(s1[k]-'0')\n\t\t\t\t\tif\
        \ dfs(k+1, j, diff+valNum) {\n\t\t\t\t\t\tres = true\n\t\t\t\t\t\tbreak\n\t\t\
        \t\t\t}\n\t\t\t\t}\n\t\t\t} else if j < n2 && s2[j] >= '0' && s2[j] <= '9' {\n\
        \t\t\t\tvalNum := 0\n\t\t\t\tfor k := j; k < n2 && k < j+3 && s2[k] >= '0' &&\
        \ s2[k] <= '9'; k++ {\n\t\t\t\t\tvalNum = valNum*10 + int(s2[k]-'0')\n\t\t\t\
        \t\tif dfs(i, k+1, diff-valNum) {\n\t\t\t\t\t\tres = true\n\t\t\t\t\t\tbreak\n\
        \t\t\t\t\t}\n\t\t\t\t}\n\t\t\t} else if i < n1 && j < n2 && s1[i] == s2[j] {\n\
        \t\t\t\tres = dfs(i+1, j+1, 0)\n\t\t\t}\n\t\t}\n\n\t\tif res {\n\t\t\tmemo[idx]\
        \ = 1\n\t\t} else {\n\t\t\tmemo[idx] = 2\n\t\t}\n\t\treturn res\n\t}\n\n\treturn\
        \ dfs(0, 0, 0)\n}"
      ruby: "def possibly_equals(s1, s2)\n  memo = {}\n\n  dfs = lambda do |i, j, diff|\n\
        \    state = [i, j, diff]\n    return memo[state] if memo.key?(state)\n\n  \
        \  if i == s1.length && j == s2.length\n      return diff == 0\n    end\n\n\
        \    res = false\n    if diff > 0\n      if j < s2.length\n        if s2[j]\
        \ >= '0' && s2[j] <= '9'\n          valNum = 0\n          (j...[s2.length, j\
        \ + 3].min).each do |k|\n            break unless s2[k] >= '0' && s2[k] <= '9'\n\
        \            valNum = valNum * 10 + s2[k].to_i\n            if dfs.call(i, k\
        \ + 1, diff - valNum)\n              res = true\n              break\n     \
        \       end\n          end\n        else\n          res = dfs.call(i, j + 1,\
        \ diff - 1)\n        end\n      end\n    elsif diff < 0\n      if i < s1.length\n\
        \        if s1[i] >= '0' && s1[i] <= '9'\n          valNum = 0\n          (i...[s1.length,\
        \ i + 3].min).each do |k|\n            break unless s1[k] >= '0' && s1[k] <=\
        \ '9'\n            valNum = valNum * 10 + s1[k].to_i\n            if dfs.call(k\
        \ + 1, j, diff + valNum)\n              res = true\n              break\n  \
        \          end\n          end\n        else\n          res = dfs.call(i + 1,\
        \ j, diff + 1)\n        end\n      end\n    else\n      if i < s1.length &&\
        \ s1[i] >= '0' && s1[i] <= '9'\n        valNum = 0\n        (i...[s1.length,\
        \ i + 3].min).each do |k|\n          break unless s1[k] >= '0' && s1[k] <= '9'\n\
        \          valNum = valNum * 10 + s1[k].to_i\n          if dfs.call(k + 1, j,\
        \ diff + valNum)\n            res = true\n            break\n          end\n\
        \        end\n      elsif j < s2.length && s2[j] >= '0' && s2[j] <= '9'\n  \
        \      valNum = 0\n        (j...[s2.length, j + 3].min).each do |k|\n      \
        \    break unless s2[k] >= '0' && s2[k] <= '9'\n          valNum = valNum *\
        \ 10 + s2[k].to_i\n          if dfs.call(i, k + 1, diff - valNum)\n        \
        \    res = true\n            break\n          end\n        end\n      elsif\
        \ i < s1.length && j < s2.length && s1[i] == s2[j]\n        res = dfs.call(i\
        \ + 1, j + 1, 0)\n      end\n    end\n\n    memo[state] = res\n  end\n\n  dfs.call(0,\
        \ 0, 0)\nend"
      scala: "import scala.collection.mutable\n\nobject Solution {\n  def possiblyEquals(s1:\
        \ String, s2: String): Boolean = {\n    val n1 = s1.length\n    val n2 = s2.length\n\
        \    val memo = Array.fill(n1 + 1, n2 + 1, 2001)(-1)\n\n    def dfs(i: Int,\
        \ j: Int, diff: Int): Boolean = {\n      if (i == n1 && j == n2) return diff\
        \ == 0\n      if (memo(i)(j)(diff + 1000) != -1) return memo(i)(j)(diff + 1000)\
        \ == 1\n\n      var res = false\n      if (diff > 0) {\n        if (j < n2)\
        \ {\n          if (s2(j).isDigit) {\n            var valNum = 0\n          \
        \  var k = j\n            while (k < n2 && k < j + 3 && s2(k).isDigit) {\n \
        \             valNum = valNum * 10 + (s2(k) - '0')\n              if (dfs(i,\
        \ k + 1, diff - valNum)) {\n                res = true\n                k =\
        \ j + 3\n              } else {\n                k += 1\n              }\n \
        \           }\n          } else {\n            res = dfs(i, j + 1, diff - 1)\n\
        \          }\n        }\n      } else if (diff < 0) {\n        if (i < n1) {\n\
        \          if (s1(i).isDigit) {\n            var valNum = 0\n            var\
        \ k = i\n            while (k < n1 && k < i + 3 && s1(k).isDigit) {\n      \
        \        valNum = valNum * 10 + (s1(k) - '0')\n              if (dfs(k + 1,\
        \ j, diff + valNum)) {\n                res = true\n                k = i +\
        \ 3\n              } else {\n                k += 1\n              }\n     \
        \       }\n          } else {\n            res = dfs(i + 1, j, diff + 1)\n \
        \         }\n        }\n      } else {\n        if (i < n1 && s1(i).isDigit)\
        \ {\n          var valNum = 0\n          var k = i\n          while (k < n1\
        \ && k < i + 3 && s1(k).isDigit) {\n            valNum = valNum * 10 + (s1(k)\
        \ - '0')\n            if (dfs(k + 1, j, diff + valNum)) {\n              res\
        \ = true\n              k = i + 3\n            } else {\n              k +=\
        \ 1\n            }\n          }\n        } else if (j < n2 && s2(j).isDigit)\
        \ {\n          var valNum = 0\n          var k = j\n          while (k < n2\
        \ && k < j + 3 && s2(k).isDigit) {\n            valNum = valNum * 10 + (s2(k)\
        \ - '0')\n            if (dfs(i, k + 1, diff - valNum)) {\n              res\
        \ = true\n              k = j + 3\n            } else {\n              k +=\
        \ 1\n            }\n          }\n        } else if (i < n1 && j < n2 && s1(i)\
        \ == s2(j)) {\n          res = dfs(i + 1, j + 1, 0)\n        }\n      }\n\n\
        \      memo(i)(j)(diff + 1000) = if (res) 1 else 0\n      res\n    }\n\n   \
        \ dfs(0, 0, 0)\n  }\n}"
      rust: "use std::collections::HashMap;\n\nimpl Solution {\n    pub fn possibly_equals(s1:\
        \ String, s2: String) -> bool {\n        let s1 = s1.as_bytes();\n        let\
        \ s2 = s2.as_bytes();\n        let mut memo = HashMap::new();\n        Self::dfs(0,\
        \ 0, 0, s1, s2, &mut memo)\n    }\n\n    fn dfs(i: usize, j: usize, diff: i32,\
        \ s1: &[u8], s2: &[u8], memo: &mut HashMap<(usize, usize, i32), bool>) -> bool\
        \ {\n        if i == s1.len() && j == s2.len() {\n            return diff ==\
        \ 0;\n        }\n\n        let state = (i, j, diff);\n        if let Some(&res)\
        \ = memo.get(&state) {\n            return res;\n        }\n\n        let mut\
        \ res = false;\n        if diff > 0 {\n            if j < s2.len() {\n     \
        \           if s2[j].is_ascii_digit() {\n                    let mut val = 0;\n\
        \                    for k in j..std::cmp::min(s2.len(), j + 3) {\n        \
        \                if !s2[k].is_ascii_digit() { break; }\n                   \
        \     val = val * 10 + (s2[k] - b'0') as i32;\n                        if Self::dfs(i,\
        \ k + 1, diff - val, s1, s2, memo) {\n                            res = true;\n\
        \                            break;\n                        }\n           \
        \         }\n                } else {\n                    res = Self::dfs(i,\
        \ j + 1, diff - 1, s1, s2, memo);\n                }\n            }\n      \
        \  } else if diff < 0 {\n            if i < s1.len() {\n                if s1[i].is_ascii_digit()\
        \ {\n                    let mut val = 0;\n                    for k in i..std::cmp::min(s1.len(),\
        \ i + 3) {\n                        if !s1[k].is_ascii_digit() { break; }\n\
        \                        val = val * 10 + (s1[k] - b'0') as i32;\n         \
        \               if Self::dfs(k + 1, j, diff + val, s1, s2, memo) {\n       \
        \                     res = true;\n                            break;\n    \
        \                    }\n                    }\n                } else {\n  \
        \                  res = Self::dfs(i + 1, j, diff + 1, s1, s2, memo);\n    \
        \            }\n            }\n        } else {\n            if i < s1.len()\
        \ && s1[i].is_ascii_digit() {\n                let mut val = 0;\n          \
        \      for k in i..std::cmp::min(s1.len(), i + 3) {\n                    if\
        \ !s1[k].is_ascii_digit() { break; }\n                    val = val * 10 + (s1[k]\
        \ - b'0') as i32;\n                    if Self::dfs(k + 1, j, diff + val, s1,\
        \ s2, memo) {\n                        res = true;\n                       \
        \ break;\n                    }\n                }\n            } else if j\
        \ < s2.len() && s2[j].is_ascii_digit() {\n                let mut val = 0;\n\
        \                for k in j..std::cmp::min(s2.len(), j + 3) {\n            \
        \        if !s2[k].is_ascii_digit() { break; }\n                    val = val\
        \ * 10 + (s2[k] - b'0') as i32;\n                    if Self::dfs(i, k + 1,\
        \ diff - val, s1, s2, memo) {\n                        res = true;\n       \
        \                 break;\n                    }\n                }\n       \
        \     } else if i < s1.len() && j < s2.len() && s1[i] == s2[j] {\n         \
        \       res = Self::dfs(i + 1, j + 1, 0, s1, s2, memo);\n            }\n   \
        \     }\n\n        memo.insert(state, res);\n        res\n    }\n}"
      racket: "(define/contract (possibly-equals s1 s2)\n  (-> string? string? boolean?)\n\
        \  (let* ([n1 (string-length s1)]\n         [n2 (string-length s2)]\n      \
        \   [memo (make-hash)])\n    (letrec ([get-digits (lambda (s start n)\n    \
        \                       (let loop ([k 0] [val 0] [acc '()])\n              \
        \               (if (and (< k 3) (< (+ start k) n) (char-numeric? (string-ref\
        \ s (+ start k))))\n                                 (let ([new-val (+ (* val\
        \ 10) (- (char->integer (string-ref s (+ start k))) (char->integer #\\0)))])\n\
        \                                   (loop (+ k 1) new-val (cons (cons (+ start\
        \ k 1) new-val) acc)))\n                                 (reverse acc))))]\n\
        \             [dfs (lambda (i j diff)\n                    (let ([state (list\
        \ i j diff)])\n                      (if (hash-has-key? memo state)\n      \
        \                    (hash-ref memo state)\n                          (let ([res\
        \ (cond\n                                       [(and (= i n1) (= j n2)) (=\
        \ diff 0)]\n                                       [(> diff 0)\n           \
        \                             (if (< j n2)\n                               \
        \             (if (char-numeric? (string-ref s2 j))\n                      \
        \                          (ormap (lambda (p) (dfs i (car p) (- diff (cdr p))))\
        \ (get-digits s2 j n2))\n                                                (dfs\
        \ i (+ j 1) (- diff 1)))\n                                            #f)]\n\
        \                                       [(< diff 0)\n                      \
        \                  (if (< i n1)\n                                          \
        \  (if (char-numeric? (string-ref s1 i))\n                                 \
        \               (ormap (lambda (p) (dfs (car p) j (+ diff (cdr p)))) (get-digits\
        \ s1 i n1))\n                                                (dfs (+ i 1) j\
        \ (+ diff 1)))\n                                            #f)]\n         \
        \                              [else\n                                     \
        \   (cond\n                                          [(and (< i n1) (char-numeric?\
        \ (string-ref s1 i)))\n                                           (ormap (lambda\
        \ (p) (dfs (car p) j (+ diff (cdr p)))) (get-digits s1 i n1))]\n           \
        \                               [(and (< j n2) (char-numeric? (string-ref s2\
        \ j)))\n                                           (ormap (lambda (p) (dfs i\
        \ (car p) (- diff (cdr p)))) (get-digits s2 j n2))]\n                      \
        \                    [(and (< i n1) (< j n2) (char=? (string-ref s1 i) (string-ref\
        \ s2 j)))\n                                           (dfs (+ i 1) (+ j 1) 0)]\n\
        \                                          [else #f])])])\n                \
        \            (hash-set! memo state res)\n                            res))))])\n\
        \      (dfs 0 0 0))))"
      erlang: "-spec possibly_equals(S1 :: unicode:unicode_binary(), S2 :: unicode:unicode_binary())\
        \ -> boolean().\npossibly_equals(S1, S2) ->\n  Memo = ets:new(memo, [set, private]),\n\
        \  Res = try_dfs(0, 0, 0, S1, S2, Memo),\n  ets:delete(Memo),\n  Res.\n\ntry_dfs(I,\
        \ J, Diff, S1, S2, Memo) ->\n  State = {I, J, Diff},\n  case ets:lookup(Memo,\
        \ State) of\n    [{_, Val}] -> Val;\n    [] ->\n      Res = do_dfs(I, J, Diff,\
        \ S1, S2, Memo),\n      ets:insert(Memo, {State, Res}),\n      Res\n  end.\n\
        \ndo_dfs(I, J, Diff, S1, S2, Memo) ->\n  N1 = byte_size(S1),\n  N2 = byte_size(S2),\n\
        \  if\n    I == N1, J == N2 -> Diff == 0;\n    Diff > 0 ->\n      if\n     \
        \   J < N2 ->\n          C2 = binary:at(S2, J),\n          if\n            C2\
        \ >= $0, C2 =< $9 ->\n              lists:any(fun({NextJ, Val}) -> try_dfs(I,\
        \ NextJ, Diff - Val, S1, S2, Memo) end, get_digits(S2, J, N2));\n          \
        \  true -> try_dfs(I, J + 1, Diff - 1, S1, S2, Memo)\n          end;\n     \
        \   true -> false\n      end;\n    Diff < 0 ->\n      if\n        I < N1 ->\n\
        \          C1 = binary:at(S1, I),\n          if\n            C1 >= $0, C1 =<\
        \ $9 ->\n              lists:any(fun({NextI, Val}) -> try_dfs(NextI, J, Diff\
        \ + Val, S1, S2, Memo) end, get_digits(S1, I, N1));\n            true -> try_dfs(I\
        \ + 1, J, Diff + 1, S1, S2, Memo)\n          end;\n        true -> false\n \
        \     end;\n    true ->\n      C1 = if I < N1 -> binary:at(S1, I); true -> undefined\
        \ end,\n      C2 = if J < N2 -> binary:at(S2, J); true -> undefined end,\n \
        \     if\n        C1 >= $0, C1 =< $9 ->\n          lists:any(fun({NextI, Val})\
        \ -> try_dfs(NextI, J, Diff + Val, S1, S2, Memo) end, get_digits(S1, I, N1));\n\
        \        C2 >= $0, C2 =< $9 ->\n          lists:any(fun({NextJ, Val}) -> try_dfs(I,\
        \ NextJ, Diff - Val, S1, S2, Memo) end, get_digits(S2, J, N2));\n        I <\
        \ N1, J < N2, C1 == C2 ->\n          try_dfs(I + 1, J + 1, 0, S1, S2, Memo);\n\
        \        true -> false\n      end\n  end.\n\nget_digits(S, Start, N) ->\n  case\
        \ Start < N of\n    true ->\n      C1 = binary:at(S, Start),\n      if C1 >=\
        \ $0, C1 =< $9 ->\n        V1 = C1 - $0,\n        case Start + 1 < N of\n  \
        \        true ->\n            C2 = binary:at(S, Start + 1),\n            if\
        \ C2 >= $0, C2 =< $9 ->\n              V2 = V1 * 10 + (C2 - $0),\n         \
        \     case Start + 2 < N of\n                true ->\n                  C3 =\
        \ binary:at(S, Start + 2),\n                  if C3 >= $0, C3 =< $9 ->\n   \
        \                 V3 = V2 * 10 + (C3 - $0),\n                    [{Start + 1,\
        \ V1}, {Start + 2, V2}, {Start + 3, V3}];\n                  true -> [{Start\
        \ + 1, V1}, {Start + 2, V2}]\n                  end;\n                false\
        \ -> [{Start + 1, V1}, {Start + 2, V2}]\n              end;\n            true\
        \ -> [{Start + 1, V1}]\n            end;\n          false -> [{Start + 1, V1}]\n\
        \        end;\n      true -> []\n      end;\n    false -> []\n  end."
      elixir: "defmodule Solution do\n  @spec possibly_equals(s1 :: String.t(), s2 ::\
        \ String.t()) :: boolean\n  def possibly_equals(s1, s2) do\n    memo = :ets.new(:memo,\
        \ [:set, :private])\n    res = try_dfs(0, 0, 0, s1, s2, memo)\n    :ets.delete(memo)\n\
        \    res\n  end\n\n  defp try_dfs(i, j, diff, s1, s2, memo) do\n    state =\
        \ {i, j, diff}\n\n    case :ets.lookup(memo, state) do\n      [{_, res}] ->\n\
        \        res\n\n      [] ->\n        res = do_dfs(i, j, diff, s1, s2, memo)\n\
        \        :ets.insert(memo, {state, res})\n        res\n    end\n  end\n\n  defp\
        \ do_dfs(i, j, diff, s1, s2, memo) do\n    n1 = byte_size(s1)\n    n2 = byte_size(s2)\n\
        \n    cond do\n      i == n1 and j == n2 ->\n        diff == 0\n\n      diff\
        \ > 0 ->\n        if j < n2 do\n          c2 = :binary.at(s2, j)\n\n       \
        \   if c2 in ?0..?9 do\n            Enum.any?(get_digits(s2, j, n2), fn {next_j,\
        \ val} ->\n              try_dfs(i, next_j, diff - val, s1, s2, memo)\n    \
        \        end)\n          else\n            try_dfs(i, j + 1, diff - 1, s1, s2,\
        \ memo)\n          end\n        else\n          false\n        end\n\n     \
        \ diff < 0 ->\n        if i < n1 do\n          c1 = :binary.at(s1, i)\n\n  \
        \        if c1 in ?0..?9 do\n            Enum.any?(get_digits(s1, i, n1), fn\
        \ {next_i, val} ->\n              try_dfs(next_i, j, diff + val, s1, s2, memo)\n\
        \            end)\n          else\n            try_dfs(i + 1, j, diff + 1, s1,\
        \ s2, memo)\n          end\n        else\n          false\n        end\n\n \
        \     true ->\n        c1 = if i < n1, do: :binary.at(s1, i), else: nil\n  \
        \      c2 = if j < n2, do: :binary.at(s2, j), else: nil\n\n        cond do\n\
        \          c1 && c1 in ?0..?9 ->\n            Enum.any?(get_digits(s1, i, n1),\
        \ fn {next_i, val} ->\n              try_dfs(next_i, j, diff + val, s1, s2,\
        \ memo)\n            end)\n\n          c2 && c2 in ?0..?9 ->\n            Enum.any?(get_digits(s2,\
        \ j, n2), fn {next_j, val} ->\n              try_dfs(i, next_j, diff - val,\
        \ s1, s2, memo)\n            end)\n\n          i < n1 and j < n2 and c1 == c2\
        \ ->\n            try_dfs(i + 1, j + 1, 0, s1, s2, memo)\n\n          true ->\n\
        \            false\n        end\n    end\n  end\n\n  defp get_digits(s, start,\
        \ n) do\n    if start < n do\n      c1 = :binary.at(s, start)\n\n      if c1\
        \ in ?0..?9 do\n        v1 = c1 - ?0\n\n        if start + 1 < n do\n      \
        \    c2 = :binary.at(s, start + 1)\n\n          if c2 in ?0..?9 do\n       \
        \     v2 = v1 * 10 + (c2 - ?0)\n\n            if start + 2 < n do\n        \
        \      c3 = :binary.at(s, start + 2)\n\n              if c3 in ?0..?9 do\n \
        \               v3 = v2 * 10 + (c3 - ?0)\n                [{start + 1, v1},\
        \ {start + 2, v2}, {start + 3, v3}]\n              else\n                [{start\
        \ + 1, v1}, {start + 2, v2}]\n              end\n            else\n        \
        \      [{start + 1, v1}, {start + 2, v2}]\n            end\n          else\n\
        \            [{start + 1, v1}]\n          end\n        else\n          [{start\
        \ + 1, v1}]\n        end\n      else\n        []\n      end\n    else\n    \
        \  []\n    end\n  end\nend"
    approach: 'The problem can be modeled as a search problem where we find whether
      two encoded strings can produce the identical sequence of characters. We maintain
      the current index $i$ in $s_1$, index $j$ in $s_2$, and a running integer difference
      $\text{diff}$, which represents the number of pending wildcard characters by which
      $s_1$ is currently ahead of $s_2$. When $\text{diff} > 0$, $s_1$ has generated
      more characters than $s_2$, so $s_2$ must consume characters to catch up. When
      $\text{diff} < 0$, $s_2$ is ahead, and $s_1$ must advance. When $\text{diff} =
      0$, both strings are aligned at the current position.


      Whenever a string needs to advance and its current character is a digit, it can
      consume a sequence of up to 3 consecutive digits. Each digit sequence can be interpreted
      as one or more integer values formed by grouping consecutive digits (e.g., "123"
      can be parsed as 1, 12, 123, etc., added iteratively). If the string encounters
      a letter, it consumes 1 character if it is catching up (since the other string''s
      wildcard covers it). If $\text{diff} = 0$ and both strings point to letters, the
      letters must match and both pointers advance by 1. We memoize visited states $(i,
      j, \text{diff})$ to prevent redundant work. Since consecutive digits never exceed
      3, $\text{diff}$ is strictly bounded between $-1000$ and $1000$, ensuring a small
      state space.'
    time_complexity: O(N * M * D) where N is the length of s1, M is the length of s2,
      and D is the range of possible diff values (at most 2000). With N, M <= 40, the
      number of reachable states is small and each state performs at most 3 transitions.
    space_complexity: O(N * M * D) to store the memoization table or visited states
      and recursion stack depth bounded by O(N + M).
    elapsed_time: 412.86091208457947
    model: gemini-3-flash-preview
    generated_at: 2026-12-21 03:32:13 UTC
---

## Problem #2060: Check if an Original String Exists Given Two Encoded Strings

**Difficulty:** Hard

**Topics:** String, Dynamic Programming

## Problem Description

<p>An original string, consisting of lowercase English letters, can be encoded by the following steps:</p>

<ul>
	<li>Arbitrarily <strong>split</strong> it into a <strong>sequence</strong> of some number of <strong>non-empty</strong> substrings.</li>
	<li>Arbitrarily choose some elements (possibly none) of the sequence, and <strong>replace</strong> each with <strong>its length</strong> (as a numeric string).</li>
	<li><strong>Concatenate</strong> the sequence as the encoded string.</li>
</ul>

<p>For example, <strong>one way</strong> to encode an original string <code>&quot;abcdefghijklmnop&quot;</code> might be:</p>

<ul>
	<li>Split it as a sequence: <code>[&quot;ab&quot;, &quot;cdefghijklmn&quot;, &quot;o&quot;, &quot;p&quot;]</code>.</li>
	<li>Choose the second and third elements to be replaced by their lengths, respectively. The sequence becomes <code>[&quot;ab&quot;, &quot;12&quot;, &quot;1&quot;, &quot;p&quot;]</code>.</li>
	<li>Concatenate the elements of the sequence to get the encoded string: <code>&quot;ab121p&quot;</code>.</li>
</ul>

<p>Given two encoded strings <code>s1</code> and <code>s2</code>, consisting of lowercase English letters and digits <code>1-9</code> (inclusive), return <code>true</code><em> if there exists an original string that could be encoded as <strong>both</strong> </em><code>s1</code><em> and </em><code>s2</code><em>. Otherwise, return </em><code>false</code>.</p>

<p><strong>Note</strong>: The test cases are generated such that the number of consecutive digits in <code>s1</code> and <code>s2</code> does not exceed <code>3</code>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> s1 = &quot;internationalization&quot;, s2 = &quot;i18n&quot;
<strong>Output:</strong> true
<strong>Explanation:</strong> It is possible that &quot;internationalization&quot; was the original string.
- &quot;internationalization&quot; 
  -&gt; Split:       [&quot;internationalization&quot;]
  -&gt; Do not replace any element
  -&gt; Concatenate:  &quot;internationalization&quot;, which is s1.
- &quot;internationalization&quot;
  -&gt; Split:       [&quot;i&quot;, &quot;nternationalizatio&quot;, &quot;n&quot;]
  -&gt; Replace:     [&quot;i&quot;, &quot;18&quot;,                 &quot;n&quot;]
  -&gt; Concatenate:  &quot;i18n&quot;, which is s2
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> s1 = &quot;l123e&quot;, s2 = &quot;44&quot;
<strong>Output:</strong> true
<strong>Explanation:</strong> It is possible that &quot;leetcode&quot; was the original string.
- &quot;leetcode&quot; 
  -&gt; Split:      [&quot;l&quot;, &quot;e&quot;, &quot;et&quot;, &quot;cod&quot;, &quot;e&quot;]
  -&gt; Replace:    [&quot;l&quot;, &quot;1&quot;, &quot;2&quot;,  &quot;3&quot;,   &quot;e&quot;]
  -&gt; Concatenate: &quot;l123e&quot;, which is s1.
- &quot;leetcode&quot; 
  -&gt; Split:      [&quot;leet&quot;, &quot;code&quot;]
  -&gt; Replace:    [&quot;4&quot;,    &quot;4&quot;]
  -&gt; Concatenate: &quot;44&quot;, which is s2.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> s1 = &quot;a5b&quot;, s2 = &quot;c5b&quot;
<strong>Output:</strong> false
<strong>Explanation:</strong> It is impossible.
- The original string encoded as s1 must start with the letter &#39;a&#39;.
- The original string encoded as s2 must start with the letter &#39;c&#39;.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s1.length, s2.length &lt;= 40</code></li>
	<li><code>s1</code> and <code>s2</code> consist of digits <code>1-9</code> (inclusive), and lowercase English letters only.</li>
	<li>The number of consecutive digits in <code>s1</code> and <code>s2</code> does not exceed <code>3</code>.</li>
</ul>


## Hints

1. For s1 and s2, divide each into a sequence of single alphabet strings and digital strings. The problem now becomes comparing if two sequences are equal.

2. A single alphabet string has no variation, but a digital string has variations. For example: "124" can be interpreted as 1+2+4, 12+4, 1+24, and 124 wildcard characters.

3. There are four kinds of comparisons: a single alphabet vs another; a single alphabet vs a number, a number vs a single alphabet, and a number vs another number. In the case of a number vs another (a single alphabet or a number), can you decrease the number by the min length of both?

4. There is a recurrence relation in the search which ends when either a single alphabet != another, or one sequence ran out, or both sequences ran out.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The problem can be modeled as a search problem where we find whether two encoded strings can produce the identical sequence of characters. We maintain the current index $i$ in $s_1$, index $j$ in $s_2$, and a running integer difference $\text{diff}$, which represents the number of pending wildcard characters by which $s_1$ is currently ahead of $s_2$. When $\text{diff} > 0$, $s_1$ has generated more characters than $s_2$, so $s_2$ must consume characters to catch up. When $\text{diff} < 0$, $s_2$ is ahead, and $s_1$ must advance. When $\text{diff} = 0$, both strings are aligned at the current position.

Whenever a string needs to advance and its current character is a digit, it can consume a sequence of up to 3 consecutive digits. Each digit sequence can be interpreted as one or more integer values formed by grouping consecutive digits (e.g., "123" can be parsed as 1, 12, 123, etc., added iteratively). If the string encounters a letter, it consumes 1 character if it is catching up (since the other string's wildcard covers it). If $\text{diff} = 0$ and both strings point to letters, the letters must match and both pointers advance by 1. We memoize visited states $(i, j, \text{diff})$ to prevent redundant work. Since consecutive digits never exceed 3, $\text{diff}$ is strictly bounded between $-1000$ and $1000$, ensuring a small state space.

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
    bool memo[41][41][2000];
    bool visited[41][41][2000];

    bool dfs(const string& s1, const string& s2, int i, int j, int diff) {
        if (i == s1.length() && j == s2.length()) {
            return diff == 0;
        }
        if (visited[i][j][diff + 1000]) {
            return memo[i][j][diff + 1000];
        }

        bool res = false;
        if (diff > 0) {
            if (j < s2.length()) {
                if (isdigit(s2[j])) {
                    int val = 0;
                    for (int k = j; k < s2.length() && k < j + 3 && isdigit(s2[k]); ++k) {
                        val = val * 10 + (s2[k] - '0');
                        if (dfs(s1, s2, i, k + 1, diff - val)) {
                            res = true;
                            break;
                        }
                    }
                } else {
                    res = dfs(s1, s2, i, j + 1, diff - 1);
                }
            }
        } else if (diff < 0) {
            if (i < s1.length()) {
                if (isdigit(s1[i])) {
                    int val = 0;
                    for (int k = i; k < s1.length() && k < i + 3 && isdigit(s1[k]); ++k) {
                        val = val * 10 + (s1[k] - '0');
                        if (dfs(s1, s2, k + 1, j, diff + val)) {
                            res = true;
                            break;
                        }
                    }
                } else {
                    res = dfs(s1, s2, i + 1, j, diff + 1);
                }
            }
        } else {
            if (i < s1.length() && isdigit(s1[i])) {
                int val = 0;
                for (int k = i; k < s1.length() && k < i + 3 && isdigit(s1[k]); ++k) {
                    val = val * 10 + (s1[k] - '0');
                    if (dfs(s1, s2, k + 1, j, diff + val)) {
                        res = true;
                        break;
                    }
                }
            } else if (j < s2.length() && isdigit(s2[j])) {
                int val = 0;
                for (int k = j; k < s2.length() && k < j + 3 && isdigit(s2[k]); ++k) {
                    val = val * 10 + (s2[k] - '0');
                    if (dfs(s1, s2, i, k + 1, diff - val)) {
                        res = true;
                        break;
                    }
                }
            } else if (i < s1.length() && j < s2.length() && s1[i] == s2[j]) {
                res = dfs(s1, s2, i + 1, j + 1, 0);
            }
        }

        visited[i][j][diff + 1000] = true;
        return memo[i][j][diff + 1000] = res;
    }

public:
    bool possiblyEquals(string s1, string s2) {
        memset(visited, 0, sizeof(visited));
        return dfs(s1, s2, 0, 0, 0);
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    private Boolean[][][] memo;

    public boolean possiblyEquals(String s1, String s2) {
        memo = new Boolean[s1.length() + 1][s2.length() + 1][2000];
        return dfs(s1, s2, 0, 0, 0);
    }

    private boolean dfs(String s1, String s2, int i, int j, int diff) {
        if (i == s1.length() && j == s2.length()) {
            return diff == 0;
        }
        if (memo[i][j][diff + 1000] != null) {
            return memo[i][j][diff + 1000];
        }

        boolean res = false;
        if (diff > 0) {
            if (j < s2.length()) {
                if (Character.isDigit(s2.charAt(j))) {
                    int val = 0;
                    for (int k = j; k < s2.length() && k < j + 3 && Character.isDigit(s2.charAt(k)); ++k) {
                        val = val * 10 + (s2.charAt(k) - '0');
                        if (dfs(s1, s2, i, k + 1, diff - val)) {
                            res = true;
                            break;
                        }
                    }
                } else {
                    res = dfs(s1, s2, i, j + 1, diff - 1);
                }
            }
        } else if (diff < 0) {
            if (i < s1.length()) {
                if (Character.isDigit(s1.charAt(i))) {
                    int val = 0;
                    for (int k = i; k < s1.length() && k < i + 3 && Character.isDigit(s1.charAt(k)); ++k) {
                        val = val * 10 + (s1.charAt(k) - '0');
                        if (dfs(s1, s2, k + 1, j, diff + val)) {
                            res = true;
                            break;
                        }
                    }
                } else {
                    res = dfs(s1, s2, i + 1, j, diff + 1);
                }
            }
        } else {
            if (i < s1.length() && Character.isDigit(s1.charAt(i))) {
                int val = 0;
                for (int k = i; k < s1.length() && k < i + 3 && Character.isDigit(s1.charAt(k)); ++k) {
                    val = val * 10 + (s1.charAt(k) - '0');
                    if (dfs(s1, s2, k + 1, j, diff + val)) {
                        res = true;
                        break;
                    }
                }
            } else if (j < s2.length() && Character.isDigit(s2.charAt(j))) {
                int val = 0;
                for (int k = j; k < s2.length() && k < j + 3 && Character.isDigit(s2.charAt(k)); ++k) {
                    val = val * 10 + (s2.charAt(k) - '0');
                    if (dfs(s1, s2, i, k + 1, diff - val)) {
                        res = true;
                        break;
                    }
                }
            } else if (i < s1.length() && j < s2.length() && s1.charAt(i) == s2.charAt(j)) {
                res = dfs(s1, s2, i + 1, j + 1, 0);
            }
        }

        return memo[i][j][diff + 1000] = res;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        memo = {}

        def dfs(i, j, diff):
            if i == len(s1) and j == len(s2):
                return diff == 0
            state = (i, j, diff)
            if state in memo:
                return memo[state]

            res = False
            if diff > 0:
                if j < len(s2):
                    if s2[j].isdigit():
                        val = 0
                        for k in range(j, min(len(s2), j + 3)):
                            if not s2[k].isdigit():
                                break
                            val = val * 10 + int(s2[k])
                            if dfs(i, k + 1, diff - val):
                                res = True
                                break
                    else:
                        res = dfs(i, j + 1, diff - 1)
            elif diff < 0:
                if i < len(s1):
                    if s1[i].isdigit():
                        val = 0
                        for k in range(i, min(len(s1), i + 3)):
                            if not s1[k].isdigit():
                                break
                            val = val * 10 + int(s1[k])
                            if dfs(k + 1, j, diff + val):
                                res = True
                                break
                    else:
                        res = dfs(i + 1, j, diff + 1)
            else:
                if i < len(s1) and s1[i].isdigit():
                    val = 0
                    for k in range(i, min(len(s1), i + 3)):
                        if not s1[k].isdigit():
                            break
                        val = val * 10 + int(s1[k])
                        if dfs(k + 1, j, diff + val):
                            res = True
                            break
                elif j < len(s2) and s2[j].isdigit():
                    val = 0
                    for k in range(j, min(len(s2), j + 3)):
                        if not s2[k].isdigit():
                            break
                        val = val * 10 + int(s2[k])
                        if dfs(i, k + 1, diff - val):
                            res = True
                            break
                elif i < len(s1) and j < len(s2) and s1[i] == s2[j]:
                    res = dfs(i + 1, j + 1, 0)

            memo[state] = res
            return res

        return dfs(0, 0, 0)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        memo = {}

        def dfs(i, j, diff):
            if i == len(s1) and j == len(s2):
                return diff == 0
            state = (i, j, diff)
            if state in memo:
                return memo[state]

            res = False
            if diff > 0:
                if j < len(s2):
                    if s2[j].isdigit():
                        val = 0
                        for k in range(j, min(len(s2), j + 3)):
                            if not s2[k].isdigit():
                                break
                            val = val * 10 + int(s2[k])
                            if dfs(i, k + 1, diff - val):
                                res = True
                                break
                    else:
                        res = dfs(i, j + 1, diff - 1)
            elif diff < 0:
                if i < len(s1):
                    if s1[i].isdigit():
                        val = 0
                        for k in range(i, min(len(s1), i + 3)):
                            if not s1[k].isdigit():
                                break
                            val = val * 10 + int(s1[k])
                            if dfs(k + 1, j, diff + val):
                                res = True
                                break
                    else:
                        res = dfs(i + 1, j, diff + 1)
            else:
                if i < len(s1) and s1[i].isdigit():
                    val = 0
                    for k in range(i, min(len(s1), i + 3)):
                        if not s1[k].isdigit():
                            break
                        val = val * 10 + int(s1[k])
                        if dfs(k + 1, j, diff + val):
                            res = True
                            break
                elif j < len(s2) and s2[j].isdigit():
                    val = 0
                    for k in range(j, min(len(s2), j + 3)):
                        if not s2[k].isdigit():
                            break
                        val = val * 10 + int(s2[k])
                        if dfs(i, k + 1, diff - val):
                            res = True
                            break
                elif i < len(s1) and j < len(s2) and s1[i] == s2[j]:
                    res = dfs(i + 1, j + 1, 0)

            memo[state] = res
            return res

        return dfs(0, 0, 0)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
#include <stdbool.h>
#include <string.h>
#include <ctype.h>

static char visited[41][41][2001];

static bool dfs(const char* s1, const char* s2, int len1, int len2, int i, int j, int diff) {
    if (i == len1 && j == len2) {
        return diff == 0;
    }
    if (visited[i][j][diff + 1000]) {
        return false;
    }
    visited[i][j][diff + 1000] = 1;

    if (diff > 0) {
        if (j < len2) {
            if (isdigit((unsigned char)s2[j])) {
                int val = 0;
                int limit = j + 3 < len2 ? j + 3 : len2;
                for (int k = j; k < limit; ++k) {
                    if (!isdigit((unsigned char)s2[k])) break;
                    val = val * 10 + (s2[k] - '0');
                    if (dfs(s1, s2, len1, len2, i, k + 1, diff - val)) return true;
                }
            } else {
                if (dfs(s1, s2, len1, len2, i, j + 1, diff - 1)) return true;
            }
        }
    } else if (diff < 0) {
        if (i < len1) {
            if (isdigit((unsigned char)s1[i])) {
                int val = 0;
                int limit = i + 3 < len1 ? i + 3 : len1;
                for (int k = i; k < limit; ++k) {
                    if (!isdigit((unsigned char)s1[k])) break;
                    val = val * 10 + (s1[k] - '0');
                    if (dfs(s1, s2, len1, len2, k + 1, j, diff + val)) return true;
                }
            } else {
                if (dfs(s1, s2, len1, len2, i + 1, j, diff + 1)) return true;
            }
        }
    } else {
        if (i < len1 && isdigit((unsigned char)s1[i])) {
            int val = 0;
            int limit = i + 3 < len1 ? i + 3 : len1;
            for (int k = i; k < limit; ++k) {
                if (!isdigit((unsigned char)s1[k])) break;
                val = val * 10 + (s1[k] - '0');
                if (dfs(s1, s2, len1, len2, k + 1, j, diff + val)) return true;
            }
        } else if (j < len2 && isdigit((unsigned char)s2[j])) {
            int val = 0;
            int limit = j + 3 < len2 ? j + 3 : len2;
            for (int k = j; k < limit; ++k) {
                if (!isdigit((unsigned char)s2[k])) break;
                val = val * 10 + (s2[k] - '0');
                if (dfs(s1, s2, len1, len2, i, k + 1, diff - val)) return true;
            }
        } else if (i < len1 && j < len2 && s1[i] == s2[j]) {
            if (dfs(s1, s2, len1, len2, i + 1, j + 1, 0)) return true;
        }
    }

    return false;
}

bool possiblyEquals(char* s1, char* s2) {
    int len1 = strlen(s1);
    int len2 = strlen(s2);
    memset(visited, 0, sizeof(visited));
    return dfs(s1, s2, len1, len2, 0, 0, 0);
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
using System;

public class Solution {
    private bool[,,] visited;

    public bool PossiblyEquals(string s1, string s2) {
        visited = new bool[s1.Length + 1, s2.Length + 1, 2001];
        return Dfs(s1, s2, 0, 0, 0);
    }

    private bool Dfs(string s1, string s2, int i, int j, int diff) {
        if (i == s1.Length && j == s2.Length) {
            return diff == 0;
        }
        if (visited[i, j, diff + 1000]) {
            return false;
        }
        visited[i, j, diff + 1000] = true;

        if (diff > 0) {
            if (j < s2.Length) {
                if (char.IsDigit(s2[j])) {
                    int val = 0;
                    int limit = Math.Min(s2.Length, j + 3);
                    for (int k = j; k < limit; ++k) {
                        if (!char.IsDigit(s2[k])) break;
                        val = val * 10 + (s2[k] - '0');
                        if (Dfs(s1, s2, i, k + 1, diff - val)) return true;
                    }
                } else {
                    if (Dfs(s1, s2, i, j + 1, diff - 1)) return true;
                }
            }
        } else if (diff < 0) {
            if (i < s1.Length) {
                if (char.IsDigit(s1[i])) {
                    int val = 0;
                    int limit = Math.Min(s1.Length, i + 3);
                    for (int k = i; k < limit; ++k) {
                        if (!char.IsDigit(s1[k])) break;
                        val = val * 10 + (s1[k] - '0');
                        if (Dfs(s1, s2, k + 1, j, diff + val)) return true;
                    }
                } else {
                    if (Dfs(s1, s2, i + 1, j, diff + 1)) return true;
                }
            }
        } else {
            if (i < s1.Length && char.IsDigit(s1[i])) {
                int val = 0;
                int limit = Math.Min(s1.Length, i + 3);
                for (int k = i; k < limit; ++k) {
                    if (!char.IsDigit(s1[k])) break;
                    val = val * 10 + (s1[k] - '0');
                    if (Dfs(s1, s2, k + 1, j, diff + val)) return true;
                }
            } else if (j < s2.Length && char.IsDigit(s2[j])) {
                int val = 0;
                int limit = Math.Min(s2.Length, j + 3);
                for (int k = j; k < limit; ++k) {
                    if (!char.IsDigit(s2[k])) break;
                    val = val * 10 + (s2[k] - '0');
                    if (Dfs(s1, s2, i, k + 1, diff - val)) return true;
                }
            } else if (i < s1.Length && j < s2.Length && s1[i] == s2[j]) {
                if (Dfs(s1, s2, i + 1, j + 1, 0)) return true;
            }
        }

        return false;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
/**
 * @param {string} s1
 * @param {string} s2
 * @return {boolean}
 */
var possiblyEquals = function(s1, s2) {
    const memo = new Set();

    const dfs = (i, j, diff) => {
        if (i === s1.length && j === s2.length) {
            return diff === 0;
        }
        const key = `${i},${j},${diff}`;
        if (memo.has(key)) {
            return false;
        }
        memo.add(key);

        if (diff > 0) {
            if (j < s2.length) {
                if (s2[j] >= '0' && s2[j] <= '9') {
                    let val = 0;
                    const limit = Math.min(s2.length, j + 3);
                    for (let k = j; k < limit; ++k) {
                        if (!(s2[k] >= '0' && s2[k] <= '9')) break;
                        val = val * 10 + Number(s2[k]);
                        if (dfs(i, k + 1, diff - val)) return true;
                    }
                } else {
                    if (dfs(i, j + 1, diff - 1)) return true;
                }
            }
        } else if (diff < 0) {
            if (i < s1.length) {
                if (s1[i] >= '0' && s1[i] <= '9') {
                    let val = 0;
                    const limit = Math.min(s1.length, i + 3);
                    for (let k = i; k < limit; ++k) {
                        if (!(s1[k] >= '0' && s1[k] <= '9')) break;
                        val = val * 10 + Number(s1[k]);
                        if (dfs(k + 1, j, diff + val)) return true;
                    }
                } else {
                    if (dfs(i + 1, j, diff + 1)) return true;
                }
            }
        } else {
            if (i < s1.length && s1[i] >= '0' && s1[i] <= '9') {
                let val = 0;
                const limit = Math.min(s1.length, i + 3);
                for (let k = i; k < limit; ++k) {
                    if (!(s1[k] >= '0' && s1[k] <= '9')) break;
                    val = val * 10 + Number(s1[k]);
                    if (dfs(k + 1, j, diff + val)) return true;
                }
            } else if (j < s2.length && s2[j] >= '0' && s2[j] <= '9') {
                let val = 0;
                const limit = Math.min(s2.length, j + 3);
                for (let k = j; k < limit; ++k) {
                    if (!(s2[k] >= '0' && s2[k] <= '9')) break;
                    val = val * 10 + Number(s2[k]);
                    if (dfs(i, k + 1, diff - val)) return true;
                }
            } else if (i < s1.length && j < s2.length && s1[i] === s2[j]) {
                if (dfs(i + 1, j + 1, 0)) return true;
            }
        }

        return false;
    };

    return dfs(0, 0, 0);
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
// Generation failed for TypeScript
// Reason: Parsing failed
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
// Generation failed for PHP
// Reason: Parsing failed
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
// Generation failed for Swift
// Reason: Parsing failed
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
// Generation failed for Kotlin
// Reason: Parsing failed
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  bool possiblyEquals(String s1, String s2) {
    Map<int, bool> memo = {};

    bool dfs(int i, int j, int diff) {
      int key = (i << 17) | (j << 11) | (diff + 1000);
      if (memo.containsKey(key)) return memo[key]!;

      if (i == s1.length && j == s2.length) {
        return diff == 0;
      }

      bool res = false;
      if (diff > 0) {
        if (j < s2.length) {
          int code = s2.codeUnitAt(j);
          if (code >= 48 && code <= 57) {
            int valNum = 0;
            for (int k = j; k < s2.length && k < j + 3; k++) {
              int nextCode = s2.codeUnitAt(k);
              if (nextCode >= 48 && nextCode <= 57) {
                valNum = valNum * 10 + (nextCode - 48);
                if (dfs(i, k + 1, diff - valNum)) {
                  res = true;
                  break;
                }
              } else {
                break;
              }
            }
          } else {
            res = dfs(i, j + 1, diff - 1);
          }
        }
      } else if (diff < 0) {
        if (i < s1.length) {
          int code = s1.codeUnitAt(i);
          if (code >= 48 && code <= 57) {
            int valNum = 0;
            for (int k = i; k < s1.length && k < i + 3; k++) {
              int nextCode = s1.codeUnitAt(k);
              if (nextCode >= 48 && nextCode <= 57) {
                valNum = valNum * 10 + (nextCode - 48);
                if (dfs(k + 1, j, diff + valNum)) {
                  res = true;
                  break;
                }
              } else {
                break;
              }
            }
          } else {
            res = dfs(i + 1, j, diff + 1);
          }
        }
      } else {
        if (i < s1.length && s1.codeUnitAt(i) >= 48 && s1.codeUnitAt(i) <= 57) {
          int valNum = 0;
          for (int k = i; k < s1.length && k < i + 3; k++) {
            int nextCode = s1.codeUnitAt(k);
            if (nextCode >= 48 && nextCode <= 57) {
              valNum = valNum * 10 + (nextCode - 48);
              if (dfs(k + 1, j, diff + valNum)) {
                res = true;
                break;
              }
            } else {
              break;
            }
          }
        } else if (j < s2.length && s2.codeUnitAt(j) >= 48 && s2.codeUnitAt(j) <= 57) {
          int valNum = 0;
          for (int k = j; k < s2.length && k < j + 3; k++) {
            int nextCode = s2.codeUnitAt(k);
            if (nextCode >= 48 && nextCode <= 57) {
              valNum = valNum * 10 + (nextCode - 48);
              if (dfs(i, k + 1, diff - valNum)) {
                res = true;
                break;
              }
            } else {
              break;
            }
          }
        } else if (i < s1.length && j < s2.length && s1[i] == s2[j]) {
          res = dfs(i + 1, j + 1, 0);
        }
      }

      return memo[key] = res;
    }

    return dfs(0, 0, 0);
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func possiblyEquals(s1 string, s2 string) bool {
	n1, n2 := len(s1), len(s2)
	memo := make([]int8, (n1+1)*(n2+1)*2001)

	var dfs func(int, int, int) bool
	dfs = func(i, j, diff int) bool {
		if i == n1 && j == n2 {
			return diff == 0
		}

		idx := (i*(n2+1)+j)*2001 + diff + 1000
		if memo[idx] != 0 {
			return memo[idx] == 1
		}

		res := false
		if diff > 0 {
			if j < n2 {
				if s2[j] >= '0' && s2[j] <= '9' {
					valNum := 0
					for k := j; k < n2 && k < j+3 && s2[k] >= '0' && s2[k] <= '9'; k++ {
						valNum = valNum*10 + int(s2[k]-'0')
						if dfs(i, k+1, diff-valNum) {
							res = true
							break
						}
					}
				} else {
					res = dfs(i, j+1, diff-1)
				}
			}
		} else if diff < 0 {
			if i < n1 {
				if s1[i] >= '0' && s1[i] <= '9' {
					valNum := 0
					for k := i; k < n1 && k < i+3 && s1[k] >= '0' && s1[k] <= '9'; k++ {
						valNum = valNum*10 + int(s1[k]-'0')
						if dfs(k+1, j, diff+valNum) {
							res = true
							break
						}
					}
				} else {
					res = dfs(i+1, j, diff+1)
				}
			}
		} else {
			if i < n1 && s1[i] >= '0' && s1[i] <= '9' {
				valNum := 0
				for k := i; k < n1 && k < i+3 && s1[k] >= '0' && s1[k] <= '9'; k++ {
					valNum = valNum*10 + int(s1[k]-'0')
					if dfs(k+1, j, diff+valNum) {
						res = true
						break
					}
				}
			} else if j < n2 && s2[j] >= '0' && s2[j] <= '9' {
				valNum := 0
				for k := j; k < n2 && k < j+3 && s2[k] >= '0' && s2[k] <= '9'; k++ {
					valNum = valNum*10 + int(s2[k]-'0')
					if dfs(i, k+1, diff-valNum) {
						res = true
						break
					}
				}
			} else if i < n1 && j < n2 && s1[i] == s2[j] {
				res = dfs(i+1, j+1, 0)
			}
		}

		if res {
			memo[idx] = 1
		} else {
			memo[idx] = 2
		}
		return res
	}

	return dfs(0, 0, 0)
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
def possibly_equals(s1, s2)
  memo = {}

  dfs = lambda do |i, j, diff|
    state = [i, j, diff]
    return memo[state] if memo.key?(state)

    if i == s1.length && j == s2.length
      return diff == 0
    end

    res = false
    if diff > 0
      if j < s2.length
        if s2[j] >= '0' && s2[j] <= '9'
          valNum = 0
          (j...[s2.length, j + 3].min).each do |k|
            break unless s2[k] >= '0' && s2[k] <= '9'
            valNum = valNum * 10 + s2[k].to_i
            if dfs.call(i, k + 1, diff - valNum)
              res = true
              break
            end
          end
        else
          res = dfs.call(i, j + 1, diff - 1)
        end
      end
    elsif diff < 0
      if i < s1.length
        if s1[i] >= '0' && s1[i] <= '9'
          valNum = 0
          (i...[s1.length, i + 3].min).each do |k|
            break unless s1[k] >= '0' && s1[k] <= '9'
            valNum = valNum * 10 + s1[k].to_i
            if dfs.call(k + 1, j, diff + valNum)
              res = true
              break
            end
          end
        else
          res = dfs.call(i + 1, j, diff + 1)
        end
      end
    else
      if i < s1.length && s1[i] >= '0' && s1[i] <= '9'
        valNum = 0
        (i...[s1.length, i + 3].min).each do |k|
          break unless s1[k] >= '0' && s1[k] <= '9'
          valNum = valNum * 10 + s1[k].to_i
          if dfs.call(k + 1, j, diff + valNum)
            res = true
            break
          end
        end
      elsif j < s2.length && s2[j] >= '0' && s2[j] <= '9'
        valNum = 0
        (j...[s2.length, j + 3].min).each do |k|
          break unless s2[k] >= '0' && s2[k] <= '9'
          valNum = valNum * 10 + s2[k].to_i
          if dfs.call(i, k + 1, diff - valNum)
            res = true
            break
          end
        end
      elsif i < s1.length && j < s2.length && s1[i] == s2[j]
        res = dfs.call(i + 1, j + 1, 0)
      end
    end

    memo[state] = res
  end

  dfs.call(0, 0, 0)
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
import scala.collection.mutable

object Solution {
  def possiblyEquals(s1: String, s2: String): Boolean = {
    val n1 = s1.length
    val n2 = s2.length
    val memo = Array.fill(n1 + 1, n2 + 1, 2001)(-1)

    def dfs(i: Int, j: Int, diff: Int): Boolean = {
      if (i == n1 && j == n2) return diff == 0
      if (memo(i)(j)(diff + 1000) != -1) return memo(i)(j)(diff + 1000) == 1

      var res = false
      if (diff > 0) {
        if (j < n2) {
          if (s2(j).isDigit) {
            var valNum = 0
            var k = j
            while (k < n2 && k < j + 3 && s2(k).isDigit) {
              valNum = valNum * 10 + (s2(k) - '0')
              if (dfs(i, k + 1, diff - valNum)) {
                res = true
                k = j + 3
              } else {
                k += 1
              }
            }
          } else {
            res = dfs(i, j + 1, diff - 1)
          }
        }
      } else if (diff < 0) {
        if (i < n1) {
          if (s1(i).isDigit) {
            var valNum = 0
            var k = i
            while (k < n1 && k < i + 3 && s1(k).isDigit) {
              valNum = valNum * 10 + (s1(k) - '0')
              if (dfs(k + 1, j, diff + valNum)) {
                res = true
                k = i + 3
              } else {
                k += 1
              }
            }
          } else {
            res = dfs(i + 1, j, diff + 1)
          }
        }
      } else {
        if (i < n1 && s1(i).isDigit) {
          var valNum = 0
          var k = i
          while (k < n1 && k < i + 3 && s1(k).isDigit) {
            valNum = valNum * 10 + (s1(k) - '0')
            if (dfs(k + 1, j, diff + valNum)) {
              res = true
              k = i + 3
            } else {
              k += 1
            }
          }
        } else if (j < n2 && s2(j).isDigit) {
          var valNum = 0
          var k = j
          while (k < n2 && k < j + 3 && s2(k).isDigit) {
            valNum = valNum * 10 + (s2(k) - '0')
            if (dfs(i, k + 1, diff - valNum)) {
              res = true
              k = j + 3
            } else {
              k += 1
            }
          }
        } else if (i < n1 && j < n2 && s1(i) == s2(j)) {
          res = dfs(i + 1, j + 1, 0)
        }
      }

      memo(i)(j)(diff + 1000) = if (res) 1 else 0
      res
    }

    dfs(0, 0, 0)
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
    pub fn possibly_equals(s1: String, s2: String) -> bool {
        let s1 = s1.as_bytes();
        let s2 = s2.as_bytes();
        let mut memo = HashMap::new();
        Self::dfs(0, 0, 0, s1, s2, &mut memo)
    }

    fn dfs(i: usize, j: usize, diff: i32, s1: &[u8], s2: &[u8], memo: &mut HashMap<(usize, usize, i32), bool>) -> bool {
        if i == s1.len() && j == s2.len() {
            return diff == 0;
        }

        let state = (i, j, diff);
        if let Some(&res) = memo.get(&state) {
            return res;
        }

        let mut res = false;
        if diff > 0 {
            if j < s2.len() {
                if s2[j].is_ascii_digit() {
                    let mut val = 0;
                    for k in j..std::cmp::min(s2.len(), j + 3) {
                        if !s2[k].is_ascii_digit() { break; }
                        val = val * 10 + (s2[k] - b'0') as i32;
                        if Self::dfs(i, k + 1, diff - val, s1, s2, memo) {
                            res = true;
                            break;
                        }
                    }
                } else {
                    res = Self::dfs(i, j + 1, diff - 1, s1, s2, memo);
                }
            }
        } else if diff < 0 {
            if i < s1.len() {
                if s1[i].is_ascii_digit() {
                    let mut val = 0;
                    for k in i..std::cmp::min(s1.len(), i + 3) {
                        if !s1[k].is_ascii_digit() { break; }
                        val = val * 10 + (s1[k] - b'0') as i32;
                        if Self::dfs(k + 1, j, diff + val, s1, s2, memo) {
                            res = true;
                            break;
                        }
                    }
                } else {
                    res = Self::dfs(i + 1, j, diff + 1, s1, s2, memo);
                }
            }
        } else {
            if i < s1.len() && s1[i].is_ascii_digit() {
                let mut val = 0;
                for k in i..std::cmp::min(s1.len(), i + 3) {
                    if !s1[k].is_ascii_digit() { break; }
                    val = val * 10 + (s1[k] - b'0') as i32;
                    if Self::dfs(k + 1, j, diff + val, s1, s2, memo) {
                        res = true;
                        break;
                    }
                }
            } else if j < s2.len() && s2[j].is_ascii_digit() {
                let mut val = 0;
                for k in j..std::cmp::min(s2.len(), j + 3) {
                    if !s2[k].is_ascii_digit() { break; }
                    val = val * 10 + (s2[k] - b'0') as i32;
                    if Self::dfs(i, k + 1, diff - val, s1, s2, memo) {
                        res = true;
                        break;
                    }
                }
            } else if i < s1.len() && j < s2.len() && s1[i] == s2[j] {
                res = Self::dfs(i + 1, j + 1, 0, s1, s2, memo);
            }
        }

        memo.insert(state, res);
        res
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (possibly-equals s1 s2)
  (-> string? string? boolean?)
  (let* ([n1 (string-length s1)]
         [n2 (string-length s2)]
         [memo (make-hash)])
    (letrec ([get-digits (lambda (s start n)
                           (let loop ([k 0] [val 0] [acc '()])
                             (if (and (< k 3) (< (+ start k) n) (char-numeric? (string-ref s (+ start k))))
                                 (let ([new-val (+ (* val 10) (- (char->integer (string-ref s (+ start k))) (char->integer #\0)))])
                                   (loop (+ k 1) new-val (cons (cons (+ start k 1) new-val) acc)))
                                 (reverse acc))))]
             [dfs (lambda (i j diff)
                    (let ([state (list i j diff)])
                      (if (hash-has-key? memo state)
                          (hash-ref memo state)
                          (let ([res (cond
                                       [(and (= i n1) (= j n2)) (= diff 0)]
                                       [(> diff 0)
                                        (if (< j n2)
                                            (if (char-numeric? (string-ref s2 j))
                                                (ormap (lambda (p) (dfs i (car p) (- diff (cdr p)))) (get-digits s2 j n2))
                                                (dfs i (+ j 1) (- diff 1)))
                                            #f)]
                                       [(< diff 0)
                                        (if (< i n1)
                                            (if (char-numeric? (string-ref s1 i))
                                                (ormap (lambda (p) (dfs (car p) j (+ diff (cdr p)))) (get-digits s1 i n1))
                                                (dfs (+ i 1) j (+ diff 1)))
                                            #f)]
                                       [else
                                        (cond
                                          [(and (< i n1) (char-numeric? (string-ref s1 i)))
                                           (ormap (lambda (p) (dfs (car p) j (+ diff (cdr p)))) (get-digits s1 i n1))]
                                          [(and (< j n2) (char-numeric? (string-ref s2 j)))
                                           (ormap (lambda (p) (dfs i (car p) (- diff (cdr p)))) (get-digits s2 j n2))]
                                          [(and (< i n1) (< j n2) (char=? (string-ref s1 i) (string-ref s2 j)))
                                           (dfs (+ i 1) (+ j 1) 0)]
                                          [else #f])])])
                            (hash-set! memo state res)
                            res))))])
      (dfs 0 0 0))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec possibly_equals(S1 :: unicode:unicode_binary(), S2 :: unicode:unicode_binary()) -> boolean().
possibly_equals(S1, S2) ->
  Memo = ets:new(memo, [set, private]),
  Res = try_dfs(0, 0, 0, S1, S2, Memo),
  ets:delete(Memo),
  Res.

try_dfs(I, J, Diff, S1, S2, Memo) ->
  State = {I, J, Diff},
  case ets:lookup(Memo, State) of
    [{_, Val}] -> Val;
    [] ->
      Res = do_dfs(I, J, Diff, S1, S2, Memo),
      ets:insert(Memo, {State, Res}),
      Res
  end.

do_dfs(I, J, Diff, S1, S2, Memo) ->
  N1 = byte_size(S1),
  N2 = byte_size(S2),
  if
    I == N1, J == N2 -> Diff == 0;
    Diff > 0 ->
      if
        J < N2 ->
          C2 = binary:at(S2, J),
          if
            C2 >= $0, C2 =< $9 ->
              lists:any(fun({NextJ, Val}) -> try_dfs(I, NextJ, Diff - Val, S1, S2, Memo) end, get_digits(S2, J, N2));
            true -> try_dfs(I, J + 1, Diff - 1, S1, S2, Memo)
          end;
        true -> false
      end;
    Diff < 0 ->
      if
        I < N1 ->
          C1 = binary:at(S1, I),
          if
            C1 >= $0, C1 =< $9 ->
              lists:any(fun({NextI, Val}) -> try_dfs(NextI, J, Diff + Val, S1, S2, Memo) end, get_digits(S1, I, N1));
            true -> try_dfs(I + 1, J, Diff + 1, S1, S2, Memo)
          end;
        true -> false
      end;
    true ->
      C1 = if I < N1 -> binary:at(S1, I); true -> undefined end,
      C2 = if J < N2 -> binary:at(S2, J); true -> undefined end,
      if
        C1 >= $0, C1 =< $9 ->
          lists:any(fun({NextI, Val}) -> try_dfs(NextI, J, Diff + Val, S1, S2, Memo) end, get_digits(S1, I, N1));
        C2 >= $0, C2 =< $9 ->
          lists:any(fun({NextJ, Val}) -> try_dfs(I, NextJ, Diff - Val, S1, S2, Memo) end, get_digits(S2, J, N2));
        I < N1, J < N2, C1 == C2 ->
          try_dfs(I + 1, J + 1, 0, S1, S2, Memo);
        true -> false
      end
  end.

get_digits(S, Start, N) ->
  case Start < N of
    true ->
      C1 = binary:at(S, Start),
      if C1 >= $0, C1 =< $9 ->
        V1 = C1 - $0,
        case Start + 1 < N of
          true ->
            C2 = binary:at(S, Start + 1),
            if C2 >= $0, C2 =< $9 ->
              V2 = V1 * 10 + (C2 - $0),
              case Start + 2 < N of
                true ->
                  C3 = binary:at(S, Start + 2),
                  if C3 >= $0, C3 =< $9 ->
                    V3 = V2 * 10 + (C3 - $0),
                    [{Start + 1, V1}, {Start + 2, V2}, {Start + 3, V3}];
                  true -> [{Start + 1, V1}, {Start + 2, V2}]
                  end;
                false -> [{Start + 1, V1}, {Start + 2, V2}]
              end;
            true -> [{Start + 1, V1}]
            end;
          false -> [{Start + 1, V1}]
        end;
      true -> []
      end;
    false -> []
  end.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec possibly_equals(s1 :: String.t(), s2 :: String.t()) :: boolean
  def possibly_equals(s1, s2) do
    memo = :ets.new(:memo, [:set, :private])
    res = try_dfs(0, 0, 0, s1, s2, memo)
    :ets.delete(memo)
    res
  end

  defp try_dfs(i, j, diff, s1, s2, memo) do
    state = {i, j, diff}

    case :ets.lookup(memo, state) do
      [{_, res}] ->
        res

      [] ->
        res = do_dfs(i, j, diff, s1, s2, memo)
        :ets.insert(memo, {state, res})
        res
    end
  end

  defp do_dfs(i, j, diff, s1, s2, memo) do
    n1 = byte_size(s1)
    n2 = byte_size(s2)

    cond do
      i == n1 and j == n2 ->
        diff == 0

      diff > 0 ->
        if j < n2 do
          c2 = :binary.at(s2, j)

          if c2 in ?0..?9 do
            Enum.any?(get_digits(s2, j, n2), fn {next_j, val} ->
              try_dfs(i, next_j, diff - val, s1, s2, memo)
            end)
          else
            try_dfs(i, j + 1, diff - 1, s1, s2, memo)
          end
        else
          false
        end

      diff < 0 ->
        if i < n1 do
          c1 = :binary.at(s1, i)

          if c1 in ?0..?9 do
            Enum.any?(get_digits(s1, i, n1), fn {next_i, val} ->
              try_dfs(next_i, j, diff + val, s1, s2, memo)
            end)
          else
            try_dfs(i + 1, j, diff + 1, s1, s2, memo)
          end
        else
          false
        end

      true ->
        c1 = if i < n1, do: :binary.at(s1, i), else: nil
        c2 = if j < n2, do: :binary.at(s2, j), else: nil

        cond do
          c1 && c1 in ?0..?9 ->
            Enum.any?(get_digits(s1, i, n1), fn {next_i, val} ->
              try_dfs(next_i, j, diff + val, s1, s2, memo)
            end)

          c2 && c2 in ?0..?9 ->
            Enum.any?(get_digits(s2, j, n2), fn {next_j, val} ->
              try_dfs(i, next_j, diff - val, s1, s2, memo)
            end)

          i < n1 and j < n2 and c1 == c2 ->
            try_dfs(i + 1, j + 1, 0, s1, s2, memo)

          true ->
            false
        end
    end
  end

  defp get_digits(s, start, n) do
    if start < n do
      c1 = :binary.at(s, start)

      if c1 in ?0..?9 do
        v1 = c1 - ?0

        if start + 1 < n do
          c2 = :binary.at(s, start + 1)

          if c2 in ?0..?9 do
            v2 = v1 * 10 + (c2 - ?0)

            if start + 2 < n do
              c3 = :binary.at(s, start + 2)

              if c3 in ?0..?9 do
                v3 = v2 * 10 + (c3 - ?0)
                [{start + 1, v1}, {start + 2, v2}, {start + 3, v3}]
              else
                [{start + 1, v1}, {start + 2, v2}]
              end
            else
              [{start + 1, v1}, {start + 2, v2}]
            end
          else
            [{start + 1, v1}]
          end
        else
          [{start + 1, v1}]
        end
      else
        []
      end
    else
      []
    end
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(N * M * D) where N is the length of s1, M is the length of s2, and D is the range of possible diff values (at most 2000). With N, M <= 40, the number of reachable states is small and each state performs at most 3 transitions.
- **Space Complexity:** O(N * M * D) to store the memoization table or visited states and recursion stack depth bounded by O(N + M).
