---
layout: post
title: "First Matching Character From Both Ends"
date: 2026-12-04 09:00:00 +0900
categories: [LeetCode, Easy]
tags: ["Two Pointers", "String"]
difficulty: Easy
leetcode_url: https://leetcode.com/problems/first-matching-character-from-both-ends/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    int firstMatchingIndex(string s) {\n    \
        \    int n = s.length();\n        for (int i = 0; i < n; i++) {\n          \
        \  if (s[i] == s[n - i - 1]) {\n                return i;\n            }\n \
        \       }\n        return -1;\n    }\n};"
      java: "class Solution {\n    public int firstMatchingIndex(String s) {\n     \
        \   int n = s.length();\n        for (int i = 0; i < n; i++) {\n           \
        \ if (s.charAt(i) == s.charAt(n - i - 1)) {\n                return i;\n   \
        \         }\n        }\n        return -1;\n    }\n}"
      python: "class Solution(object):\n    def firstMatchingIndex(self, s):\n     \
        \   \"\"\"\n        :type s: str\n        :rtype: int\n        \"\"\"\n    \
        \    n = len(s)\n        for i in range(n):\n            if s[i] == s[n - i\
        \ - 1]:\n                return i\n        return -1"
      python3: "class Solution:\n    def firstMatchingIndex(self, s: str) -> int:\n\
        \        n = len(s)\n        for i in range(n):\n            if s[i] == s[n\
        \ - i - 1]:\n                return i\n        return -1"
      c: "int firstMatchingIndex(char* s) {\n    int n = 0;\n    while (s[n] != '\\\
        0') {\n        n++;\n    }\n    for (int i = 0; i < n; i++) {\n        if (s[i]\
        \ == s[n - i - 1]) {\n            return i;\n        }\n    }\n    return -1;\n\
        }"
      csharp: "public class Solution {\n    public int FirstMatchingIndex(string s)\
        \ {\n        int n = s.Length;\n        for (int i = 0; i < n; i++) {\n    \
        \        if (s[i] == s[n - i - 1]) {\n                return i;\n          \
        \  }\n        }\n        return -1;\n    }\n}"
      javascript: "/**\n * @param {string} s\n * @return {number}\n */\nvar firstMatchingIndex\
        \ = function(s) {\n    let n = s.length;\n    for (let i = 0; i < n; i++) {\n\
        \        if (s[i] === s[n - i - 1]) {\n            return i;\n        }\n  \
        \  }\n    return -1;\n};"
      typescript: "function firstMatchingIndex(s: string): number {\n    const n = s.length;\n\
        \    for (let i = 0; i < n; i++) {\n        if (s[i] === s[n - i - 1]) {\n \
        \           return i;\n        }\n    }\n    return -1;\n};"
      php: "class Solution {\n\n    /**\n     * @param String $s\n     * @return Integer\n\
        \     */\n    function firstMatchingIndex($s) {\n        $n = strlen($s);\n\
        \        for ($i = 0; $i < $n; $i++) {\n            if ($s[$i] === $s[$n - $i\
        \ - 1]) {\n                return $i;\n            }\n        }\n        return\
        \ -1;\n    }\n}"
      swift: "class Solution {\n    func firstMatchingIndex(_ s: String) -> Int {\n\
        \        let n = s.count\n        let chars = Array(s)\n        for i in 0..<n\
        \ {\n            if chars[i] == chars[n - i - 1] {\n                return i\n\
        \            }\n        }\n        return -1\n    }\n}"
      kotlin: "class Solution {\n    fun firstMatchingIndex(s: String): Int {\n    \
        \    val n = s.length\n        for (i in 0 until n) {\n            if (s[i]\
        \ == s[n - i - 1]) {\n                return i\n            }\n        }\n \
        \       return -1\n    }\n}"
      dart: "class Solution {\n  int firstMatchingIndex(String s) {\n    int n = s.length;\n\
        \    for (int i = 0; i < n; i++) {\n      if (s[i] == s[n - i - 1]) {\n    \
        \    return i;\n      }\n    }\n    return -1;\n  }\n}"
      go: "func firstMatchingIndex(s string) int {\n    n := len(s)\n    for i := 0;\
        \ i < n; i++ {\n        if s[i] == s[n - i - 1] {\n            return i\n  \
        \      }\n    }\n    return -1\n}"
      ruby: "# @param {String} s\n# @return {Integer}\ndef first_matching_index(s)\n\
        \  n = s.length\n  (0...n).each do |i|\n    return i if s[i] == s[n - i - 1]\n\
        \  end\n  -1\nend"
      scala: "object Solution {\n    def firstMatchingIndex(s: String): Int = {\n  \
        \      val n = s.length\n        (0 until n).find(i => s(i) == s(n - i - 1)).getOrElse(-1)\n\
        \    }\n}"
      rust: "impl Solution {\n    pub fn first_matching_index(s: String) -> i32 {\n\
        \        let n = s.len();\n        let bytes = s.as_bytes();\n        for i\
        \ in 0..n {\n            if bytes[i] == bytes[n - i - 1] {\n               \
        \ return i as i32;\n            }\n        }\n        -1\n    }\n}"
      racket: "(define/contract (first-matching-index s)\n  (-> string? exact-integer?)\n\
        \  (let ([n (string-length s)])\n    (let loop ([i 0])\n      (if (< i n)\n\
        \          (if (char=? (string-ref s i) (string-ref s (- n i 1)))\n        \
        \      i\n              (loop (+ i 1)))\n          -1))))"
      erlang: "-spec first_matching_index(S :: unicode:unicode_binary()) -> integer().\n\
        first_matching_index(S) ->\n  N = byte_size(S),\n  Loop = fun L(I) ->\n    case\
        \ I < N of\n      true ->\n        case binary:at(S, I) =:= binary:at(S, N -\
        \ I - 1) of\n          true -> I;\n          false -> L(I + 1)\n        end;\n\
        \      false -> -1\n    end\n  end,\n  Loop(0)."
      elixir: "defmodule Solution do\n  @spec first_matching_index(s :: String.t) ::\
        \ integer\n  def first_matching_index(s) do\n    n = String.length(s)\n    Enum.find(0..(n\
        \ - 1), -1, fn i ->\n      String.at(s, i) == String.at(s, n - i - 1)\n    end)\n\
        \  end\nend"
    approach: 'The algorithm employs a linear scan starting from the beginning of the
      string to evaluate every possible index $i$ from 0 to $n-1$. For each index, it
      compares the character at position $i$ with its symmetric counterpart at index
      $n - i - 1$, where $n$ is the length of the string. By iterating through the indices
      in increasing order, we ensure that the first match found is the smallest index
      satisfying the matching condition.


      This approach effectively checks for symmetry relative to the string''s center.
      In strings with an odd length, the middle element always coincides with its own
      mirrored position ($i = n - i - 1$), meaning a match will always be found at or
      before that middle point. If the scan finishes without finding any pair of identical
      characters at mirrored positions, the function returns -1 to indicate no valid
      index exists.'
    time_complexity: O(n), where n is the length of the string. The algorithm performs
      a single linear pass through the string, with each comparison and index calculation
      taking constant time.
    space_complexity: O(1), as the algorithm only uses a fixed amount of extra space
      for integer variables regardless of the input string length.
    elapsed_time: 138.93962574005127
    model: gemini-3-flash-preview
    generated_at: '2026-12-04 12:20:37 '
---

## Problem #3884: First Matching Character From Both Ends

**Difficulty:** Easy

**Topics:** Two Pointers, String

## Problem Description

<p>You are given a string <code>s</code> of length <code>n</code> consisting of lowercase English letters.</p>

<p>Return the smallest index <code>i</code> such that <code>s[i] == s[n - i - 1]</code>.</p>

<p>If no such index exists, return -1.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = &quot;abcacbd&quot;</span></p>

<p><strong>Output:</strong> <span class="example-io">1</span></p>

<p><strong>Explanation:</strong></p>

<p>At index <code>i = 1</code>, <code>s[1]</code> and <code>s[5]</code> are both <code>&#39;b&#39;</code>.</p>

<p>No smaller index satisfies the condition, so the answer is 1.</p>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = &quot;abc&quot;</span></p>

<p><strong>Output:</strong> <span class="example-io">1</span></p>

<p><strong>Explanation:</strong></p>

<p>​​​​​​​At index <code>i = 1</code>, the two compared positions coincide, so both characters are <code>&#39;b&#39;</code>.</p>

<p>No smaller index satisfies the condition, so the answer is 1.</p>
</div>

<p><strong class="example">Example 3:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = &quot;abcdab&quot;</span></p>

<p><strong>Output:</strong> <span class="example-io">-1</span></p>

<p><strong>Explanation:</strong></p>

<p>​​​​​​​For every index <code>i</code>, the characters at positions <code>i</code> and <code>n - i - 1</code> are different.</p>

<p>Therefore, no valid index exists, so the answer is -1.</p>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= n == s.length &lt;= 100</code></li>
	<li><code>s</code> consists of lowercase English letters.</li>
</ul>


## Hints

1. Use two pointers

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The algorithm employs a linear scan starting from the beginning of the string to evaluate every possible index $i$ from 0 to $n-1$. For each index, it compares the character at position $i$ with its symmetric counterpart at index $n - i - 1$, where $n$ is the length of the string. By iterating through the indices in increasing order, we ensure that the first match found is the smallest index satisfying the matching condition.

This approach effectively checks for symmetry relative to the string's center. In strings with an odd length, the middle element always coincides with its own mirrored position ($i = n - i - 1$), meaning a match will always be found at or before that middle point. If the scan finishes without finding any pair of identical characters at mirrored positions, the function returns -1 to indicate no valid index exists.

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
    int firstMatchingIndex(string s) {
        int n = s.length();
        for (int i = 0; i < n; i++) {
            if (s[i] == s[n - i - 1]) {
                return i;
            }
        }
        return -1;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public int firstMatchingIndex(String s) {
        int n = s.length();
        for (int i = 0; i < n; i++) {
            if (s.charAt(i) == s.charAt(n - i - 1)) {
                return i;
            }
        }
        return -1;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def firstMatchingIndex(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i
        return -1
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i
        return -1
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
int firstMatchingIndex(char* s) {
    int n = 0;
    while (s[n] != '\0') {
        n++;
    }
    for (int i = 0; i < n; i++) {
        if (s[i] == s[n - i - 1]) {
            return i;
        }
    }
    return -1;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public int FirstMatchingIndex(string s) {
        int n = s.Length;
        for (int i = 0; i < n; i++) {
            if (s[i] == s[n - i - 1]) {
                return i;
            }
        }
        return -1;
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
var firstMatchingIndex = function(s) {
    let n = s.length;
    for (let i = 0; i < n; i++) {
        if (s[i] === s[n - i - 1]) {
            return i;
        }
    }
    return -1;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function firstMatchingIndex(s: string): number {
    const n = s.length;
    for (let i = 0; i < n; i++) {
        if (s[i] === s[n - i - 1]) {
            return i;
        }
    }
    return -1;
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
    function firstMatchingIndex($s) {
        $n = strlen($s);
        for ($i = 0; $i < $n; $i++) {
            if ($s[$i] === $s[$n - $i - 1]) {
                return $i;
            }
        }
        return -1;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func firstMatchingIndex(_ s: String) -> Int {
        let n = s.count
        let chars = Array(s)
        for i in 0..<n {
            if chars[i] == chars[n - i - 1] {
                return i
            }
        }
        return -1
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun firstMatchingIndex(s: String): Int {
        val n = s.length
        for (i in 0 until n) {
            if (s[i] == s[n - i - 1]) {
                return i
            }
        }
        return -1
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  int firstMatchingIndex(String s) {
    int n = s.length;
    for (int i = 0; i < n; i++) {
      if (s[i] == s[n - i - 1]) {
        return i;
      }
    }
    return -1;
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func firstMatchingIndex(s string) int {
    n := len(s)
    for i := 0; i < n; i++ {
        if s[i] == s[n - i - 1] {
            return i
        }
    }
    return -1
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {String} s
# @return {Integer}
def first_matching_index(s)
  n = s.length
  (0...n).each do |i|
    return i if s[i] == s[n - i - 1]
  end
  -1
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def firstMatchingIndex(s: String): Int = {
        val n = s.length
        (0 until n).find(i => s(i) == s(n - i - 1)).getOrElse(-1)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn first_matching_index(s: String) -> i32 {
        let n = s.len();
        let bytes = s.as_bytes();
        for i in 0..n {
            if bytes[i] == bytes[n - i - 1] {
                return i as i32;
            }
        }
        -1
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (first-matching-index s)
  (-> string? exact-integer?)
  (let ([n (string-length s)])
    (let loop ([i 0])
      (if (< i n)
          (if (char=? (string-ref s i) (string-ref s (- n i 1)))
              i
              (loop (+ i 1)))
          -1))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec first_matching_index(S :: unicode:unicode_binary()) -> integer().
first_matching_index(S) ->
  N = byte_size(S),
  Loop = fun L(I) ->
    case I < N of
      true ->
        case binary:at(S, I) =:= binary:at(S, N - I - 1) of
          true -> I;
          false -> L(I + 1)
        end;
      false -> -1
    end
  end,
  Loop(0).
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec first_matching_index(s :: String.t) :: integer
  def first_matching_index(s) do
    n = String.length(s)
    Enum.find(0..(n - 1), -1, fn i ->
      String.at(s, i) == String.at(s, n - i - 1)
    end)
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(n), where n is the length of the string. The algorithm performs a single linear pass through the string, with each comparison and index calculation taking constant time.
- **Space Complexity:** O(1), as the algorithm only uses a fixed amount of extra space for integer variables regardless of the input string length.
