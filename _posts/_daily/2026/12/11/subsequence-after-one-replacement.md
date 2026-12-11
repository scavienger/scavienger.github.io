---
layout: post
title: "Subsequence After One Replacement"
date: 2026-12-11 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["Two Pointers", "String"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/subsequence-after-one-replacement/
ai_solutions:
  - solutions:
      cpp: '// Generation failed for C++

        // Reason: Parsing failed'
      java: '// Generation failed for Java

        // Reason: Parsing failed'
      python: '// Generation failed for Python

        // Reason: Parsing failed'
      python3: '// Generation failed for Python3

        // Reason: Parsing failed'
      c: '// Generation failed for C

        // Reason: Parsing failed'
      csharp: "public class Solution {\n    public bool CanMakeSubsequence(string s,\
        \ string t) {\n        int n = s.Length;\n        int m = t.Length;\n      \
        \  if (n > m) return false;\n\n        int[] left = new int[n];\n        int\
        \ p = 0;\n        for (int i = 0; i < n; i++) {\n            while (p < m &&\
        \ t[p] != s[i]) {\n                p++;\n            }\n            left[i]\
        \ = p < m ? p : m;\n            if (p < m) p++;\n        }\n\n        if (left[n\
        \ - 1] < m) return true;\n\n        int[] right = new int[n];\n        p = m\
        \ - 1;\n        for (int i = n - 1; i >= 0; i--) {\n            while (p >=\
        \ 0 && t[p] != s[i]) {\n                p--;\n            }\n            right[i]\
        \ = p >= 0 ? p : -1;\n            if (p >= 0) p--;\n        }\n\n        for\
        \ (int i = 0; i < n; i++) {\n            int l = (i == 0) ? -1 : left[i - 1];\n\
        \            int r = (i == n - 1) ? m : right[i + 1];\n            if (l < m\
        \ && r >= 0 && l + 1 < r) {\n                return true;\n            }\n \
        \       }\n\n        return false;\n    }\n}"
      javascript: "/**\n * @param {string} s\n * @param {string} t\n * @return {boolean}\n\
        \ */\nvar canMakeSubsequence = function(s, t) {\n    const n = s.length;\n \
        \   const m = t.length;\n    if (n > m) return false;\n\n    const left = new\
        \ Int32Array(n);\n    let p = 0;\n    for (let i = 0; i < n; i++) {\n      \
        \  while (p < m && t.charCodeAt(p) !== s.charCodeAt(i)) {\n            p++;\n\
        \        }\n        left[i] = p < m ? p : m;\n        if (p < m) p++;\n    }\n\
        \n    if (left[n - 1] < m) return true;\n\n    const right = new Int32Array(n);\n\
        \    p = m - 1;\n    for (let i = n - 1; i >= 0; i--) {\n        while (p >=\
        \ 0 && t.charCodeAt(p) !== s.charCodeAt(i)) {\n            p--;\n        }\n\
        \        right[i] = p >= 0 ? p : -1;\n        if (p >= 0) p--;\n    }\n\n  \
        \  for (let i = 0; i < n; i++) {\n        const l = i === 0 ? -1 : left[i -\
        \ 1];\n        const r = i === n - 1 ? m : right[i + 1];\n        if (l < m\
        \ && r >= 0 && l + 1 < r) {\n            return true;\n        }\n    }\n\n\
        \    return false;\n};"
      typescript: "function canMakeSubsequence(s: string, t: string): boolean {\n  \
        \  const n = s.length;\n    const m = t.length;\n    if (n > m) return false;\n\
        \n    const left = new Int32Array(n);\n    let p = 0;\n    for (let i = 0; i\
        \ < n; i++) {\n        while (p < m && t.charCodeAt(p) !== s.charCodeAt(i))\
        \ {\n            p++;\n        }\n        left[i] = p < m ? p : m;\n       \
        \ if (p < m) p++;\n    }\n\n    if (left[n - 1] < m) return true;\n\n    const\
        \ right = new Int32Array(n);\n    p = m - 1;\n    for (let i = n - 1; i >= 0;\
        \ i--) {\n        while (p >= 0 && t.charCodeAt(p) !== s.charCodeAt(i)) {\n\
        \            p--;\n        }\n        right[i] = p >= 0 ? p : -1;\n        if\
        \ (p >= 0) p--;\n    }\n\n    for (let i = 0; i < n; i++) {\n        const l\
        \ = i === 0 ? -1 : left[i - 1];\n        const r = i === n - 1 ? m : right[i\
        \ + 1];\n        if (l < m && r >= 0 && l + 1 < r) {\n            return true;\n\
        \        }\n    }\n\n    return false;\n};"
      php: "class Solution {\n\n    /**\n     * @param String $s\n     * @param String\
        \ $t\n     * @return Boolean\n     */\n    function canMakeSubsequence($s, $t)\
        \ {\n        $n = strlen($s);\n        $m = strlen($t);\n        if ($n > $m)\
        \ return false;\n\n        $left = array_fill(0, $n, 0);\n        $p = 0;\n\
        \        for ($i = 0; $i < $n; $i++) {\n            while ($p < $m && $t[$p]\
        \ !== $s[$i]) {\n                $p++;\n            }\n            $left[$i]\
        \ = $p < $m ? $p : $m;\n            if ($p < $m) $p++;\n        }\n\n      \
        \  if ($left[$n - 1] < $m) return true;\n\n        $right = array_fill(0, $n,\
        \ 0);\n        $p = $m - 1;\n        for ($i = $n - 1; $i >= 0; $i--) {\n  \
        \          while ($p >= 0 && $t[$p] !== $s[$i]) {\n                $p--;\n \
        \           }\n            $right[$i] = $p >= 0 ? $p : -1;\n            if ($p\
        \ >= 0) $p--;\n        }\n\n        for ($i = 0; $i < $n; $i++) {\n        \
        \    $l = ($i === 0) ? -1 : $left[$i - 1];\n            $r = ($i === $n - 1)\
        \ ? $m : $right[$i + 1];\n            if ($l < $m && $r >= 0 && $l + 1 < $r)\
        \ {\n                return true;\n            }\n        }\n\n        return\
        \ false;\n    }\n}"
      swift: "class Solution {\n    func canMakeSubsequence(_ s: String, _ t: String)\
        \ -> Bool {\n        let sArr = Array(s.utf8)\n        let tArr = Array(t.utf8)\n\
        \        let n = sArr.count\n        let m = tArr.count\n        if n > m {\
        \ return false }\n\n        var left = [Int](repeating: 0, count: n)\n     \
        \   var p = 0\n        for i in 0..<n {\n            while p < m && tArr[p]\
        \ != sArr[i] {\n                p += 1\n            }\n            left[i] =\
        \ p < m ? p : m\n            if p < m { p += 1 }\n        }\n\n        if left[n\
        \ - 1] < m { return true }\n\n        var right = [Int](repeating: 0, count:\
        \ n)\n        p = m - 1\n        for i in stride(from: n - 1, through: 0, by:\
        \ -1) {\n            while p >= 0 && tArr[p] != sArr[i] {\n                p\
        \ -= 1\n            }\n            right[i] = p >= 0 ? p : -1\n            if\
        \ p >= 0 { p -= 1 }\n        }\n\n        for i in 0..<n {\n            let\
        \ l = (i == 0) ? -1 : left[i - 1]\n            let r = (i == n - 1) ? m : right[i\
        \ + 1]\n            if l < m && r >= 0 && l + 1 < r {\n                return\
        \ true\n            }\n        }\n\n        return false\n    }\n}"
      kotlin: "class Solution {\n    fun canMakeSubsequence(s: String, t: String): Boolean\
        \ {\n        val n = s.length\n        val m = t.length\n        if (n > m)\
        \ return false\n\n        val left = IntArray(n) { m }\n        var p = 0\n\
        \        for (i in 0 until n) {\n            while (p < m && t[p] != s[i]) {\n\
        \                p++\n            }\n            if (p < m) {\n            \
        \    left[i] = p\n                p++\n            } else {\n              \
        \  break\n            }\n        }\n\n        if (left[n - 1] < m) return true\n\
        \n        val right = IntArray(n) { -1 }\n        p = m - 1\n        for (i\
        \ in n - 1 downTo 0) {\n            while (p >= 0 && t[p] != s[i]) {\n     \
        \           p--\n            }\n            if (p >= 0) {\n                right[i]\
        \ = p\n                p--\n            } else {\n                break\n  \
        \          }\n        }\n\n        for (i in 0 until n) {\n            val l\
        \ = if (i == 0) -1 else left[i - 1]\n            val r = if (i == n - 1) m else\
        \ right[i + 1]\n            if (l != m && r != -1 && l + 1 < r) {\n        \
        \        return true\n            }\n        }\n\n        return false\n   \
        \ }\n}"
      dart: "class Solution {\n  bool canMakeSubsequence(String s, String t) {\n   \
        \ int n = s.length;\n    int m = t.length;\n    if (n > m) return false;\n\n\
        \    List<int> left = List.filled(n, m);\n    int p = 0;\n    for (int i = 0;\
        \ i < n; i++) {\n      while (p < m && t.codeUnitAt(p) != s.codeUnitAt(i)) {\n\
        \        p++;\n      }\n      if (p < m) {\n        left[i] = p;\n        p++;\n\
        \      } else {\n        break;\n      }\n    }\n\n    if (left[n - 1] < m)\
        \ return true;\n\n    List<int> right = List.filled(n, -1);\n    p = m - 1;\n\
        \    for (int i = n - 1; i >= 0; i--) {\n      while (p >= 0 && t.codeUnitAt(p)\
        \ != s.codeUnitAt(i)) {\n        p--;\n      }\n      if (p >= 0) {\n      \
        \  right[i] = p;\n        p--;\n      } else {\n        break;\n      }\n  \
        \  }\n\n    for (int i = 0; i < n; i++) {\n      int l = (i == 0) ? -1 : left[i\
        \ - 1];\n      int r = (i == n - 1) ? m : right[i + 1];\n      if (l != m &&\
        \ r != -1 && l + 1 < r) {\n        return true;\n      }\n    }\n\n    return\
        \ false;\n  }\n}"
      go: "func canMakeSubsequence(s string, t string) bool {\n    n := len(s)\n   \
        \ m := len(t)\n    if n > m {\n        return false\n    }\n\n    left := make([]int,\
        \ n)\n    for i := range left {\n        left[i] = m\n    }\n    p := 0\n  \
        \  for i := 0; i < n; i++ {\n        for p < m && t[p] != s[i] {\n         \
        \   p++\n        }\n        if p < m {\n            left[i] = p\n          \
        \  p++\n        } else {\n            break\n        }\n    }\n\n    if left[n-1]\
        \ < m {\n        return true\n    }\n\n    right := make([]int, n)\n    for\
        \ i := range right {\n        right[i] = -1\n    }\n    p = m - 1\n    for i\
        \ := n - 1; i >= 0; i-- {\n        for p >= 0 && t[p] != s[i] {\n          \
        \  p--\n        }\n        if p >= 0 {\n            right[i] = p\n         \
        \   p--\n        } else {\n            break\n        }\n    }\n\n    for i\
        \ := 0; i < n; i++ {\n        l := -1\n        if i > 0 {\n            l = left[i-1]\n\
        \        }\n        r := m\n        if i < n-1 {\n            r = right[i+1]\n\
        \        }\n        if l != m && r != -1 && l+1 < r {\n            return true\n\
        \        }\n    }\n\n    return false\n}"
      ruby: "# @param {String} s\n# @param {String} t\n# @return {Boolean}\ndef can_make_subsequence(s,\
        \ t)\n    n = s.length\n    m = t.length\n    return false if n > m\n\n    left\
        \ = Array.new(n, m)\n    p = 0\n    (0...n).each do |i|\n        while p < m\
        \ && t[p] != s[i]\n            p += 1\n        end\n        if p < m\n     \
        \       left[i] = p\n            p += 1\n        else\n            break\n \
        \       end\n    end\n\n    return true if left[n - 1] < m\n\n    right = Array.new(n,\
        \ -1)\n    p = m - 1\n    (n - 1).downto(0) do |i|\n        while p >= 0 &&\
        \ t[p] != s[i]\n            p -= 1\n        end\n        if p >= 0\n       \
        \     right[i] = p\n            p -= 1\n        else\n            break\n  \
        \      end\n    end\n\n    (0...n).each do |i|\n        l = (i == 0) ? -1 :\
        \ left[i - 1]\n        r = (i == n - 1) ? m : right[i + 1]\n        if l !=\
        \ m && r != -1 && l + 1 < r\n            return true\n        end\n    end\n\
        \n    false\nend"
      scala: "object Solution {\n    def canMakeSubsequence(s: String, t: String): Boolean\
        \ = {\n        val n = s.length\n        val m = t.length\n        if (n > m)\
        \ return false\n\n        val left = Array.fill(n)(m)\n        var p = 0\n \
        \       var i = 0\n        while (i < n && p < m) {\n            while (p <\
        \ m && t(p) != s(i)) {\n                p += 1\n            }\n            if\
        \ (p < m) {\n                left(i) = p\n                p += 1\n         \
        \       i += 1\n            }\n        }\n\n        if (left(n - 1) < m) return\
        \ true\n\n        val right = Array.fill(n)(-1)\n        p = m - 1\n       \
        \ i = n - 1\n        while (i >= 0 && p >= 0) {\n            while (p >= 0 &&\
        \ t(p) != s(i)) {\n                p -= 1\n            }\n            if (p\
        \ >= 0) {\n                right(i) = p\n                p -= 1\n          \
        \      i -= 1\n            }\n        }\n\n        i = 0\n        while (i <\
        \ n) {\n            val l = if (i == 0) -1 else left(i - 1)\n            val\
        \ r = if (i == n - 1) m else right(i + 1)\n            if (l != m && r != -1\
        \ && l + 1 < r) {\n                return true\n            }\n            i\
        \ += 1\n        }\n\n        false\n    }\n}"
      rust: "impl Solution {\n    pub fn can_make_subsequence(s: String, t: String)\
        \ -> bool {\n        let s_bytes = s.as_bytes();\n        let t_bytes = t.as_bytes();\n\
        \        let n = s_bytes.len();\n        let m = t_bytes.len();\n\n        if\
        \ n > m {\n            return false;\n        }\n\n        let mut l = vec![-1i32;\
        \ n];\n        let mut j = 0;\n        for i in 0..n {\n            while j\
        \ < m && s_bytes[i] != t_bytes[j] {\n                j += 1;\n            }\n\
        \            if j < m {\n                l[i] = j as i32;\n                j\
        \ += 1;\n            } else {\n                break;\n            }\n     \
        \   }\n\n        if l[n - 1] != -1 {\n            return true;\n        }\n\n\
        \        let mut r = vec![-1i32; n];\n        let mut j = m as i32 - 1;\n  \
        \      for i in (0..n).rev() {\n            while j >= 0 && s_bytes[i] != t_bytes[j\
        \ as usize] {\n                j -= 1;\n            }\n            if j >= 0\
        \ {\n                r[i] = j;\n                j -= 1;\n            } else\
        \ {\n                break;\n            }\n        }\n\n        for k in 0..n\
        \ {\n            let left = if k == 0 { -1 } else { l[k - 1] };\n          \
        \  let right = if k == n - 1 { m as i32 } else { r[k + 1] };\n\n           \
        \ if (k == 0 || left != -1) && (k == n - 1 || right != -1) {\n             \
        \   if right - left > 1 {\n                    return true;\n              \
        \  }\n            }\n        }\n\n        false\n    }\n}"
      racket: "(define/contract (can-make-subsequence s t)\n  (-> string? string? boolean?)\n\
        \  (let ([n (string-length s)]\n        [m (string-length t)])\n    (if (> n\
        \ m)\n        #f\n        (let* ([l (let loop-i ([i 0] [j 0] [acc (make-vector\
        \ n -1)])\n                    (if (< i n)\n                        (let loop-j\
        \ ([curr-j j])\n                          (if (< curr-j m)\n               \
        \               (if (char=? (string-ref s i) (string-ref t curr-j))\n      \
        \                            (begin\n                                    (vector-set!\
        \ acc i curr-j)\n                                    (loop-i (+ i 1) (+ curr-j\
        \ 1) acc))\n                                  (loop-j (+ curr-j 1)))\n     \
        \                         acc))\n                        acc))])\n         \
        \ (if (not (= (vector-ref l (- n 1)) -1))\n              #t\n              (let*\
        \ ([r (let loop-i ([i (- n 1)] [j (- m 1)] [acc (make-vector n -1)])\n     \
        \                     (if (>= i 0)\n                              (let loop-j\
        \ ([curr-j j])\n                                (if (>= curr-j 0)\n        \
        \                            (if (char=? (string-ref s i) (string-ref t curr-j))\n\
        \                                        (begin\n                          \
        \                (vector-set! acc i curr-j)\n                              \
        \            (loop-i (- i 1) (- curr-j 1) acc))\n                          \
        \              (loop-j (- curr-j 1)))\n                                    acc))\n\
        \                              acc))])\n                (for/or ([k (in-range\
        \ n)])\n                  (let ([left (if (= k 0) -1 (vector-ref l (- k 1)))]\n\
        \                        [right (if (= k (- n 1)) m (vector-ref r (+ k 1)))])\n\
        \                    (and (or (= k 0) (not (= left -1)))\n                 \
        \        (or (= k (- n 1)) (not (= right -1)))\n                         (>\
        \ (- right left) 1))))))))))"
      erlang: "-spec can_make_subsequence(S :: unicode:unicode_binary(), T :: unicode:unicode_binary())\
        \ -> boolean().\ncan_make_subsequence(S_bin, T_bin) ->\n    S_list = binary_to_list(S_bin),\n\
        \    T_list = binary_to_list(T_bin),\n    N = length(S_list),\n    M = length(T_list),\n\
        \    if\n        N > M -> false;\n        true ->\n            S = list_to_tuple(S_list),\n\
        \            T = list_to_tuple(T_list),\n            L = fill_l(S, T, N, M,\
        \ 1, 1, []),\n            case element(N, L) of\n                -1 ->\n   \
        \                 R = fill_r(S, T, N, M, N, M, []),\n                    check_k(L,\
        \ R, N, M, 1);\n                _ -> true\n            end\n    end.\n\nfill_l(S,\
        \ T, N, M, I, J, Acc) when I =< N ->\n    case find_j_l(element(I, S), T, M,\
        \ J) of\n        not_found ->\n            list_to_tuple(lists:reverse(Acc)\
        \ ++ lists:duplicate(N - I + 1, -1));\n        NextJ ->\n            fill_l(S,\
        \ T, N, M, I + 1, NextJ + 1, [NextJ | Acc])\n    end;\nfill_l(_, _, _, _, _,\
        \ _, Acc) ->\n    list_to_tuple(lists:reverse(Acc)).\n\nfind_j_l(Char, T, M,\
        \ J) when J > M -> not_found;\nfind_j_l(Char, T, M, J) ->\n    case element(J,\
        \ T) of\n        Char -> J;\n        _ -> find_j_l(Char, T, M, J + 1)\n    end.\n\
        \nfill_r(S, T, N, M, I, J, Acc) when I >= 1 ->\n    case find_j_r(element(I,\
        \ S), T, J) of\n        not_found ->\n            list_to_tuple(lists:duplicate(I,\
        \ -1) ++ Acc);\n        NextJ ->\n            fill_r(S, T, N, M, I - 1, NextJ\
        \ - 1, [NextJ | Acc])\n    end;\nfill_r(_, _, _, _, _, _, Acc) ->\n    list_to_tuple(Acc).\n\
        \nfind_j_r(_Char, _T, J) when J < 1 -> not_found;\nfind_j_r(Char, T, J) ->\n\
        \    case element(J, T) of\n        Char -> J;\n        _ -> find_j_r(Char,\
        \ T, J - 1)\n    end.\n\ncheck_k(L, R, N, M, K) when K =< N ->\n    Left = if\
        \ K == 1 -> 0; true -> element(K - 1, L) end,\n    Right = if K == N -> M +\
        \ 1; true -> element(K + 1, R) end,\n    case (K == 1 orelse Left /= -1) andalso\
        \ (K == N orelse Right /= -1) andalso (Right - Left > 1) of\n        true ->\
        \ true;\n        false -> check_k(L, R, N, M, K + 1)\n    end;\ncheck_k(_, _,\
        \ _, _, _) -> false."
      elixir: "defmodule Solution do\n  @spec can_make_subsequence(s :: String.t, t\
        \ :: String.t) :: boolean\n  def can_make_subsequence(s, t) do\n    n = String.length(s)\n\
        \    m = String.length(t)\n    if n > m do\n      false\n    else\n      s_chars\
        \ = String.to_charlist(s) |> List.to_tuple()\n      t_chars = String.to_charlist(t)\
        \ |> List.to_tuple()\n\n      l = fill_l(s_chars, t_chars, n, m, 0, 0, [])\n\
        \      if elem(l, n - 1) != -1 do\n        true\n      else\n        r = fill_r(s_chars,\
        \ t_chars, n, m, n - 1, m - 1, [])\n        check_k(l, r, n, m, 0)\n      end\n\
        \    end\n  end\n\n  defp fill_l(s_chars, t_chars, n, m, i, j, acc) when i <\
        \ n do\n    next_j = find_j_l(elem(s_chars, i), t_chars, m, j)\n    if next_j\
        \ == -1 do\n      List.duplicate(-1, n - i) |> Enum.reverse() |> Enum.concat(acc)\
        \ |> Enum.reverse() |> List.to_tuple()\n    else\n      fill_l(s_chars, t_chars,\
        \ n, m, i + 1, next_j + 1, [next_j | acc])\n    end\n  end\n  defp fill_l(_,\
        \ _, _, _, _, _, acc), do: Enum.reverse(acc) |> List.to_tuple()\n\n  defp find_j_l(_char,\
        \ _t_chars, m, j) when j >= m, do: -1\n  defp find_j_l(char, t_chars, m, j)\
        \ do\n    if elem(t_chars, j) == char, do: j, else: find_j_l(char, t_chars,\
        \ m, j + 1)\n  end\n\n  defp fill_r(s_chars, t_chars, n, m, i, j, acc) when\
        \ i >= 0 do\n    next_j = find_j_r(elem(s_chars, i), t_chars, j)\n    if next_j\
        \ == -1 do\n      List.duplicate(-1, i + 1) |> Enum.concat(acc) |> List.to_tuple()\n\
        \    else\n      fill_r(s_chars, t_chars, n, m, i - 1, next_j - 1, [next_j |\
        \ acc])\n    end\n  end\n  defp fill_r(_, _, _, _, _, _, acc), do: List.to_tuple(acc)\n\
        \n  defp find_j_r(_char, _t_chars, j) when j < 0, do: -1\n  defp find_j_r(char,\
        \ t_chars, j) do\n    if elem(t_chars, j) == char, do: j, else: find_j_r(char,\
        \ t_chars, j - 1)\n  end\n\n  defp check_k(l, r, n, m, k) when k < n do\n  \
        \  left = if k == 0, do: -1, else: elem(l, k - 1)\n    right = if k == n - 1,\
        \ do: m, else: elem(r, k + 1)\n    if (k == 0 or left != -1) and (k == n - 1\
        \ or right != -1) and (right - left > 1) do\n      true\n    else\n      check_k(l,\
        \ r, n, m, k + 1)\n    end\n  end\n  defp check_k(_l, _r, _n, _m, _k), do: false\n\
        end"
    approach: 'To determine if string s can become a subsequence of string t with at
      most one character replacement, we can precompute the earliest match positions
      for prefixes of s and the latest match positions for suffixes of s in t. First,
      if the length of s exceeds the length of t, it is impossible, so we immediately
      return false. If s is already a subsequence of t, no replacements are needed,
      and we can return true.


      Otherwise, we test whether replacing the character at index i in s allows the
      entire string to be matched in t. For a fixed index i, the prefix s[0..i-1] must
      match greedily from the left ending at some earliest index L[i-1], and the suffix
      s[i+1..n-1] must match greedily from the right starting at some latest index R[i+1].
      Because s[i] can be replaced by any character, it can match any character in t
      that lies strictly between L[i-1] and R[i+1]. Therefore, if L[i-1] + 1 < R[i+1]
      for any index i, there is at least one unused position in t for the replacement
      character, making s a valid subsequence.'
    time_complexity: O(n + m) where n is the length of s and m is the length of t. Computing
      the greedy prefix and suffix match positions requires a single pass over t from
      left to right and right to left, respectively, followed by an O(n) check across
      all indices of s.
    space_complexity: O(n) where n is the length of s. Arrays of size n are maintained
      to store the earliest and latest matching positions for the prefix and suffix
      of s.
    elapsed_time: 451.2351882457733
    model: gemini-3-flash-preview
    generated_at: '2026-12-11 13:09:07 '
---

## Problem #3983: Subsequence After One Replacement

**Difficulty:** Medium

**Topics:** Two Pointers, String

## Problem Description

<p>You are given two strings <code>s</code> and <code>t</code> consisting of lowercase English letters.</p>

<p>You may choose <strong>at most</strong> one index in <code>s</code> and replace the character at that index with any lowercase English letter.</p>

<p>Return <code>true</code> if it is possible to make <code>s</code> a <span data-keyword="subsequence-string">subsequence</span> of <code>t</code>; otherwise, return <code>false</code>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = &quot;cat&quot;, t = &quot;chat&quot;</span></p>

<p><strong>Output:</strong> <span class="example-io">true</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li>Replace <code>s[1]</code> from <code>&#39;a&#39;</code> to <code>&#39;h&#39;</code>. The resulting string is <code>&quot;cht&quot;</code>.</li>
	<li><code>&quot;cht&quot;</code> is a subsequence of <code>&quot;chat&quot;</code> because we can match <code>&#39;c&#39;</code>, <code>&#39;h&#39;</code>, and <code>&#39;t&#39;</code> in order.</li>
</ul>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = &quot;plane&quot;, t = &quot;apple&quot;</span></p>

<p><strong>Output:</strong> <span class="example-io">false</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li>The characters <code>&#39;p&#39;</code>, <code>&#39;l&#39;</code>, and <code>&#39;e&#39;</code> can be matched in <code>t</code>, but the remaining characters cannot be matched while preserving the required order.</li>
	<li>Even after replacing any one character in <code>s</code>, it is impossible to make <code>s</code> a subsequence of <code>t</code>.</li>
</ul>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length, t.length &lt;= 10<sup>5</sup></code></li>
	<li><code>s</code> and <code>t</code> consist only of lowercase English letters.</li>
</ul>


## Hints

1. If `s.length > t.length`, the answer is `false`.

2. First check whether `s` is already a subsequence of `t`.

3. For each index `i` in `s`, compute the earliest position in `t` after matching `s[0..i-1]`, and the latest position in `t` before matching `s[i+1..s.length - 1]`.

4. Try each index `i` of `s` as the character to replace. The characters before `i` and after `i` must still be matchable in order inside `t`, with at least one unused position between them for the replaced character.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

To determine if string s can become a subsequence of string t with at most one character replacement, we can precompute the earliest match positions for prefixes of s and the latest match positions for suffixes of s in t. First, if the length of s exceeds the length of t, it is impossible, so we immediately return false. If s is already a subsequence of t, no replacements are needed, and we can return true.

Otherwise, we test whether replacing the character at index i in s allows the entire string to be matched in t. For a fixed index i, the prefix s[0..i-1] must match greedily from the left ending at some earliest index L[i-1], and the suffix s[i+1..n-1] must match greedily from the right starting at some latest index R[i+1]. Because s[i] can be replaced by any character, it can match any character in t that lies strictly between L[i-1] and R[i+1]. Therefore, if L[i-1] + 1 < R[i+1] for any index i, there is at least one unused position in t for the replacement character, making s a valid subsequence.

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
// Generation failed for C++
// Reason: Parsing failed
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
// Generation failed for Java
// Reason: Parsing failed
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
// Generation failed for Python
// Reason: Parsing failed
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
// Generation failed for Python3
// Reason: Parsing failed
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
// Generation failed for C
// Reason: Parsing failed
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public bool CanMakeSubsequence(string s, string t) {
        int n = s.Length;
        int m = t.Length;
        if (n > m) return false;

        int[] left = new int[n];
        int p = 0;
        for (int i = 0; i < n; i++) {
            while (p < m && t[p] != s[i]) {
                p++;
            }
            left[i] = p < m ? p : m;
            if (p < m) p++;
        }

        if (left[n - 1] < m) return true;

        int[] right = new int[n];
        p = m - 1;
        for (int i = n - 1; i >= 0; i--) {
            while (p >= 0 && t[p] != s[i]) {
                p--;
            }
            right[i] = p >= 0 ? p : -1;
            if (p >= 0) p--;
        }

        for (int i = 0; i < n; i++) {
            int l = (i == 0) ? -1 : left[i - 1];
            int r = (i == n - 1) ? m : right[i + 1];
            if (l < m && r >= 0 && l + 1 < r) {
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
 * @param {string} t
 * @return {boolean}
 */
var canMakeSubsequence = function(s, t) {
    const n = s.length;
    const m = t.length;
    if (n > m) return false;

    const left = new Int32Array(n);
    let p = 0;
    for (let i = 0; i < n; i++) {
        while (p < m && t.charCodeAt(p) !== s.charCodeAt(i)) {
            p++;
        }
        left[i] = p < m ? p : m;
        if (p < m) p++;
    }

    if (left[n - 1] < m) return true;

    const right = new Int32Array(n);
    p = m - 1;
    for (let i = n - 1; i >= 0; i--) {
        while (p >= 0 && t.charCodeAt(p) !== s.charCodeAt(i)) {
            p--;
        }
        right[i] = p >= 0 ? p : -1;
        if (p >= 0) p--;
    }

    for (let i = 0; i < n; i++) {
        const l = i === 0 ? -1 : left[i - 1];
        const r = i === n - 1 ? m : right[i + 1];
        if (l < m && r >= 0 && l + 1 < r) {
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
function canMakeSubsequence(s: string, t: string): boolean {
    const n = s.length;
    const m = t.length;
    if (n > m) return false;

    const left = new Int32Array(n);
    let p = 0;
    for (let i = 0; i < n; i++) {
        while (p < m && t.charCodeAt(p) !== s.charCodeAt(i)) {
            p++;
        }
        left[i] = p < m ? p : m;
        if (p < m) p++;
    }

    if (left[n - 1] < m) return true;

    const right = new Int32Array(n);
    p = m - 1;
    for (let i = n - 1; i >= 0; i--) {
        while (p >= 0 && t.charCodeAt(p) !== s.charCodeAt(i)) {
            p--;
        }
        right[i] = p >= 0 ? p : -1;
        if (p >= 0) p--;
    }

    for (let i = 0; i < n; i++) {
        const l = i === 0 ? -1 : left[i - 1];
        const r = i === n - 1 ? m : right[i + 1];
        if (l < m && r >= 0 && l + 1 < r) {
            return true;
        }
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
     * @param String $t
     * @return Boolean
     */
    function canMakeSubsequence($s, $t) {
        $n = strlen($s);
        $m = strlen($t);
        if ($n > $m) return false;

        $left = array_fill(0, $n, 0);
        $p = 0;
        for ($i = 0; $i < $n; $i++) {
            while ($p < $m && $t[$p] !== $s[$i]) {
                $p++;
            }
            $left[$i] = $p < $m ? $p : $m;
            if ($p < $m) $p++;
        }

        if ($left[$n - 1] < $m) return true;

        $right = array_fill(0, $n, 0);
        $p = $m - 1;
        for ($i = $n - 1; $i >= 0; $i--) {
            while ($p >= 0 && $t[$p] !== $s[$i]) {
                $p--;
            }
            $right[$i] = $p >= 0 ? $p : -1;
            if ($p >= 0) $p--;
        }

        for ($i = 0; $i < $n; $i++) {
            $l = ($i === 0) ? -1 : $left[$i - 1];
            $r = ($i === $n - 1) ? $m : $right[$i + 1];
            if ($l < $m && $r >= 0 && $l + 1 < $r) {
                return true;
            }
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
    func canMakeSubsequence(_ s: String, _ t: String) -> Bool {
        let sArr = Array(s.utf8)
        let tArr = Array(t.utf8)
        let n = sArr.count
        let m = tArr.count
        if n > m { return false }

        var left = [Int](repeating: 0, count: n)
        var p = 0
        for i in 0..<n {
            while p < m && tArr[p] != sArr[i] {
                p += 1
            }
            left[i] = p < m ? p : m
            if p < m { p += 1 }
        }

        if left[n - 1] < m { return true }

        var right = [Int](repeating: 0, count: n)
        p = m - 1
        for i in stride(from: n - 1, through: 0, by: -1) {
            while p >= 0 && tArr[p] != sArr[i] {
                p -= 1
            }
            right[i] = p >= 0 ? p : -1
            if p >= 0 { p -= 1 }
        }

        for i in 0..<n {
            let l = (i == 0) ? -1 : left[i - 1]
            let r = (i == n - 1) ? m : right[i + 1]
            if l < m && r >= 0 && l + 1 < r {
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
    fun canMakeSubsequence(s: String, t: String): Boolean {
        val n = s.length
        val m = t.length
        if (n > m) return false

        val left = IntArray(n) { m }
        var p = 0
        for (i in 0 until n) {
            while (p < m && t[p] != s[i]) {
                p++
            }
            if (p < m) {
                left[i] = p
                p++
            } else {
                break
            }
        }

        if (left[n - 1] < m) return true

        val right = IntArray(n) { -1 }
        p = m - 1
        for (i in n - 1 downTo 0) {
            while (p >= 0 && t[p] != s[i]) {
                p--
            }
            if (p >= 0) {
                right[i] = p
                p--
            } else {
                break
            }
        }

        for (i in 0 until n) {
            val l = if (i == 0) -1 else left[i - 1]
            val r = if (i == n - 1) m else right[i + 1]
            if (l != m && r != -1 && l + 1 < r) {
                return true
            }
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
  bool canMakeSubsequence(String s, String t) {
    int n = s.length;
    int m = t.length;
    if (n > m) return false;

    List<int> left = List.filled(n, m);
    int p = 0;
    for (int i = 0; i < n; i++) {
      while (p < m && t.codeUnitAt(p) != s.codeUnitAt(i)) {
        p++;
      }
      if (p < m) {
        left[i] = p;
        p++;
      } else {
        break;
      }
    }

    if (left[n - 1] < m) return true;

    List<int> right = List.filled(n, -1);
    p = m - 1;
    for (int i = n - 1; i >= 0; i--) {
      while (p >= 0 && t.codeUnitAt(p) != s.codeUnitAt(i)) {
        p--;
      }
      if (p >= 0) {
        right[i] = p;
        p--;
      } else {
        break;
      }
    }

    for (int i = 0; i < n; i++) {
      int l = (i == 0) ? -1 : left[i - 1];
      int r = (i == n - 1) ? m : right[i + 1];
      if (l != m && r != -1 && l + 1 < r) {
        return true;
      }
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
func canMakeSubsequence(s string, t string) bool {
    n := len(s)
    m := len(t)
    if n > m {
        return false
    }

    left := make([]int, n)
    for i := range left {
        left[i] = m
    }
    p := 0
    for i := 0; i < n; i++ {
        for p < m && t[p] != s[i] {
            p++
        }
        if p < m {
            left[i] = p
            p++
        } else {
            break
        }
    }

    if left[n-1] < m {
        return true
    }

    right := make([]int, n)
    for i := range right {
        right[i] = -1
    }
    p = m - 1
    for i := n - 1; i >= 0; i-- {
        for p >= 0 && t[p] != s[i] {
            p--
        }
        if p >= 0 {
            right[i] = p
            p--
        } else {
            break
        }
    }

    for i := 0; i < n; i++ {
        l := -1
        if i > 0 {
            l = left[i-1]
        }
        r := m
        if i < n-1 {
            r = right[i+1]
        }
        if l != m && r != -1 && l+1 < r {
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
# @param {String} s
# @param {String} t
# @return {Boolean}
def can_make_subsequence(s, t)
    n = s.length
    m = t.length
    return false if n > m

    left = Array.new(n, m)
    p = 0
    (0...n).each do |i|
        while p < m && t[p] != s[i]
            p += 1
        end
        if p < m
            left[i] = p
            p += 1
        else
            break
        end
    end

    return true if left[n - 1] < m

    right = Array.new(n, -1)
    p = m - 1
    (n - 1).downto(0) do |i|
        while p >= 0 && t[p] != s[i]
            p -= 1
        end
        if p >= 0
            right[i] = p
            p -= 1
        else
            break
        end
    end

    (0...n).each do |i|
        l = (i == 0) ? -1 : left[i - 1]
        r = (i == n - 1) ? m : right[i + 1]
        if l != m && r != -1 && l + 1 < r
            return true
        end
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
    def canMakeSubsequence(s: String, t: String): Boolean = {
        val n = s.length
        val m = t.length
        if (n > m) return false

        val left = Array.fill(n)(m)
        var p = 0
        var i = 0
        while (i < n && p < m) {
            while (p < m && t(p) != s(i)) {
                p += 1
            }
            if (p < m) {
                left(i) = p
                p += 1
                i += 1
            }
        }

        if (left(n - 1) < m) return true

        val right = Array.fill(n)(-1)
        p = m - 1
        i = n - 1
        while (i >= 0 && p >= 0) {
            while (p >= 0 && t(p) != s(i)) {
                p -= 1
            }
            if (p >= 0) {
                right(i) = p
                p -= 1
                i -= 1
            }
        }

        i = 0
        while (i < n) {
            val l = if (i == 0) -1 else left(i - 1)
            val r = if (i == n - 1) m else right(i + 1)
            if (l != m && r != -1 && l + 1 < r) {
                return true
            }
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
    pub fn can_make_subsequence(s: String, t: String) -> bool {
        let s_bytes = s.as_bytes();
        let t_bytes = t.as_bytes();
        let n = s_bytes.len();
        let m = t_bytes.len();

        if n > m {
            return false;
        }

        let mut l = vec![-1i32; n];
        let mut j = 0;
        for i in 0..n {
            while j < m && s_bytes[i] != t_bytes[j] {
                j += 1;
            }
            if j < m {
                l[i] = j as i32;
                j += 1;
            } else {
                break;
            }
        }

        if l[n - 1] != -1 {
            return true;
        }

        let mut r = vec![-1i32; n];
        let mut j = m as i32 - 1;
        for i in (0..n).rev() {
            while j >= 0 && s_bytes[i] != t_bytes[j as usize] {
                j -= 1;
            }
            if j >= 0 {
                r[i] = j;
                j -= 1;
            } else {
                break;
            }
        }

        for k in 0..n {
            let left = if k == 0 { -1 } else { l[k - 1] };
            let right = if k == n - 1 { m as i32 } else { r[k + 1] };

            if (k == 0 || left != -1) && (k == n - 1 || right != -1) {
                if right - left > 1 {
                    return true;
                }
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
(define/contract (can-make-subsequence s t)
  (-> string? string? boolean?)
  (let ([n (string-length s)]
        [m (string-length t)])
    (if (> n m)
        #f
        (let* ([l (let loop-i ([i 0] [j 0] [acc (make-vector n -1)])
                    (if (< i n)
                        (let loop-j ([curr-j j])
                          (if (< curr-j m)
                              (if (char=? (string-ref s i) (string-ref t curr-j))
                                  (begin
                                    (vector-set! acc i curr-j)
                                    (loop-i (+ i 1) (+ curr-j 1) acc))
                                  (loop-j (+ curr-j 1)))
                              acc))
                        acc))])
          (if (not (= (vector-ref l (- n 1)) -1))
              #t
              (let* ([r (let loop-i ([i (- n 1)] [j (- m 1)] [acc (make-vector n -1)])
                          (if (>= i 0)
                              (let loop-j ([curr-j j])
                                (if (>= curr-j 0)
                                    (if (char=? (string-ref s i) (string-ref t curr-j))
                                        (begin
                                          (vector-set! acc i curr-j)
                                          (loop-i (- i 1) (- curr-j 1) acc))
                                        (loop-j (- curr-j 1)))
                                    acc))
                              acc))])
                (for/or ([k (in-range n)])
                  (let ([left (if (= k 0) -1 (vector-ref l (- k 1)))]
                        [right (if (= k (- n 1)) m (vector-ref r (+ k 1)))])
                    (and (or (= k 0) (not (= left -1)))
                         (or (= k (- n 1)) (not (= right -1)))
                         (> (- right left) 1))))))))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec can_make_subsequence(S :: unicode:unicode_binary(), T :: unicode:unicode_binary()) -> boolean().
can_make_subsequence(S_bin, T_bin) ->
    S_list = binary_to_list(S_bin),
    T_list = binary_to_list(T_bin),
    N = length(S_list),
    M = length(T_list),
    if
        N > M -> false;
        true ->
            S = list_to_tuple(S_list),
            T = list_to_tuple(T_list),
            L = fill_l(S, T, N, M, 1, 1, []),
            case element(N, L) of
                -1 ->
                    R = fill_r(S, T, N, M, N, M, []),
                    check_k(L, R, N, M, 1);
                _ -> true
            end
    end.

fill_l(S, T, N, M, I, J, Acc) when I =< N ->
    case find_j_l(element(I, S), T, M, J) of
        not_found ->
            list_to_tuple(lists:reverse(Acc) ++ lists:duplicate(N - I + 1, -1));
        NextJ ->
            fill_l(S, T, N, M, I + 1, NextJ + 1, [NextJ | Acc])
    end;
fill_l(_, _, _, _, _, _, Acc) ->
    list_to_tuple(lists:reverse(Acc)).

find_j_l(Char, T, M, J) when J > M -> not_found;
find_j_l(Char, T, M, J) ->
    case element(J, T) of
        Char -> J;
        _ -> find_j_l(Char, T, M, J + 1)
    end.

fill_r(S, T, N, M, I, J, Acc) when I >= 1 ->
    case find_j_r(element(I, S), T, J) of
        not_found ->
            list_to_tuple(lists:duplicate(I, -1) ++ Acc);
        NextJ ->
            fill_r(S, T, N, M, I - 1, NextJ - 1, [NextJ | Acc])
    end;
fill_r(_, _, _, _, _, _, Acc) ->
    list_to_tuple(Acc).

find_j_r(_Char, _T, J) when J < 1 -> not_found;
find_j_r(Char, T, J) ->
    case element(J, T) of
        Char -> J;
        _ -> find_j_r(Char, T, J - 1)
    end.

check_k(L, R, N, M, K) when K =< N ->
    Left = if K == 1 -> 0; true -> element(K - 1, L) end,
    Right = if K == N -> M + 1; true -> element(K + 1, R) end,
    case (K == 1 orelse Left /= -1) andalso (K == N orelse Right /= -1) andalso (Right - Left > 1) of
        true -> true;
        false -> check_k(L, R, N, M, K + 1)
    end;
check_k(_, _, _, _, _) -> false.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec can_make_subsequence(s :: String.t, t :: String.t) :: boolean
  def can_make_subsequence(s, t) do
    n = String.length(s)
    m = String.length(t)
    if n > m do
      false
    else
      s_chars = String.to_charlist(s) |> List.to_tuple()
      t_chars = String.to_charlist(t) |> List.to_tuple()

      l = fill_l(s_chars, t_chars, n, m, 0, 0, [])
      if elem(l, n - 1) != -1 do
        true
      else
        r = fill_r(s_chars, t_chars, n, m, n - 1, m - 1, [])
        check_k(l, r, n, m, 0)
      end
    end
  end

  defp fill_l(s_chars, t_chars, n, m, i, j, acc) when i < n do
    next_j = find_j_l(elem(s_chars, i), t_chars, m, j)
    if next_j == -1 do
      List.duplicate(-1, n - i) |> Enum.reverse() |> Enum.concat(acc) |> Enum.reverse() |> List.to_tuple()
    else
      fill_l(s_chars, t_chars, n, m, i + 1, next_j + 1, [next_j | acc])
    end
  end
  defp fill_l(_, _, _, _, _, _, acc), do: Enum.reverse(acc) |> List.to_tuple()

  defp find_j_l(_char, _t_chars, m, j) when j >= m, do: -1
  defp find_j_l(char, t_chars, m, j) do
    if elem(t_chars, j) == char, do: j, else: find_j_l(char, t_chars, m, j + 1)
  end

  defp fill_r(s_chars, t_chars, n, m, i, j, acc) when i >= 0 do
    next_j = find_j_r(elem(s_chars, i), t_chars, j)
    if next_j == -1 do
      List.duplicate(-1, i + 1) |> Enum.concat(acc) |> List.to_tuple()
    else
      fill_r(s_chars, t_chars, n, m, i - 1, next_j - 1, [next_j | acc])
    end
  end
  defp fill_r(_, _, _, _, _, _, acc), do: List.to_tuple(acc)

  defp find_j_r(_char, _t_chars, j) when j < 0, do: -1
  defp find_j_r(char, t_chars, j) do
    if elem(t_chars, j) == char, do: j, else: find_j_r(char, t_chars, j - 1)
  end

  defp check_k(l, r, n, m, k) when k < n do
    left = if k == 0, do: -1, else: elem(l, k - 1)
    right = if k == n - 1, do: m, else: elem(r, k + 1)
    if (k == 0 or left != -1) and (k == n - 1 or right != -1) and (right - left > 1) do
      true
    else
      check_k(l, r, n, m, k + 1)
    end
  end
  defp check_k(_l, _r, _n, _m, _k), do: false
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(n + m) where n is the length of s and m is the length of t. Computing the greedy prefix and suffix match positions requires a single pass over t from left to right and right to left, respectively, followed by an O(n) check across all indices of s.
- **Space Complexity:** O(n) where n is the length of s. Arrays of size n are maintained to store the earliest and latest matching positions for the prefix and suffix of s.
