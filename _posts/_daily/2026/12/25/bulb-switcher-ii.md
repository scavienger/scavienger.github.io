---
layout: post
title: "Bulb Switcher II"
date: 2026-12-25 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["Math", "Bit Manipulation", "Depth-First Search", "Breadth-First Search"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/bulb-switcher-ii/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    int flipLights(int n, int presses) {\n  \
        \      if (presses == 0) return 1;\n        if (n == 1) return 2;\n        if\
        \ (n == 2) return presses == 1 ? 3 : 4;\n        if (presses == 1) return 4;\n\
        \        if (presses == 2) return 7;\n        return 8;\n    }\n};"
      java: "class Solution {\n    public int flipLights(int n, int presses) {\n   \
        \     if (presses == 0) return 1;\n        if (n == 1) return 2;\n        if\
        \ (n == 2) return presses == 1 ? 3 : 4;\n        if (presses == 1) return 4;\n\
        \        if (presses == 2) return 7;\n        return 8;\n    }\n}"
      python: "class Solution(object):\n    def flipLights(self, n, presses):\n    \
        \    \"\"\"\n        :type n: int\n        :type presses: int\n        :rtype:\
        \ int\n        \"\"\"\n        if presses == 0:\n            return 1\n    \
        \    if n == 1:\n            return 2\n        if n == 2:\n            return\
        \ 3 if presses == 1 else 4\n        if presses == 1:\n            return 4\n\
        \        if presses == 2:\n            return 7\n        return 8"
      python3: "class Solution:\n    def flipLights(self, n: int, presses: int) -> int:\n\
        \        if presses == 0:\n            return 1\n        if n == 1:\n      \
        \      return 2\n        if n == 2:\n            return 3 if presses == 1 else\
        \ 4\n        if presses == 1:\n            return 4\n        if presses == 2:\n\
        \            return 7\n        return 8"
      c: "int flipLights(int n, int presses) {\n    if (presses == 0) return 1;\n  \
        \  if (n == 1) return 2;\n    if (n == 2) return presses == 1 ? 3 : 4;\n   \
        \ if (presses == 1) return 4;\n    if (presses == 2) return 7;\n    return 8;\n\
        }"
      csharp: "public class Solution {\n    public int FlipLights(int n, int presses)\
        \ {\n        if (presses == 0) return 1;\n        if (n == 1) return 2;\n  \
        \      if (n == 2) return presses == 1 ? 3 : 4;\n        if (presses == 1) return\
        \ 4;\n        if (presses == 2) return 7;\n        return 8;\n    }\n}"
      javascript: "/**\n * @param {number} n\n * @param {number} presses\n * @return\
        \ {number}\n */\nvar flipLights = function(n, presses) {\n    if (presses ===\
        \ 0) return 1;\n    if (n === 1) return 2;\n    if (n === 2) return presses\
        \ === 1 ? 3 : 4;\n    if (presses === 1) return 4;\n    if (presses === 2) return\
        \ 7;\n    return 8;\n};"
      typescript: "function flipLights(n: number, presses: number): number {\n    if\
        \ (presses === 0) return 1;\n    if (n === 1) return 2;\n    if (n === 2) return\
        \ presses === 1 ? 3 : 4;\n    if (presses === 1) return 4;\n    if (presses\
        \ === 2) return 7;\n    return 8;\n}"
      php: "class Solution {\n\n    /**\n     * @param Integer $n\n     * @param Integer\
        \ $presses\n     * @return Integer\n     */\n    function flipLights($n, $presses)\
        \ {\n        if ($presses == 0) return 1;\n        if ($n == 1) return 2;\n\
        \        if ($n == 2) return $presses == 1 ? 3 : 4;\n        if ($presses ==\
        \ 1) return 4;\n        if ($presses == 2) return 7;\n        return 8;\n  \
        \  }\n}"
      swift: "class Solution {\n    func flipLights(_ n: Int, _ presses: Int) -> Int\
        \ {\n        if presses == 0 {\n            return 1\n        }\n        if\
        \ n == 1 {\n            return 2\n        }\n        if n == 2 {\n         \
        \   return presses == 1 ? 3 : 4\n        }\n        if presses == 1 {\n    \
        \        return 4\n        }\n        if presses == 2 {\n            return\
        \ 7\n        }\n        return 8\n    }\n}"
      kotlin: "class Solution {\n    fun flipLights(n: Int, presses: Int): Int {\n \
        \       if (presses == 0) return 1\n        if (n == 1) return 2\n        if\
        \ (n == 2) return if (presses == 1) 3 else 4\n        if (presses == 1) return\
        \ 4\n        if (presses == 2) return 7\n        return 8\n    }\n}"
      dart: "class Solution {\n  int flipLights(int n, int presses) {\n    if (presses\
        \ == 0) return 1;\n    if (n == 1) return 2;\n    if (n == 2) return presses\
        \ == 1 ? 3 : 4;\n    if (presses == 1) return 4;\n    if (presses == 2) return\
        \ 7;\n    return 8;\n  }\n}"
      go: "func flipLights(n int, presses int) int {\n    if presses == 0 {\n      \
        \  return 1\n    }\n    if n == 1 {\n        return 2\n    }\n    if n == 2\
        \ {\n        if presses == 1 {\n            return 3\n        }\n        return\
        \ 4\n    }\n    if presses == 1 {\n        return 4\n    }\n    if presses ==\
        \ 2 {\n        return 7\n    }\n    return 8\n}"
      ruby: "# @param {Integer} n\n# @param {Integer} presses\n# @return {Integer}\n\
        def flip_lights(n, presses)\n  return 1 if presses == 0\n  return 2 if n ==\
        \ 1\n  return presses == 1 ? 3 : 4 if n == 2\n  return 4 if presses == 1\n \
        \ return 7 if presses == 2\n  8\nend"
      scala: "object Solution {\n    def flipLights(n: Int, presses: Int): Int = {\n\
        \        if (presses == 0) 1\n        else if (n == 1) 2\n        else if (n\
        \ == 2) if (presses == 1) 3 else 4\n        else if (presses == 1) 4\n     \
        \   else if (presses == 2) 7\n        else 8\n    }\n}"
      rust: "impl Solution {\n    pub fn flip_lights(n: i32, presses: i32) -> i32 {\n\
        \        if presses == 0 {\n            return 1;\n        }\n        if n ==\
        \ 1 {\n            return 2;\n        }\n        if n == 2 {\n            return\
        \ if presses == 1 { 3 } else { 4 };\n        }\n        if presses == 1 {\n\
        \            return 4;\n        }\n        if presses == 2 {\n            return\
        \ 7;\n        }\n        8\n    }\n}"
      racket: "(define/contract (flip-lights n presses)\n  (-> exact-integer? exact-integer?\
        \ exact-integer?)\n  (cond\n    [(= presses 0) 1]\n    [(= n 1) 2]\n    [(=\
        \ n 2) (if (= presses 1) 3 4)]\n    [(= presses 1) 4]\n    [(= presses 2) 7]\n\
        \    [else 8]))"
      erlang: '-spec flip_lights(N :: integer(), Presses :: integer()) -> integer().

        flip_lights(_N, 0) -> 1;

        flip_lights(1, _Presses) -> 2;

        flip_lights(2, 1) -> 3;

        flip_lights(2, _Presses) -> 4;

        flip_lights(_N, 1) -> 4;

        flip_lights(_N, 2) -> 7;

        flip_lights(_N, _Presses) -> 8.'
      elixir: "defmodule Solution do\n  @spec flip_lights(n :: integer, presses :: integer)\
        \ :: integer\n  def flip_lights(_n, 0), do: 1\n  def flip_lights(1, _presses),\
        \ do: 2\n  def flip_lights(2, 1), do: 3\n  def flip_lights(2, _presses), do:\
        \ 4\n  def flip_lights(_n, 1), do: 4\n  def flip_lights(_n, 2), do: 7\n  def\
        \ flip_lights(_n, _presses), do: 8\nend"
    approach: 'The state of each bulb is periodic with period 6 because the operations
      depend only on the index modulo 2 and modulo 3. More specifically, the status
      of the first 3 bulbs uniquely determines the status of all other bulbs. Furthermore,
      pressing any button twice is equivalent to not pressing it at all, and pressing
      Button 1 followed by Button 2 produces the exact same effect as pressing Button
      3. As a result, we can simplify the problem by capping $n$ at $\min(n, 3)$ and
      analyzing the small number of possible states based on the values of $n$ and $presses$.


      When $presses = 0$, no changes occur, resulting in exactly 1 state. For $n = 1$,
      any press can toggle the single bulb, leading to 2 possible states for $presses
      \ge 1$. For $n = 2$, there are 3 possible states when $presses = 1$, and all 4
      states can be reached when $presses \ge 2$. For $n \ge 3$, the number of reachable
      configurations is 4 when $presses = 1$, 7 when $presses = 2$, and all 8 linearly
      independent configurations become reachable when $presses \ge 3$.'
    time_complexity: O(1) because the problem reduces to a constant number of conditional
      checks based on small capped values of $n$ and $presses$.
    space_complexity: O(1) since no additional memory or data structures are allocated.
    elapsed_time: 489.80949544906616
    model: gemini-3.8-flash
    generated_at: 2026-12-25 04:10:00 UTC
---

## Problem #672: Bulb Switcher II

**Difficulty:** Medium

**Topics:** Math, Bit Manipulation, Depth-First Search, Breadth-First Search

## Problem Description

<p>There is a room with <code>n</code> bulbs labeled from <code>1</code> to <code>n</code> that all are turned on initially, and <strong>four buttons</strong> on the wall. Each of the four buttons has a different functionality where:</p>

<ul>
	<li><strong>Button 1:</strong> Flips the status of all the bulbs.</li>
	<li><strong>Button 2:</strong> Flips the status of all the bulbs with even labels (i.e., <code>2, 4, ...</code>).</li>
	<li><strong>Button 3:</strong> Flips the status of all the bulbs with odd labels (i.e., <code>1, 3, ...</code>).</li>
	<li><strong>Button 4:</strong> Flips the status of all the bulbs with a label <code>j = 3k + 1</code> where <code>k = 0, 1, 2, ...</code> (i.e., <code>1, 4, 7, 10, ...</code>).</li>
</ul>

<p>You must make <strong>exactly</strong> <code>presses</code> button presses in total. For each press, you may pick <strong>any</strong> of the four buttons to press.</p>

<p>Given the two integers <code>n</code> and <code>presses</code>, return <em>the number of <strong>different possible statuses</strong> after performing all </em><code>presses</code><em> button presses</em>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> n = 1, presses = 1
<strong>Output:</strong> 2
<strong>Explanation:</strong> Status can be:
- [off] by pressing button 1
- [on] by pressing button 2
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> n = 2, presses = 1
<strong>Output:</strong> 3
<strong>Explanation:</strong> Status can be:
- [off, off] by pressing button 1
- [on, off] by pressing button 2
- [off, on] by pressing button 3
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> n = 3, presses = 1
<strong>Output:</strong> 4
<strong>Explanation:</strong> Status can be:
- [off, off, off] by pressing button 1
- [on, off, on] by pressing button 2
- [off, on, off] by pressing button 3
- [off, on, on] by pressing button 4
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= n &lt;= 1000</code></li>
	<li><code>0 &lt;= presses &lt;= 1000</code></li>
</ul>


## ✨ AI-Generated Solution (gemini-3.8-flash)

### Approach

The state of each bulb is periodic with period 6 because the operations depend only on the index modulo 2 and modulo 3. More specifically, the status of the first 3 bulbs uniquely determines the status of all other bulbs. Furthermore, pressing any button twice is equivalent to not pressing it at all, and pressing Button 1 followed by Button 2 produces the exact same effect as pressing Button 3. As a result, we can simplify the problem by capping $n$ at $\min(n, 3)$ and analyzing the small number of possible states based on the values of $n$ and $presses$.

When $presses = 0$, no changes occur, resulting in exactly 1 state. For $n = 1$, any press can toggle the single bulb, leading to 2 possible states for $presses \ge 1$. For $n = 2$, there are 3 possible states when $presses = 1$, and all 4 states can be reached when $presses \ge 2$. For $n \ge 3$, the number of reachable configurations is 4 when $presses = 1$, 7 when $presses = 2$, and all 8 linearly independent configurations become reachable when $presses \ge 3$.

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
    int flipLights(int n, int presses) {
        if (presses == 0) return 1;
        if (n == 1) return 2;
        if (n == 2) return presses == 1 ? 3 : 4;
        if (presses == 1) return 4;
        if (presses == 2) return 7;
        return 8;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public int flipLights(int n, int presses) {
        if (presses == 0) return 1;
        if (n == 1) return 2;
        if (n == 2) return presses == 1 ? 3 : 4;
        if (presses == 1) return 4;
        if (presses == 2) return 7;
        return 8;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def flipLights(self, n, presses):
        """
        :type n: int
        :type presses: int
        :rtype: int
        """
        if presses == 0:
            return 1
        if n == 1:
            return 2
        if n == 2:
            return 3 if presses == 1 else 4
        if presses == 1:
            return 4
        if presses == 2:
            return 7
        return 8
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1
        if n == 1:
            return 2
        if n == 2:
            return 3 if presses == 1 else 4
        if presses == 1:
            return 4
        if presses == 2:
            return 7
        return 8
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
int flipLights(int n, int presses) {
    if (presses == 0) return 1;
    if (n == 1) return 2;
    if (n == 2) return presses == 1 ? 3 : 4;
    if (presses == 1) return 4;
    if (presses == 2) return 7;
    return 8;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public int FlipLights(int n, int presses) {
        if (presses == 0) return 1;
        if (n == 1) return 2;
        if (n == 2) return presses == 1 ? 3 : 4;
        if (presses == 1) return 4;
        if (presses == 2) return 7;
        return 8;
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
 * @param {number} presses
 * @return {number}
 */
var flipLights = function(n, presses) {
    if (presses === 0) return 1;
    if (n === 1) return 2;
    if (n === 2) return presses === 1 ? 3 : 4;
    if (presses === 1) return 4;
    if (presses === 2) return 7;
    return 8;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function flipLights(n: number, presses: number): number {
    if (presses === 0) return 1;
    if (n === 1) return 2;
    if (n === 2) return presses === 1 ? 3 : 4;
    if (presses === 1) return 4;
    if (presses === 2) return 7;
    return 8;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
class Solution {

    /**
     * @param Integer $n
     * @param Integer $presses
     * @return Integer
     */
    function flipLights($n, $presses) {
        if ($presses == 0) return 1;
        if ($n == 1) return 2;
        if ($n == 2) return $presses == 1 ? 3 : 4;
        if ($presses == 1) return 4;
        if ($presses == 2) return 7;
        return 8;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func flipLights(_ n: Int, _ presses: Int) -> Int {
        if presses == 0 {
            return 1
        }
        if n == 1 {
            return 2
        }
        if n == 2 {
            return presses == 1 ? 3 : 4
        }
        if presses == 1 {
            return 4
        }
        if presses == 2 {
            return 7
        }
        return 8
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun flipLights(n: Int, presses: Int): Int {
        if (presses == 0) return 1
        if (n == 1) return 2
        if (n == 2) return if (presses == 1) 3 else 4
        if (presses == 1) return 4
        if (presses == 2) return 7
        return 8
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  int flipLights(int n, int presses) {
    if (presses == 0) return 1;
    if (n == 1) return 2;
    if (n == 2) return presses == 1 ? 3 : 4;
    if (presses == 1) return 4;
    if (presses == 2) return 7;
    return 8;
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func flipLights(n int, presses int) int {
    if presses == 0 {
        return 1
    }
    if n == 1 {
        return 2
    }
    if n == 2 {
        if presses == 1 {
            return 3
        }
        return 4
    }
    if presses == 1 {
        return 4
    }
    if presses == 2 {
        return 7
    }
    return 8
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer} n
# @param {Integer} presses
# @return {Integer}
def flip_lights(n, presses)
  return 1 if presses == 0
  return 2 if n == 1
  return presses == 1 ? 3 : 4 if n == 2
  return 4 if presses == 1
  return 7 if presses == 2
  8
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def flipLights(n: Int, presses: Int): Int = {
        if (presses == 0) 1
        else if (n == 1) 2
        else if (n == 2) if (presses == 1) 3 else 4
        else if (presses == 1) 4
        else if (presses == 2) 7
        else 8
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn flip_lights(n: i32, presses: i32) -> i32 {
        if presses == 0 {
            return 1;
        }
        if n == 1 {
            return 2;
        }
        if n == 2 {
            return if presses == 1 { 3 } else { 4 };
        }
        if presses == 1 {
            return 4;
        }
        if presses == 2 {
            return 7;
        }
        8
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (flip-lights n presses)
  (-> exact-integer? exact-integer? exact-integer?)
  (cond
    [(= presses 0) 1]
    [(= n 1) 2]
    [(= n 2) (if (= presses 1) 3 4)]
    [(= presses 1) 4]
    [(= presses 2) 7]
    [else 8]))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec flip_lights(N :: integer(), Presses :: integer()) -> integer().
flip_lights(_N, 0) -> 1;
flip_lights(1, _Presses) -> 2;
flip_lights(2, 1) -> 3;
flip_lights(2, _Presses) -> 4;
flip_lights(_N, 1) -> 4;
flip_lights(_N, 2) -> 7;
flip_lights(_N, _Presses) -> 8.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec flip_lights(n :: integer, presses :: integer) :: integer
  def flip_lights(_n, 0), do: 1
  def flip_lights(1, _presses), do: 2
  def flip_lights(2, 1), do: 3
  def flip_lights(2, _presses), do: 4
  def flip_lights(_n, 1), do: 4
  def flip_lights(_n, 2), do: 7
  def flip_lights(_n, _presses), do: 8
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(1) because the problem reduces to a constant number of conditional checks based on small capped values of $n$ and $presses$.
- **Space Complexity:** O(1) since no additional memory or data structures are allocated.
