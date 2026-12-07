---
layout: post
title: "Minimum Number of Food Buckets to Feed the Hamsters"
date: 2026-12-07 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["String", "Dynamic Programming", "Greedy"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    int minimumBuckets(string hamsters) {\n \
        \       int n = hamsters.length();\n        int ans = 0;\n        int last_bucket\
        \ = -2;\n        for (int i = 0; i < n; i++) {\n            if (hamsters[i]\
        \ == 'H') {\n                if (last_bucket == i - 1) {\n                 \
        \   continue;\n                }\n                if (i + 1 < n && hamsters[i\
        \ + 1] == '.') {\n                    ans++;\n                    last_bucket\
        \ = i + 1;\n                } else if (i - 1 >= 0 && hamsters[i - 1] == '.')\
        \ {\n                    ans++;\n                    last_bucket = i - 1;\n\
        \                } else {\n                    return -1;\n                }\n\
        \            }\n        }\n        return ans;\n    }\n};"
      java: "class Solution {\n    public int minimumBuckets(String hamsters) {\n  \
        \      int n = hamsters.length();\n        int ans = 0;\n        int lastBucket\
        \ = -2;\n        for (int i = 0; i < n; i++) {\n            if (hamsters.charAt(i)\
        \ == 'H') {\n                if (lastBucket == i - 1) {\n                  \
        \  continue;\n                }\n                if (i + 1 < n && hamsters.charAt(i\
        \ + 1) == '.') {\n                    ans++;\n                    lastBucket\
        \ = i + 1;\n                } else if (i - 1 >= 0 && hamsters.charAt(i - 1)\
        \ == '.') {\n                    ans++;\n                    lastBucket = i\
        \ - 1;\n                } else {\n                    return -1;\n         \
        \       }\n            }\n        }\n        return ans;\n    }\n}"
      python: "class Solution(object):\n    def minimumBuckets(self, hamsters):\n  \
        \      \"\"\"\n        :type hamsters: str\n        :rtype: int\n        \"\"\
        \"\n        n = len(hamsters)\n        ans = 0\n        last_bucket = -2\n \
        \       for i in range(n):\n            if hamsters[i] == 'H':\n           \
        \     if last_bucket == i - 1:\n                    continue\n             \
        \   if i + 1 < n and hamsters[i + 1] == '.':\n                    ans += 1\n\
        \                    last_bucket = i + 1\n                elif i - 1 >= 0 and\
        \ hamsters[i - 1] == '.':\n                    ans += 1\n                  \
        \  last_bucket = i - 1\n                else:\n                    return -1\n\
        \        return ans"
      python3: "class Solution:\n    def minimumBuckets(self, hamsters: str) -> int:\n\
        \        n = len(hamsters)\n        ans = 0\n        last_bucket = -2\n    \
        \    for i in range(n):\n            if hamsters[i] == 'H':\n              \
        \  if last_bucket == i - 1:\n                    continue\n                if\
        \ i + 1 < n and hamsters[i + 1] == '.':\n                    ans += 1\n    \
        \                last_bucket = i + 1\n                elif i - 1 >= 0 and hamsters[i\
        \ - 1] == '.':\n                    ans += 1\n                    last_bucket\
        \ = i - 1\n                else:\n                    return -1\n        return\
        \ ans"
      c: "#include <string.h>\n\nint minimumBuckets(char* hamsters) {\n    int n = (int)strlen(hamsters);\n\
        \    int ans = 0;\n    int last_bucket = -2;\n    for (int i = 0; i < n; i++)\
        \ {\n        if (hamsters[i] == 'H') {\n            if (last_bucket == i - 1)\
        \ {\n                continue;\n            }\n            if (i + 1 < n &&\
        \ hamsters[i + 1] == '.') {\n                ans++;\n                last_bucket\
        \ = i + 1;\n            } else if (i - 1 >= 0 && hamsters[i - 1] == '.') {\n\
        \                ans++;\n                last_bucket = i - 1;\n            }\
        \ else {\n                return -1;\n            }\n        }\n    }\n    return\
        \ ans;\n}"
      csharp: "public class Solution {\n    public int MinimumBuckets(string hamsters)\
        \ {\n        int n = hamsters.Length;\n        int ans = 0;\n        int lastBucket\
        \ = -2;\n        for (int i = 0; i < n; i++) {\n            if (hamsters[i]\
        \ == 'H') {\n                if (lastBucket == i - 1) {\n                  \
        \  continue;\n                }\n                if (i + 1 < n && hamsters[i\
        \ + 1] == '.') {\n                    ans++;\n                    lastBucket\
        \ = i + 1;\n                } else if (i - 1 >= 0 && hamsters[i - 1] == '.')\
        \ {\n                    ans++;\n                    lastBucket = i - 1;\n \
        \               } else {\n                    return -1;\n                }\n\
        \            }\n        }\n        return ans;\n    }\n}"
      javascript: "/**\n * @param {string} hamsters\n * @return {number}\n */\nvar minimumBuckets\
        \ = function(hamsters) {\n    const n = hamsters.length;\n    let ans = 0;\n\
        \    let lastBucket = -2;\n    for (let i = 0; i < n; i++) {\n        if (hamsters[i]\
        \ === 'H') {\n            if (lastBucket === i - 1) {\n                continue;\n\
        \            }\n            if (i + 1 < n && hamsters[i + 1] === '.') {\n  \
        \              ans++;\n                lastBucket = i + 1;\n            } else\
        \ if (i - 1 >= 0 && hamsters[i - 1] === '.') {\n                ans++;\n   \
        \             lastBucket = i - 1;\n            } else {\n                return\
        \ -1;\n            }\n        }\n    }\n    return ans;\n};"
      typescript: "function minimumBuckets(hamsters: string): number {\n    const n:\
        \ number = hamsters.length;\n    let ans: number = 0;\n    let lastBucket: number\
        \ = -2;\n    for (let i: number = 0; i < n; i++) {\n        if (hamsters[i]\
        \ === 'H') {\n            if (lastBucket === i - 1) {\n                continue;\n\
        \            }\n            if (i + 1 < n && hamsters[i + 1] === '.') {\n  \
        \              ans++;\n                lastBucket = i + 1;\n            } else\
        \ if (i - 1 >= 0 && hamsters[i - 1] === '.') {\n                ans++;\n   \
        \             lastBucket = i - 1;\n            } else {\n                return\
        \ -1;\n            }\n        }\n    }\n    return ans;\n};"
      php: "class Solution {\n\n    /**\n     * @param String $hamsters\n     * @return\
        \ Integer\n     */\n    function minimumBuckets($hamsters) {\n        $n = strlen($hamsters);\n\
        \        $ans = 0;\n        $last_bucket = -2;\n        for ($i = 0; $i < $n;\
        \ $i++) {\n            if ($hamsters[$i] == 'H') {\n                if ($last_bucket\
        \ == $i - 1) {\n                    continue;\n                }\n         \
        \       if ($i + 1 < $n && $hamsters[$i + 1] == '.') {\n                   \
        \ $ans++;\n                    $last_bucket = $i + 1;\n                } else\
        \ if ($i - 1 >= 0 && $hamsters[$i - 1] == '.') {\n                    $ans++;\n\
        \                    $last_bucket = $i - 1;\n                } else {\n    \
        \                return -1;\n                }\n            }\n        }\n \
        \       return $ans;\n    }\n}"
      swift: "class Solution {\n    func minimumBuckets(_ hamsters: String) -> Int {\n\
        \        let n = hamsters.count\n        let hChars = Array(hamsters)\n    \
        \    var ans = 0\n        var lastBucket = -2\n        for i in 0..<n {\n  \
        \          if hChars[i] == \"H\" {\n                if lastBucket == i - 1 {\n\
        \                    continue\n                }\n                if i + 1 <\
        \ n && hChars[i + 1] == \".\" {\n                    ans += 1\n            \
        \        lastBucket = i + 1\n                } else if i - 1 >= 0 && hChars[i\
        \ - 1] == \".\" {\n                    ans += 1\n                    lastBucket\
        \ = i - 1\n                } else {\n                    return -1\n       \
        \         }\n            }\n        }\n        return ans\n    }\n}"
      kotlin: "class Solution {\n    fun minimumBuckets(hamsters: String): Int {\n \
        \       val n = hamsters.length\n        var ans = 0\n        var lastBucket\
        \ = -2\n        for (i in 0 until n) {\n            if (hamsters[i] == 'H')\
        \ {\n                if (lastBucket == i - 1) {\n                    continue\n\
        \                }\n                if (i + 1 < n && hamsters[i + 1] == '.')\
        \ {\n                    ans++\n                    lastBucket = i + 1\n   \
        \             } else if (i - 1 >= 0 && hamsters[i - 1] == '.') {\n         \
        \           ans++\n                    lastBucket = i - 1\n                }\
        \ else {\n                    return -1\n                }\n            }\n\
        \        }\n        return ans\n    }\n}"
      dart: "class Solution {\n  int minimumBuckets(String hamsters) {\n    int n =\
        \ hamsters.length;\n    int ans = 0;\n    int lastBucket = -2;\n    for (int\
        \ i = 0; i < n; i++) {\n      if (hamsters[i] == 'H') {\n        if (lastBucket\
        \ == i - 1) {\n          continue;\n        }\n        if (i + 1 < n && hamsters[i\
        \ + 1] == '.') {\n          ans++;\n          lastBucket = i + 1;\n        }\
        \ else if (i - 1 >= 0 && hamsters[i - 1] == '.') {\n          ans++;\n     \
        \     lastBucket = i - 1;\n        } else {\n          return -1;\n        }\n\
        \      }\n    }\n    return ans;\n  }\n}"
      go: "func minimumBuckets(hamsters string) int {\n    n := len(hamsters)\n    ans\
        \ := 0\n    lastBucket := -2\n    for i := 0; i < n; i++ {\n        if hamsters[i]\
        \ == 'H' {\n            if lastBucket == i-1 {\n                continue\n \
        \           }\n            if i+1 < n && hamsters[i+1] == '.' {\n          \
        \      ans++\n                lastBucket = i + 1\n            } else if i-1\
        \ >= 0 && hamsters[i-1] == '.' {\n                ans++\n                lastBucket\
        \ = i - 1\n            } else {\n                return -1\n            }\n\
        \        }\n    }\n    return ans\n}"
      ruby: "# @param {String} hamsters\n# @return {Integer}\ndef minimum_buckets(hamsters)\n\
        \  n = hamsters.length\n  ans = 0\n  last_bucket = -2\n  (0...n).each do |i|\n\
        \    if hamsters[i] == 'H'\n      if last_bucket == i - 1\n        next\n  \
        \    end\n      if i + 1 < n && hamsters[i + 1] == '.'\n        ans += 1\n \
        \       last_bucket = i + 1\n      elsif i - 1 >= 0 && hamsters[i - 1] == '.'\n\
        \        ans += 1\n        last_bucket = i - 1\n      else\n        return -1\n\
        \      end\n    end\n  end\n  ans\nend"
      scala: "object Solution {\n    def minimumBuckets(hamsters: String): Int = {\n\
        \        val n = hamsters.length\n        var ans = 0\n        var lastBucket\
        \ = -2\n        for (i <- 0 until n) {\n            if (hamsters(i) == 'H' &&\
        \ lastBucket != i - 1) {\n                if (i + 1 < n && hamsters(i + 1) ==\
        \ '.') {\n                    ans += 1\n                    lastBucket = i +\
        \ 1\n                } else if (i - 1 >= 0 && hamsters(i - 1) == '.') {\n  \
        \                  ans += 1\n                    lastBucket = i - 1\n      \
        \          } else {\n                    return -1\n                }\n    \
        \        }\n        }\n        ans\n    }\n}"
      rust: "impl Solution {\n    pub fn minimum_buckets(hamsters: String) -> i32 {\n\
        \        let n = hamsters.len();\n        let h_bytes = hamsters.as_bytes();\n\
        \        let mut ans = 0;\n        let mut last_bucket: i32 = -2;\n        for\
        \ i in 0..n {\n            if h_bytes[i] == b'H' {\n                let idx\
        \ = i as i32;\n                if last_bucket == idx - 1 {\n               \
        \     continue;\n                }\n                if i + 1 < n && h_bytes[i\
        \ + 1] == b'.' {\n                    ans += 1;\n                    last_bucket\
        \ = idx + 1;\n                } else if i > 0 && h_bytes[i - 1] == b'.' {\n\
        \                    ans += 1;\n                    last_bucket = idx - 1;\n\
        \                } else {\n                    return -1;\n                }\n\
        \            }\n        }\n        ans\n    }\n}"
      racket: "(define/contract (minimum-buckets hamsters)\n  (-> string? exact-integer?)\n\
        \  (let ([n (string-length hamsters)])\n    (let loop ([i 0] [ans 0] [last-bucket\
        \ -2])\n      (if (= i n)\n          ans\n          (if (char=? (string-ref\
        \ hamsters i) #\\H)\n              (cond\n                [(= last-bucket (-\
        \ i 1)) (loop (+ i 1) ans last-bucket)]\n                [(and (< (+ i 1) n)\
        \ (char=? (string-ref hamsters (+ i 1)) #\\.))\n                 (loop (+ i\
        \ 1) (+ ans 1) (+ i 1))]\n                [(and (> i 0) (char=? (string-ref\
        \ hamsters (- i 1)) #\\.))\n                 (loop (+ i 1) (+ ans 1) (- i 1))]\n\
        \                [else -1])\n              (loop (+ i 1) ans last-bucket))))))"
      erlang: "-spec minimum_buckets(Hamsters :: unicode:unicode_binary()) -> integer().\n\
        minimum_buckets(Hamsters) ->\n  List = binary_to_list(Hamsters),\n  Vec = list_to_tuple(List),\n\
        \  N = tuple_size(Vec),\n  loop(Vec, 1, -2, 0, N).\n\nloop(_Vec, I, _Last, Ans,\
        \ N) when I > N -> Ans;\nloop(Vec, I, Last, Ans, N) ->\n  Char = element(I,\
        \ Vec),\n  if\n    Char =:= $H ->\n      if\n        Last =:= I - 1 ->\n   \
        \       loop(Vec, I + 1, Last, Ans, N);\n        I + 1 =< N, element(I + 1,\
        \ Vec) =:= $. ->\n          loop(Vec, I + 1, I + 1, Ans + 1, N);\n        I\
        \ - 1 >= 1, element(I - 1, Vec) =:= $. ->\n          loop(Vec, I + 1, I - 1,\
        \ Ans + 1, N);\n        true -> -1\n      end;\n    true ->\n      loop(Vec,\
        \ I + 1, Last, Ans, N)\n  end."
      elixir: "defmodule Solution do\n  @spec minimum_buckets(hamsters :: String.t)\
        \ :: integer\n  def minimum_buckets(hamsters) do\n    n = String.length(hamsters)\n\
        \    tuple = hamsters |> String.to_charlist() |> List.to_tuple()\n    solve(tuple,\
        \ 0, -2, 0, n)\n  end\n\n  defp solve(_tuple, i, _last_bucket, ans, n) when\
        \ i >= n do\n    ans\n  end\n\n  defp solve(tuple, i, last_bucket, ans, n) do\n\
        \    if elem(tuple, i) == ?H do\n      cond do\n        last_bucket == i - 1\
        \ ->\n          solve(tuple, i + 1, last_bucket, ans, n)\n        i + 1 < n\
        \ and elem(tuple, i + 1) == ?. ->\n          solve(tuple, i + 1, i + 1, ans\
        \ + 1, n)\n        i - 1 >= 0 and elem(tuple, i - 1) == ?. ->\n          solve(tuple,\
        \ i + 1, i - 1, ans + 1, n)\n        true ->\n          -1\n      end\n    else\n\
        \      solve(tuple, i + 1, last_bucket, ans, n)\n    end\n  end\nend"
    approach: 'The algorithm uses a greedy strategy by iterating through the string
      from left to right. For each hamster ''H'' encountered at index i, it first checks
      if the hamster is already fed by a bucket placed at index i-1. If not, the algorithm
      attempts to place a bucket at the most beneficial position, which is index i+1.
      A bucket at i+1 is superior to one at i-1 because it can potentially feed a future
      hamster at index i+2, thereby reducing the total count of buckets needed.


      If index i+1 is not available (either it is out of bounds or contains another
      hamster), the algorithm then checks if a bucket can be placed at index i-1. If
      neither adjacent position is an empty space (''.''), it is impossible to feed
      the hamster, and the function returns -1. By prioritizing the forward-looking
      position (i+1) and only placing a bucket when a hamster is not already fed, we
      achieve the minimum number of food buckets required to satisfy all hamsters in
      a single pass.'
    time_complexity: O(N) where N is the length of the string hamsters. The algorithm
      performs a single pass through the string, and each operation within the loop
      (checking adjacency and placing a bucket) is performed in O(1) time.
    space_complexity: O(1) because the solution only uses a fixed amount of extra space,
      such as variables for the bucket count and the index of the most recently placed
      bucket, regardless of the input size.
    elapsed_time: 177.31190657615662
    model: gemini-3-flash-preview
    generated_at: '2026-12-07 05:35:18 '
---

## Problem #2086: Minimum Number of Food Buckets to Feed the Hamsters

**Difficulty:** Medium

**Topics:** String, Dynamic Programming, Greedy

## Problem Description

<p>You are given a <strong>0-indexed</strong> string <code>hamsters</code> where <code>hamsters[i]</code> is either:</p>

<ul>
	<li><code>&#39;H&#39;</code> indicating that there is a hamster at index <code>i</code>, or</li>
	<li><code>&#39;.&#39;</code> indicating that index <code>i</code> is empty.</li>
</ul>

<p>You will add some number of food buckets at the empty indices in order to feed the hamsters. A hamster can be fed if there is at least one food bucket to its left or to its right. More formally, a hamster at index <code>i</code> can be fed if you place a food bucket at index <code>i - 1</code> <strong>and/or</strong> at index <code>i + 1</code>.</p>

<p>Return <em>the minimum number of food buckets you should <strong>place at empty indices</strong> to feed all the hamsters or </em><code>-1</code><em> if it is impossible to feed all of them</em>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://assets.leetcode.com/uploads/2022/11/01/example1.png" style="width: 482px; height: 162px;" />
<pre>
<strong>Input:</strong> hamsters = &quot;H..H&quot;
<strong>Output:</strong> 2
<strong>Explanation:</strong> We place two food buckets at indices 1 and 2.
It can be shown that if we place only one food bucket, one of the hamsters will not be fed.
</pre>

<p><strong class="example">Example 2:</strong></p>
<img alt="" src="https://assets.leetcode.com/uploads/2022/11/01/example2.png" style="width: 602px; height: 162px;" />
<pre>
<strong>Input:</strong> hamsters = &quot;.H.H.&quot;
<strong>Output:</strong> 1
<strong>Explanation:</strong> We place one food bucket at index 2.
</pre>

<p><strong class="example">Example 3:</strong></p>
<img alt="" src="https://assets.leetcode.com/uploads/2022/11/01/example3.png" style="width: 602px; height: 162px;" />
<pre>
<strong>Input:</strong> hamsters = &quot;.HHH.&quot;
<strong>Output:</strong> -1
<strong>Explanation:</strong> If we place a food bucket at every empty index as shown, the hamster at index 2 will not be able to eat.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= hamsters.length &lt;= 10<sup>5</sup></code></li>
	<li><code>hamsters[i]</code> is either<code>&#39;H&#39;</code> or <code>&#39;.&#39;</code>.</li>
</ul>


## Hints

1. When is it impossible to feed all the hamsters?

2. When one or more hamsters do not have an empty space adjacent to it.

3. Assuming all previous hamsters are fed. If there is a hamster at index i and you are able to place a bucket at index i - 1 or i + 1, where should you put it?

4. It is always better to place a bucket at index i + 1 because it can feed the next hamster as well.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The algorithm uses a greedy strategy by iterating through the string from left to right. For each hamster 'H' encountered at index i, it first checks if the hamster is already fed by a bucket placed at index i-1. If not, the algorithm attempts to place a bucket at the most beneficial position, which is index i+1. A bucket at i+1 is superior to one at i-1 because it can potentially feed a future hamster at index i+2, thereby reducing the total count of buckets needed.

If index i+1 is not available (either it is out of bounds or contains another hamster), the algorithm then checks if a bucket can be placed at index i-1. If neither adjacent position is an empty space ('.'), it is impossible to feed the hamster, and the function returns -1. By prioritizing the forward-looking position (i+1) and only placing a bucket when a hamster is not already fed, we achieve the minimum number of food buckets required to satisfy all hamsters in a single pass.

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
    int minimumBuckets(string hamsters) {
        int n = hamsters.length();
        int ans = 0;
        int last_bucket = -2;
        for (int i = 0; i < n; i++) {
            if (hamsters[i] == 'H') {
                if (last_bucket == i - 1) {
                    continue;
                }
                if (i + 1 < n && hamsters[i + 1] == '.') {
                    ans++;
                    last_bucket = i + 1;
                } else if (i - 1 >= 0 && hamsters[i - 1] == '.') {
                    ans++;
                    last_bucket = i - 1;
                } else {
                    return -1;
                }
            }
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
    public int minimumBuckets(String hamsters) {
        int n = hamsters.length();
        int ans = 0;
        int lastBucket = -2;
        for (int i = 0; i < n; i++) {
            if (hamsters.charAt(i) == 'H') {
                if (lastBucket == i - 1) {
                    continue;
                }
                if (i + 1 < n && hamsters.charAt(i + 1) == '.') {
                    ans++;
                    lastBucket = i + 1;
                } else if (i - 1 >= 0 && hamsters.charAt(i - 1) == '.') {
                    ans++;
                    lastBucket = i - 1;
                } else {
                    return -1;
                }
            }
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
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        n = len(hamsters)
        ans = 0
        last_bucket = -2
        for i in range(n):
            if hamsters[i] == 'H':
                if last_bucket == i - 1:
                    continue
                if i + 1 < n and hamsters[i + 1] == '.':
                    ans += 1
                    last_bucket = i + 1
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    ans += 1
                    last_bucket = i - 1
                else:
                    return -1
        return ans
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        ans = 0
        last_bucket = -2
        for i in range(n):
            if hamsters[i] == 'H':
                if last_bucket == i - 1:
                    continue
                if i + 1 < n and hamsters[i + 1] == '.':
                    ans += 1
                    last_bucket = i + 1
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    ans += 1
                    last_bucket = i - 1
                else:
                    return -1
        return ans
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
#include <string.h>

int minimumBuckets(char* hamsters) {
    int n = (int)strlen(hamsters);
    int ans = 0;
    int last_bucket = -2;
    for (int i = 0; i < n; i++) {
        if (hamsters[i] == 'H') {
            if (last_bucket == i - 1) {
                continue;
            }
            if (i + 1 < n && hamsters[i + 1] == '.') {
                ans++;
                last_bucket = i + 1;
            } else if (i - 1 >= 0 && hamsters[i - 1] == '.') {
                ans++;
                last_bucket = i - 1;
            } else {
                return -1;
            }
        }
    }
    return ans;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public int MinimumBuckets(string hamsters) {
        int n = hamsters.Length;
        int ans = 0;
        int lastBucket = -2;
        for (int i = 0; i < n; i++) {
            if (hamsters[i] == 'H') {
                if (lastBucket == i - 1) {
                    continue;
                }
                if (i + 1 < n && hamsters[i + 1] == '.') {
                    ans++;
                    lastBucket = i + 1;
                } else if (i - 1 >= 0 && hamsters[i - 1] == '.') {
                    ans++;
                    lastBucket = i - 1;
                } else {
                    return -1;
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
 * @param {string} hamsters
 * @return {number}
 */
var minimumBuckets = function(hamsters) {
    const n = hamsters.length;
    let ans = 0;
    let lastBucket = -2;
    for (let i = 0; i < n; i++) {
        if (hamsters[i] === 'H') {
            if (lastBucket === i - 1) {
                continue;
            }
            if (i + 1 < n && hamsters[i + 1] === '.') {
                ans++;
                lastBucket = i + 1;
            } else if (i - 1 >= 0 && hamsters[i - 1] === '.') {
                ans++;
                lastBucket = i - 1;
            } else {
                return -1;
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
function minimumBuckets(hamsters: string): number {
    const n: number = hamsters.length;
    let ans: number = 0;
    let lastBucket: number = -2;
    for (let i: number = 0; i < n; i++) {
        if (hamsters[i] === 'H') {
            if (lastBucket === i - 1) {
                continue;
            }
            if (i + 1 < n && hamsters[i + 1] === '.') {
                ans++;
                lastBucket = i + 1;
            } else if (i - 1 >= 0 && hamsters[i - 1] === '.') {
                ans++;
                lastBucket = i - 1;
            } else {
                return -1;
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
     * @param String $hamsters
     * @return Integer
     */
    function minimumBuckets($hamsters) {
        $n = strlen($hamsters);
        $ans = 0;
        $last_bucket = -2;
        for ($i = 0; $i < $n; $i++) {
            if ($hamsters[$i] == 'H') {
                if ($last_bucket == $i - 1) {
                    continue;
                }
                if ($i + 1 < $n && $hamsters[$i + 1] == '.') {
                    $ans++;
                    $last_bucket = $i + 1;
                } else if ($i - 1 >= 0 && $hamsters[$i - 1] == '.') {
                    $ans++;
                    $last_bucket = $i - 1;
                } else {
                    return -1;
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
    func minimumBuckets(_ hamsters: String) -> Int {
        let n = hamsters.count
        let hChars = Array(hamsters)
        var ans = 0
        var lastBucket = -2
        for i in 0..<n {
            if hChars[i] == "H" {
                if lastBucket == i - 1 {
                    continue
                }
                if i + 1 < n && hChars[i + 1] == "." {
                    ans += 1
                    lastBucket = i + 1
                } else if i - 1 >= 0 && hChars[i - 1] == "." {
                    ans += 1
                    lastBucket = i - 1
                } else {
                    return -1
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
    fun minimumBuckets(hamsters: String): Int {
        val n = hamsters.length
        var ans = 0
        var lastBucket = -2
        for (i in 0 until n) {
            if (hamsters[i] == 'H') {
                if (lastBucket == i - 1) {
                    continue
                }
                if (i + 1 < n && hamsters[i + 1] == '.') {
                    ans++
                    lastBucket = i + 1
                } else if (i - 1 >= 0 && hamsters[i - 1] == '.') {
                    ans++
                    lastBucket = i - 1
                } else {
                    return -1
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
  int minimumBuckets(String hamsters) {
    int n = hamsters.length;
    int ans = 0;
    int lastBucket = -2;
    for (int i = 0; i < n; i++) {
      if (hamsters[i] == 'H') {
        if (lastBucket == i - 1) {
          continue;
        }
        if (i + 1 < n && hamsters[i + 1] == '.') {
          ans++;
          lastBucket = i + 1;
        } else if (i - 1 >= 0 && hamsters[i - 1] == '.') {
          ans++;
          lastBucket = i - 1;
        } else {
          return -1;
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
func minimumBuckets(hamsters string) int {
    n := len(hamsters)
    ans := 0
    lastBucket := -2
    for i := 0; i < n; i++ {
        if hamsters[i] == 'H' {
            if lastBucket == i-1 {
                continue
            }
            if i+1 < n && hamsters[i+1] == '.' {
                ans++
                lastBucket = i + 1
            } else if i-1 >= 0 && hamsters[i-1] == '.' {
                ans++
                lastBucket = i - 1
            } else {
                return -1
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
# @param {String} hamsters
# @return {Integer}
def minimum_buckets(hamsters)
  n = hamsters.length
  ans = 0
  last_bucket = -2
  (0...n).each do |i|
    if hamsters[i] == 'H'
      if last_bucket == i - 1
        next
      end
      if i + 1 < n && hamsters[i + 1] == '.'
        ans += 1
        last_bucket = i + 1
      elsif i - 1 >= 0 && hamsters[i - 1] == '.'
        ans += 1
        last_bucket = i - 1
      else
        return -1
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
    def minimumBuckets(hamsters: String): Int = {
        val n = hamsters.length
        var ans = 0
        var lastBucket = -2
        for (i <- 0 until n) {
            if (hamsters(i) == 'H' && lastBucket != i - 1) {
                if (i + 1 < n && hamsters(i + 1) == '.') {
                    ans += 1
                    lastBucket = i + 1
                } else if (i - 1 >= 0 && hamsters(i - 1) == '.') {
                    ans += 1
                    lastBucket = i - 1
                } else {
                    return -1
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
    pub fn minimum_buckets(hamsters: String) -> i32 {
        let n = hamsters.len();
        let h_bytes = hamsters.as_bytes();
        let mut ans = 0;
        let mut last_bucket: i32 = -2;
        for i in 0..n {
            if h_bytes[i] == b'H' {
                let idx = i as i32;
                if last_bucket == idx - 1 {
                    continue;
                }
                if i + 1 < n && h_bytes[i + 1] == b'.' {
                    ans += 1;
                    last_bucket = idx + 1;
                } else if i > 0 && h_bytes[i - 1] == b'.' {
                    ans += 1;
                    last_bucket = idx - 1;
                } else {
                    return -1;
                }
            }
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
(define/contract (minimum-buckets hamsters)
  (-> string? exact-integer?)
  (let ([n (string-length hamsters)])
    (let loop ([i 0] [ans 0] [last-bucket -2])
      (if (= i n)
          ans
          (if (char=? (string-ref hamsters i) #\H)
              (cond
                [(= last-bucket (- i 1)) (loop (+ i 1) ans last-bucket)]
                [(and (< (+ i 1) n) (char=? (string-ref hamsters (+ i 1)) #\.))
                 (loop (+ i 1) (+ ans 1) (+ i 1))]
                [(and (> i 0) (char=? (string-ref hamsters (- i 1)) #\.))
                 (loop (+ i 1) (+ ans 1) (- i 1))]
                [else -1])
              (loop (+ i 1) ans last-bucket))))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec minimum_buckets(Hamsters :: unicode:unicode_binary()) -> integer().
minimum_buckets(Hamsters) ->
  List = binary_to_list(Hamsters),
  Vec = list_to_tuple(List),
  N = tuple_size(Vec),
  loop(Vec, 1, -2, 0, N).

loop(_Vec, I, _Last, Ans, N) when I > N -> Ans;
loop(Vec, I, Last, Ans, N) ->
  Char = element(I, Vec),
  if
    Char =:= $H ->
      if
        Last =:= I - 1 ->
          loop(Vec, I + 1, Last, Ans, N);
        I + 1 =< N, element(I + 1, Vec) =:= $. ->
          loop(Vec, I + 1, I + 1, Ans + 1, N);
        I - 1 >= 1, element(I - 1, Vec) =:= $. ->
          loop(Vec, I + 1, I - 1, Ans + 1, N);
        true -> -1
      end;
    true ->
      loop(Vec, I + 1, Last, Ans, N)
  end.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec minimum_buckets(hamsters :: String.t) :: integer
  def minimum_buckets(hamsters) do
    n = String.length(hamsters)
    tuple = hamsters |> String.to_charlist() |> List.to_tuple()
    solve(tuple, 0, -2, 0, n)
  end

  defp solve(_tuple, i, _last_bucket, ans, n) when i >= n do
    ans
  end

  defp solve(tuple, i, last_bucket, ans, n) do
    if elem(tuple, i) == ?H do
      cond do
        last_bucket == i - 1 ->
          solve(tuple, i + 1, last_bucket, ans, n)
        i + 1 < n and elem(tuple, i + 1) == ?. ->
          solve(tuple, i + 1, i + 1, ans + 1, n)
        i - 1 >= 0 and elem(tuple, i - 1) == ?. ->
          solve(tuple, i + 1, i - 1, ans + 1, n)
        true ->
          -1
      end
    else
      solve(tuple, i + 1, last_bucket, ans, n)
    end
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(N) where N is the length of the string hamsters. The algorithm performs a single pass through the string, and each operation within the loop (checking adjacency and placing a bucket) is performed in O(1) time.
- **Space Complexity:** O(1) because the solution only uses a fixed amount of extra space, such as variables for the bucket count and the index of the most recently placed bucket, regardless of the input size.
