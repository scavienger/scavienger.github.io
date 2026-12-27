---
layout: post
title: "Traffic Signal Color"
date: 2026-12-27 09:00:00 +0900
categories: [LeetCode, Easy]
tags: ["Math", "String", "Simulation"]
difficulty: Easy
leetcode_url: https://leetcode.com/problems/traffic-signal-color/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    string trafficSignal(int timer) {\n     \
        \   if (timer == 0) {\n            return \"Green\";\n        }\n        if\
        \ (timer == 30) {\n            return \"Orange\";\n        }\n        if (timer\
        \ > 30 && timer <= 90) {\n            return \"Red\";\n        }\n        return\
        \ \"Invalid\";\n    }\n};"
      java: "class Solution {\n    public String trafficSignal(int timer) {\n      \
        \  if (timer == 0) {\n            return \"Green\";\n        }\n        if (timer\
        \ == 30) {\n            return \"Orange\";\n        }\n        if (timer > 30\
        \ && timer <= 90) {\n            return \"Red\";\n        }\n        return\
        \ \"Invalid\";\n    }\n}"
      python: "class Solution(object):\n    def trafficSignal(self, timer):\n      \
        \  \"\"\"\n        :type timer: int\n        :rtype: str\n        \"\"\"\n \
        \       if timer == 0:\n            return \"Green\"\n        if timer == 30:\n\
        \            return \"Orange\"\n        if 30 < timer <= 90:\n            return\
        \ \"Red\"\n        return \"Invalid\""
      python3: "class Solution:\n    def trafficSignal(self, timer: int) -> str:\n \
        \       if timer == 0:\n            return \"Green\"\n        if timer == 30:\n\
        \            return \"Orange\"\n        if 30 < timer <= 90:\n            return\
        \ \"Red\"\n        return \"Invalid\""
      c: "char* trafficSignal(int timer) {\n    if (timer == 0) {\n        return \"\
        Green\";\n    }\n    if (timer == 30) {\n        return \"Orange\";\n    }\n\
        \    if (timer > 30 && timer <= 90) {\n        return \"Red\";\n    }\n    return\
        \ \"Invalid\";\n}"
      csharp: "public class Solution {\n    public string TrafficSignal(int timer) {\n\
        \        if (timer == 0) {\n            return \"Green\";\n        }\n     \
        \   if (timer == 30) {\n            return \"Orange\";\n        }\n        if\
        \ (timer > 30 && timer <= 90) {\n            return \"Red\";\n        }\n  \
        \      return \"Invalid\";\n    }\n}"
      javascript: "/**\n * @param {number} timer\n * @return {string}\n */\nvar trafficSignal\
        \ = function(timer) {\n    if (timer === 0) {\n        return \"Green\";\n \
        \   }\n    if (timer === 30) {\n        return \"Orange\";\n    }\n    if (timer\
        \ > 30 && timer <= 90) {\n        return \"Red\";\n    }\n    return \"Invalid\"\
        ;\n};"
      typescript: "function trafficSignal(timer: number): string {\n    if (timer ===\
        \ 0) {\n        return \"Green\";\n    }\n    if (timer === 30) {\n        return\
        \ \"Orange\";\n    }\n    if (timer > 30 && timer <= 90) {\n        return \"\
        Red\";\n    }\n    return \"Invalid\";\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer $timer\n     * @return\
        \ String\n     */\n    function trafficSignal($timer) {\n        if ($timer\
        \ == 0) {\n            return \"Green\";\n        }\n        if ($timer == 30)\
        \ {\n            return \"Orange\";\n        }\n        if ($timer > 30 && $timer\
        \ <= 90) {\n            return \"Red\";\n        }\n        return \"Invalid\"\
        ;\n    }\n}"
      swift: "class Solution {\n    func trafficSignal(_ timer: Int) -> String {\n \
        \       if timer == 0 {\n            return \"Green\"\n        }\n        if\
        \ timer == 30 {\n            return \"Orange\"\n        }\n        if timer\
        \ > 30 && timer <= 90 {\n            return \"Red\"\n        }\n        return\
        \ \"Invalid\"\n    }\n}"
      kotlin: "class Solution {\n    fun trafficSignal(timer: Int): String {\n     \
        \   if (timer == 0) {\n            return \"Green\"\n        }\n        if (timer\
        \ == 30) {\n            return \"Orange\"\n        }\n        if (timer > 30\
        \ && timer <= 90) {\n            return \"Red\"\n        }\n        return \"\
        Invalid\"\n    }\n}"
      dart: "class Solution {\n  String trafficSignal(int timer) {\n    if (timer ==\
        \ 0) {\n      return \"Green\";\n    }\n    if (timer == 30) {\n      return\
        \ \"Orange\";\n    }\n    if (timer > 30 && timer <= 90) {\n      return \"\
        Red\";\n    }\n    return \"Invalid\";\n  }\n}"
      go: "func trafficSignal(timer int) string {\n    if timer == 0 {\n        return\
        \ \"Green\"\n    }\n    if timer == 30 {\n        return \"Orange\"\n    }\n\
        \    if timer > 30 && timer <= 90 {\n        return \"Red\"\n    }\n    return\
        \ \"Invalid\"\n}"
      ruby: "# @param {Integer} timer\n# @return {String}\ndef traffic_signal(timer)\n\
        \  if timer == 0\n    \"Green\"\n  elsif timer == 30\n    \"Orange\"\n  elsif\
        \ timer > 30 && timer <= 90\n    \"Red\"\n  else\n    \"Invalid\"\n  end\nend"
      scala: "object Solution {\n    def trafficSignal(timer: Int): String = {\n   \
        \     if (timer == 0) {\n            \"Green\"\n        } else if (timer ==\
        \ 30) {\n            \"Orange\"\n        } else if (timer > 30 && timer <= 90)\
        \ {\n            \"Red\"\n        } else {\n            \"Invalid\"\n      \
        \  }\n    }\n}"
      rust: "impl Solution {\n    pub fn traffic_signal(timer: i32) -> String {\n  \
        \      if timer == 0 {\n            \"Green\".to_string()\n        } else if\
        \ timer == 30 {\n            \"Orange\".to_string()\n        } else if timer\
        \ > 30 && timer <= 90 {\n            \"Red\".to_string()\n        } else {\n\
        \            \"Invalid\".to_string()\n        }\n    }\n}"
      racket: "(define/contract (traffic-signal timer)\n  (-> exact-integer? string?)\n\
        \  (cond\n    [(= timer 0) \"Green\"]\n    [(= timer 30) \"Orange\"]\n    [(and\
        \ (> timer 30) (<= timer 90)) \"Red\"]\n    [else \"Invalid\"]))"
      erlang: "-spec traffic_signal(Timer :: integer()) -> unicode:unicode_binary().\n\
        traffic_signal(Timer) ->\n  if\n    Timer == 0 -> <<\"Green\">>;\n    Timer\
        \ == 30 -> <<\"Orange\">>;\n    Timer > 30, Timer =< 90 -> <<\"Red\">>;\n  \
        \  true -> <<\"Invalid\">>\n  end."
      elixir: "defmodule Solution do\n  @spec traffic_signal(timer :: integer) :: String.t\n\
        \  def traffic_signal(timer) do\n    cond do\n      timer == 0 -> \"Green\"\n\
        \      timer == 30 -> \"Orange\"\n      timer > 30 and timer <= 90 -> \"Red\"\
        \n      true -> \"Invalid\"\n    end\n  end\nend"
    approach: 'The problem asks us to determine the color of a traffic signal based
      on the given remaining time in seconds. We directly check the conditions specified
      in the problem statement in sequential order. First, if the timer is exactly 0,
      the corresponding state is "Green". Second, if the timer is exactly 30, the signal
      state is "Orange".


      Third, we evaluate whether the timer falls strictly between 30 and 90, inclusive
      of 90 (that is, 30 < timer <= 90), in which case the output is "Red". If the timer
      does not satisfy any of these mutually exclusive conditions, it represents an
      unrecognized time interval, so we return "Invalid".'
    time_complexity: O(1) because the algorithm only performs a constant number of comparison
      operations and conditional checks.
    space_complexity: O(1) because no additional memory or data structures are allocated.
    elapsed_time: 317.6526765823364
    model: gemini-3-flash-preview
    generated_at: 2026-12-27 03:48:29 UTC
---

## Problem #3894: Traffic Signal Color

**Difficulty:** Easy

**Topics:** Math, String, Simulation

## Problem Description

<p>You are given an integer <code>timer</code> representing the remaining time (in seconds) on a traffic signal.</p>

<p>The signal follows these rules:</p>

<ul>
	<li>If <code>timer == 0</code>, the signal is <code>&quot;Green&quot;</code></li>
	<li>If <code>timer == 30</code>, the signal is <code>&quot;Orange&quot;</code></li>
	<li>If <code>30 &lt; timer &lt;= 90</code>, the signal is <code>&quot;Red&quot;</code></li>
</ul>

<p>Return the current state of the signal. If none of the above conditions are met, return <code>&quot;Invalid&quot;</code>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">timer = 60</span></p>

<p><strong>Output:</strong> <span class="example-io">&quot;Red&quot;</span></p>

<p><strong>Explanation:</strong></p>

<p>Since <code>timer = 60</code>, and <code>30 &lt; timer &lt;= 90</code>, the answer is <code>&quot;Red&quot;</code>.</p>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">timer = 5</span></p>

<p><strong>Output:</strong> <span class="example-io">&quot;Invalid&quot;</span></p>

<p><strong>Explanation:</strong></p>

<p>Since <code>timer = 5</code>, it does not satisfy any of the given conditions, the answer is <code>&quot;Invalid&quot;</code>.</p>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>0 &lt;= timer &lt;= 1000</code></li>
</ul>


## Hints

1. Simulate as described

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The problem asks us to determine the color of a traffic signal based on the given remaining time in seconds. We directly check the conditions specified in the problem statement in sequential order. First, if the timer is exactly 0, the corresponding state is "Green". Second, if the timer is exactly 30, the signal state is "Orange".

Third, we evaluate whether the timer falls strictly between 30 and 90, inclusive of 90 (that is, 30 < timer <= 90), in which case the output is "Red". If the timer does not satisfy any of these mutually exclusive conditions, it represents an unrecognized time interval, so we return "Invalid".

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
    string trafficSignal(int timer) {
        if (timer == 0) {
            return "Green";
        }
        if (timer == 30) {
            return "Orange";
        }
        if (timer > 30 && timer <= 90) {
            return "Red";
        }
        return "Invalid";
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public String trafficSignal(int timer) {
        if (timer == 0) {
            return "Green";
        }
        if (timer == 30) {
            return "Orange";
        }
        if (timer > 30 && timer <= 90) {
            return "Red";
        }
        return "Invalid";
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def trafficSignal(self, timer):
        """
        :type timer: int
        :rtype: str
        """
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
char* trafficSignal(int timer) {
    if (timer == 0) {
        return "Green";
    }
    if (timer == 30) {
        return "Orange";
    }
    if (timer > 30 && timer <= 90) {
        return "Red";
    }
    return "Invalid";
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public string TrafficSignal(int timer) {
        if (timer == 0) {
            return "Green";
        }
        if (timer == 30) {
            return "Orange";
        }
        if (timer > 30 && timer <= 90) {
            return "Red";
        }
        return "Invalid";
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
/**
 * @param {number} timer
 * @return {string}
 */
var trafficSignal = function(timer) {
    if (timer === 0) {
        return "Green";
    }
    if (timer === 30) {
        return "Orange";
    }
    if (timer > 30 && timer <= 90) {
        return "Red";
    }
    return "Invalid";
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function trafficSignal(timer: number): string {
    if (timer === 0) {
        return "Green";
    }
    if (timer === 30) {
        return "Orange";
    }
    if (timer > 30 && timer <= 90) {
        return "Red";
    }
    return "Invalid";
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
class Solution {

    /**
     * @param Integer $timer
     * @return String
     */
    function trafficSignal($timer) {
        if ($timer == 0) {
            return "Green";
        }
        if ($timer == 30) {
            return "Orange";
        }
        if ($timer > 30 && $timer <= 90) {
            return "Red";
        }
        return "Invalid";
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func trafficSignal(_ timer: Int) -> String {
        if timer == 0 {
            return "Green"
        }
        if timer == 30 {
            return "Orange"
        }
        if timer > 30 && timer <= 90 {
            return "Red"
        }
        return "Invalid"
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun trafficSignal(timer: Int): String {
        if (timer == 0) {
            return "Green"
        }
        if (timer == 30) {
            return "Orange"
        }
        if (timer > 30 && timer <= 90) {
            return "Red"
        }
        return "Invalid"
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  String trafficSignal(int timer) {
    if (timer == 0) {
      return "Green";
    }
    if (timer == 30) {
      return "Orange";
    }
    if (timer > 30 && timer <= 90) {
      return "Red";
    }
    return "Invalid";
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func trafficSignal(timer int) string {
    if timer == 0 {
        return "Green"
    }
    if timer == 30 {
        return "Orange"
    }
    if timer > 30 && timer <= 90 {
        return "Red"
    }
    return "Invalid"
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer} timer
# @return {String}
def traffic_signal(timer)
  if timer == 0
    "Green"
  elsif timer == 30
    "Orange"
  elsif timer > 30 && timer <= 90
    "Red"
  else
    "Invalid"
  end
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def trafficSignal(timer: Int): String = {
        if (timer == 0) {
            "Green"
        } else if (timer == 30) {
            "Orange"
        } else if (timer > 30 && timer <= 90) {
            "Red"
        } else {
            "Invalid"
        }
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn traffic_signal(timer: i32) -> String {
        if timer == 0 {
            "Green".to_string()
        } else if timer == 30 {
            "Orange".to_string()
        } else if timer > 30 && timer <= 90 {
            "Red".to_string()
        } else {
            "Invalid".to_string()
        }
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (traffic-signal timer)
  (-> exact-integer? string?)
  (cond
    [(= timer 0) "Green"]
    [(= timer 30) "Orange"]
    [(and (> timer 30) (<= timer 90)) "Red"]
    [else "Invalid"]))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec traffic_signal(Timer :: integer()) -> unicode:unicode_binary().
traffic_signal(Timer) ->
  if
    Timer == 0 -> <<"Green">>;
    Timer == 30 -> <<"Orange">>;
    Timer > 30, Timer =< 90 -> <<"Red">>;
    true -> <<"Invalid">>
  end.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec traffic_signal(timer :: integer) :: String.t
  def traffic_signal(timer) do
    cond do
      timer == 0 -> "Green"
      timer == 30 -> "Orange"
      timer > 30 and timer <= 90 -> "Red"
      true -> "Invalid"
    end
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(1) because the algorithm only performs a constant number of comparison operations and conditional checks.
- **Space Complexity:** O(1) because no additional memory or data structures are allocated.
