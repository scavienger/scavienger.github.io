---
layout: post
title: "Resulting String After Adjacent Removals"
date: 2026-12-05 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["String", "Stack", "Simulation"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/resulting-string-after-adjacent-removals/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    string resultingString(string s) {\n    \
        \    string st;\n        for (char c : s) {\n            if (!st.empty()) {\n\
        \                int diff = std::abs(st.back() - c);\n                if (diff\
        \ == 1 || diff == 25) {\n                    st.pop_back();\n              \
        \      continue;\n                }\n            }\n            st.push_back(c);\n\
        \        }\n        return st;\n    }\n};"
      java: "class Solution {\n    public String resultingString(String s) {\n     \
        \   StringBuilder sb = new StringBuilder();\n        for (int i = 0; i < s.length();\
        \ i++) {\n            char c = s.charAt(i);\n            int len = sb.length();\n\
        \            if (len > 0) {\n                int diff = Math.abs(sb.charAt(len\
        \ - 1) - c);\n                if (diff == 1 || diff == 25) {\n             \
        \       sb.deleteCharAt(len - 1);\n                    continue;\n         \
        \       }\n            }\n            sb.append(c);\n        }\n        return\
        \ sb.toString();\n    }\n}"
      python: "class Solution(object):\n    def resultingString(self, s):\n        \"\
        \"\"\n        :type s: str\n        :rtype: str\n        \"\"\"\n        stack\
        \ = []\n        for c in s:\n            if stack:\n                diff = abs(ord(stack[-1])\
        \ - ord(c))\n                if diff == 1 or diff == 25:\n                 \
        \   stack.pop()\n                    continue\n            stack.append(c)\n\
        \        return \"\".join(stack)"
      python3: "class Solution:\n    def resultingString(self, s: str) -> str:\n   \
        \     stack = []\n        for c in s:\n            if stack:\n             \
        \   diff = abs(ord(stack[-1]) - ord(c))\n                if diff == 1 or diff\
        \ == 25:\n                    stack.pop()\n                    continue\n  \
        \          stack.append(c)\n        return \"\".join(stack)"
      c: "char* resultingString(char* s) {\n    int n = strlen(s);\n    char* stack\
        \ = (char*)malloc((n + 1) * sizeof(char));\n    int top = 0;\n    for (int i\
        \ = 0; i < n; i++) {\n        char c = s[i];\n        if (top > 0) {\n     \
        \       int diff = abs(stack[top - 1] - c);\n            if (diff == 1 || diff\
        \ == 25) {\n                top--;\n                continue;\n            }\n\
        \        }\n        stack[top++] = c;\n    }\n    stack[top] = '\\0';\n    return\
        \ stack;\n}"
      csharp: "public class Solution {\n    public string ResultingString(string s)\
        \ {\n        System.Text.StringBuilder stack = new System.Text.StringBuilder();\n\
        \        foreach (char c in s) {\n            if (stack.Length > 0) {\n    \
        \            char lastChar = stack[stack.Length - 1];\n                int diff\
        \ = System.Math.Abs((int)lastChar - (int)c);\n                if (diff == 1\
        \ || diff == 25) {\n                    stack.Length--;\n                  \
        \  continue;\n                }\n            }\n            stack.Append(c);\n\
        \        }\n        return stack.ToString();\n    }\n}"
      javascript: "/**\n * @param {string} s\n * @return {string}\n */\nvar resultingString\
        \ = function(s) {\n    const stack = [];\n    for (let i = 0; i < s.length;\
        \ i++) {\n        const char = s[i];\n        if (stack.length > 0) {\n    \
        \        const lastChar = stack[stack.length - 1];\n            const diff =\
        \ Math.abs(lastChar.charCodeAt(0) - char.charCodeAt(0));\n            if (diff\
        \ === 1 || diff === 25) {\n                stack.pop();\n                continue;\n\
        \            }\n        }\n        stack.push(char);\n    }\n    return stack.join(\"\
        \");\n};"
      typescript: "function resultingString(s: string): string {\n    const stack: string[]\
        \ = [];\n    for (let i = 0; i < s.length; i++) {\n        const char = s[i];\n\
        \        if (stack.length > 0) {\n            const lastChar = stack[stack.length\
        \ - 1];\n            const diff = Math.abs(lastChar.charCodeAt(0) - char.charCodeAt(0));\n\
        \            if (diff === 1 || diff === 25) {\n                stack.pop();\n\
        \                continue;\n            }\n        }\n        stack.push(char);\n\
        \    }\n    return stack.join(\"\");\n};"
      php: "class Solution {\n\n    /**\n     * @param String $s\n     * @return String\n\
        \     */\n    function resultingString($s) {\n        $stack = [];\n       \
        \ $len = strlen($s);\n        for ($i = 0; $i < $len; $i++) {\n            $char\
        \ = $s[$i];\n            if (count($stack) > 0) {\n                $last = $stack[count($stack)\
        \ - 1];\n                $diff = abs(ord($last) - ord($char));\n           \
        \     if ($diff === 1 || $diff === 25) {\n                    array_pop($stack);\n\
        \                    continue;\n                }\n            }\n         \
        \   $stack[] = $char;\n        }\n        return implode('', $stack);\n    }\n\
        }"
      swift: "class Solution {\n    func resultingString(_ s: String) -> String {\n\
        \        var stack = [Character]()\n        for char in s {\n            if\
        \ let last = stack.last {\n                let lastVal = Int(last.asciiValue!)\n\
        \                let currVal = Int(char.asciiValue!)\n                let diff\
        \ = abs(lastVal - currVal)\n                if diff == 1 || diff == 25 {\n \
        \                   stack.removeLast()\n                    continue\n     \
        \           }\n            }\n            stack.append(char)\n        }\n  \
        \      return String(stack)\n    }\n}"
      kotlin: "class Solution {\n    fun resultingString(s: String): String {\n    \
        \    val sb = StringBuilder()\n        for (c in s) {\n            if (sb.isNotEmpty())\
        \ {\n                val top = sb[sb.length - 1]\n                val diff =\
        \ Math.abs(top.toInt() - c.toInt())\n                if (diff == 1 || diff ==\
        \ 25) {\n                    sb.deleteCharAt(sb.length - 1)\n              \
        \      continue\n                }\n            }\n            sb.append(c)\n\
        \        }\n        return sb.toString()\n    }\n}"
      dart: "class Solution {\n  String resultingString(String s) {\n    List<int> stack\
        \ = [];\n    for (int charCode in s.codeUnits) {\n      if (stack.isNotEmpty)\
        \ {\n        int top = stack.last;\n        int diff = (top - charCode).abs();\n\
        \        if (diff == 1 || diff == 25) {\n          stack.removeLast();\n   \
        \       continue;\n        }\n      }\n      stack.add(charCode);\n    }\n \
        \   return String.fromCharCodes(stack);\n  }\n}"
      go: "func resultingString(s string) string {\n    stack := make([]rune, 0, len(s))\n\
        \    for _, c := range s {\n        if len(stack) > 0 {\n            top :=\
        \ stack[len(stack)-1]\n            diff := int(top) - int(c)\n            if\
        \ diff < 0 {\n                diff = -diff\n            }\n            if diff\
        \ == 1 || diff == 25 {\n                stack = stack[:len(stack)-1]\n     \
        \           continue\n            }\n        }\n        stack = append(stack,\
        \ c)\n    }\n    return string(stack)\n}"
      ruby: "# @param {String} s\n# @return {String}\ndef resulting_string(s)\n  stack\
        \ = []\n  s.each_char do |c|\n    if !stack.empty?\n      diff = (stack.last.ord\
        \ - c.ord).abs\n      if diff == 1 || diff == 25\n        stack.pop\n      \
        \  next\n      end\n    end\n    stack << c\n  end\n  stack.join('')\nend"
      scala: "object Solution {\n    def resultingString(s: String): String = {\n  \
        \      val sb = new StringBuilder()\n        for (c <- s) {\n            if\
        \ (sb.nonEmpty) {\n                val top = sb.last\n                val diff\
        \ = (top.toInt - c.toInt).abs\n                if (diff == 1 || diff == 25)\
        \ {\n                    sb.deleteCharAt(sb.length - 1)\n                } else\
        \ {\n                    sb.append(c)\n                }\n            } else\
        \ {\n                sb.append(c)\n            }\n        }\n        sb.toString()\n\
        \    }\n}"
      rust: "impl Solution {\n    pub fn resulting_string(s: String) -> String {\n \
        \       let mut stack: Vec<char> = Vec::new();\n        for c in s.chars() {\n\
        \            if let Some(&top) = stack.last() {\n                let diff =\
        \ (top as i32 - c as i32).abs();\n                if diff == 1 || diff == 25\
        \ {\n                    stack.pop();\n                    continue;\n     \
        \           }\n            }\n            stack.push(c);\n        }\n      \
        \  stack.into_iter().collect()\n    }\n}"
      racket: "(define/contract (resulting-string s)\n  (-> string? string?)\n  (let\
        \ loop ([chars (string->list s)]\n             [stack '()])\n    (if (null?\
        \ chars)\n        (list->string (reverse stack))\n        (let ([c (car chars)])\n\
        \          (if (and (not (null? stack))\n                   (let ([diff (abs\
        \ (- (char->integer c) (char->integer (car stack))))])\n                   \
        \  (or (= diff 1) (= diff 25))))\n              (loop (cdr chars) (cdr stack))\n\
        \              (loop (cdr chars) (cons c stack)))))))"
      erlang: "-spec resulting_string(S :: unicode:unicode_binary()) -> unicode:unicode_binary().\n\
        resulting_string(S) ->\n    Chars = unicode:characters_to_list(S),\n    ResultStack\
        \ = solve(Chars, []),\n    unicode:characters_to_binary(lists:reverse(ResultStack)).\n\
        \nsolve([], Stack) ->\n    Stack;\nsolve([H | T], [Top | Rest]) when abs(H -\
        \ Top) =:= 1; abs(H - Top) =:= 25 ->\n    solve(T, Rest);\nsolve([H | T], Stack)\
        \ ->\n    solve(T, [H | Stack])."
      elixir: "defmodule Solution do\n  @spec resulting_string(s :: String.t) :: String.t\n\
        \  def resulting_string(s) do\n    s\n    |> String.to_charlist()\n    |> Enum.reduce([],\
        \ fn char, stack ->\n      case stack do\n        [top | rest] ->\n        \
        \  diff = abs(char - top)\n          if diff == 1 or diff == 25 do\n       \
        \     rest\n          else\n            [char | stack]\n          end\n    \
        \    [] ->\n          [char]\n      end\n    end)\n    |> Enum.reverse()\n \
        \   |> List.to_string()\n  end\nend"
    approach: 'The problem asks us to repeatedly eliminate adjacent pairs of characters
      that are consecutive in the circular alphabet (''a'' through ''z'', where ''a''
      and ''z'' are also adjacent). Since we must remove the leftmost adjacent pair
      as soon as it appears, this process can be simulated efficiently using a stack.
      As we iterate through the string from left to right, the top of the stack always
      represents the character immediately to the left of the current character in the
      modified string.


      For each character in the string, we check whether the stack is non-empty and
      whether the current character is consecutive to the character at the top of the
      stack. Two characters are consecutive if the absolute difference between their
      ASCII values is either 1 or 25. If they are consecutive, they form an adjacent
      pair and are eliminated by popping the top character from the stack without pushing
      the current one. Otherwise, the current character is pushed onto the stack. After
      processing all characters, the remaining characters in the stack represent the
      final resulting string.'
    time_complexity: O(n), where n is the length of the string s. Each character is
      pushed onto and popped from the stack at most once, and each consecutive check
      takes O(1) time.
    space_complexity: O(n), where n is the length of the string s. In the worst case
      where no characters are removed, the stack stores all n characters.
    elapsed_time: 204.01351642608643
    model: gemini-3-flash-preview
    generated_at: '2026-12-05 05:33:21 '
---

## Problem #3561: Resulting String After Adjacent Removals

**Difficulty:** Medium

**Topics:** String, Stack, Simulation

## Problem Description

<p>You are given a string <code>s</code> consisting of lowercase English letters.</p>

<p>You <strong>must</strong> repeatedly perform the following operation while the string <code>s</code> has <strong>at least</strong> two <strong>consecutive </strong>characters:</p>

<ul>
	<li>Remove the <strong>leftmost</strong> pair of <strong>adjacent</strong> characters in the string that are <strong>consecutive</strong> in the alphabet, in either order (e.g., <code>&#39;a&#39;</code> and <code>&#39;b&#39;</code>, or <code>&#39;b&#39;</code> and <code>&#39;a&#39;</code>).</li>
	<li>Shift the remaining characters to the left to fill the gap.</li>
</ul>

<p>Return the resulting string after no more operations can be performed.</p>

<p><strong>Note:</strong> Consider the alphabet as circular, thus <code>&#39;a&#39;</code> and <code>&#39;z&#39;</code> are consecutive.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = &quot;abc&quot;</span></p>

<p><strong>Output:</strong> <span class="example-io">&quot;c&quot;</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li>Remove <code>&quot;ab&quot;</code> from the string, leaving <code>&quot;c&quot;</code> as the remaining string.</li>
	<li>No further operations are possible. Thus, the resulting string after all possible removals is <code>&quot;c&quot;</code>.</li>
</ul>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = &quot;adcb&quot;</span></p>

<p><strong>Output:</strong> <span class="example-io">&quot;&quot;</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li>Remove <code>&quot;dc&quot;</code> from the string, leaving <code>&quot;ab&quot;</code> as the remaining string.</li>
	<li>Remove <code>&quot;ab&quot;</code> from the string, leaving <code>&quot;&quot;</code> as the remaining string.</li>
	<li>No further operations are possible. Thus, the resulting string after all possible removals is <code>&quot;&quot;</code>.</li>
</ul>
</div>

<p><strong class="example">Example 3:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = &quot;zadb&quot;</span></p>

<p><strong>Output:</strong> <span class="example-io">&quot;db&quot;</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li>Remove <code>&quot;za&quot;</code> from the string, leaving <code>&quot;db&quot;</code> as the remaining string.</li>
	<li>No further operations are possible. Thus, the resulting string after all possible removals is <code>&quot;db&quot;</code>.</li>
</ul>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length &lt;= 10<sup>5</sup></code></li>
	<li><code>s</code> consists only of lowercase English letters.</li>
</ul>


## Hints

1. Traverse the string from left to right and use a stack to perform the removals.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The problem asks us to repeatedly eliminate adjacent pairs of characters that are consecutive in the circular alphabet ('a' through 'z', where 'a' and 'z' are also adjacent). Since we must remove the leftmost adjacent pair as soon as it appears, this process can be simulated efficiently using a stack. As we iterate through the string from left to right, the top of the stack always represents the character immediately to the left of the current character in the modified string.

For each character in the string, we check whether the stack is non-empty and whether the current character is consecutive to the character at the top of the stack. Two characters are consecutive if the absolute difference between their ASCII values is either 1 or 25. If they are consecutive, they form an adjacent pair and are eliminated by popping the top character from the stack without pushing the current one. Otherwise, the current character is pushed onto the stack. After processing all characters, the remaining characters in the stack represent the final resulting string.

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
    string resultingString(string s) {
        string st;
        for (char c : s) {
            if (!st.empty()) {
                int diff = std::abs(st.back() - c);
                if (diff == 1 || diff == 25) {
                    st.pop_back();
                    continue;
                }
            }
            st.push_back(c);
        }
        return st;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public String resultingString(String s) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            int len = sb.length();
            if (len > 0) {
                int diff = Math.abs(sb.charAt(len - 1) - c);
                if (diff == 1 || diff == 25) {
                    sb.deleteCharAt(len - 1);
                    continue;
                }
            }
            sb.append(c);
        }
        return sb.toString();
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        for c in s:
            if stack:
                diff = abs(ord(stack[-1]) - ord(c))
                if diff == 1 or diff == 25:
                    stack.pop()
                    continue
            stack.append(c)
        return "".join(stack)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for c in s:
            if stack:
                diff = abs(ord(stack[-1]) - ord(c))
                if diff == 1 or diff == 25:
                    stack.pop()
                    continue
            stack.append(c)
        return "".join(stack)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
char* resultingString(char* s) {
    int n = strlen(s);
    char* stack = (char*)malloc((n + 1) * sizeof(char));
    int top = 0;
    for (int i = 0; i < n; i++) {
        char c = s[i];
        if (top > 0) {
            int diff = abs(stack[top - 1] - c);
            if (diff == 1 || diff == 25) {
                top--;
                continue;
            }
        }
        stack[top++] = c;
    }
    stack[top] = '\0';
    return stack;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public string ResultingString(string s) {
        System.Text.StringBuilder stack = new System.Text.StringBuilder();
        foreach (char c in s) {
            if (stack.Length > 0) {
                char lastChar = stack[stack.Length - 1];
                int diff = System.Math.Abs((int)lastChar - (int)c);
                if (diff == 1 || diff == 25) {
                    stack.Length--;
                    continue;
                }
            }
            stack.Append(c);
        }
        return stack.ToString();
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
 * @return {string}
 */
var resultingString = function(s) {
    const stack = [];
    for (let i = 0; i < s.length; i++) {
        const char = s[i];
        if (stack.length > 0) {
            const lastChar = stack[stack.length - 1];
            const diff = Math.abs(lastChar.charCodeAt(0) - char.charCodeAt(0));
            if (diff === 1 || diff === 25) {
                stack.pop();
                continue;
            }
        }
        stack.push(char);
    }
    return stack.join("");
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function resultingString(s: string): string {
    const stack: string[] = [];
    for (let i = 0; i < s.length; i++) {
        const char = s[i];
        if (stack.length > 0) {
            const lastChar = stack[stack.length - 1];
            const diff = Math.abs(lastChar.charCodeAt(0) - char.charCodeAt(0));
            if (diff === 1 || diff === 25) {
                stack.pop();
                continue;
            }
        }
        stack.push(char);
    }
    return stack.join("");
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
     * @return String
     */
    function resultingString($s) {
        $stack = [];
        $len = strlen($s);
        for ($i = 0; $i < $len; $i++) {
            $char = $s[$i];
            if (count($stack) > 0) {
                $last = $stack[count($stack) - 1];
                $diff = abs(ord($last) - ord($char));
                if ($diff === 1 || $diff === 25) {
                    array_pop($stack);
                    continue;
                }
            }
            $stack[] = $char;
        }
        return implode('', $stack);
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func resultingString(_ s: String) -> String {
        var stack = [Character]()
        for char in s {
            if let last = stack.last {
                let lastVal = Int(last.asciiValue!)
                let currVal = Int(char.asciiValue!)
                let diff = abs(lastVal - currVal)
                if diff == 1 || diff == 25 {
                    stack.removeLast()
                    continue
                }
            }
            stack.append(char)
        }
        return String(stack)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun resultingString(s: String): String {
        val sb = StringBuilder()
        for (c in s) {
            if (sb.isNotEmpty()) {
                val top = sb[sb.length - 1]
                val diff = Math.abs(top.toInt() - c.toInt())
                if (diff == 1 || diff == 25) {
                    sb.deleteCharAt(sb.length - 1)
                    continue
                }
            }
            sb.append(c)
        }
        return sb.toString()
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  String resultingString(String s) {
    List<int> stack = [];
    for (int charCode in s.codeUnits) {
      if (stack.isNotEmpty) {
        int top = stack.last;
        int diff = (top - charCode).abs();
        if (diff == 1 || diff == 25) {
          stack.removeLast();
          continue;
        }
      }
      stack.add(charCode);
    }
    return String.fromCharCodes(stack);
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func resultingString(s string) string {
    stack := make([]rune, 0, len(s))
    for _, c := range s {
        if len(stack) > 0 {
            top := stack[len(stack)-1]
            diff := int(top) - int(c)
            if diff < 0 {
                diff = -diff
            }
            if diff == 1 || diff == 25 {
                stack = stack[:len(stack)-1]
                continue
            }
        }
        stack = append(stack, c)
    }
    return string(stack)
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {String} s
# @return {String}
def resulting_string(s)
  stack = []
  s.each_char do |c|
    if !stack.empty?
      diff = (stack.last.ord - c.ord).abs
      if diff == 1 || diff == 25
        stack.pop
        next
      end
    end
    stack << c
  end
  stack.join('')
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def resultingString(s: String): String = {
        val sb = new StringBuilder()
        for (c <- s) {
            if (sb.nonEmpty) {
                val top = sb.last
                val diff = (top.toInt - c.toInt).abs
                if (diff == 1 || diff == 25) {
                    sb.deleteCharAt(sb.length - 1)
                } else {
                    sb.append(c)
                }
            } else {
                sb.append(c)
            }
        }
        sb.toString()
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn resulting_string(s: String) -> String {
        let mut stack: Vec<char> = Vec::new();
        for c in s.chars() {
            if let Some(&top) = stack.last() {
                let diff = (top as i32 - c as i32).abs();
                if diff == 1 || diff == 25 {
                    stack.pop();
                    continue;
                }
            }
            stack.push(c);
        }
        stack.into_iter().collect()
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (resulting-string s)
  (-> string? string?)
  (let loop ([chars (string->list s)]
             [stack '()])
    (if (null? chars)
        (list->string (reverse stack))
        (let ([c (car chars)])
          (if (and (not (null? stack))
                   (let ([diff (abs (- (char->integer c) (char->integer (car stack))))])
                     (or (= diff 1) (= diff 25))))
              (loop (cdr chars) (cdr stack))
              (loop (cdr chars) (cons c stack)))))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec resulting_string(S :: unicode:unicode_binary()) -> unicode:unicode_binary().
resulting_string(S) ->
    Chars = unicode:characters_to_list(S),
    ResultStack = solve(Chars, []),
    unicode:characters_to_binary(lists:reverse(ResultStack)).

solve([], Stack) ->
    Stack;
solve([H | T], [Top | Rest]) when abs(H - Top) =:= 1; abs(H - Top) =:= 25 ->
    solve(T, Rest);
solve([H | T], Stack) ->
    solve(T, [H | Stack]).
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec resulting_string(s :: String.t) :: String.t
  def resulting_string(s) do
    s
    |> String.to_charlist()
    |> Enum.reduce([], fn char, stack ->
      case stack do
        [top | rest] ->
          diff = abs(char - top)
          if diff == 1 or diff == 25 do
            rest
          else
            [char | stack]
          end
        [] ->
          [char]
      end
    end)
    |> Enum.reverse()
    |> List.to_string()
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(n), where n is the length of the string s. Each character is pushed onto and popped from the stack at most once, and each consecutive check takes O(1) time.
- **Space Complexity:** O(n), where n is the length of the string s. In the worst case where no characters are removed, the stack stores all n characters.
