---
layout: post
title: "Check If String Is a Prefix of Array"
date: 2026-12-19 09:00:00 +0900
categories: [LeetCode, Easy]
tags: ["Array", "Two Pointers", "String"]
difficulty: Easy
leetcode_url: https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    bool isPrefixString(string s, vector<string>&\
        \ words) {\n        string prefix = \"\";\n        for (const string& word :\
        \ words) {\n            prefix += word;\n            if (prefix == s) {\n  \
        \              return true;\n            }\n            if (prefix.length()\
        \ > s.length()) {\n                return false;\n            }\n        }\n\
        \        return false;\n    }\n};"
      java: "class Solution {\n    public boolean isPrefixString(String s, String[]\
        \ words) {\n        StringBuilder sb = new StringBuilder();\n        for (String\
        \ word : words) {\n            sb.append(word);\n            if (sb.length()\
        \ == s.length()) {\n                return sb.toString().equals(s);\n      \
        \      }\n            if (sb.length() > s.length()) {\n                return\
        \ false;\n            }\n        }\n        return false;\n    }\n}"
      python: "class Solution(object):\n    def isPrefixString(self, s, words):\n  \
        \      \"\"\"\n        :type s: str\n        :type words: List[str]\n      \
        \  :rtype: bool\n        \"\"\"\n        prefix = \"\"\n        for word in\
        \ words:\n            prefix += word\n            if prefix == s:\n        \
        \        return True\n            if len(prefix) > len(s):\n               \
        \ return False\n        return False"
      python3: "class Solution:\n    def isPrefixString(self, s: str, words: list[str])\
        \ -> bool:\n        prefix = \"\"\n        for word in words:\n            prefix\
        \ += word\n            if prefix == s:\n                return True\n      \
        \      if len(prefix) > len(s):\n                return False\n        return\
        \ False"
      c: "bool isPrefixString(char* s, char** words, int wordsSize) {\n    int sIdx\
        \ = 0;\n    for (int i = 0; i < wordsSize; i++) {\n        int wIdx = 0;\n \
        \       while (words[i][wIdx] != '\\0') {\n            if (s[sIdx] == '\\0'\
        \ || s[sIdx] != words[i][wIdx]) {\n                return false;\n         \
        \   }\n            sIdx++;\n            wIdx++;\n        }\n        if (s[sIdx]\
        \ == '\\0') {\n            return true;\n        }\n    }\n    return false;\n\
        }"
      csharp: "public class Solution {\n    public bool IsPrefixString(string s, string[]\
        \ words) {\n        System.Text.StringBuilder sb = new System.Text.StringBuilder();\n\
        \        foreach (string word in words) {\n            sb.Append(word);\n  \
        \          if (sb.Length == s.Length) {\n                return sb.ToString()\
        \ == s;\n            }\n            if (sb.Length > s.Length) {\n          \
        \      return false;\n            }\n        }\n        return false;\n    }\n\
        }"
      javascript: "/**\n * @param {string} s\n * @param {string[]} words\n * @return\
        \ {boolean}\n */\nvar isPrefixString = function(s, words) {\n    let prefix\
        \ = \"\";\n    for (const word of words) {\n        prefix += word;\n      \
        \  if (prefix === s) {\n            return true;\n        }\n        if (prefix.length\
        \ > s.length) {\n            return false;\n        }\n    }\n    return false;\n\
        };"
      typescript: "function isPrefixString(s: string, words: string[]): boolean {\n\
        \    let prefix = \"\";\n    for (const word of words) {\n        prefix +=\
        \ word;\n        if (prefix === s) {\n            return true;\n        }\n\
        \        if (prefix.length > s.length) {\n            return false;\n      \
        \  }\n    }\n    return false;\n};"
      php: "class Solution {\n\n    /**\n     * @param String $s\n     * @param String[]\
        \ $words\n     * @return Boolean\n     */\n    function isPrefixString($s, $words)\
        \ {\n        $prefix = \"\";\n        foreach ($words as $word) {\n        \
        \    $prefix .= $word;\n            if ($prefix === $s) {\n                return\
        \ true;\n            }\n            if (strlen($prefix) > strlen($s)) {\n  \
        \              return false;\n            }\n        }\n        return false;\n\
        \    }\n}"
      swift: "class Solution {\n    func isPrefixString(_ s: String, _ words: [String])\
        \ -> Bool {\n        var prefix = \"\"\n        for word in words {\n      \
        \      prefix += word\n            if prefix == s {\n                return\
        \ true\n            }\n            if prefix.count > s.count {\n           \
        \     return false\n            }\n        }\n        return false\n    }\n}"
      kotlin: "class Solution {\n    fun isPrefixString(s: String, words: Array<String>):\
        \ Boolean {\n        var prefix = \"\"\n        for (word in words) {\n    \
        \        prefix += word\n            if (prefix == s) {\n                return\
        \ true\n            }\n            if (prefix.length > s.length) {\n       \
        \         return false\n            }\n        }\n        return false\n   \
        \ }\n}"
      dart: "class Solution {\n  bool isPrefixString(String s, List<String> words) {\n\
        \    String prefix = \"\";\n    for (String word in words) {\n      prefix +=\
        \ word;\n      if (prefix == s) {\n        return true;\n      }\n      if (prefix.length\
        \ > s.length) {\n        return false;\n      }\n    }\n    return false;\n\
        \  }\n}"
      go: "func isPrefixString(s string, words []string) bool {\n    prefix := \"\"\n\
        \    for _, word := range words {\n        prefix += word\n        if prefix\
        \ == s {\n            return true\n        }\n        if len(prefix) > len(s)\
        \ {\n            return false\n        }\n    }\n    return false\n}"
      ruby: "def is_prefix_string(s, words)\n  prefix = \"\"\n  words.each do |word|\n\
        \    prefix += word\n    return true if prefix == s\n    return false if prefix.length\
        \ > s.length\n  end\n  false\nend"
      scala: "object Solution {\n    def isPrefixString(s: String, words: Array[String]):\
        \ Boolean = {\n        var prefix = \"\"\n        for (word <- words) {\n  \
        \          prefix += word\n            if (prefix == s) return true\n      \
        \      if (prefix.length > s.length) return false\n        }\n        false\n\
        \    }\n}"
      rust: "impl Solution {\n    pub fn is_prefix_string(s: String, words: Vec<String>)\
        \ -> bool {\n        let mut prefix = String::new();\n        for word in words\
        \ {\n            prefix.push_str(&word);\n            if prefix == s {\n   \
        \             return true;\n            }\n            if prefix.len() > s.len()\
        \ {\n                return false;\n            }\n        }\n        false\n\
        \    }\n}"
      racket: "(define/contract (is-prefix-string s words)\n  (-> string? (listof string?)\
        \ boolean?)\n  (let loop ([remaining-words words]\n             [prefix \"\"\
        ])\n    (cond\n      [(null? remaining-words) #f]\n      [else\n       (let\
        \ ([new-prefix (string-append prefix (car remaining-words))])\n         (cond\n\
        \           [(string=? new-prefix s) #t]\n           [(> (string-length new-prefix)\
        \ (string-length s)) #f]\n           [else (loop (cdr remaining-words) new-prefix)]))])))"
      erlang: "is_prefix_string(S, Words) ->\n  check(S, Words, <<>>).\n\ncheck(S, [Word\
        \ | Rest], Prefix) ->\n  NewPrefix = <<Prefix/binary, Word/binary>>,\n  if\n\
        \    NewPrefix =:= S -> true;\n    byte_size(NewPrefix) > byte_size(S) -> false;\n\
        \    true -> check(S, Rest, NewPrefix)\n  end;\ncheck(_S, [], _Prefix) ->\n\
        \  false."
      elixir: "defmodule Solution do\n  @spec is_prefix_string(s :: String.t, words\
        \ :: [String.t]) :: boolean\n  def is_prefix_string(s, words) do\n    check(s,\
        \ words, \"\")\n  end\n\n  defp check(s, [word | rest], acc) do\n    new_acc\
        \ = acc <> word\n    cond do\n      new_acc == s -> true\n      String.length(new_acc)\
        \ > String.length(s) -> false\n      true -> check(s, rest, new_acc)\n    end\n\
        \  end\n  defp check(_s, [], _acc), do: false\nend"
    approach: 'To determine if the string s is a prefix string of the words array, we
      can iterate through words from the beginning while keeping track of the concatenated
      prefix. At each word, we append it to our accumulating prefix or alternatively
      compare its characters directly against the corresponding slice of s. If at any
      point the length of the accumulated prefix exceeds the length of s, or if any
      character does not match, s cannot be formed as a prefix string, and we can immediately
      return false.


      If the accumulated prefix matches s completely and has the exact same length as
      s, then s is formed by concatenating the first k strings of words for some positive
      k, so we return true. If we finish processing all words in the array and the concatenated
      string has still not reached the length of s, or never exactly matched s at a
      word boundary, then s is not a prefix string, and we return false.'
    time_complexity: O(min(N, M)) where N is the length of s and M is the total number
      of characters across all words in the words array. We stop processing as soon
      as the matched prefix reaches or exceeds the length of s, performing at most O(N)
      character comparisons.
    space_complexity: O(1) auxiliary space beyond the input when matching characters
      using pointers or indices, or O(N) auxiliary space if using a string builder or
      accumulator to store the current prefix.
    elapsed_time: 194.30397248268127
    model: gemini-3-flash-preview
    generated_at: 2026-12-19 03:25:26 UTC
---

## Problem #1961: Check If String Is a Prefix of Array

**Difficulty:** Easy

**Topics:** Array, Two Pointers, String

## Problem Description

<p>Given a string <code>s</code> and an array of strings <code>words</code>, determine whether <code>s</code> is a <strong>prefix string</strong> of <code>words</code>.</p>

<p>A string <code>s</code> is a <strong>prefix string</strong> of <code>words</code> if <code>s</code> can be made by concatenating the first <code>k</code> strings in <code>words</code> for some <strong>positive</strong> <code>k</code> no larger than <code>words.length</code>.</p>

<p>Return <code>true</code><em> if </em><code>s</code><em> is a <strong>prefix string</strong> of </em><code>words</code><em>, or </em><code>false</code><em> otherwise</em>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;iloveleetcode&quot;, words = [&quot;i&quot;,&quot;love&quot;,&quot;leetcode&quot;,&quot;apples&quot;]
<strong>Output:</strong> true
<strong>Explanation:</strong>
s can be made by concatenating &quot;i&quot;, &quot;love&quot;, and &quot;leetcode&quot; together.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;iloveleetcode&quot;, words = [&quot;apples&quot;,&quot;i&quot;,&quot;love&quot;,&quot;leetcode&quot;]
<strong>Output:</strong> false
<strong>Explanation:</strong>
It is impossible to make s using a prefix of arr.</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= words.length &lt;= 100</code></li>
	<li><code>1 &lt;= words[i].length &lt;= 20</code></li>
	<li><code>1 &lt;= s.length &lt;= 1000</code></li>
	<li><code>words[i]</code> and <code>s</code> consist of only lowercase English letters.</li>
</ul>


## Hints

1. There are only words.length prefix strings.

2. Create all of them and see if s is one of them.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

To determine if the string s is a prefix string of the words array, we can iterate through words from the beginning while keeping track of the concatenated prefix. At each word, we append it to our accumulating prefix or alternatively compare its characters directly against the corresponding slice of s. If at any point the length of the accumulated prefix exceeds the length of s, or if any character does not match, s cannot be formed as a prefix string, and we can immediately return false.

If the accumulated prefix matches s completely and has the exact same length as s, then s is formed by concatenating the first k strings of words for some positive k, so we return true. If we finish processing all words in the array and the concatenated string has still not reached the length of s, or never exactly matched s at a word boundary, then s is not a prefix string, and we return false.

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
    bool isPrefixString(string s, vector<string>& words) {
        string prefix = "";
        for (const string& word : words) {
            prefix += word;
            if (prefix == s) {
                return true;
            }
            if (prefix.length() > s.length()) {
                return false;
            }
        }
        return false;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public boolean isPrefixString(String s, String[] words) {
        StringBuilder sb = new StringBuilder();
        for (String word : words) {
            sb.append(word);
            if (sb.length() == s.length()) {
                return sb.toString().equals(s);
            }
            if (sb.length() > s.length()) {
                return false;
            }
        }
        return false;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        prefix = ""
        for word in words:
            prefix += word
            if prefix == s:
                return True
            if len(prefix) > len(s):
                return False
        return False
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefix = ""
        for word in words:
            prefix += word
            if prefix == s:
                return True
            if len(prefix) > len(s):
                return False
        return False
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
bool isPrefixString(char* s, char** words, int wordsSize) {
    int sIdx = 0;
    for (int i = 0; i < wordsSize; i++) {
        int wIdx = 0;
        while (words[i][wIdx] != '\0') {
            if (s[sIdx] == '\0' || s[sIdx] != words[i][wIdx]) {
                return false;
            }
            sIdx++;
            wIdx++;
        }
        if (s[sIdx] == '\0') {
            return true;
        }
    }
    return false;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public bool IsPrefixString(string s, string[] words) {
        System.Text.StringBuilder sb = new System.Text.StringBuilder();
        foreach (string word in words) {
            sb.Append(word);
            if (sb.Length == s.Length) {
                return sb.ToString() == s;
            }
            if (sb.Length > s.Length) {
                return false;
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
 * @param {string[]} words
 * @return {boolean}
 */
var isPrefixString = function(s, words) {
    let prefix = "";
    for (const word of words) {
        prefix += word;
        if (prefix === s) {
            return true;
        }
        if (prefix.length > s.length) {
            return false;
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
function isPrefixString(s: string, words: string[]): boolean {
    let prefix = "";
    for (const word of words) {
        prefix += word;
        if (prefix === s) {
            return true;
        }
        if (prefix.length > s.length) {
            return false;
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
     * @param String[] $words
     * @return Boolean
     */
    function isPrefixString($s, $words) {
        $prefix = "";
        foreach ($words as $word) {
            $prefix .= $word;
            if ($prefix === $s) {
                return true;
            }
            if (strlen($prefix) > strlen($s)) {
                return false;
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
    func isPrefixString(_ s: String, _ words: [String]) -> Bool {
        var prefix = ""
        for word in words {
            prefix += word
            if prefix == s {
                return true
            }
            if prefix.count > s.count {
                return false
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
    fun isPrefixString(s: String, words: Array<String>): Boolean {
        var prefix = ""
        for (word in words) {
            prefix += word
            if (prefix == s) {
                return true
            }
            if (prefix.length > s.length) {
                return false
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
  bool isPrefixString(String s, List<String> words) {
    String prefix = "";
    for (String word in words) {
      prefix += word;
      if (prefix == s) {
        return true;
      }
      if (prefix.length > s.length) {
        return false;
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
func isPrefixString(s string, words []string) bool {
    prefix := ""
    for _, word := range words {
        prefix += word
        if prefix == s {
            return true
        }
        if len(prefix) > len(s) {
            return false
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
def is_prefix_string(s, words)
  prefix = ""
  words.each do |word|
    prefix += word
    return true if prefix == s
    return false if prefix.length > s.length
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
    def isPrefixString(s: String, words: Array[String]): Boolean = {
        var prefix = ""
        for (word <- words) {
            prefix += word
            if (prefix == s) return true
            if (prefix.length > s.length) return false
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
    pub fn is_prefix_string(s: String, words: Vec<String>) -> bool {
        let mut prefix = String::new();
        for word in words {
            prefix.push_str(&word);
            if prefix == s {
                return true;
            }
            if prefix.len() > s.len() {
                return false;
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
(define/contract (is-prefix-string s words)
  (-> string? (listof string?) boolean?)
  (let loop ([remaining-words words]
             [prefix ""])
    (cond
      [(null? remaining-words) #f]
      [else
       (let ([new-prefix (string-append prefix (car remaining-words))])
         (cond
           [(string=? new-prefix s) #t]
           [(> (string-length new-prefix) (string-length s)) #f]
           [else (loop (cdr remaining-words) new-prefix)]))])))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
is_prefix_string(S, Words) ->
  check(S, Words, <<>>).

check(S, [Word | Rest], Prefix) ->
  NewPrefix = <<Prefix/binary, Word/binary>>,
  if
    NewPrefix =:= S -> true;
    byte_size(NewPrefix) > byte_size(S) -> false;
    true -> check(S, Rest, NewPrefix)
  end;
check(_S, [], _Prefix) ->
  false.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec is_prefix_string(s :: String.t, words :: [String.t]) :: boolean
  def is_prefix_string(s, words) do
    check(s, words, "")
  end

  defp check(s, [word | rest], acc) do
    new_acc = acc <> word
    cond do
      new_acc == s -> true
      String.length(new_acc) > String.length(s) -> false
      true -> check(s, rest, new_acc)
    end
  end
  defp check(_s, [], _acc), do: false
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(min(N, M)) where N is the length of s and M is the total number of characters across all words in the words array. We stop processing as soon as the matched prefix reaches or exceeds the length of s, performing at most O(N) character comparisons.
- **Space Complexity:** O(1) auxiliary space beyond the input when matching characters using pointers or indices, or O(N) auxiliary space if using a string builder or accumulator to store the current prefix.
