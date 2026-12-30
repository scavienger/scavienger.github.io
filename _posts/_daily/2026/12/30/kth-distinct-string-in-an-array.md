---
layout: post
title: "Kth Distinct String in an Array"
date: 2026-12-30 09:00:00 +0900
categories: [LeetCode, Easy]
tags: ["Array", "Hash Table", "String", "Counting"]
difficulty: Easy
leetcode_url: https://leetcode.com/problems/kth-distinct-string-in-an-array/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    string kthDistinct(vector<string>& arr, int\
        \ k) {\n        unordered_map<string, int> count;\n        for (const string&\
        \ s : arr) {\n            count[s]++;\n        }\n        for (const string&\
        \ s : arr) {\n            if (count[s] == 1) {\n                k--;\n     \
        \           if (k == 0) {\n                    return s;\n                }\n\
        \            }\n        }\n        return \"\";\n    }\n};"
      java: "class Solution {\n    public String kthDistinct(String[] arr, int k) {\n\
        \        Map<String, Integer> count = new HashMap<>();\n        for (String\
        \ s : arr) {\n            count.put(s, count.getOrDefault(s, 0) + 1);\n    \
        \    }\n        for (String s : arr) {\n            if (count.get(s) == 1) {\n\
        \                k--;\n                if (k == 0) {\n                    return\
        \ s;\n                }\n            }\n        }\n        return \"\";\n  \
        \  }\n}"
      python: "class Solution(object):\n    def kthDistinct(self, arr, k):\n       \
        \ \"\"\"\n        :type arr: List[str]\n        :type k: int\n        :rtype:\
        \ str\n        \"\"\"\n        count = collections.Counter(arr)\n        for\
        \ s in arr:\n            if count[s] == 1:\n                k -= 1\n       \
        \         if k == 0:\n                    return s\n        return \"\""
      python3: "class Solution:\n    def kthDistinct(self, arr: list[str], k: int) ->\
        \ str:\n        count = collections.Counter(arr)\n        for s in arr:\n  \
        \          if count[s] == 1:\n                k -= 1\n                if k ==\
        \ 0:\n                    return s\n        return \"\""
      c: "char* kthDistinct(char** arr, int arrSize, int k) {\n    int count[1000] =\
        \ {0};\n    for (int i = 0; i < arrSize; i++) {\n        for (int j = 0; j <\
        \ arrSize; j++) {\n            if (strcmp(arr[i], arr[j]) == 0) {\n        \
        \        count[i]++;\n            }\n        }\n    }\n    for (int i = 0; i\
        \ < arrSize; i++) {\n        if (count[i] == 1) {\n            k--;\n      \
        \      if (k == 0) {\n                return arr[i];\n            }\n      \
        \  }\n    }\n    return \"\";\n}"
      csharp: "public class Solution {\n    public string KthDistinct(string[] arr,\
        \ int k) {\n        Dictionary<string, int> count = new Dictionary<string, int>();\n\
        \        foreach (string s in arr) {\n            if (count.ContainsKey(s))\
        \ {\n                count[s]++;\n            } else {\n                count[s]\
        \ = 1;\n            }\n        }\n        foreach (string s in arr) {\n    \
        \        if (count[s] == 1) {\n                k--;\n                if (k ==\
        \ 0) {\n                    return s;\n                }\n            }\n  \
        \      }\n        return \"\";\n    }\n}"
      javascript: "/**\n * @param {string[]} arr\n * @param {number} k\n * @return {string}\n\
        \ */\nvar kthDistinct = function(arr, k) {\n    const count = new Map();\n \
        \   for (const s of arr) {\n        count.set(s, (count.get(s) || 0) + 1);\n\
        \    }\n    for (const s of arr) {\n        if (count.get(s) === 1) {\n    \
        \        k--;\n            if (k === 0) {\n                return s;\n     \
        \       }\n        }\n    }\n    return \"\";\n};"
      typescript: "function kthDistinct(arr: string[], k: number): string {\n    const\
        \ count = new Map<string, number>();\n    for (const s of arr) {\n        count.set(s,\
        \ (count.get(s) || 0) + 1);\n    }\n    for (const s of arr) {\n        if (count.get(s)\
        \ === 1) {\n            k--;\n            if (k === 0) {\n                return\
        \ s;\n            }\n        }\n    }\n    return \"\";\n};"
      php: "class Solution {\n\n    /**\n     * @param String[] $arr\n     * @param\
        \ Integer $k\n     * @return String\n     */\n    function kthDistinct($arr,\
        \ $k) {\n        $count = array_count_values($arr);\n        foreach ($arr as\
        \ $s) {\n            if ($count[$s] === 1) {\n                $k--;\n      \
        \          if ($k === 0) {\n                    return $s;\n               \
        \ }\n            }\n        }\n        return \"\";\n    }\n}"
      swift: "class Solution {\n    func kthDistinct(_ arr: [String], _ k: Int) -> String\
        \ {\n        var count = [String: Int]()\n        for s in arr {\n         \
        \   count[s, default: 0] += 1\n        }\n        var remainingK = k\n     \
        \   for s in arr {\n            if count[s] == 1 {\n                remainingK\
        \ -= 1\n                if remainingK == 0 {\n                    return s\n\
        \                }\n            }\n        }\n        return \"\"\n    }\n}"
      kotlin: "class Solution {\n    fun kthDistinct(arr: Array<String>, k: Int): String\
        \ {\n        val count = HashMap<String, Int>()\n        for (s in arr) {\n\
        \            count[s] = count.getOrDefault(s, 0) + 1\n        }\n        var\
        \ remainingK = k\n        for (s in arr) {\n            if (count[s] == 1) {\n\
        \                remainingK--\n                if (remainingK == 0) {\n    \
        \                return s\n                }\n            }\n        }\n   \
        \     return \"\"\n    }\n}"
      dart: "class Solution {\n  String kthDistinct(List<String> arr, int k) {\n   \
        \ Map<String, int> count = {};\n    for (var s in arr) {\n      count[s] = (count[s]\
        \ ?? 0) + 1;\n    }\n    for (var s in arr) {\n      if (count[s] == 1) {\n\
        \        k--;\n        if (k == 0) {\n          return s;\n        }\n     \
        \ }\n    }\n    return \"\";\n  }\n}"
      go: "func kthDistinct(arr []string, k int) string {\n    count := make(map[string]int)\n\
        \    for _, s := range arr {\n        count[s]++\n    }\n    for _, s := range\
        \ arr {\n        if count[s] == 1 {\n            k--\n            if k == 0\
        \ {\n                return s\n            }\n        }\n    }\n    return \"\
        \"\n}"
      ruby: "# @param {String[]} arr\n# @param {Integer} k\n# @return {String}\ndef\
        \ kth_distinct(arr, k)\n    counts = arr.tally\n    arr.each do |s|\n      \
        \  if counts[s] == 1\n            k -= 1\n            return s if k == 0\n \
        \       end\n    end\n    \"\"\nend"
      scala: "object Solution {\n    def kthDistinct(arr: Array[String], k: Int): String\
        \ = {\n        val counts = arr.groupMapReduce(identity)(_ => 1)(_ + _)\n  \
        \      var rem = k\n        for (s <- arr) {\n            if (counts(s) == 1)\
        \ {\n                rem -= 1\n                if (rem == 0) return s\n    \
        \        }\n        }\n        \"\"\n    }\n}"
      rust: "use std::collections::HashMap;\n\nimpl Solution {\n    pub fn kth_distinct(arr:\
        \ Vec<String>, k: i32) -> String {\n        let mut counts = HashMap::new();\n\
        \        for s in &arr {\n            *counts.entry(s.as_str()).or_insert(0)\
        \ += 1;\n        }\n        let mut rem = k;\n        for s in &arr {\n    \
        \        if counts[s.as_str()] == 1 {\n                rem -= 1;\n         \
        \       if rem == 0 {\n                    return s.clone();\n             \
        \   }\n            }\n        }\n        String::new()\n    }\n}"
      racket: "(define/contract (kth-distinct arr k)\n  (-> (listof string?) exact-integer?\
        \ string?)\n  (define counts (make-hash))\n  (for ([s arr])\n    (hash-set!\
        \ counts s (add1 (hash-ref counts s 0))))\n  (let loop ([lst arr] [rem k])\n\
        \    (cond\n      [(null? lst) \"\"]\n      [(= (hash-ref counts (car lst))\
        \ 1)\n       (if (= rem 1)\n           (car lst)\n           (loop (cdr lst)\
        \ (sub1 rem)))]\n      [else\n       (loop (cdr lst) rem)])))"
      erlang: "-spec kth_distinct(Arr :: [unicode:unicode_binary()], K :: integer())\
        \ -> unicode:unicode_binary().\nkth_distinct(Arr, K) ->\n  Counts = lists:foldl(fun(S,\
        \ Acc) ->\n    maps:update_with(S, fun(V) -> V + 1 end, 1, Acc)\n  end, #{},\
        \ Arr),\n  find_kth(Arr, Counts, K).\n\nfind_kth([], _Counts, _K) ->\n  <<>>;\n\
        find_kth([H | T], Counts, K) ->\n  case maps:get(H, Counts) of\n    1 when K\
        \ =:= 1 -> H;\n    1 -> find_kth(T, Counts, K - 1);\n    _ -> find_kth(T, Counts,\
        \ K)\n  end."
      elixir: "defmodule Solution do\n  @spec kth_distinct(arr :: [String.t], k :: integer)\
        \ :: String.t\n  def kth_distinct(arr, k) do\n    counts = Enum.frequencies(arr)\n\
        \    arr\n    |> Enum.filter(&(Map.get(counts, &1) == 1))\n    |> Enum.at(k\
        \ - 1, \"\")\n  end\nend"
    approach: 'To find the kth distinct string, we first determine the frequency of
      each string in the array. We can use a hash map or frequency table to record how
      many times each string appears. In the first pass over the array, we populate
      the map with the occurrence count for every string.


      In the second pass, we iterate through the original array in order, checking the
      frequency of each string from the map. When we encounter a string with a frequency
      of exactly one, it qualifies as distinct. We decrement k by one each time we find
      such a string. As soon as k reaches zero, that string is the kth distinct string
      and is returned immediately. If the array is exhausted and fewer than k distinct
      strings have been found, we return an empty string.'
    time_complexity: O(n * m), where n is the length of the array arr and m is the maximum
      length of a string (at most 5). Populating the frequency map takes O(n * m) time
      because hashing and string comparisons take O(m) time. The second pass also takes
      O(n * m) time to perform lookups in the map. Thus, the total time complexity is
      linear with respect to the input size.
    space_complexity: O(n * m), where n is the number of strings and m is the maximum
      length of each string. The auxiliary space is utilized by the hash map to store
      each distinct string and its frequency count.
    elapsed_time: 132.65815544128418
    model: gemini-3.8-flash
    generated_at: 2026-12-30 04:26:53 UTC
---

## Problem #2053: Kth Distinct String in an Array

**Difficulty:** Easy

**Topics:** Array, Hash Table, String, Counting

## Problem Description

<p>A <strong>distinct string</strong> is a string that is present only <strong>once</strong> in an array.</p>

<p>Given an array of strings <code>arr</code>, and an integer <code>k</code>, return <em>the </em><code>k<sup>th</sup></code><em> <strong>distinct string</strong> present in </em><code>arr</code>. If there are <strong>fewer</strong> than <code>k</code> distinct strings, return <em>an <strong>empty string </strong></em><code>&quot;&quot;</code>.</p>

<p>Note that the strings are considered in the <strong>order in which they appear</strong> in the array.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> arr = [&quot;d&quot;,&quot;b&quot;,&quot;c&quot;,&quot;b&quot;,&quot;c&quot;,&quot;a&quot;], k = 2
<strong>Output:</strong> &quot;a&quot;
<strong>Explanation:</strong>
The only distinct strings in arr are &quot;d&quot; and &quot;a&quot;.
&quot;d&quot; appears 1<sup>st</sup>, so it is the 1<sup>st</sup> distinct string.
&quot;a&quot; appears 2<sup>nd</sup>, so it is the 2<sup>nd</sup> distinct string.
Since k == 2, &quot;a&quot; is returned. 
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> arr = [&quot;aaa&quot;,&quot;aa&quot;,&quot;a&quot;], k = 1
<strong>Output:</strong> &quot;aaa&quot;
<strong>Explanation:</strong>
All strings in arr are distinct, so the 1<sup>st</sup> string &quot;aaa&quot; is returned.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> arr = [&quot;a&quot;,&quot;b&quot;,&quot;a&quot;], k = 3
<strong>Output:</strong> &quot;&quot;
<strong>Explanation:</strong>
The only distinct string is &quot;b&quot;. Since there are fewer than 3 distinct strings, we return an empty string &quot;&quot;.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= k &lt;= arr.length &lt;= 1000</code></li>
	<li><code>1 &lt;= arr[i].length &lt;= 5</code></li>
	<li><code>arr[i]</code> consists of lowercase English letters.</li>
</ul>


## Hints

1. Try 'mapping' the strings to check if they are unique or not.

## ✨ AI-Generated Solution (gemini-3.8-flash)

### Approach

To find the kth distinct string, we first determine the frequency of each string in the array. We can use a hash map or frequency table to record how many times each string appears. In the first pass over the array, we populate the map with the occurrence count for every string.

In the second pass, we iterate through the original array in order, checking the frequency of each string from the map. When we encounter a string with a frequency of exactly one, it qualifies as distinct. We decrement k by one each time we find such a string. As soon as k reaches zero, that string is the kth distinct string and is returned immediately. If the array is exhausted and fewer than k distinct strings have been found, we return an empty string.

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
    string kthDistinct(vector<string>& arr, int k) {
        unordered_map<string, int> count;
        for (const string& s : arr) {
            count[s]++;
        }
        for (const string& s : arr) {
            if (count[s] == 1) {
                k--;
                if (k == 0) {
                    return s;
                }
            }
        }
        return "";
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public String kthDistinct(String[] arr, int k) {
        Map<String, Integer> count = new HashMap<>();
        for (String s : arr) {
            count.put(s, count.getOrDefault(s, 0) + 1);
        }
        for (String s : arr) {
            if (count.get(s) == 1) {
                k--;
                if (k == 0) {
                    return s;
                }
            }
        }
        return "";
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        count = collections.Counter(arr)
        for s in arr:
            if count[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = collections.Counter(arr)
        for s in arr:
            if count[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
char* kthDistinct(char** arr, int arrSize, int k) {
    int count[1000] = {0};
    for (int i = 0; i < arrSize; i++) {
        for (int j = 0; j < arrSize; j++) {
            if (strcmp(arr[i], arr[j]) == 0) {
                count[i]++;
            }
        }
    }
    for (int i = 0; i < arrSize; i++) {
        if (count[i] == 1) {
            k--;
            if (k == 0) {
                return arr[i];
            }
        }
    }
    return "";
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public string KthDistinct(string[] arr, int k) {
        Dictionary<string, int> count = new Dictionary<string, int>();
        foreach (string s in arr) {
            if (count.ContainsKey(s)) {
                count[s]++;
            } else {
                count[s] = 1;
            }
        }
        foreach (string s in arr) {
            if (count[s] == 1) {
                k--;
                if (k == 0) {
                    return s;
                }
            }
        }
        return "";
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
/**
 * @param {string[]} arr
 * @param {number} k
 * @return {string}
 */
var kthDistinct = function(arr, k) {
    const count = new Map();
    for (const s of arr) {
        count.set(s, (count.get(s) || 0) + 1);
    }
    for (const s of arr) {
        if (count.get(s) === 1) {
            k--;
            if (k === 0) {
                return s;
            }
        }
    }
    return "";
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function kthDistinct(arr: string[], k: number): string {
    const count = new Map<string, number>();
    for (const s of arr) {
        count.set(s, (count.get(s) || 0) + 1);
    }
    for (const s of arr) {
        if (count.get(s) === 1) {
            k--;
            if (k === 0) {
                return s;
            }
        }
    }
    return "";
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
class Solution {

    /**
     * @param String[] $arr
     * @param Integer $k
     * @return String
     */
    function kthDistinct($arr, $k) {
        $count = array_count_values($arr);
        foreach ($arr as $s) {
            if ($count[$s] === 1) {
                $k--;
                if ($k === 0) {
                    return $s;
                }
            }
        }
        return "";
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func kthDistinct(_ arr: [String], _ k: Int) -> String {
        var count = [String: Int]()
        for s in arr {
            count[s, default: 0] += 1
        }
        var remainingK = k
        for s in arr {
            if count[s] == 1 {
                remainingK -= 1
                if remainingK == 0 {
                    return s
                }
            }
        }
        return ""
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun kthDistinct(arr: Array<String>, k: Int): String {
        val count = HashMap<String, Int>()
        for (s in arr) {
            count[s] = count.getOrDefault(s, 0) + 1
        }
        var remainingK = k
        for (s in arr) {
            if (count[s] == 1) {
                remainingK--
                if (remainingK == 0) {
                    return s
                }
            }
        }
        return ""
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  String kthDistinct(List<String> arr, int k) {
    Map<String, int> count = {};
    for (var s in arr) {
      count[s] = (count[s] ?? 0) + 1;
    }
    for (var s in arr) {
      if (count[s] == 1) {
        k--;
        if (k == 0) {
          return s;
        }
      }
    }
    return "";
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func kthDistinct(arr []string, k int) string {
    count := make(map[string]int)
    for _, s := range arr {
        count[s]++
    }
    for _, s := range arr {
        if count[s] == 1 {
            k--
            if k == 0 {
                return s
            }
        }
    }
    return ""
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {String[]} arr
# @param {Integer} k
# @return {String}
def kth_distinct(arr, k)
    counts = arr.tally
    arr.each do |s|
        if counts[s] == 1
            k -= 1
            return s if k == 0
        end
    end
    ""
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def kthDistinct(arr: Array[String], k: Int): String = {
        val counts = arr.groupMapReduce(identity)(_ => 1)(_ + _)
        var rem = k
        for (s <- arr) {
            if (counts(s) == 1) {
                rem -= 1
                if (rem == 0) return s
            }
        }
        ""
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
use std::collections::HashMap;

impl Solution {
    pub fn kth_distinct(arr: Vec<String>, k: i32) -> String {
        let mut counts = HashMap::new();
        for s in &arr {
            *counts.entry(s.as_str()).or_insert(0) += 1;
        }
        let mut rem = k;
        for s in &arr {
            if counts[s.as_str()] == 1 {
                rem -= 1;
                if rem == 0 {
                    return s.clone();
                }
            }
        }
        String::new()
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (kth-distinct arr k)
  (-> (listof string?) exact-integer? string?)
  (define counts (make-hash))
  (for ([s arr])
    (hash-set! counts s (add1 (hash-ref counts s 0))))
  (let loop ([lst arr] [rem k])
    (cond
      [(null? lst) ""]
      [(= (hash-ref counts (car lst)) 1)
       (if (= rem 1)
           (car lst)
           (loop (cdr lst) (sub1 rem)))]
      [else
       (loop (cdr lst) rem)])))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec kth_distinct(Arr :: [unicode:unicode_binary()], K :: integer()) -> unicode:unicode_binary().
kth_distinct(Arr, K) ->
  Counts = lists:foldl(fun(S, Acc) ->
    maps:update_with(S, fun(V) -> V + 1 end, 1, Acc)
  end, #{}, Arr),
  find_kth(Arr, Counts, K).

find_kth([], _Counts, _K) ->
  <<>>;
find_kth([H | T], Counts, K) ->
  case maps:get(H, Counts) of
    1 when K =:= 1 -> H;
    1 -> find_kth(T, Counts, K - 1);
    _ -> find_kth(T, Counts, K)
  end.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec kth_distinct(arr :: [String.t], k :: integer) :: String.t
  def kth_distinct(arr, k) do
    counts = Enum.frequencies(arr)
    arr
    |> Enum.filter(&(Map.get(counts, &1) == 1))
    |> Enum.at(k - 1, "")
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(n * m), where n is the length of the array arr and m is the maximum length of a string (at most 5). Populating the frequency map takes O(n * m) time because hashing and string comparisons take O(m) time. The second pass also takes O(n * m) time to perform lookups in the map. Thus, the total time complexity is linear with respect to the input size.
- **Space Complexity:** O(n * m), where n is the number of strings and m is the maximum length of each string. The auxiliary space is utilized by the hash map to store each distinct string and its frequency count.
