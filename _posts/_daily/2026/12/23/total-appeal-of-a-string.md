---
layout: post
title: "Total Appeal of A String"
date: 2026-12-23 09:00:00 +0900
categories: [LeetCode, Hard]
tags: ["Hash Table", "String", "Dynamic Programming"]
difficulty: Hard
leetcode_url: https://leetcode.com/problems/total-appeal-of-a-string/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    long long appealSum(string s) {\n       \
        \ long long totalAppeal = 0;\n        long long currentDP = 0;\n        vector<int>\
        \ lastPos(26, -1);\n        int n = s.length();\n        for (int i = 0; i <\
        \ n; ++i) {\n            int charIdx = s[i] - 'a';\n            currentDP +=\
        \ (i - lastPos[charIdx]);\n            totalAppeal += currentDP;\n         \
        \   lastPos[charIdx] = i;\n        }\n        return totalAppeal;\n    }\n};"
      java: "class Solution {\n    public long appealSum(String s) {\n        long totalAppeal\
        \ = 0;\n        long currentDP = 0;\n        int[] lastPos = new int[26];\n\
        \        for (int i = 0; i < 26; i++) {\n            lastPos[i] = -1;\n    \
        \    }\n        int n = s.length();\n        for (int i = 0; i < n; i++) {\n\
        \            int charIdx = s.charAt(i) - 'a';\n            currentDP += (i -\
        \ lastPos[charIdx]);\n            totalAppeal += currentDP;\n            lastPos[charIdx]\
        \ = i;\n        }\n        return totalAppeal;\n    }\n}"
      python: "class Solution(object):\n    def appealSum(self, s):\n        \"\"\"\n\
        \        :type s: str\n        :rtype: int\n        \"\"\"\n        total_appeal\
        \ = 0\n        current_dp = 0\n        last_pos = [-1] * 26\n        for i,\
        \ char in enumerate(s):\n            char_idx = ord(char) - ord('a')\n     \
        \       current_dp += (i - last_pos[char_idx])\n            total_appeal +=\
        \ current_dp\n            last_pos[char_idx] = i\n        return total_appeal"
      python3: "class Solution:\n    def appealSum(self, s: str) -> int:\n        total_appeal\
        \ = 0\n        current_dp = 0\n        last_pos = [-1] * 26\n        for i,\
        \ char in enumerate(s):\n            char_idx = ord(char) - ord('a')\n     \
        \       current_dp += (i - last_pos[char_idx])\n            total_appeal +=\
        \ current_dp\n            last_pos[char_idx] = i\n        return total_appeal"
      c: "long long appealSum(char* s) {\n    long long total_appeal = 0;\n    long\
        \ long current_dp = 0;\n    int last_pos[26];\n    for (int i = 0; i < 26; i++)\
        \ {\n        last_pos[i] = -1;\n    }\n    for (int i = 0; s[i] != '\\0'; i++)\
        \ {\n        int char_idx = s[i] - 'a';\n        current_dp += (i - last_pos[char_idx]);\n\
        \        total_appeal += current_dp;\n        last_pos[char_idx] = i;\n    }\n\
        \    return total_appeal;\n}"
      csharp: "public class Solution {\n    public long AppealSum(string s) {\n    \
        \    long totalAppeal = 0;\n        long currentDp = 0;\n        int[] lastPos\
        \ = new int[26];\n        for (int i = 0; i < 26; i++) {\n            lastPos[i]\
        \ = -1;\n        }\n        for (int i = 0; i < s.Length; i++) {\n         \
        \   int charIdx = s[i] - 'a';\n            currentDp += (long)(i - lastPos[charIdx]);\n\
        \            totalAppeal += currentDp;\n            lastPos[charIdx] = i;\n\
        \        }\n        return totalAppeal;\n    }\n}"
      javascript: "/**\n * @param {string} s\n * @return {number}\n */\nvar appealSum\
        \ = function(s) {\n    let totalAppeal = 0;\n    let currentDp = 0;\n    let\
        \ lastPos = new Array(26).fill(-1);\n    for (let i = 0; i < s.length; i++)\
        \ {\n        let charIdx = s.charCodeAt(i) - 97;\n        currentDp += (i -\
        \ lastPos[charIdx]);\n        totalAppeal += currentDp;\n        lastPos[charIdx]\
        \ = i;\n    }\n    return totalAppeal;\n};"
      typescript: "function appealSum(s: string): number {\n    let totalAppeal: number\
        \ = 0;\n    let currentDP: number = 0;\n    const lastPos: number[] = new Array(26).fill(-1);\n\
        \    for (let i = 0; i < s.length; i++) {\n        const charIdx = s.charCodeAt(i)\
        \ - 97;\n        currentDP += (i - lastPos[charIdx]);\n        totalAppeal +=\
        \ currentDP;\n        lastPos[charIdx] = i;\n    }\n    return totalAppeal;\n\
        };"
      php: "class Solution {\n\n    /**\n     * @param String $s\n     * @return Integer\n\
        \     */\n    function appealSum($s) {\n        $totalAppeal = 0;\n        $currentDP\
        \ = 0;\n        $lastPos = array_fill(0, 26, -1);\n        $n = strlen($s);\n\
        \        for ($i = 0; $i < $n; $i++) {\n            $charIdx = ord($s[$i]) -\
        \ 97;\n            $currentDP += ($i - $lastPos[$charIdx]);\n            $totalAppeal\
        \ += $currentDP;\n            $lastPos[$charIdx] = $i;\n        }\n        return\
        \ $totalAppeal;\n    }\n}"
      swift: "class Solution {\n    func appealSum(_ s: String) -> Int {\n        var\
        \ totalAppeal: Int = 0\n        var currentDP: Int = 0\n        var lastPos\
        \ = Array(repeating: -1, count: 26)\n        for (i, charCode) in s.utf8.enumerated()\
        \ {\n            let charIdx = Int(charCode) - 97\n            currentDP +=\
        \ (i - lastPos[charIdx])\n            totalAppeal += currentDP\n           \
        \ lastPos[charIdx] = i\n        }\n        return totalAppeal\n    }\n}"
      kotlin: "class Solution {\n    fun appealSum(s: String): Long {\n        var totalAppeal:\
        \ Long = 0\n        var currentDP: Long = 0\n        val lastPos = IntArray(26)\
        \ { -1 }\n        for (i in s.indices) {\n            val charIdx = s[i] - 'a'\n\
        \            currentDP += (i - lastPos[charIdx]).toLong()\n            totalAppeal\
        \ += currentDP\n            lastPos[charIdx] = i\n        }\n        return\
        \ totalAppeal\n    }\n}"
      dart: "class Solution {\n  int appealSum(String s) {\n    int totalAppeal = 0;\n\
        \    int currentDp = 0;\n    List<int> lastPos = List.filled(26, -1);\n    for\
        \ (int i = 0; i < s.length; i++) {\n      int charIdx = s.codeUnitAt(i) - 'a'.codeUnitAt(0);\n\
        \      currentDp += (i - lastPos[charIdx]);\n      totalAppeal += currentDp;\n\
        \      lastPos[charIdx] = i;\n    }\n    return totalAppeal;\n  }\n}"
      go: "func appealSum(s string) int64 {\n    var totalAppeal int64 = 0\n    var\
        \ currentDp int64 = 0\n    lastPos := make([]int, 26)\n    for i := range lastPos\
        \ {\n        lastPos[i] = -1\n    }\n    for i, char := range s {\n        charIdx\
        \ := int(char - 'a')\n        currentDp += int64(i - lastPos[charIdx])\n   \
        \     totalAppeal += currentDp\n        lastPos[charIdx] = i\n    }\n    return\
        \ totalAppeal\n}"
      ruby: "# @param {String} s\n# @return {Integer}\ndef appeal_sum(s)\n  total_appeal\
        \ = 0\n  current_dp = 0\n  last_pos = Array.new(26, -1)\n  s.each_char.with_index\
        \ do |char, i|\n    char_idx = char.ord - 'a'.ord\n    current_dp += (i - last_pos[char_idx])\n\
        \    total_appeal += current_dp\n    last_pos[char_idx] = i\n  end\n  total_appeal\n\
        end"
      scala: "object Solution {\n    def appealSum(s: String): Long = {\n        var\
        \ totalAppeal: Long = 0\n        var currentDp: Long = 0\n        val lastPos\
        \ = Array.fill(26)(-1)\n        for (i <- 0 until s.length) {\n            val\
        \ charIdx = s.charAt(i) - 'a'\n            currentDp += (i - lastPos(charIdx))\n\
        \            totalAppeal += currentDp\n            lastPos(charIdx) = i\n  \
        \      }\n        totalAppeal\n    }\n}"
      rust: "impl Solution {\n    pub fn appeal_sum(s: String) -> i64 {\n        let\
        \ mut total_appeal: i64 = 0;\n        let mut current_dp: i64 = 0;\n       \
        \ let mut last_pos = [-1i32; 26];\n        for (i, b) in s.bytes().enumerate()\
        \ {\n            let char_idx = (b - b'a') as usize;\n            let i_i32\
        \ = i as i32;\n            current_dp += (i_i32 - last_pos[char_idx]) as i64;\n\
        \            total_appeal += current_dp;\n            last_pos[char_idx] = i_i32;\n\
        \        }\n        total_appeal\n    }\n}"
      racket: "(define/contract (appeal-sum s)\n  (-> string? exact-integer?)\n  (let\
        \ ([last-pos (make-vector 26 -1)]\n        [n (string-length s)])\n    (let-values\
        \ ([(total-appeal current-dp)\n                  (for/fold ([total-appeal 0]\n\
        \                             [current-dp 0])\n                            ([i\
        \ (in-range n)])\n                    (let* ([char-idx (- (char->integer (string-ref\
        \ s i)) (char->integer #\\a))]\n                           [prev-pos (vector-ref\
        \ last-pos char-idx)]\n                           [new-dp (+ current-dp (- i\
        \ prev-pos))])\n                      (vector-set! last-pos char-idx i)\n  \
        \                    (values (+ total-appeal new-dp) new-dp)))])\n      total-appeal)))"
      erlang: "-spec appeal_sum(S :: unicode:unicode_binary()) -> integer().\nappeal_sum(S)\
        \ ->\n    appeal_sum_h(S, 0, 0, 0, erlang:make_tuple(26, -1)).\n\nappeal_sum_h(<<>>,\
        \ _I, _CurrentDp, TotalAppeal, _LastPos) ->\n    TotalAppeal;\nappeal_sum_h(<<C,\
        \ Rest/binary>>, I, CurrentDp, TotalAppeal, LastPos) ->\n    CharIdx = C - $a\
        \ + 1,\n    PrevPos = element(CharIdx, LastPos),\n    NewDp = CurrentDp + (I\
        \ - PrevPos),\n    NewLastPos = setelement(CharIdx, LastPos, I),\n    appeal_sum_h(Rest,\
        \ I + 1, NewDp, TotalAppeal + NewDp, NewLastPos)."
      elixir: "defmodule Solution do\n  @spec appeal_sum(s :: String.t) :: integer\n\
        \  def appeal_sum(s) do\n    do_appeal_sum(s, 0, 0, 0, Tuple.duplicate(-1, 26))\n\
        \  end\n\n  defp do_appeal_sum(<<>>, _i, _current_dp, total_appeal, _last_pos)\
        \ do\n    total_appeal\n  end\n\n  defp do_appeal_sum(<<char, rest::binary>>,\
        \ i, current_dp, total_appeal, last_pos) do\n    char_idx = char - ?a\n    prev_pos\
        \ = elem(last_pos, char_idx)\n    new_dp = current_dp + (i - prev_pos)\n   \
        \ do_appeal_sum(rest, i + 1, new_dp, total_appeal + new_dp, put_elem(last_pos,\
        \ char_idx, i))\n  end\nend"
    approach: 'To solve this problem efficiently, we use a dynamic programming approach.
      Let $dp[i]$ represent the total appeal of all substrings ending exactly at index
      $i$. When moving from index $i-1$ to $i$, each substring ending at $i-1$ is extended
      by the character $s[i]$. If $s[i]$ has never appeared before, its inclusion increases
      the number of distinct characters in all substrings ending at $i$ by one. If $s[i]$
      previously appeared at index $j$, then for all substrings starting after index
      $j$ and ending at $i$, the character $s[i]$ is new, increasing their appeal by
      1. For substrings starting at or before index $j$, $s[i]$ was already present,
      so their appeal remains unchanged.


      The transition can be formulated as $dp[i] = dp[i-1] + (i - j)$, where $j$ is
      the index of the most recent occurrence of character $s[i]$ (defaulting to -1
      if the character has not appeared yet). By maintaining an array of the last seen
      positions for each of the 26 lowercase English letters, we can compute $dp[i]$
      in constant time for each character in the string. The final answer is the sum
      of $dp[i]$ for all $i$ from 0 to $n-1$.'
    time_complexity: O(n) where n is the length of the string. We iterate through the
      string exactly once, performing constant time operations at each step.
    space_complexity: O(1) if we consider the alphabet size constant. We only store
      an array of size 26 to track the last seen positions of each lowercase English
      letter.
    elapsed_time: 178.9535312652588
    model: gemini-3-flash-preview
    generated_at: 2026-12-23 04:19:15 UTC
---

## Problem #2262: Total Appeal of A String

**Difficulty:** Hard

**Topics:** Hash Table, String, Dynamic Programming

## Problem Description

<p>The <b>appeal</b> of a string is the number of <strong>distinct</strong> characters found in the string.</p>

<ul>
	<li>For example, the appeal of <code>&quot;abbca&quot;</code> is <code>3</code> because it has <code>3</code> distinct characters: <code>&#39;a&#39;</code>, <code>&#39;b&#39;</code>, and <code>&#39;c&#39;</code>.</li>
</ul>

<p>Given a string <code>s</code>, return <em>the <strong>total appeal of all of its <strong>substrings</strong>.</strong></em></p>

<p>A <strong>substring</strong> is a contiguous sequence of characters within a string.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;abbca&quot;
<strong>Output:</strong> 28
<strong>Explanation:</strong> The following are the substrings of &quot;abbca&quot;:
- Substrings of length 1: &quot;a&quot;, &quot;b&quot;, &quot;b&quot;, &quot;c&quot;, &quot;a&quot; have an appeal of 1, 1, 1, 1, and 1 respectively. The sum is 5.
- Substrings of length 2: &quot;ab&quot;, &quot;bb&quot;, &quot;bc&quot;, &quot;ca&quot; have an appeal of 2, 1, 2, and 2 respectively. The sum is 7.
- Substrings of length 3: &quot;abb&quot;, &quot;bbc&quot;, &quot;bca&quot; have an appeal of 2, 2, and 3 respectively. The sum is 7.
- Substrings of length 4: &quot;abbc&quot;, &quot;bbca&quot; have an appeal of 3 and 3 respectively. The sum is 6.
- Substrings of length 5: &quot;abbca&quot; has an appeal of 3. The sum is 3.
The total sum is 5 + 7 + 7 + 6 + 3 = 28.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;code&quot;
<strong>Output:</strong> 20
<strong>Explanation:</strong> The following are the substrings of &quot;code&quot;:
- Substrings of length 1: &quot;c&quot;, &quot;o&quot;, &quot;d&quot;, &quot;e&quot; have an appeal of 1, 1, 1, and 1 respectively. The sum is 4.
- Substrings of length 2: &quot;co&quot;, &quot;od&quot;, &quot;de&quot; have an appeal of 2, 2, and 2 respectively. The sum is 6.
- Substrings of length 3: &quot;cod&quot;, &quot;ode&quot; have an appeal of 3 and 3 respectively. The sum is 6.
- Substrings of length 4: &quot;code&quot; has an appeal of 4. The sum is 4.
The total sum is 4 + 6 + 6 + 4 = 20.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length &lt;= 10<sup>5</sup></code></li>
	<li><code>s</code> consists of lowercase English letters.</li>
</ul>


## Hints

1. Consider the set of substrings that end at a certain index i. Then, consider a specific alphabetic character. How do you count the number of substrings ending at index i that contain that character?

2. The number of substrings that contain the alphabetic character is equivalent to 1 plus the index of the last occurrence of the character before index i + 1.

3. The total appeal of all substrings ending at index i is the total sum of the number of substrings that contain each alphabetic character.

4. To find the total appeal of all substrings, we simply sum up the total appeal for each index.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

To solve this problem efficiently, we use a dynamic programming approach. Let $dp[i]$ represent the total appeal of all substrings ending exactly at index $i$. When moving from index $i-1$ to $i$, each substring ending at $i-1$ is extended by the character $s[i]$. If $s[i]$ has never appeared before, its inclusion increases the number of distinct characters in all substrings ending at $i$ by one. If $s[i]$ previously appeared at index $j$, then for all substrings starting after index $j$ and ending at $i$, the character $s[i]$ is new, increasing their appeal by 1. For substrings starting at or before index $j$, $s[i]$ was already present, so their appeal remains unchanged.

The transition can be formulated as $dp[i] = dp[i-1] + (i - j)$, where $j$ is the index of the most recent occurrence of character $s[i]$ (defaulting to -1 if the character has not appeared yet). By maintaining an array of the last seen positions for each of the 26 lowercase English letters, we can compute $dp[i]$ in constant time for each character in the string. The final answer is the sum of $dp[i]$ for all $i$ from 0 to $n-1$.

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
    long long appealSum(string s) {
        long long totalAppeal = 0;
        long long currentDP = 0;
        vector<int> lastPos(26, -1);
        int n = s.length();
        for (int i = 0; i < n; ++i) {
            int charIdx = s[i] - 'a';
            currentDP += (i - lastPos[charIdx]);
            totalAppeal += currentDP;
            lastPos[charIdx] = i;
        }
        return totalAppeal;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public long appealSum(String s) {
        long totalAppeal = 0;
        long currentDP = 0;
        int[] lastPos = new int[26];
        for (int i = 0; i < 26; i++) {
            lastPos[i] = -1;
        }
        int n = s.length();
        for (int i = 0; i < n; i++) {
            int charIdx = s.charAt(i) - 'a';
            currentDP += (i - lastPos[charIdx]);
            totalAppeal += currentDP;
            lastPos[charIdx] = i;
        }
        return totalAppeal;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        total_appeal = 0
        current_dp = 0
        last_pos = [-1] * 26
        for i, char in enumerate(s):
            char_idx = ord(char) - ord('a')
            current_dp += (i - last_pos[char_idx])
            total_appeal += current_dp
            last_pos[char_idx] = i
        return total_appeal
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def appealSum(self, s: str) -> int:
        total_appeal = 0
        current_dp = 0
        last_pos = [-1] * 26
        for i, char in enumerate(s):
            char_idx = ord(char) - ord('a')
            current_dp += (i - last_pos[char_idx])
            total_appeal += current_dp
            last_pos[char_idx] = i
        return total_appeal
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
long long appealSum(char* s) {
    long long total_appeal = 0;
    long long current_dp = 0;
    int last_pos[26];
    for (int i = 0; i < 26; i++) {
        last_pos[i] = -1;
    }
    for (int i = 0; s[i] != '\0'; i++) {
        int char_idx = s[i] - 'a';
        current_dp += (i - last_pos[char_idx]);
        total_appeal += current_dp;
        last_pos[char_idx] = i;
    }
    return total_appeal;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public long AppealSum(string s) {
        long totalAppeal = 0;
        long currentDp = 0;
        int[] lastPos = new int[26];
        for (int i = 0; i < 26; i++) {
            lastPos[i] = -1;
        }
        for (int i = 0; i < s.Length; i++) {
            int charIdx = s[i] - 'a';
            currentDp += (long)(i - lastPos[charIdx]);
            totalAppeal += currentDp;
            lastPos[charIdx] = i;
        }
        return totalAppeal;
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
 * @return {number}
 */
var appealSum = function(s) {
    let totalAppeal = 0;
    let currentDp = 0;
    let lastPos = new Array(26).fill(-1);
    for (let i = 0; i < s.length; i++) {
        let charIdx = s.charCodeAt(i) - 97;
        currentDp += (i - lastPos[charIdx]);
        totalAppeal += currentDp;
        lastPos[charIdx] = i;
    }
    return totalAppeal;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function appealSum(s: string): number {
    let totalAppeal: number = 0;
    let currentDP: number = 0;
    const lastPos: number[] = new Array(26).fill(-1);
    for (let i = 0; i < s.length; i++) {
        const charIdx = s.charCodeAt(i) - 97;
        currentDP += (i - lastPos[charIdx]);
        totalAppeal += currentDP;
        lastPos[charIdx] = i;
    }
    return totalAppeal;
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
     * @return Integer
     */
    function appealSum($s) {
        $totalAppeal = 0;
        $currentDP = 0;
        $lastPos = array_fill(0, 26, -1);
        $n = strlen($s);
        for ($i = 0; $i < $n; $i++) {
            $charIdx = ord($s[$i]) - 97;
            $currentDP += ($i - $lastPos[$charIdx]);
            $totalAppeal += $currentDP;
            $lastPos[$charIdx] = $i;
        }
        return $totalAppeal;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func appealSum(_ s: String) -> Int {
        var totalAppeal: Int = 0
        var currentDP: Int = 0
        var lastPos = Array(repeating: -1, count: 26)
        for (i, charCode) in s.utf8.enumerated() {
            let charIdx = Int(charCode) - 97
            currentDP += (i - lastPos[charIdx])
            totalAppeal += currentDP
            lastPos[charIdx] = i
        }
        return totalAppeal
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun appealSum(s: String): Long {
        var totalAppeal: Long = 0
        var currentDP: Long = 0
        val lastPos = IntArray(26) { -1 }
        for (i in s.indices) {
            val charIdx = s[i] - 'a'
            currentDP += (i - lastPos[charIdx]).toLong()
            totalAppeal += currentDP
            lastPos[charIdx] = i
        }
        return totalAppeal
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  int appealSum(String s) {
    int totalAppeal = 0;
    int currentDp = 0;
    List<int> lastPos = List.filled(26, -1);
    for (int i = 0; i < s.length; i++) {
      int charIdx = s.codeUnitAt(i) - 'a'.codeUnitAt(0);
      currentDp += (i - lastPos[charIdx]);
      totalAppeal += currentDp;
      lastPos[charIdx] = i;
    }
    return totalAppeal;
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func appealSum(s string) int64 {
    var totalAppeal int64 = 0
    var currentDp int64 = 0
    lastPos := make([]int, 26)
    for i := range lastPos {
        lastPos[i] = -1
    }
    for i, char := range s {
        charIdx := int(char - 'a')
        currentDp += int64(i - lastPos[charIdx])
        totalAppeal += currentDp
        lastPos[charIdx] = i
    }
    return totalAppeal
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {String} s
# @return {Integer}
def appeal_sum(s)
  total_appeal = 0
  current_dp = 0
  last_pos = Array.new(26, -1)
  s.each_char.with_index do |char, i|
    char_idx = char.ord - 'a'.ord
    current_dp += (i - last_pos[char_idx])
    total_appeal += current_dp
    last_pos[char_idx] = i
  end
  total_appeal
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def appealSum(s: String): Long = {
        var totalAppeal: Long = 0
        var currentDp: Long = 0
        val lastPos = Array.fill(26)(-1)
        for (i <- 0 until s.length) {
            val charIdx = s.charAt(i) - 'a'
            currentDp += (i - lastPos(charIdx))
            totalAppeal += currentDp
            lastPos(charIdx) = i
        }
        totalAppeal
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn appeal_sum(s: String) -> i64 {
        let mut total_appeal: i64 = 0;
        let mut current_dp: i64 = 0;
        let mut last_pos = [-1i32; 26];
        for (i, b) in s.bytes().enumerate() {
            let char_idx = (b - b'a') as usize;
            let i_i32 = i as i32;
            current_dp += (i_i32 - last_pos[char_idx]) as i64;
            total_appeal += current_dp;
            last_pos[char_idx] = i_i32;
        }
        total_appeal
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (appeal-sum s)
  (-> string? exact-integer?)
  (let ([last-pos (make-vector 26 -1)]
        [n (string-length s)])
    (let-values ([(total-appeal current-dp)
                  (for/fold ([total-appeal 0]
                             [current-dp 0])
                            ([i (in-range n)])
                    (let* ([char-idx (- (char->integer (string-ref s i)) (char->integer #\a))]
                           [prev-pos (vector-ref last-pos char-idx)]
                           [new-dp (+ current-dp (- i prev-pos))])
                      (vector-set! last-pos char-idx i)
                      (values (+ total-appeal new-dp) new-dp)))])
      total-appeal)))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec appeal_sum(S :: unicode:unicode_binary()) -> integer().
appeal_sum(S) ->
    appeal_sum_h(S, 0, 0, 0, erlang:make_tuple(26, -1)).

appeal_sum_h(<<>>, _I, _CurrentDp, TotalAppeal, _LastPos) ->
    TotalAppeal;
appeal_sum_h(<<C, Rest/binary>>, I, CurrentDp, TotalAppeal, LastPos) ->
    CharIdx = C - $a + 1,
    PrevPos = element(CharIdx, LastPos),
    NewDp = CurrentDp + (I - PrevPos),
    NewLastPos = setelement(CharIdx, LastPos, I),
    appeal_sum_h(Rest, I + 1, NewDp, TotalAppeal + NewDp, NewLastPos).
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec appeal_sum(s :: String.t) :: integer
  def appeal_sum(s) do
    do_appeal_sum(s, 0, 0, 0, Tuple.duplicate(-1, 26))
  end

  defp do_appeal_sum(<<>>, _i, _current_dp, total_appeal, _last_pos) do
    total_appeal
  end

  defp do_appeal_sum(<<char, rest::binary>>, i, current_dp, total_appeal, last_pos) do
    char_idx = char - ?a
    prev_pos = elem(last_pos, char_idx)
    new_dp = current_dp + (i - prev_pos)
    do_appeal_sum(rest, i + 1, new_dp, total_appeal + new_dp, put_elem(last_pos, char_idx, i))
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(n) where n is the length of the string. We iterate through the string exactly once, performing constant time operations at each step.
- **Space Complexity:** O(1) if we consider the alphabet size constant. We only store an array of size 26 to track the last seen positions of each lowercase English letter.
