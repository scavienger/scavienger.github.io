---
layout: post
title: "Bulb Switcher"
date: 2026-12-24 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["Math", "Brainteaser"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/bulb-switcher/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    int bulbSwitch(int n) {\n        return sqrt(n);\n\
        \    }\n};"
      java: "class Solution {\n    public int bulbSwitch(int n) {\n        return (int)\
        \ Math.sqrt(n);\n    }\n}"
      python: "import math\n\nclass Solution(object):\n    def bulbSwitch(self, n):\n\
        \        \"\"\"\n        :type n: int\n        :rtype: int\n        \"\"\"\n\
        \        return int(math.isqrt(n))"
      python3: "import math\n\nclass Solution:\n    def bulbSwitch(self, n: int) ->\
        \ int:\n        return math.isqrt(n)"
      c: "int bulbSwitch(int n) {\n    return (int)sqrt(n);\n}"
      csharp: "public class Solution {\n    public int BulbSwitch(int n) {\n       \
        \ return (int)System.Math.Sqrt(n);\n    }\n}"
      javascript: "/**\n * @param {number} n\n * @return {number}\n */\nvar bulbSwitch\
        \ = function(n) {\n    return Math.floor(Math.sqrt(n));\n};"
      typescript: "function bulbSwitch(n: number): number {\n    return Math.floor(Math.sqrt(n));\n\
        };"
      php: "class Solution {\n\n    /**\n     * @param Integer $n\n     * @return Integer\n\
        \     */\n    function bulbSwitch($n) {\n        return (int)sqrt($n);\n   \
        \ }\n}"
      swift: "class Solution {\n    func bulbSwitch(_ n: Int) -> Int {\n        return\
        \ Int(Double(n).squareRoot())\n    }\n}"
      kotlin: "class Solution {\n    fun bulbSwitch(n: Int): Int {\n        return Math.sqrt(n.toDouble()).toInt()\n\
        \    }\n}"
      dart: "import 'dart:math';\n\nclass Solution {\n  int bulbSwitch(int n) {\n  \
        \  return sqrt(n).toInt();\n  }\n}"
      go: "import \"math\"\n\nfunc bulbSwitch(n int) int {\n    return int(math.Sqrt(float64(n)))\n\
        }"
      ruby: "# @param {Integer} n\n# @return {Integer}\ndef bulb_switch(n)\n    Integer.sqrt(n)\n\
        end"
      scala: "object Solution {\n    def bulbSwitch(n: Int): Int = {\n        math.sqrt(n).toInt\n\
        \    }\n}"
      rust: "impl Solution {\n    pub fn bulb_switch(n: i32) -> i32 {\n        (n as\
        \ f64).sqrt() as i32\n    }\n}"
      racket: "(define/contract (bulb-switch n)\n  (-> exact-integer? exact-integer?)\n\
        \  (integer-sqrt n)\n  )"
      erlang: "-spec bulb_switch(N :: integer()) -> integer().\nbulb_switch(N) ->\n\
        \  trunc(math:sqrt(N))."
      elixir: "defmodule Solution do\n  @spec bulb_switch(n :: integer) :: integer\n\
        \  def bulb_switch(n) do\n    n |> :math.sqrt() |> trunc()\n  end\nend"
    approach: 'A bulb at position k (1-indexed) is toggled in round i if and only if
      i divides k. Thus, the total number of times bulb k is toggled equals the number
      of distinct divisors of k. Since all bulbs start in the off state, a bulb ends
      up on if and only if it has been toggled an odd number of times, which requires
      k to have an odd number of divisors.


      Divisors of an integer typically come in pairs (d, k / d). The only time a divisor
      pairs with itself is when d * d = k, meaning k is a perfect square. Consequently,
      only bulbs whose 1-based indices are perfect squares will have an odd number of
      divisors and remain on. The problem therefore reduces to finding the number of
      perfect squares less than or equal to n, which is mathematically given by the
      integer square root of n, floor(sqrt(n)).'
    time_complexity: O(1) because computing the square root of an integer takes constant
      time using hardware floating-point operations or standard library mathematical
      routines.
    space_complexity: O(1) as no auxiliary space or data structures are required to
      perform the calculation.
    elapsed_time: 673.2350134849548
    model: gemini-3-flash-preview
    generated_at: 2026-12-24 04:34:19 UTC
---

## Problem #319: Bulb Switcher

**Difficulty:** Medium

**Topics:** Math, Brainteaser

## Problem Description

<p>There are <code>n</code> bulbs that are initially off. You first turn on all the bulbs, then&nbsp;you turn off every second bulb.</p>

<p>On the third round, you toggle every third bulb (turning on if it&#39;s off or turning off if it&#39;s on). For the <code>i<sup>th</sup></code> round, you toggle every <code>i</code> bulb. For the <code>n<sup>th</sup></code> round, you only toggle the last bulb.</p>

<p>Return <em>the number of bulbs that are on after <code>n</code> rounds</em>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://assets.leetcode.com/uploads/2020/11/05/bulb.jpg" style="width: 421px; height: 321px;" />
<pre>
<strong>Input:</strong> n = 3
<strong>Output:</strong> 1
<strong>Explanation:</strong> At first, the three bulbs are [off, off, off].
After the first round, the three bulbs are [on, on, on].
After the second round, the three bulbs are [on, off, on].
After the third round, the three bulbs are [on, off, off]. 
So you should return 1 because there is only one bulb is on.</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> n = 0
<strong>Output:</strong> 0
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> n = 1
<strong>Output:</strong> 1
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>0 &lt;= n &lt;= 10<sup>9</sup></code></li>
</ul>


## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

A bulb at position k (1-indexed) is toggled in round i if and only if i divides k. Thus, the total number of times bulb k is toggled equals the number of distinct divisors of k. Since all bulbs start in the off state, a bulb ends up on if and only if it has been toggled an odd number of times, which requires k to have an odd number of divisors.

Divisors of an integer typically come in pairs (d, k / d). The only time a divisor pairs with itself is when d * d = k, meaning k is a perfect square. Consequently, only bulbs whose 1-based indices are perfect squares will have an odd number of divisors and remain on. The problem therefore reduces to finding the number of perfect squares less than or equal to n, which is mathematically given by the integer square root of n, floor(sqrt(n)).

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
    int bulbSwitch(int n) {
        return sqrt(n);
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public int bulbSwitch(int n) {
        return (int) Math.sqrt(n);
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
import math

class Solution(object):
    def bulbSwitch(self, n):
        """
        :type n: int
        :rtype: int
        """
        return int(math.isqrt(n))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
import math

class Solution:
    def bulbSwitch(self, n: int) -> int:
        return math.isqrt(n)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
int bulbSwitch(int n) {
    return (int)sqrt(n);
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public int BulbSwitch(int n) {
        return (int)System.Math.Sqrt(n);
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
 * @return {number}
 */
var bulbSwitch = function(n) {
    return Math.floor(Math.sqrt(n));
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function bulbSwitch(n: number): number {
    return Math.floor(Math.sqrt(n));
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
     * @return Integer
     */
    function bulbSwitch($n) {
        return (int)sqrt($n);
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func bulbSwitch(_ n: Int) -> Int {
        return Int(Double(n).squareRoot())
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun bulbSwitch(n: Int): Int {
        return Math.sqrt(n.toDouble()).toInt()
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
import 'dart:math';

class Solution {
  int bulbSwitch(int n) {
    return sqrt(n).toInt();
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
import "math"

func bulbSwitch(n int) int {
    return int(math.Sqrt(float64(n)))
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer} n
# @return {Integer}
def bulb_switch(n)
    Integer.sqrt(n)
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def bulbSwitch(n: Int): Int = {
        math.sqrt(n).toInt
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn bulb_switch(n: i32) -> i32 {
        (n as f64).sqrt() as i32
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (bulb-switch n)
  (-> exact-integer? exact-integer?)
  (integer-sqrt n)
  )
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec bulb_switch(N :: integer()) -> integer().
bulb_switch(N) ->
  trunc(math:sqrt(N)).
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec bulb_switch(n :: integer) :: integer
  def bulb_switch(n) do
    n |> :math.sqrt() |> trunc()
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(1) because computing the square root of an integer takes constant time using hardware floating-point operations or standard library mathematical routines.
- **Space Complexity:** O(1) as no auxiliary space or data structures are required to perform the calculation.
