---
layout: post
title: "Second Largest Digit in a String"
date: 2027-01-02 09:00:00 +0900
categories: [LeetCode, Easy]
tags: ["Hash Table", "String"]
difficulty: Easy
leetcode_url: https://leetcode.com/problems/second-largest-digit-in-a-string/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    int secondHighest(string s) {\n        int\
        \ first = -1;\n        int second = -1;\n        for (char c : s) {\n      \
        \      if (c >= '0' && c <= '9') {\n                int d = c - '0';\n     \
        \           if (d > first) {\n                    second = first;\n        \
        \            first = d;\n                } else if (d < first && d > second)\
        \ {\n                    second = d;\n                }\n            }\n   \
        \     }\n        return second;\n    }\n};"
      java: "class Solution {\n    public int secondHighest(String s) {\n        int\
        \ first = -1;\n        int second = -1;\n        for (int i = 0; i < s.length();\
        \ i++) {\n            char c = s.charAt(i);\n            if (c >= '0' && c <=\
        \ '9') {\n                int d = c - '0';\n                if (d > first) {\n\
        \                    second = first;\n                    first = d;\n     \
        \           } else if (d < first && d > second) {\n                    second\
        \ = d;\n                }\n            }\n        }\n        return second;\n\
        \    }\n}"
      python: "class Solution(object):\n    def secondHighest(self, s):\n        \"\"\
        \"\n        :type s: str\n        :rtype: int\n        \"\"\"\n        first\
        \ = -1\n        second = -1\n        for char in s:\n            if '0' <= char\
        \ <= '9':\n                d = ord(char) - ord('0')\n                if d >\
        \ first:\n                    second = first\n                    first = d\n\
        \                elif d < first and d > second:\n                    second\
        \ = d\n        return second"
      python3: "class Solution:\n    def secondHighest(self, s: str) -> int:\n     \
        \   first = -1\n        second = -1\n        for char in s:\n            if\
        \ '0' <= char <= '9':\n                d = int(char)\n                if d >\
        \ first:\n                    second = first\n                    first = d\n\
        \                elif d < first and d > second:\n                    second\
        \ = d\n        return second"
      c: "int secondHighest(char* s) {\n    int first = -1;\n    int second = -1;\n\
        \    for (int i = 0; s[i] != '\\0'; i++) {\n        if (s[i] >= '0' && s[i]\
        \ <= '9') {\n            int d = s[i] - '0';\n            if (d > first) {\n\
        \                second = first;\n                first = d;\n            }\
        \ else if (d < first && d > second) {\n                second = d;\n       \
        \     }\n        }\n    }\n    return second;\n}"
      csharp: "public class Solution {\n    public int SecondHighest(string s) {\n \
        \       int first = -1;\n        int second = -1;\n        foreach (char c in\
        \ s) {\n            if (c >= '0' && c <= '9') {\n                int d = c -\
        \ '0';\n                if (d > first) {\n                    second = first;\n\
        \                    first = d;\n                } else if (d < first && d >\
        \ second) {\n                    second = d;\n                }\n          \
        \  }\n        }\n        return second;\n    }\n}"
      javascript: "/**\n * @param {string} s\n * @return {number}\n */\nvar secondHighest\
        \ = function(s) {\n    let first = -1;\n    let second = -1;\n    for (let i\
        \ = 0; i < s.length; i++) {\n        let char = s[i];\n        if (char >= '0'\
        \ && char <= '9') {\n            let d = char - '0';\n            if (d > first)\
        \ {\n                second = first;\n                first = d;\n         \
        \   } else if (d < first && d > second) {\n                second = d;\n   \
        \         }\n        }\n    }\n    return second;\n};"
      typescript: "function secondHighest(s: string): number {\n    let first = -1;\n\
        \    let second = -1;\n    for (let i = 0; i < s.length; i++) {\n        const\
        \ char = s[i];\n        if (char >= '0' && char <= '9') {\n            const\
        \ d = parseInt(char);\n            if (d > first) {\n                second\
        \ = first;\n                first = d;\n            } else if (d < first &&\
        \ d > second) {\n                second = d;\n            }\n        }\n   \
        \ }\n    return second;\n};"
      php: "class Solution {\n\n    /**\n     * @param String $s\n     * @return Integer\n\
        \     */\n    function secondHighest($s) {\n        $first = -1;\n        $second\
        \ = -1;\n        $len = strlen($s);\n        for ($i = 0; $i < $len; $i++) {\n\
        \            $char = $s[$i];\n            if ($char >= '0' && $char <= '9')\
        \ {\n                $d = (int)$char;\n                if ($d > $first) {\n\
        \                    $second = $first;\n                    $first = $d;\n \
        \               } else if ($d < $first && $d > $second) {\n                \
        \    $second = $d;\n                }\n            }\n        }\n        return\
        \ $second;\n    }\n}"
      swift: "class Solution {\n    func secondHighest(_ s: String) -> Int {\n     \
        \   var first = -1\n        var second = -1\n        for char in s {\n     \
        \       if let d = char.wholeNumberValue {\n                if d > first {\n\
        \                    second = first\n                    first = d\n       \
        \         } else if d < first && d > second {\n                    second =\
        \ d\n                }\n            }\n        }\n        return second\n  \
        \  }\n}"
      kotlin: "class Solution {\n    fun secondHighest(s: String): Int {\n        var\
        \ first = -1\n        var second = -1\n        for (char in s) {\n         \
        \   if (char in '0'..'9') {\n                val d = char - '0'\n          \
        \      if (d > first) {\n                    second = first\n              \
        \      first = d\n                } else if (d < first && d > second) {\n  \
        \                  second = d\n                }\n            }\n        }\n\
        \        return second\n    }\n}"
      dart: "class Solution {\n  int secondHighest(String s) {\n    int first = -1;\n\
        \    int second = -1;\n    for (int i = 0; i < s.length; i++) {\n      int?\
        \ d = int.tryParse(s[i]);\n      if (d != null) {\n        if (d > first) {\n\
        \          second = first;\n          first = d;\n        } else if (d < first\
        \ && d > second) {\n          second = d;\n        }\n      }\n    }\n    return\
        \ second;\n  }\n}"
      go: "func secondHighest(s string) int {\n    first := -1\n    second := -1\n \
        \   for _, char := range s {\n        if char >= '0' && char <= '9' {\n    \
        \        d := int(char - '0')\n            if d > first {\n                second\
        \ = first\n                first = d\n            } else if d < first && d >\
        \ second {\n                second = d\n            }\n        }\n    }\n  \
        \  return second\n}"
      ruby: "# @param {String} s\n# @return {Integer}\ndef second_highest(s)\n  first\
        \ = -1\n  second = -1\n  s.each_char do |char|\n    if char >= '0' && char <=\
        \ '9'\n      d = char.to_i\n      if d > first\n        second = first\n   \
        \     first = d\n      elsif d < first && d > second\n        second = d\n \
        \     end\n    end\n  end\n  second\nend"
      scala: "object Solution {\n    def secondHighest(s: String): Int = {\n       \
        \ var first = -1\n        var second = -1\n        for (char <- s) {\n     \
        \       if (char.isDigit) {\n                val d = char.asDigit\n        \
        \        if (d > first) {\n                    second = first\n            \
        \        first = d\n                } else if (d < first && d > second) {\n\
        \                    second = d\n                }\n            }\n        }\n\
        \        second\n    }\n}"
      rust: "impl Solution {\n    pub fn second_highest(s: String) -> i32 {\n      \
        \  let mut first: i32 = -1;\n        let mut second: i32 = -1;\n        for\
        \ c in s.chars() {\n            if let Some(d) = c.to_digit(10) {\n        \
        \        let d = d as i32;\n                if d > first {\n               \
        \     second = first;\n                    first = d;\n                } else\
        \ if d < first && d > second {\n                    second = d;\n          \
        \      }\n            }\n        }\n        second\n    }\n}"
      racket: "(define/contract (second-highest s)\n  (-> string? exact-integer?)\n\
        \  (let-values ([(first second)\n                (for/fold ([f -1] [sec -1])\
        \ ([c (in-string s)])\n                  (if (char-numeric? c)\n           \
        \           (let ([d (- (char->integer c) 48)])\n                        (cond\n\
        \                          [(> d f) (values d f)]\n                        \
        \  [(and (< d f) (> d sec)) (values f d)]\n                          [else (values\
        \ f sec)]))\n                      (values f sec)))])\n    second))"
      erlang: "-spec second_highest(S :: unicode:unicode_binary()) -> integer().\nsecond_highest(S)\
        \ ->\n  Digits = binary_to_list(S),\n  find_second(Digits, -1, -1).\n\nfind_second([],\
        \ _First, Second) ->\n  Second;\nfind_second([H | T], First, Second) when H\
        \ >= $0, H =< $9 ->\n  D = H - $0,\n  if\n    D > First -> find_second(T, D,\
        \ First);\n    D < First, D > Second -> find_second(T, First, D);\n    true\
        \ -> find_second(T, First, Second)\n  end;\nfind_second([_ | T], First, Second)\
        \ ->\n  find_second(T, First, Second)."
      elixir: "defmodule Solution do\n  @spec second_highest(s :: String.t) :: integer\n\
        \  def second_highest(s) do\n    s\n    |> String.to_charlist()\n    |> Enum.reduce({-1,\
        \ -1}, fn char, {first, second} ->\n      if char >= ?0 and char <= ?9 do\n\
        \        d = char - ?0\n        cond do\n          d > first -> {d, first}\n\
        \          d < first and d > second -> {first, d}\n          true -> {first,\
        \ second}\n        end\n      else\n        {first, second}\n      end\n   \
        \ end)\n    |> elem(1)\n  end\nend"
    approach: The algorithm employs a single-pass scan of the alphanumeric string to
      track the two highest distinct numerical digits. We initialize two integer variables,
      first and second, to -1. As we iterate through each character in the string, we
      identify if it is a digit and compare its numerical value against our two tracking
      variables to maintain the hierarchy of the largest and second-largest values found.
    time_complexity: O(n) where n is the length of the string s. The algorithm iterates
      through the string once, performing a constant number of comparisons and assignments
      for each character, resulting in linear time complexity.
    space_complexity: O(1) because the algorithm only uses two integer variables to
      keep track of the largest and second-largest digits found. This memory usage is
      constant and does not scale with the size of the input string.
    elapsed_time: 41.22753715515137
    model: gemini-3-flash-preview
    generated_at: 2027-01-02 04:19:56 UTC
---

## Problem #1796: Second Largest Digit in a String

**Difficulty:** Easy

**Topics:** Hash Table, String

## Problem Description

<p>Given an alphanumeric string <code>s</code>, return <em>the <strong>second largest</strong> numerical digit that appears in </em><code>s</code><em>, or </em><code>-1</code><em> if it does not exist</em>.</p>

<p>An <strong>alphanumeric</strong><strong> </strong>string is a string consisting of lowercase English letters and digits.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;dfa12321afd&quot;
<strong>Output:</strong> 2
<strong>Explanation:</strong> The digits that appear in s are [1, 2, 3]. The second largest digit is 2.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;abc1111&quot;
<strong>Output:</strong> -1
<strong>Explanation:</strong> The digits that appear in s are [1]. There is no second largest digit. 
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length &lt;= 500</code></li>
	<li><code>s</code> consists of only lowercase English letters and digits.</li>
</ul>


## Hints

1. First of all, get the distinct characters since we are only interested in those

2. Let's note that there might not be any digits.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The algorithm employs a single-pass scan of the alphanumeric string to track the two highest distinct numerical digits. We initialize two integer variables, first and second, to -1. As we iterate through each character in the string, we identify if it is a digit and compare its numerical value against our two tracking variables to maintain the hierarchy of the largest and second-largest values found.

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
    int secondHighest(string s) {
        int first = -1;
        int second = -1;
        for (char c : s) {
            if (c >= '0' && c <= '9') {
                int d = c - '0';
                if (d > first) {
                    second = first;
                    first = d;
                } else if (d < first && d > second) {
                    second = d;
                }
            }
        }
        return second;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public int secondHighest(String s) {
        int first = -1;
        int second = -1;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c >= '0' && c <= '9') {
                int d = c - '0';
                if (d > first) {
                    second = first;
                    first = d;
                } else if (d < first && d > second) {
                    second = d;
                }
            }
        }
        return second;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        first = -1
        second = -1
        for char in s:
            if '0' <= char <= '9':
                d = ord(char) - ord('0')
                if d > first:
                    second = first
                    first = d
                elif d < first and d > second:
                    second = d
        return second
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def secondHighest(self, s: str) -> int:
        first = -1
        second = -1
        for char in s:
            if '0' <= char <= '9':
                d = int(char)
                if d > first:
                    second = first
                    first = d
                elif d < first and d > second:
                    second = d
        return second
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
int secondHighest(char* s) {
    int first = -1;
    int second = -1;
    for (int i = 0; s[i] != '\0'; i++) {
        if (s[i] >= '0' && s[i] <= '9') {
            int d = s[i] - '0';
            if (d > first) {
                second = first;
                first = d;
            } else if (d < first && d > second) {
                second = d;
            }
        }
    }
    return second;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public int SecondHighest(string s) {
        int first = -1;
        int second = -1;
        foreach (char c in s) {
            if (c >= '0' && c <= '9') {
                int d = c - '0';
                if (d > first) {
                    second = first;
                    first = d;
                } else if (d < first && d > second) {
                    second = d;
                }
            }
        }
        return second;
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
var secondHighest = function(s) {
    let first = -1;
    let second = -1;
    for (let i = 0; i < s.length; i++) {
        let char = s[i];
        if (char >= '0' && char <= '9') {
            let d = char - '0';
            if (d > first) {
                second = first;
                first = d;
            } else if (d < first && d > second) {
                second = d;
            }
        }
    }
    return second;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function secondHighest(s: string): number {
    let first = -1;
    let second = -1;
    for (let i = 0; i < s.length; i++) {
        const char = s[i];
        if (char >= '0' && char <= '9') {
            const d = parseInt(char);
            if (d > first) {
                second = first;
                first = d;
            } else if (d < first && d > second) {
                second = d;
            }
        }
    }
    return second;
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
    function secondHighest($s) {
        $first = -1;
        $second = -1;
        $len = strlen($s);
        for ($i = 0; $i < $len; $i++) {
            $char = $s[$i];
            if ($char >= '0' && $char <= '9') {
                $d = (int)$char;
                if ($d > $first) {
                    $second = $first;
                    $first = $d;
                } else if ($d < $first && $d > $second) {
                    $second = $d;
                }
            }
        }
        return $second;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func secondHighest(_ s: String) -> Int {
        var first = -1
        var second = -1
        for char in s {
            if let d = char.wholeNumberValue {
                if d > first {
                    second = first
                    first = d
                } else if d < first && d > second {
                    second = d
                }
            }
        }
        return second
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun secondHighest(s: String): Int {
        var first = -1
        var second = -1
        for (char in s) {
            if (char in '0'..'9') {
                val d = char - '0'
                if (d > first) {
                    second = first
                    first = d
                } else if (d < first && d > second) {
                    second = d
                }
            }
        }
        return second
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  int secondHighest(String s) {
    int first = -1;
    int second = -1;
    for (int i = 0; i < s.length; i++) {
      int? d = int.tryParse(s[i]);
      if (d != null) {
        if (d > first) {
          second = first;
          first = d;
        } else if (d < first && d > second) {
          second = d;
        }
      }
    }
    return second;
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func secondHighest(s string) int {
    first := -1
    second := -1
    for _, char := range s {
        if char >= '0' && char <= '9' {
            d := int(char - '0')
            if d > first {
                second = first
                first = d
            } else if d < first && d > second {
                second = d
            }
        }
    }
    return second
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {String} s
# @return {Integer}
def second_highest(s)
  first = -1
  second = -1
  s.each_char do |char|
    if char >= '0' && char <= '9'
      d = char.to_i
      if d > first
        second = first
        first = d
      elsif d < first && d > second
        second = d
      end
    end
  end
  second
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def secondHighest(s: String): Int = {
        var first = -1
        var second = -1
        for (char <- s) {
            if (char.isDigit) {
                val d = char.asDigit
                if (d > first) {
                    second = first
                    first = d
                } else if (d < first && d > second) {
                    second = d
                }
            }
        }
        second
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn second_highest(s: String) -> i32 {
        let mut first: i32 = -1;
        let mut second: i32 = -1;
        for c in s.chars() {
            if let Some(d) = c.to_digit(10) {
                let d = d as i32;
                if d > first {
                    second = first;
                    first = d;
                } else if d < first && d > second {
                    second = d;
                }
            }
        }
        second
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (second-highest s)
  (-> string? exact-integer?)
  (let-values ([(first second)
                (for/fold ([f -1] [sec -1]) ([c (in-string s)])
                  (if (char-numeric? c)
                      (let ([d (- (char->integer c) 48)])
                        (cond
                          [(> d f) (values d f)]
                          [(and (< d f) (> d sec)) (values f d)]
                          [else (values f sec)]))
                      (values f sec)))])
    second))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec second_highest(S :: unicode:unicode_binary()) -> integer().
second_highest(S) ->
  Digits = binary_to_list(S),
  find_second(Digits, -1, -1).

find_second([], _First, Second) ->
  Second;
find_second([H | T], First, Second) when H >= $0, H =< $9 ->
  D = H - $0,
  if
    D > First -> find_second(T, D, First);
    D < First, D > Second -> find_second(T, First, D);
    true -> find_second(T, First, Second)
  end;
find_second([_ | T], First, Second) ->
  find_second(T, First, Second).
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec second_highest(s :: String.t) :: integer
  def second_highest(s) do
    s
    |> String.to_charlist()
    |> Enum.reduce({-1, -1}, fn char, {first, second} ->
      if char >= ?0 and char <= ?9 do
        d = char - ?0
        cond do
          d > first -> {d, first}
          d < first and d > second -> {first, d}
          true -> {first, second}
        end
      else
        {first, second}
      end
    end)
    |> elem(1)
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(n) where n is the length of the string s. The algorithm iterates through the string once, performing a constant number of comparisons and assignments for each character, resulting in linear time complexity.
- **Space Complexity:** O(1) because the algorithm only uses two integer variables to keep track of the largest and second-largest digits found. This memory usage is constant and does not scale with the size of the input string.
