---
layout: post
title: "Replace All Digits with Characters"
date: 2026-12-13 09:00:00 +0900
categories: [LeetCode, Easy]
tags: ["String"]
difficulty: Easy
leetcode_url: https://leetcode.com/problems/replace-all-digits-with-characters/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    string replaceDigits(string s) {\n      \
        \  for (int i = 1; i < s.length(); i += 2) {\n            s[i] = s[i - 1] +\
        \ (s[i] - '0');\n        }\n        return s;\n    }\n};"
      java: "class Solution {\n    public String replaceDigits(String s) {\n       \
        \ char[] chars = s.toCharArray();\n        for (int i = 1; i < chars.length;\
        \ i += 2) {\n            chars[i] = (char) (chars[i - 1] + (chars[i] - '0'));\n\
        \        }\n        return new String(chars);\n    }\n}"
      python: "class Solution(object):\n    def replaceDigits(self, s):\n        \"\"\
        \"\n        :type s: str\n        :rtype: str\n        \"\"\"\n        res =\
        \ list(s)\n        for i in range(1, len(res), 2):\n            res[i] = chr(ord(res[i\
        \ - 1]) + int(res[i]))\n        return \"\".join(res)"
      python3: "class Solution:\n    def replaceDigits(self, s: str) -> str:\n     \
        \   res = list(s)\n        for i in range(1, len(res), 2):\n            res[i]\
        \ = chr(ord(res[i - 1]) + int(res[i]))\n        return \"\".join(res)"
      c: "char* replaceDigits(char* s) {\n    for (int i = 1; s[i] != '\\0'; i += 2)\
        \ {\n        s[i] = s[i - 1] + (s[i] - '0');\n        if (s[i + 1] == '\\0')\
        \ {\n            break;\n        }\n    }\n    return s;\n}"
      csharp: "public class Solution {\n    public string ReplaceDigits(string s) {\n\
        \        char[] chars = s.ToCharArray();\n        for (int i = 1; i < chars.Length;\
        \ i += 2) {\n            chars[i] = (char)(chars[i - 1] + (chars[i] - '0'));\n\
        \        }\n        return new string(chars);\n    }\n}"
      javascript: "/**\n * @param {string} s\n * @return {string}\n */\nvar replaceDigits\
        \ = function(s) {\n    const arr = s.split('');\n    for (let i = 1; i < arr.length;\
        \ i += 2) {\n        arr[i] = String.fromCharCode(arr[i - 1].charCodeAt(0) +\
        \ Number(arr[i]));\n    }\n    return arr.join('');\n};"
      typescript: "function replaceDigits(s: string): string {\n    const chars = s.split('');\n\
        \    for (let i = 1; i < chars.length; i += 2) {\n        chars[i] = String.fromCharCode(chars[i\
        \ - 1].charCodeAt(0) + Number(chars[i]));\n    }\n    return chars.join('');\n\
        };"
      php: "class Solution {\n\n    /**\n     * @param String $s\n     * @return String\n\
        \     */\n    function replaceDigits($s) {\n        $n = strlen($s);\n     \
        \   for ($i = 1; $i < $n; $i += 2) {\n            $s[$i] = chr(ord($s[$i - 1])\
        \ + intval($s[$i]));\n        }\n        return $s;\n    }\n}"
      swift: "class Solution {\n    func replaceDigits(_ s: String) -> String {\n  \
        \      var chars = Array(s)\n        for i in stride(from: 1, to: chars.count,\
        \ by: 2) {\n            if let asciiPrev = chars[i - 1].asciiValue, let digitVal\
        \ = chars[i].wholeNumberValue {\n                chars[i] = Character(UnicodeScalar(asciiPrev\
        \ + UInt8(digitVal)))\n            }\n        }\n        return String(chars)\n\
        \    }\n}"
      kotlin: "class Solution {\n    fun replaceDigits(s: String): String {\n      \
        \  val chars = s.toCharArray()\n        for (i in 1 until chars.size step 2)\
        \ {\n            chars[i] = (chars[i - 1].code + (chars[i] - '0')).toChar()\n\
        \        }\n        return String(chars)\n    }\n}"
      dart: "class Solution {\n  String replaceDigits(String s) {\n    List<int> codeUnits\
        \ = s.codeUnits.toList();\n    for (int i = 1; i < codeUnits.length; i += 2)\
        \ {\n      codeUnits[i] = codeUnits[i - 1] + (codeUnits[i] - 48);\n    }\n \
        \   return String.fromCharCodes(codeUnits);\n  }\n}"
      go: "func replaceDigits(s string) string {\n    b := []byte(s)\n    for i := 1;\
        \ i < len(b); i += 2 {\n        b[i] = b[i-1] + (b[i] - '0')\n    }\n    return\
        \ string(b)\n}"
      ruby: "# @param {String} s\n# @return {String}\ndef replace_digits(s)\n  res =\
        \ s.chars\n  (1...res.length).step(2) do |i|\n    res[i] = (res[i - 1].ord +\
        \ res[i].to_i).chr\n  end\n  res.join\nend"
      scala: "object Solution {\n    def replaceDigits(s: String): String = {\n    \
        \    val arr = s.toCharArray\n        for (i <- 1 until arr.length by 2) {\n\
        \            arr(i) = (arr(i - 1) + (arr(i) - '0')).toChar\n        }\n    \
        \    new String(arr)\n    }\n}"
      rust: "impl Solution {\n    pub fn replace_digits(s: String) -> String {\n   \
        \     let mut bytes = s.into_bytes();\n        for i in (1..bytes.len()).step_by(2)\
        \ {\n            bytes[i] = bytes[i - 1] + (bytes[i] - b'0');\n        }\n \
        \       String::from_utf8(bytes).unwrap()\n    }\n}"
      racket: "(define/contract (replace-digits s)\n  (-> string? string?)\n  (let*\
        \ ([chars (string->list s)]\n         [n (length chars)]\n         [vec (list->vector\
        \ chars)])\n    (for ([i (in-range 1 n 2)])\n      (let* ([prev (char->integer\
        \ (vector-ref vec (- i 1)))]\n             [digit (- (char->integer (vector-ref\
        \ vec i)) (char->integer #\\0))]\n             [new-char (integer->char (+ prev\
        \ digit))])\n        (vector-set! vec i new-char)))\n    (list->string (vector->list\
        \ vec))))"
      erlang: "-spec replace_digits(S :: unicode:unicode_binary()) -> unicode:unicode_binary().\n\
        replace_digits(S) ->\n  List = unicode:characters_to_list(S),\n  Replaced =\
        \ replace_list(List),\n  unicode:characters_to_binary(Replaced).\n\nreplace_list([])\
        \ -> [];\nreplace_list([C]) -> [C];\nreplace_list([C, D | Rest]) ->\n  [C, C\
        \ + (D - $0) | replace_list(Rest)]."
      elixir: "defmodule Solution do\n  @spec replace_digits(s :: String.t) :: String.t\n\
        \  def replace_digits(s) do\n    s\n    |> to_charlist()\n    |> do_replace()\n\
        \    |> to_string()\n  end\n\n  defp do_replace([]), do: []\n  defp do_replace([c]),\
        \ do: [c]\n  defp do_replace([c, d | rest]) do\n    [c, c + (d - ?0) | do_replace(rest)]\n\
        \  end\nend"
    approach: 'The problem requires transforming each digit at an odd index into a lowercase
      letter obtained by shifting the preceding character at the even index by the value
      of that digit. Since the string has letters at even indices and digits at odd
      indices, we can iterate through the string examining indices with a step of two,
      starting from index 1 up to the end of the string.


      At each odd index, the integer value of the digit is obtained by subtracting the
      ASCII value of ''0'' from the character. We then compute the shifted character
      by adding this integer value directly to the ASCII code of the character at the
      preceding index. In languages with mutable strings or character arrays, this modification
      can be performed directly in place; otherwise, we can collect the transformed
      characters into an array or buffer and reconstruct the resulting string.'
    time_complexity: O(n) where n is the length of the string s. We iterate through
      the string once and process each character in constant time.
    space_complexity: O(1) auxiliary space beyond the output string (or character array)
      since all operations are performed in place or using a single buffer for the result.
    elapsed_time: 144.1437211036682
    model: gemini-3.8-flash
    generated_at: '2026-12-13 11:03:41 '
---

## Problem #1844: Replace All Digits with Characters

**Difficulty:** Easy

**Topics:** String

## Problem Description

<p>You are given a <strong>0-indexed</strong> string <code>s</code> that has lowercase English letters in its <strong>even</strong> indices and digits in its <strong>odd</strong> indices.</p>

<p>You must perform an operation <code>shift(c, x)</code>, where <code>c</code> is a character and <code>x</code> is a digit, that returns the <code>x<sup>th</sup></code> character after <code>c</code>.</p>

<ul>
	<li>For example, <code>shift(&#39;a&#39;, 5) = &#39;f&#39;</code> and <code>shift(&#39;x&#39;, 0) = &#39;x&#39;</code>.</li>
</ul>

<p>For every <strong>odd</strong> index <code>i</code>, you want to replace the digit <code>s[i]</code> with the result of the <code>shift(s[i-1], s[i])</code> operation.</p>

<p>Return <code>s</code><em> </em>after replacing all digits. It is <strong>guaranteed</strong> that<em> </em><code>shift(s[i-1], s[i])</code><em> </em>will never exceed<em> </em><code>&#39;z&#39;</code>.</p>

<p><strong>Note</strong> that <code>shift(c, x)</code> is <strong>not</strong> a preloaded function, but an operation <em>to be implemented</em> as part of the solution.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;a1c1e1&quot;
<strong>Output:</strong> &quot;abcdef&quot;
<strong>Explanation: </strong>The digits are replaced as follows:
- s[1] -&gt; shift(&#39;a&#39;,1) = &#39;b&#39;
- s[3] -&gt; shift(&#39;c&#39;,1) = &#39;d&#39;
- s[5] -&gt; shift(&#39;e&#39;,1) = &#39;f&#39;</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;a1b2c3d4e&quot;
<strong>Output:</strong> &quot;abbdcfdhe&quot;
<strong>Explanation: </strong>The digits are replaced as follows:
- s[1] -&gt; shift(&#39;a&#39;,1) = &#39;b&#39;
- s[3] -&gt; shift(&#39;b&#39;,2) = &#39;d&#39;
- s[5] -&gt; shift(&#39;c&#39;,3) = &#39;f&#39;
- s[7] -&gt; shift(&#39;d&#39;,4) = &#39;h&#39;</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length &lt;= 100</code></li>
	<li><code>s</code> consists only of lowercase English letters and digits.</li>
	<li><code>shift(s[i-1], s[i]) &lt;= &#39;z&#39;</code> for all <strong>odd</strong> indices <code>i</code>.</li>
</ul>


## Hints

1. We just need to replace every even positioned character with the character s[i] positions ahead of the character preceding it

2. Get the position of the preceeding character in alphabet then advance it s[i] positions and get the character at that position

## ✨ AI-Generated Solution (gemini-3.8-flash)

### Approach

The problem requires transforming each digit at an odd index into a lowercase letter obtained by shifting the preceding character at the even index by the value of that digit. Since the string has letters at even indices and digits at odd indices, we can iterate through the string examining indices with a step of two, starting from index 1 up to the end of the string.

At each odd index, the integer value of the digit is obtained by subtracting the ASCII value of '0' from the character. We then compute the shifted character by adding this integer value directly to the ASCII code of the character at the preceding index. In languages with mutable strings or character arrays, this modification can be performed directly in place; otherwise, we can collect the transformed characters into an array or buffer and reconstruct the resulting string.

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
    string replaceDigits(string s) {
        for (int i = 1; i < s.length(); i += 2) {
            s[i] = s[i - 1] + (s[i] - '0');
        }
        return s;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public String replaceDigits(String s) {
        char[] chars = s.toCharArray();
        for (int i = 1; i < chars.length; i += 2) {
            chars[i] = (char) (chars[i - 1] + (chars[i] - '0'));
        }
        return new String(chars);
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        res = list(s)
        for i in range(1, len(res), 2):
            res[i] = chr(ord(res[i - 1]) + int(res[i]))
        return "".join(res)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def replaceDigits(self, s: str) -> str:
        res = list(s)
        for i in range(1, len(res), 2):
            res[i] = chr(ord(res[i - 1]) + int(res[i]))
        return "".join(res)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
char* replaceDigits(char* s) {
    for (int i = 1; s[i] != '\0'; i += 2) {
        s[i] = s[i - 1] + (s[i] - '0');
        if (s[i + 1] == '\0') {
            break;
        }
    }
    return s;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public string ReplaceDigits(string s) {
        char[] chars = s.ToCharArray();
        for (int i = 1; i < chars.Length; i += 2) {
            chars[i] = (char)(chars[i - 1] + (chars[i] - '0'));
        }
        return new string(chars);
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
var replaceDigits = function(s) {
    const arr = s.split('');
    for (let i = 1; i < arr.length; i += 2) {
        arr[i] = String.fromCharCode(arr[i - 1].charCodeAt(0) + Number(arr[i]));
    }
    return arr.join('');
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function replaceDigits(s: string): string {
    const chars = s.split('');
    for (let i = 1; i < chars.length; i += 2) {
        chars[i] = String.fromCharCode(chars[i - 1].charCodeAt(0) + Number(chars[i]));
    }
    return chars.join('');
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
    function replaceDigits($s) {
        $n = strlen($s);
        for ($i = 1; $i < $n; $i += 2) {
            $s[$i] = chr(ord($s[$i - 1]) + intval($s[$i]));
        }
        return $s;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func replaceDigits(_ s: String) -> String {
        var chars = Array(s)
        for i in stride(from: 1, to: chars.count, by: 2) {
            if let asciiPrev = chars[i - 1].asciiValue, let digitVal = chars[i].wholeNumberValue {
                chars[i] = Character(UnicodeScalar(asciiPrev + UInt8(digitVal)))
            }
        }
        return String(chars)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun replaceDigits(s: String): String {
        val chars = s.toCharArray()
        for (i in 1 until chars.size step 2) {
            chars[i] = (chars[i - 1].code + (chars[i] - '0')).toChar()
        }
        return String(chars)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  String replaceDigits(String s) {
    List<int> codeUnits = s.codeUnits.toList();
    for (int i = 1; i < codeUnits.length; i += 2) {
      codeUnits[i] = codeUnits[i - 1] + (codeUnits[i] - 48);
    }
    return String.fromCharCodes(codeUnits);
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func replaceDigits(s string) string {
    b := []byte(s)
    for i := 1; i < len(b); i += 2 {
        b[i] = b[i-1] + (b[i] - '0')
    }
    return string(b)
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {String} s
# @return {String}
def replace_digits(s)
  res = s.chars
  (1...res.length).step(2) do |i|
    res[i] = (res[i - 1].ord + res[i].to_i).chr
  end
  res.join
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def replaceDigits(s: String): String = {
        val arr = s.toCharArray
        for (i <- 1 until arr.length by 2) {
            arr(i) = (arr(i - 1) + (arr(i) - '0')).toChar
        }
        new String(arr)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn replace_digits(s: String) -> String {
        let mut bytes = s.into_bytes();
        for i in (1..bytes.len()).step_by(2) {
            bytes[i] = bytes[i - 1] + (bytes[i] - b'0');
        }
        String::from_utf8(bytes).unwrap()
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (replace-digits s)
  (-> string? string?)
  (let* ([chars (string->list s)]
         [n (length chars)]
         [vec (list->vector chars)])
    (for ([i (in-range 1 n 2)])
      (let* ([prev (char->integer (vector-ref vec (- i 1)))]
             [digit (- (char->integer (vector-ref vec i)) (char->integer #\0))]
             [new-char (integer->char (+ prev digit))])
        (vector-set! vec i new-char)))
    (list->string (vector->list vec))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec replace_digits(S :: unicode:unicode_binary()) -> unicode:unicode_binary().
replace_digits(S) ->
  List = unicode:characters_to_list(S),
  Replaced = replace_list(List),
  unicode:characters_to_binary(Replaced).

replace_list([]) -> [];
replace_list([C]) -> [C];
replace_list([C, D | Rest]) ->
  [C, C + (D - $0) | replace_list(Rest)].
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec replace_digits(s :: String.t) :: String.t
  def replace_digits(s) do
    s
    |> to_charlist()
    |> do_replace()
    |> to_string()
  end

  defp do_replace([]), do: []
  defp do_replace([c]), do: [c]
  defp do_replace([c, d | rest]) do
    [c, c + (d - ?0) | do_replace(rest)]
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(n) where n is the length of the string s. We iterate through the string once and process each character in constant time.
- **Space Complexity:** O(1) auxiliary space beyond the output string (or character array) since all operations are performed in place or using a single buffer for the result.
