---
layout: post
title: "Match Substring After Replacement"
date: 2026-12-09 09:00:00 +0900
categories: [LeetCode, Hard]
tags: ["Array", "Hash Table", "String", "String Matching"]
difficulty: Hard
leetcode_url: https://leetcode.com/problems/match-substring-after-replacement/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\nbool matchReplacement(string s, string sub, vector<vector<char>>&\
        \ mappings) {\nbool valid[128][128] = {false};\nfor (int i = 0; i < 128; ++i)\
        \ {\n    valid[i][i] = true;\n}\nfor (const auto& m : mappings) {\n    valid[static_cast<unsigned\
        \ char>(m[0])][static_cast<unsigned char>(m[1])] = true;\n}\n\nint n = s.length(),\
        \ m = sub.length();\nfor (int i = 0; i <= n - m; ++i) {\n    bool matched =\
        \ true;\n    for (int j = 0; j < m; ++j) {\n        if (!valid[static_cast<unsigned\
        \ char>(sub[j])][static_cast<unsigned char>(s[i + j])]) {\n            matched\
        \ = false;\n            break;\n        }\n    }\n    if (matched) {\n     \
        \   return true;\n    }\n}\nreturn false;\n}\n};"
      java: "class Solution {\n    public boolean matchReplacement(String s, String\
        \ sub, char[][] mappings) {\n        boolean[][] valid = new boolean[128][128];\n\
        \        for (int i = 0; i < 128; ++i) {\n            valid[i][i] = true;\n\
        \        }\n        for (char[] m : mappings) {\n            valid[m[0]][m[1]]\
        \ = true;\n        }\n\n        int n = s.length(), m = sub.length();\n    \
        \    for (int i = 0; i <= n - m; ++i) {\n            boolean matched = true;\n\
        \            for (int j = 0; j < m; ++j) {\n                if (!valid[sub.charAt(j)][s.charAt(i\
        \ + j)]) {\n                    matched = false;\n                    break;\n\
        \                }\n            }\n            if (matched) {\n            \
        \    return true;\n            }\n        }\n        return false;\n    }\n}"
      python: "class Solution(object):\n    def matchReplacement(self, s, sub, mappings):\n\
        \        \"\"\"\n        :type s: str\n        :type sub: str\n        :type\
        \ mappings: List[List[str]]\n        :rtype: bool\n        \"\"\"\n        if\
        \ sub in s:\n            return True\n\n        from collections import defaultdict\n\
        \        valid = defaultdict(set)\n        for u, v in mappings:\n         \
        \   valid[u].add(v)\n\n        allowed = [{c} | valid[c] for c in sub]\n   \
        \     n, m = len(s), len(sub)\n\n        for i in range(n - m + 1):\n      \
        \      matched = True\n            for j in range(m):\n                if s[i\
        \ + j] not in allowed[j]:\n                    matched = False\n           \
        \         break\n            if matched:\n                return True\n    \
        \    return False"
      python3: "class Solution:\n    def matchReplacement(self, s: str, sub: str, mappings:\
        \ list[list[str]]) -> bool:\n        if sub in s:\n            return True\n\
        \n        from collections import defaultdict\n        valid = defaultdict(set)\n\
        \        for u, v in mappings:\n            valid[u].add(v)\n\n        allowed\
        \ = [{c} | valid[c] for c in sub]\n        n, m = len(s), len(sub)\n\n     \
        \   for i in range(n - m + 1):\n            matched = True\n            for\
        \ j in range(m):\n                if s[i + j] not in allowed[j]:\n         \
        \           matched = False\n                    break\n            if matched:\n\
        \                return True\n        return False"
      c: "bool matchReplacement(char* s, char* sub, char** mappings, int mappingsSize,\
        \ int* mappingsColSize) {\n    bool allowed[128][128] = {false};\n    for (int\
        \ i = 0; i < 128; i++) {\n        allowed[i][i] = true;\n    }\n    for (int\
        \ i = 0; i < mappingsSize; i++) {\n        allowed[(unsigned char)mappings[i][0]][(unsigned\
        \ char)mappings[i][1]] = true;\n    }\n    int n = strlen(s);\n    int m = strlen(sub);\n\
        \    for (int i = 0; i <= n - m; i++) {\n        bool ok = true;\n        for\
        \ (int j = 0; j < m; j++) {\n            if (!allowed[(unsigned char)sub[j]][(unsigned\
        \ char)s[i + j]]) {\n                ok = false;\n                break;\n \
        \           }\n        }\n        if (ok) {\n            return true;\n    \
        \    }\n    }\n    return false;\n}"
      csharp: "public class Solution {\n    public bool MatchReplacement(string s, string\
        \ sub, char[][] mappings) {\n        bool[,] allowed = new bool[128, 128];\n\
        \        for (int i = 0; i < 128; i++) {\n            allowed[i, i] = true;\n\
        \        }\n        foreach (var m in mappings) {\n            allowed[m[0],\
        \ m[1]] = true;\n        }\n        int n = s.Length;\n        int mLen = sub.Length;\n\
        \        for (int i = 0; i <= n - mLen; i++) {\n            bool ok = true;\n\
        \            for (int j = 0; j < mLen; j++) {\n                if (!allowed[sub[j],\
        \ s[i + j]]) {\n                    ok = false;\n                    break;\n\
        \                }\n            }\n            if (ok) {\n                return\
        \ true;\n            }\n        }\n        return false;\n    }\n}"
      javascript: "/**\n * @param {string} s\n * @param {string} sub\n * @param {character[][]}\
        \ mappings\n * @return {boolean}\n */\nvar matchReplacement = function(s, sub,\
        \ mappings) {\n    const allowed = Array.from({ length: 128 }, () => new Uint8Array(128));\n\
        \    for (let i = 0; i < 128; i++) {\n        allowed[i][i] = 1;\n    }\n  \
        \  for (let i = 0; i < mappings.length; i++) {\n        const u = mappings[i][0].charCodeAt(0);\n\
        \        const v = mappings[i][1].charCodeAt(0);\n        allowed[u][v] = 1;\n\
        \    }\n    const n = s.length;\n    const m = sub.length;\n    const subCodes\
        \ = new Uint8Array(m);\n    for (let j = 0; j < m; j++) {\n        subCodes[j]\
        \ = sub.charCodeAt(j);\n    }\n    const sCodes = new Uint8Array(n);\n    for\
        \ (let i = 0; i < n; i++) {\n        sCodes[i] = s.charCodeAt(i);\n    }\n \
        \   for (let i = 0; i <= n - m; i++) {\n        let ok = true;\n        for\
        \ (let j = 0; j < m; j++) {\n            if (!allowed[subCodes[j]][sCodes[i\
        \ + j]]) {\n                ok = false;\n                break;\n          \
        \  }\n        }\n        if (ok) {\n            return true;\n        }\n  \
        \  }\n    return false;\n};"
      typescript: "function matchReplacement(s: string, sub: string, mappings: string[][]):\
        \ boolean {\n    const n = s.length;\n    const m = sub.length;\n    if (m >\
        \ n) return false;\n\n    const canMatch = Array.from({ length: 128 }, () =>\
        \ new Uint8Array(128));\n    for (let i = 0; i < 128; i++) {\n        canMatch[i][i]\
        \ = 1;\n    }\n\n    for (const mapping of mappings) {\n        canMatch[mapping[0].charCodeAt(0)][mapping[1].charCodeAt(0)]\
        \ = 1;\n    }\n\n    const sCodes = new Uint8Array(n);\n    for (let i = 0;\
        \ i < n; i++) {\n        sCodes[i] = s.charCodeAt(i);\n    }\n\n    const subCodes\
        \ = new Uint8Array(m);\n    for (let i = 0; i < m; i++) {\n        subCodes[i]\
        \ = sub.charCodeAt(i);\n    }\n\n    for (let i = 0; i <= n - m; i++) {\n  \
        \      let matched = true;\n        for (let j = 0; j < m; j++) {\n        \
        \    if (canMatch[subCodes[j]][sCodes[i + j]] === 0) {\n                matched\
        \ = false;\n                break;\n            }\n        }\n        if (matched)\
        \ return true;\n    }\n\n    return false;\n};"
      php: "class Solution {\n\n    /**\n     * @param String $s\n     * @param String\
        \ $sub\n     * @param String[][] $mappings\n     * @return Boolean\n     */\n\
        \    function matchReplacement($s, $sub, $mappings) {\n        $n = strlen($s);\n\
        \        $m = strlen($sub);\n        if ($m > $n) return false;\n\n        $canMatch\
        \ = array_fill(0, 16384, false);\n        for ($i = 0; $i < 128; $i++) {\n \
        \           $canMatch[($i << 7) | $i] = true;\n        }\n\n        foreach\
        \ ($mappings as $map) {\n            $canMatch[(ord($map[0]) << 7) | ord($map[1])]\
        \ = true;\n        }\n\n        $sArr = unpack('C*', $s);\n        $subArr =\
        \ unpack('C*', $sub);\n\n        for ($i = 0; $i <= $n - $m; $i++) {\n     \
        \       $matched = true;\n            for ($j = 1; $j <= $m; $j++) {\n     \
        \           if (!$canMatch[($subArr[$j] << 7) | $sArr[$i + $j]]) {\n       \
        \             $matched = false;\n                    break;\n              \
        \  }\n            }\n            if ($matched) return true;\n        }\n\n \
        \       return false;\n    }\n}"
      swift: "class Solution {\n    func matchReplacement(_ s: String, _ sub: String,\
        \ _ mappings: [[Character]]) -> Bool {\n        let sBytes = Array(s.utf8)\n\
        \        let subBytes = Array(sub.utf8)\n        let n = sBytes.count\n    \
        \    let m = subBytes.count\n\n        if m > n { return false }\n\n       \
        \ var canMatch = Array(repeating: Array(repeating: false, count: 128), count:\
        \ 128)\n        for i in 0..<128 {\n            canMatch[i][i] = true\n    \
        \    }\n\n        for mapping in mappings {\n            if let oldVal = mapping[0].asciiValue,\
        \ let newVal = mapping[1].asciiValue {\n                canMatch[Int(oldVal)][Int(newVal)]\
        \ = true\n            }\n        }\n\n        for i in 0...(n - m) {\n     \
        \       var matched = true\n            for j in 0..<m {\n                if\
        \ !canMatch[Int(subBytes[j])][Int(sBytes[i + j])] {\n                    matched\
        \ = false\n                    break\n                }\n            }\n   \
        \         if matched {\n                return true\n            }\n       \
        \ }\n\n        return false\n    }\n}"
      kotlin: "class Solution {\n    fun matchReplacement(s: String, sub: String, mappings:\
        \ Array<CharArray>): Boolean {\n        val n = s.length\n        val m = sub.length\n\
        \        if (m > n) return false\n\n        val canMatch = Array(128) { BooleanArray(128)\
        \ }\n        for (i in 0 until 128) {\n            canMatch[i][i] = true\n \
        \       }\n\n        for (mapping in mappings) {\n            val oldChar =\
        \ mapping[0].toInt()\n            val newChar = mapping[1].toInt()\n       \
        \     canMatch[oldChar][newChar] = true\n        }\n\n        for (i in 0..n\
        \ - m) {\n            var matched = true\n            for (j in 0 until m) {\n\
        \                if (!canMatch[sub[j].toInt()][s[i + j].toInt()]) {\n      \
        \              matched = false\n                    break\n                }\n\
        \            }\n            if (matched) return true\n        }\n\n        return\
        \ false\n    }\n}"
      dart: "class Solution {\n  bool matchReplacement(String s, String sub, List<List<String>>\
        \ mappings) {\n    if (s.contains(sub)) return true;\n    int n = s.length;\n\
        \    int m = sub.length;\n    List<bool> canReplace = List.filled(16384, false);\n\
        \    for (final mapping in mappings) {\n      int oldC = mapping[0].codeUnitAt(0);\n\
        \      int newC = mapping[1].codeUnitAt(0);\n      canReplace[oldC * 128 + newC]\
        \ = true;\n    }\n\n    final sCodes = s.codeUnits;\n    final subCodes = sub.codeUnits;\n\
        \n    for (int i = 0; i <= n - m; i++) {\n      bool matched = true;\n     \
        \ for (int j = 0; j < m; j++) {\n        int subC = subCodes[j];\n        int\
        \ sC = sCodes[i + j];\n        if (subC != sC && !canReplace[subC * 128 + sC])\
        \ {\n          matched = false;\n          break;\n        }\n      }\n    \
        \  if (matched) return true;\n    }\n    return false;\n  }\n}"
      go: "func matchReplacement(s string, sub string, mappings [][]byte) bool {\n \
        \   n, m := len(s), len(sub)\n    var canReplace [128][128]bool\n    for i :=\
        \ 0; i < len(mappings); i++ {\n        canReplace[mappings[i][0]][mappings[i][1]]\
        \ = true\n    }\n\n    for i := 0; i <= n-m; i++ {\n        matched := true\n\
        \        for j := 0; j < m; j++ {\n            subChar := sub[j]\n         \
        \   sChar := s[i+j]\n            if subChar != sChar && !canReplace[subChar][sChar]\
        \ {\n                matched = false\n                break\n            }\n\
        \        }\n        if matched {\n            return true\n        }\n    }\n\
        \    return false\n}"
      ruby: "def match_replacement(s, sub, mappings)\n  return true if s.include?(sub)\n\
        \n  n, m = s.length, sub.length\n  can_replace = Array.new(128, 0)\n  mappings.each\
        \ do |m_pair|\n    can_replace[m_pair[0].ord] |= (1 << m_pair[1].ord)\n  end\n\
        \n  s_bytes = s.bytes\n  sub_bytes = sub.bytes\n\n  i = 0\n  limit = n - m\n\
        \  while i <= limit\n    matched = true\n    j = 0\n    while j < m\n      subc\
        \ = sub_bytes[j]\n      sc = s_bytes[i + j]\n      if subc != sc && (can_replace[subc]\
        \ & (1 << sc)) == 0\n        matched = false\n        break\n      end\n   \
        \   j += 1\n    end\n    return true if matched\n    i += 1\n  end\n  false\n\
        end"
      scala: "object Solution {\n    def matchReplacement(s: String, sub: String, mappings:\
        \ Array[Array[Char]]): Boolean = {\n        if (s.contains(sub)) return true\n\
        \n        val n = s.length\n        val m = sub.length\n        val canReplace\
        \ = Array.ofDim[Boolean](128, 128)\n        var k = 0\n        while (k < mappings.length)\
        \ {\n            canReplace(mappings(k)(0).toInt)(mappings(k)(1).toInt) = true\n\
        \            k += 1\n        }\n\n        var i = 0\n        val limit = n -\
        \ m\n        while (i <= limit) {\n            var matched = true\n        \
        \    var j = 0\n            while (j < m) {\n                val subC = sub.charAt(j).toInt\n\
        \                val sC = s.charAt(i + j).toInt\n                if (subC !=\
        \ sC && !canReplace(subC)(sC)) {\n                    matched = false\n    \
        \                j = m\n                } else {\n                    j += 1\n\
        \                }\n            }\n            if (matched) return true\n  \
        \          i += 1\n        }\n        false\n    }\n}"
      rust: "impl Solution {\n    pub fn match_replacement(s: String, sub: String, mappings:\
        \ Vec<Vec<char>>) -> bool {\n        if s.contains(&sub) {\n            return\
        \ true;\n        }\n        let s_bytes = s.as_bytes();\n        let sub_bytes\
        \ = sub.as_bytes();\n        let n = s_bytes.len();\n        let m = sub_bytes.len();\n\
        \        let mut map = [[false; 128]; 128];\n        for pair in mappings {\n\
        \            map[pair[0] as usize][pair[1] as usize] = true;\n        }\n  \
        \      for i in 0..=(n - m) {\n            let mut matched = true;\n       \
        \     for j in 0..m {\n                let old = sub_bytes[j] as usize;\n  \
        \              let new = s_bytes[i + j] as usize;\n                if old !=\
        \ new && !map[old][new] {\n                    matched = false;\n          \
        \          break;\n                }\n            }\n            if matched\
        \ {\n                return true;\n            }\n        }\n        false\n\
        \    }\n}"
      racket: "(define/contract (match-replacement s sub mappings)\n  (-> string? string?\
        \ (listof (listof char?)) boolean?)\n  (if (regexp-match? (regexp-quote sub)\
        \ s)\n      #t\n      (let* ([n (string-length s)]\n             [m (string-length\
        \ sub)]\n             [valid (make-vector 128 0)])\n        (for ([pair mappings])\n\
        \          (let* ([u (char->integer (car pair))]\n                 [v (char->integer\
        \ (cadr pair))]\n                 [current (vector-ref valid u)])\n        \
        \    (vector-set! valid u (bitwise-ior current (arithmetic-shift 1 v)))))\n\
        \        (define (check i)\n          (let loop ([j 0])\n            (if (=\
        \ j m)\n                #t\n                (let* ([old (char->integer (string-ref\
        \ sub j))]\n                       [new (char->integer (string-ref s (+ i j)))]\n\
        \                       [mask (vector-ref valid old)])\n                  (if\
        \ (or (= old new) (not (= 0 (bitwise-and mask (arithmetic-shift 1 new)))))\n\
        \                      (loop (+ j 1))\n                      #f)))))\n     \
        \   (let loop-i ([i 0])\n          (cond\n            [(> i (- n m)) #f]\n \
        \           [(check i) #t]\n            [else (loop-i (+ i 1))])))))"
      erlang: "-spec match_replacement(S :: unicode:unicode_binary(), Sub :: unicode:unicode_binary(),\
        \ Mappings :: [[char()]]) -> boolean().\nmatch_replacement(S, Sub, Mappings)\
        \ ->\n  case binary:match(S, Sub) of\n    {_, _} -> true;\n    nomatch ->\n\
        \      SList = binary_to_list(S),\n      SubList = binary_to_list(Sub),\n  \
        \    Map = lists:foldl(fun([U, V], Acc) ->\n        maps:put({U, V}, true, Acc)\n\
        \      end, #{}, Mappings),\n      check_all(SList, SubList, Map, length(SList),\
        \ length(SubList))\n  end.\n\ncheck_all(S, Sub, Map, N, M) when N >= M ->\n\
        \  case check_match(S, Sub, Map) of\n    true -> true;\n    false ->\n     \
        \ [_ | RestS] = S,\n      check_all(RestS, Sub, Map, N - 1, M)\n  end;\ncheck_all(_,\
        \ _, _, _, _) -> false.\n\ncheck_match(_, [], _) -> true;\ncheck_match([SH |\
        \ ST], [SubH | SubT], Map) ->\n  if\n    SH =:= SubH -> check_match(ST, SubT,\
        \ Map);\n    true ->\n      case maps:is_key({SubH, SH}, Map) of\n        true\
        \ -> check_match(ST, SubT, Map);\n        false -> false\n      end\n  end."
      elixir: "defmodule Solution do\n  @spec match_replacement(s :: String.t, sub ::\
        \ String.t, mappings :: [[char]]) :: boolean\n  def match_replacement(s, sub,\
        \ mappings) do\n    if String.contains?(s, sub) do\n      true\n    else\n \
        \     s_list = String.to_charlist(s)\n      sub_list = String.to_charlist(sub)\n\
        \      mapping_set = MapSet.new(Enum.map(mappings, fn [u, v] -> {u, v} end))\n\
        \      check_substrings(s_list, sub_list, mapping_set, length(s_list), length(sub_list))\n\
        \    end\n  end\n\n  defp check_substrings(s, sub, mapping_set, n, m) when n\
        \ >= m do\n    if check_match(s, sub, mapping_set) do\n      true\n    else\n\
        \      [_ | rest] = s\n      check_substrings(rest, sub, mapping_set, n - 1,\
        \ m)\n    end\n  end\n  defp check_substrings(_, _, _, _, _), do: false\n\n\
        \  defp check_match(_, [], _), do: true\n  defp check_match([sh | st], [subh\
        \ | subt], mapping_set) do\n    if sh == subh or MapSet.member?(mapping_set,\
        \ {subh, sh}) do\n      check_match(st, subt, mapping_set)\n    else\n     \
        \ false\n    end\n  end\nend"
    approach: We can determine if sub can be matched to any substring of s of the same
      length by checking every possible starting position in s. First, we construct
      a 2D lookup table (or set mapping) that records all valid character transitions.
      A character c in sub can match a character d in s if either c == d or the pair
      [c, d] exists in mappings. Since the alphabet size is bounded by ASCII characters
      (alphanumeric characters), this lookup table can be represented as a fixed-size
      2D boolean array or mapped sets, allowing O(1) verification for any character
      pair.
    time_complexity: O(N * M + K) where N is the length of s, M is the length of sub,
      and K is the number of mappings. Initializing the lookup table takes O(K + alphabet_size)
      time, and in the worst case we examine at most (N - M + 1) substrings of length
      M, with early-stopping making average performance significantly faster.
    space_complexity: O(alphabet_size^2 + M) auxiliary space, which is O(1) with respect
      to the input lengths when using a fixed 128x128 ASCII lookup table.
    elapsed_time: 465.0035123825073
    model: gemini-3-flash-preview
    generated_at: '2026-12-09 08:59:56 '
---

## Problem #2301: Match Substring After Replacement

**Difficulty:** Hard

**Topics:** Array, Hash Table, String, String Matching

## Problem Description

<p>You are given two strings <code>s</code> and <code>sub</code>. You are also given a 2D character array <code>mappings</code> where <code>mappings[i] = [old<sub>i</sub>, new<sub>i</sub>]</code> indicates that you may perform the following operation <strong>any</strong> number of times:</p>

<ul>
	<li><strong>Replace</strong> a character <code>old<sub>i</sub></code> of <code>sub</code> with <code>new<sub>i</sub></code>.</li>
</ul>

<p>Each character in <code>sub</code> <strong>cannot</strong> be replaced more than once.</p>

<p>Return <code>true</code><em> if it is possible to make </em><code>sub</code><em> a substring of </em><code>s</code><em> by replacing zero or more characters according to </em><code>mappings</code>. Otherwise, return <code>false</code>.</p>

<p>A <strong>substring</strong> is a contiguous non-empty sequence of characters within a string.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;fool3e7bar&quot;, sub = &quot;leet&quot;, mappings = [[&quot;e&quot;,&quot;3&quot;],[&quot;t&quot;,&quot;7&quot;],[&quot;t&quot;,&quot;8&quot;]]
<strong>Output:</strong> true
<strong>Explanation:</strong> Replace the first &#39;e&#39; in sub with &#39;3&#39; and &#39;t&#39; in sub with &#39;7&#39;.
Now sub = &quot;l3e7&quot; is a substring of s, so we return true.</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;fooleetbar&quot;, sub = &quot;f00l&quot;, mappings = [[&quot;o&quot;,&quot;0&quot;]]
<strong>Output:</strong> false
<strong>Explanation:</strong> The string &quot;f00l&quot; is not a substring of s and no replacements can be made.
Note that we cannot replace &#39;0&#39; with &#39;o&#39;.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;Fool33tbaR&quot;, sub = &quot;leetd&quot;, mappings = [[&quot;e&quot;,&quot;3&quot;],[&quot;t&quot;,&quot;7&quot;],[&quot;t&quot;,&quot;8&quot;],[&quot;d&quot;,&quot;b&quot;],[&quot;p&quot;,&quot;b&quot;]]
<strong>Output:</strong> true
<strong>Explanation:</strong> Replace the first and second &#39;e&#39; in sub with &#39;3&#39; and &#39;d&#39; in sub with &#39;b&#39;.
Now sub = &quot;l33tb&quot; is a substring of s, so we return true.

</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= sub.length &lt;= s.length &lt;= 5000</code></li>
	<li><code>0 &lt;= mappings.length &lt;= 1000</code></li>
	<li><code>mappings[i].length == 2</code></li>
	<li><code>old<sub>i</sub> != new<sub>i</sub></code></li>
	<li><code>s</code> and <code>sub</code> consist of uppercase and lowercase English letters and digits.</li>
	<li><code>old<sub>i</sub></code> and <code>new<sub>i</sub></code> are either uppercase or lowercase English letters or digits.</li>
</ul>


## Hints

1. Enumerate all substrings of s with the same length as sub, and compare each substring to sub for equality.

2. How can you quickly tell if a character of s can result from replacing the corresponding character in sub?

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

We can determine if sub can be matched to any substring of s of the same length by checking every possible starting position in s. First, we construct a 2D lookup table (or set mapping) that records all valid character transitions. A character c in sub can match a character d in s if either c == d or the pair [c, d] exists in mappings. Since the alphabet size is bounded by ASCII characters (alphanumeric characters), this lookup table can be represented as a fixed-size 2D boolean array or mapped sets, allowing O(1) verification for any character pair.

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
bool matchReplacement(string s, string sub, vector<vector<char>>& mappings) {
bool valid[128][128] = {false};
for (int i = 0; i < 128; ++i) {
    valid[i][i] = true;
}
for (const auto& m : mappings) {
    valid[static_cast<unsigned char>(m[0])][static_cast<unsigned char>(m[1])] = true;
}

int n = s.length(), m = sub.length();
for (int i = 0; i <= n - m; ++i) {
    bool matched = true;
    for (int j = 0; j < m; ++j) {
        if (!valid[static_cast<unsigned char>(sub[j])][static_cast<unsigned char>(s[i + j])]) {
            matched = false;
            break;
        }
    }
    if (matched) {
        return true;
    }
}
return false;
}
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public boolean matchReplacement(String s, String sub, char[][] mappings) {
        boolean[][] valid = new boolean[128][128];
        for (int i = 0; i < 128; ++i) {
            valid[i][i] = true;
        }
        for (char[] m : mappings) {
            valid[m[0]][m[1]] = true;
        }

        int n = s.length(), m = sub.length();
        for (int i = 0; i <= n - m; ++i) {
            boolean matched = true;
            for (int j = 0; j < m; ++j) {
                if (!valid[sub.charAt(j)][s.charAt(i + j)]) {
                    matched = false;
                    break;
                }
            }
            if (matched) {
                return true;
            }
        }
        return false;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        if sub in s:
            return True

        from collections import defaultdict
        valid = defaultdict(set)
        for u, v in mappings:
            valid[u].add(v)

        allowed = [{c} | valid[c] for c in sub]
        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            matched = True
            for j in range(m):
                if s[i + j] not in allowed[j]:
                    matched = False
                    break
            if matched:
                return True
        return False
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        if sub in s:
            return True

        from collections import defaultdict
        valid = defaultdict(set)
        for u, v in mappings:
            valid[u].add(v)

        allowed = [{c} | valid[c] for c in sub]
        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            matched = True
            for j in range(m):
                if s[i + j] not in allowed[j]:
                    matched = False
                    break
            if matched:
                return True
        return False
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
bool matchReplacement(char* s, char* sub, char** mappings, int mappingsSize, int* mappingsColSize) {
    bool allowed[128][128] = {false};
    for (int i = 0; i < 128; i++) {
        allowed[i][i] = true;
    }
    for (int i = 0; i < mappingsSize; i++) {
        allowed[(unsigned char)mappings[i][0]][(unsigned char)mappings[i][1]] = true;
    }
    int n = strlen(s);
    int m = strlen(sub);
    for (int i = 0; i <= n - m; i++) {
        bool ok = true;
        for (int j = 0; j < m; j++) {
            if (!allowed[(unsigned char)sub[j]][(unsigned char)s[i + j]]) {
                ok = false;
                break;
            }
        }
        if (ok) {
            return true;
        }
    }
    return false;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public bool MatchReplacement(string s, string sub, char[][] mappings) {
        bool[,] allowed = new bool[128, 128];
        for (int i = 0; i < 128; i++) {
            allowed[i, i] = true;
        }
        foreach (var m in mappings) {
            allowed[m[0], m[1]] = true;
        }
        int n = s.Length;
        int mLen = sub.Length;
        for (int i = 0; i <= n - mLen; i++) {
            bool ok = true;
            for (int j = 0; j < mLen; j++) {
                if (!allowed[sub[j], s[i + j]]) {
                    ok = false;
                    break;
                }
            }
            if (ok) {
                return true;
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
 * @param {string} s
 * @param {string} sub
 * @param {character[][]} mappings
 * @return {boolean}
 */
var matchReplacement = function(s, sub, mappings) {
    const allowed = Array.from({ length: 128 }, () => new Uint8Array(128));
    for (let i = 0; i < 128; i++) {
        allowed[i][i] = 1;
    }
    for (let i = 0; i < mappings.length; i++) {
        const u = mappings[i][0].charCodeAt(0);
        const v = mappings[i][1].charCodeAt(0);
        allowed[u][v] = 1;
    }
    const n = s.length;
    const m = sub.length;
    const subCodes = new Uint8Array(m);
    for (let j = 0; j < m; j++) {
        subCodes[j] = sub.charCodeAt(j);
    }
    const sCodes = new Uint8Array(n);
    for (let i = 0; i < n; i++) {
        sCodes[i] = s.charCodeAt(i);
    }
    for (let i = 0; i <= n - m; i++) {
        let ok = true;
        for (let j = 0; j < m; j++) {
            if (!allowed[subCodes[j]][sCodes[i + j]]) {
                ok = false;
                break;
            }
        }
        if (ok) {
            return true;
        }
    }
    return false;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function matchReplacement(s: string, sub: string, mappings: string[][]): boolean {
    const n = s.length;
    const m = sub.length;
    if (m > n) return false;

    const canMatch = Array.from({ length: 128 }, () => new Uint8Array(128));
    for (let i = 0; i < 128; i++) {
        canMatch[i][i] = 1;
    }

    for (const mapping of mappings) {
        canMatch[mapping[0].charCodeAt(0)][mapping[1].charCodeAt(0)] = 1;
    }

    const sCodes = new Uint8Array(n);
    for (let i = 0; i < n; i++) {
        sCodes[i] = s.charCodeAt(i);
    }

    const subCodes = new Uint8Array(m);
    for (let i = 0; i < m; i++) {
        subCodes[i] = sub.charCodeAt(i);
    }

    for (let i = 0; i <= n - m; i++) {
        let matched = true;
        for (let j = 0; j < m; j++) {
            if (canMatch[subCodes[j]][sCodes[i + j]] === 0) {
                matched = false;
                break;
            }
        }
        if (matched) return true;
    }

    return false;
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
     * @param String $sub
     * @param String[][] $mappings
     * @return Boolean
     */
    function matchReplacement($s, $sub, $mappings) {
        $n = strlen($s);
        $m = strlen($sub);
        if ($m > $n) return false;

        $canMatch = array_fill(0, 16384, false);
        for ($i = 0; $i < 128; $i++) {
            $canMatch[($i << 7) | $i] = true;
        }

        foreach ($mappings as $map) {
            $canMatch[(ord($map[0]) << 7) | ord($map[1])] = true;
        }

        $sArr = unpack('C*', $s);
        $subArr = unpack('C*', $sub);

        for ($i = 0; $i <= $n - $m; $i++) {
            $matched = true;
            for ($j = 1; $j <= $m; $j++) {
                if (!$canMatch[($subArr[$j] << 7) | $sArr[$i + $j]]) {
                    $matched = false;
                    break;
                }
            }
            if ($matched) return true;
        }

        return false;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func matchReplacement(_ s: String, _ sub: String, _ mappings: [[Character]]) -> Bool {
        let sBytes = Array(s.utf8)
        let subBytes = Array(sub.utf8)
        let n = sBytes.count
        let m = subBytes.count

        if m > n { return false }

        var canMatch = Array(repeating: Array(repeating: false, count: 128), count: 128)
        for i in 0..<128 {
            canMatch[i][i] = true
        }

        for mapping in mappings {
            if let oldVal = mapping[0].asciiValue, let newVal = mapping[1].asciiValue {
                canMatch[Int(oldVal)][Int(newVal)] = true
            }
        }

        for i in 0...(n - m) {
            var matched = true
            for j in 0..<m {
                if !canMatch[Int(subBytes[j])][Int(sBytes[i + j])] {
                    matched = false
                    break
                }
            }
            if matched {
                return true
            }
        }

        return false
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun matchReplacement(s: String, sub: String, mappings: Array<CharArray>): Boolean {
        val n = s.length
        val m = sub.length
        if (m > n) return false

        val canMatch = Array(128) { BooleanArray(128) }
        for (i in 0 until 128) {
            canMatch[i][i] = true
        }

        for (mapping in mappings) {
            val oldChar = mapping[0].toInt()
            val newChar = mapping[1].toInt()
            canMatch[oldChar][newChar] = true
        }

        for (i in 0..n - m) {
            var matched = true
            for (j in 0 until m) {
                if (!canMatch[sub[j].toInt()][s[i + j].toInt()]) {
                    matched = false
                    break
                }
            }
            if (matched) return true
        }

        return false
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  bool matchReplacement(String s, String sub, List<List<String>> mappings) {
    if (s.contains(sub)) return true;
    int n = s.length;
    int m = sub.length;
    List<bool> canReplace = List.filled(16384, false);
    for (final mapping in mappings) {
      int oldC = mapping[0].codeUnitAt(0);
      int newC = mapping[1].codeUnitAt(0);
      canReplace[oldC * 128 + newC] = true;
    }

    final sCodes = s.codeUnits;
    final subCodes = sub.codeUnits;

    for (int i = 0; i <= n - m; i++) {
      bool matched = true;
      for (int j = 0; j < m; j++) {
        int subC = subCodes[j];
        int sC = sCodes[i + j];
        if (subC != sC && !canReplace[subC * 128 + sC]) {
          matched = false;
          break;
        }
      }
      if (matched) return true;
    }
    return false;
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func matchReplacement(s string, sub string, mappings [][]byte) bool {
    n, m := len(s), len(sub)
    var canReplace [128][128]bool
    for i := 0; i < len(mappings); i++ {
        canReplace[mappings[i][0]][mappings[i][1]] = true
    }

    for i := 0; i <= n-m; i++ {
        matched := true
        for j := 0; j < m; j++ {
            subChar := sub[j]
            sChar := s[i+j]
            if subChar != sChar && !canReplace[subChar][sChar] {
                matched = false
                break
            }
        }
        if matched {
            return true
        }
    }
    return false
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
def match_replacement(s, sub, mappings)
  return true if s.include?(sub)

  n, m = s.length, sub.length
  can_replace = Array.new(128, 0)
  mappings.each do |m_pair|
    can_replace[m_pair[0].ord] |= (1 << m_pair[1].ord)
  end

  s_bytes = s.bytes
  sub_bytes = sub.bytes

  i = 0
  limit = n - m
  while i <= limit
    matched = true
    j = 0
    while j < m
      subc = sub_bytes[j]
      sc = s_bytes[i + j]
      if subc != sc && (can_replace[subc] & (1 << sc)) == 0
        matched = false
        break
      end
      j += 1
    end
    return true if matched
    i += 1
  end
  false
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def matchReplacement(s: String, sub: String, mappings: Array[Array[Char]]): Boolean = {
        if (s.contains(sub)) return true

        val n = s.length
        val m = sub.length
        val canReplace = Array.ofDim[Boolean](128, 128)
        var k = 0
        while (k < mappings.length) {
            canReplace(mappings(k)(0).toInt)(mappings(k)(1).toInt) = true
            k += 1
        }

        var i = 0
        val limit = n - m
        while (i <= limit) {
            var matched = true
            var j = 0
            while (j < m) {
                val subC = sub.charAt(j).toInt
                val sC = s.charAt(i + j).toInt
                if (subC != sC && !canReplace(subC)(sC)) {
                    matched = false
                    j = m
                } else {
                    j += 1
                }
            }
            if (matched) return true
            i += 1
        }
        false
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn match_replacement(s: String, sub: String, mappings: Vec<Vec<char>>) -> bool {
        if s.contains(&sub) {
            return true;
        }
        let s_bytes = s.as_bytes();
        let sub_bytes = sub.as_bytes();
        let n = s_bytes.len();
        let m = sub_bytes.len();
        let mut map = [[false; 128]; 128];
        for pair in mappings {
            map[pair[0] as usize][pair[1] as usize] = true;
        }
        for i in 0..=(n - m) {
            let mut matched = true;
            for j in 0..m {
                let old = sub_bytes[j] as usize;
                let new = s_bytes[i + j] as usize;
                if old != new && !map[old][new] {
                    matched = false;
                    break;
                }
            }
            if matched {
                return true;
            }
        }
        false
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (match-replacement s sub mappings)
  (-> string? string? (listof (listof char?)) boolean?)
  (if (regexp-match? (regexp-quote sub) s)
      #t
      (let* ([n (string-length s)]
             [m (string-length sub)]
             [valid (make-vector 128 0)])
        (for ([pair mappings])
          (let* ([u (char->integer (car pair))]
                 [v (char->integer (cadr pair))]
                 [current (vector-ref valid u)])
            (vector-set! valid u (bitwise-ior current (arithmetic-shift 1 v)))))
        (define (check i)
          (let loop ([j 0])
            (if (= j m)
                #t
                (let* ([old (char->integer (string-ref sub j))]
                       [new (char->integer (string-ref s (+ i j)))]
                       [mask (vector-ref valid old)])
                  (if (or (= old new) (not (= 0 (bitwise-and mask (arithmetic-shift 1 new)))))
                      (loop (+ j 1))
                      #f)))))
        (let loop-i ([i 0])
          (cond
            [(> i (- n m)) #f]
            [(check i) #t]
            [else (loop-i (+ i 1))])))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec match_replacement(S :: unicode:unicode_binary(), Sub :: unicode:unicode_binary(), Mappings :: [[char()]]) -> boolean().
match_replacement(S, Sub, Mappings) ->
  case binary:match(S, Sub) of
    {_, _} -> true;
    nomatch ->
      SList = binary_to_list(S),
      SubList = binary_to_list(Sub),
      Map = lists:foldl(fun([U, V], Acc) ->
        maps:put({U, V}, true, Acc)
      end, #{}, Mappings),
      check_all(SList, SubList, Map, length(SList), length(SubList))
  end.

check_all(S, Sub, Map, N, M) when N >= M ->
  case check_match(S, Sub, Map) of
    true -> true;
    false ->
      [_ | RestS] = S,
      check_all(RestS, Sub, Map, N - 1, M)
  end;
check_all(_, _, _, _, _) -> false.

check_match(_, [], _) -> true;
check_match([SH | ST], [SubH | SubT], Map) ->
  if
    SH =:= SubH -> check_match(ST, SubT, Map);
    true ->
      case maps:is_key({SubH, SH}, Map) of
        true -> check_match(ST, SubT, Map);
        false -> false
      end
  end.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec match_replacement(s :: String.t, sub :: String.t, mappings :: [[char]]) :: boolean
  def match_replacement(s, sub, mappings) do
    if String.contains?(s, sub) do
      true
    else
      s_list = String.to_charlist(s)
      sub_list = String.to_charlist(sub)
      mapping_set = MapSet.new(Enum.map(mappings, fn [u, v] -> {u, v} end))
      check_substrings(s_list, sub_list, mapping_set, length(s_list), length(sub_list))
    end
  end

  defp check_substrings(s, sub, mapping_set, n, m) when n >= m do
    if check_match(s, sub, mapping_set) do
      true
    else
      [_ | rest] = s
      check_substrings(rest, sub, mapping_set, n - 1, m)
    end
  end
  defp check_substrings(_, _, _, _, _), do: false

  defp check_match(_, [], _), do: true
  defp check_match([sh | st], [subh | subt], mapping_set) do
    if sh == subh or MapSet.member?(mapping_set, {subh, sh}) do
      check_match(st, subt, mapping_set)
    else
      false
    end
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(N * M + K) where N is the length of s, M is the length of sub, and K is the number of mappings. Initializing the lookup table takes O(K + alphabet_size) time, and in the worst case we examine at most (N - M + 1) substrings of length M, with early-stopping making average performance significantly faster.
- **Space Complexity:** O(alphabet_size^2 + M) auxiliary space, which is O(1) with respect to the input lengths when using a fixed 128x128 ASCII lookup table.
