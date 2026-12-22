---
layout: post
title: "Minimum Deletions for At Most K Distinct Characters"
date: 2026-12-22 09:00:00 +0900
categories: [LeetCode, Easy]
tags: ["Hash Table", "String", "Greedy", "Sorting", "Counting"]
difficulty: Easy
leetcode_url: https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    int minDeletion(string s, int k) {\n    \
        \    vector<int> count(26, 0);\n        for (char c : s) {\n            count[c\
        \ - 'a']++;\n        }\n        vector<int> freqs;\n        for (int c : count)\
        \ {\n            if (c > 0) {\n                freqs.push_back(c);\n       \
        \     }\n        }\n        sort(freqs.begin(), freqs.end());\n        int to_remove\
        \ = (int)freqs.size() - k;\n        if (to_remove <= 0) {\n            return\
        \ 0;\n        }\n        int deletions = 0;\n        for (int i = 0; i < to_remove;\
        \ ++i) {\n            deletions += freqs[i];\n        }\n        return deletions;\n\
        \    }\n};"
      java: "class Solution {\n    public int minDeletion(String s, int k) {\n     \
        \   int[] count = new int[26];\n        for (int i = 0; i < s.length(); i++)\
        \ {\n            count[s.charAt(i) - 'a']++;\n        }\n        List<Integer>\
        \ freqs = new ArrayList<>();\n        for (int c : count) {\n            if\
        \ (c > 0) {\n                freqs.add(c);\n            }\n        }\n     \
        \   Collections.sort(freqs);\n        int toRemove = freqs.size() - k;\n   \
        \     if (toRemove <= 0) {\n            return 0;\n        }\n        int deletions\
        \ = 0;\n        for (int i = 0; i < toRemove; i++) {\n            deletions\
        \ += freqs.get(i);\n        }\n        return deletions;\n    }\n}"
      python: "class Solution(object):\n    def minDeletion(self, s, k):\n        \"\
        \"\"\n        :type s: str\n        :type k: int\n        :rtype: int\n    \
        \    \"\"\"\n        counts = {}\n        for char in s:\n            counts[char]\
        \ = counts.get(char, 0) + 1\n        freqs = sorted(counts.values())\n     \
        \   to_remove = len(freqs) - k\n        if to_remove <= 0:\n            return\
        \ 0\n        return sum(freqs[:to_remove])"
      python3: "class Solution:\n    def minDeletion(self, s: str, k: int) -> int:\n\
        \        counts = {}\n        for char in s:\n            counts[char] = counts.get(char,\
        \ 0) + 1\n        freqs = sorted(counts.values())\n        to_remove = len(freqs)\
        \ - k\n        if to_remove <= 0:\n            return 0\n        return sum(freqs[:to_remove])"
      c: "int compare(const void* a, const void* b) {\n    return (*(int*)a - *(int*)b);\n\
        }\n\nint minDeletion(char* s, int k) {\n    int count[26] = {0};\n    for (int\
        \ i = 0; s[i] != '\\0'; i++) {\n        count[s[i] - 'a']++;\n    }\n    int\
        \ freqs[26];\n    int num_distinct = 0;\n    for (int i = 0; i < 26; i++) {\n\
        \        if (count[i] > 0) {\n            freqs[num_distinct++] = count[i];\n\
        \        }\n    }\n    qsort(freqs, num_distinct, sizeof(int), compare);\n \
        \   int to_remove = num_distinct - k;\n    if (to_remove <= 0) {\n        return\
        \ 0;\n    }\n    int deletions = 0;\n    for (int i = 0; i < to_remove; i++)\
        \ {\n        deletions += freqs[i];\n    }\n    return deletions;\n}"
      csharp: "public class Solution {\n    public int MinDeletion(string s, int k)\
        \ {\n        int[] count = new int[26];\n        foreach (char c in s) {\n \
        \           count[c - 'a']++;\n        }\n        List<int> freqs = new List<int>();\n\
        \        foreach (int c in count) {\n            if (c > 0) {\n            \
        \    freqs.Add(c);\n            }\n        }\n        freqs.Sort();\n      \
        \  int toRemove = freqs.Count - k;\n        if (toRemove <= 0) {\n         \
        \   return 0;\n        }\n        int deletions = 0;\n        for (int i = 0;\
        \ i < toRemove; i++) {\n            deletions += freqs[i];\n        }\n    \
        \    return deletions;\n    }\n}"
      javascript: "/**\n * @param {string} s\n * @param {number} k\n * @return {number}\n\
        \ */\nvar minDeletion = function(s, k) {\n    const count = {};\n    for (const\
        \ char of s) {\n        count[char] = (count[char] || 0) + 1;\n    }\n    const\
        \ freqs = Object.values(count).sort((a, b) => a - b);\n    const toRemove =\
        \ freqs.length - k;\n    if (toRemove <= 0) {\n        return 0;\n    }\n  \
        \  let deletions = 0;\n    for (let i = 0; i < toRemove; i++) {\n        deletions\
        \ += freqs[i];\n    }\n    return deletions;\n};"
      typescript: "function minDeletion(s: string, k: number): number {\n    const counts\
        \ = new Map<string, number>();\n    for (const ch of s) {\n        counts.set(ch,\
        \ (counts.get(ch) || 0) + 1);\n    }\n    const freqs = Array.from(counts.values()).sort((a,\
        \ b) => a - b);\n    const toRemove = freqs.length - k;\n    if (toRemove <=\
        \ 0) {\n        return 0;\n    }\n    let ans = 0;\n    for (let i = 0; i <\
        \ toRemove; i++) {\n        ans += freqs[i];\n    }\n    return ans;\n};"
      php: "class Solution {\n\n    /**\n     * @param String $s\n     * @param Integer\
        \ $k\n     * @return Integer\n     */\n    function minDeletion($s, $k) {\n\
        \        $counts = count_chars($s, 1);\n        sort($counts);\n        $toRemove\
        \ = count($counts) - $k;\n        if ($toRemove <= 0) {\n            return\
        \ 0;\n        }\n        $ans = 0;\n        for ($i = 0; $i < $toRemove; $i++)\
        \ {\n            $ans += $counts[$i];\n        }\n        return $ans;\n   \
        \ }\n}"
      swift: "class Solution {\n    func minDeletion(_ s: String, _ k: Int) -> Int {\n\
        \        var counts = [Character: Int]()\n        for ch in s {\n          \
        \  counts[ch, default: 0] += 1\n        }\n        let freqs = counts.values.sorted()\n\
        \        let toRemove = freqs.count - k\n        if toRemove <= 0 {\n      \
        \      return 0\n        }\n        return freqs.prefix(toRemove).reduce(0,\
        \ +)\n    }\n}"
      kotlin: "class Solution {\n    fun minDeletion(s: String, k: Int): Int {\n   \
        \     val counts = mutableMapOf<Char, Int>()\n        for (ch in s) {\n    \
        \        counts[ch] = counts.getOrDefault(ch, 0) + 1\n        }\n        val\
        \ freqs = counts.values.sorted()\n        val toRemove = freqs.size - k\n  \
        \      if (toRemove <= 0) {\n            return 0\n        }\n        return\
        \ freqs.take(toRemove).sum()\n    }\n}"
      dart: "class Solution {\n  int minDeletion(String s, int k) {\n    Map<String,\
        \ int> counts = {};\n    for (int i = 0; i < s.length; i++) {\n      String\
        \ ch = s[i];\n      counts[ch] = (counts[ch] ?? 0) + 1;\n    }\n    List<int>\
        \ freqs = counts.values.toList()..sort();\n    int toRemove = freqs.length -\
        \ k;\n    if (toRemove <= 0) {\n      return 0;\n    }\n    int ans = 0;\n \
        \   for (int i = 0; i < toRemove; i++) {\n      ans += freqs[i];\n    }\n  \
        \  return ans;\n  }\n}"
      go: "func minDeletion(s string, k int) int {\n    counts := make(map[rune]int)\n\
        \    for _, ch := range s {\n        counts[ch]++BuildConfig: \n    }\n    freqs\
        \ := make([]int, 0, len(counts))\n    for _, count := range counts {\n     \
        \   freqs = append(freqs, count)\n    }\n    sort.Ints(freqs)\n    toRemove\
        \ := len(freqs) - k\n    if toRemove <= 0 {\n        return 0\n    }\n    ans\
        \ := 0\n    for i := 0; i < toRemove; i++ {\n        ans += freqs[i]\n    }\n\
        \    return ans\n}"
      ruby: "def min_deletion(s, k)\n  counts = Hash.new(0)\n  s.each_char { |char|\
        \ counts[char] += 1 }\n  freqs = counts.values.sort\n  u = freqs.length\n  to_remove\
        \ = u - k\n  if to_remove <= 0\n    return 0\n  end\n  freqs[0...to_remove].sum\n\
        end"
      scala: "object Solution {\n    def minDeletion(s: String, k: Int): Int = {\n \
        \       val counts = s.groupBy(identity).map { case (_, v) => v.length }.toList\n\
        \        val freqs = counts.sorted\n        val u = freqs.size\n        val\
        \ toRemove = u - k\n        if (toRemove <= 0) {\n            0\n        } else\
        \ {\n            freqs.take(toRemove).sum\n        }\n    }\n}"
      rust: "use std::collections::HashMap;\n\nimpl Solution {\n    pub fn min_deletion(s:\
        \ String, k: i32) -> i32 {\n        let mut counts = HashMap::new();\n     \
        \   for c in s.chars() {\n            *counts.entry(c).or_insert(0) += 1;\n\
        \        }\n        let mut freqs: Vec<i32> = counts.values().cloned().collect();\n\
        \        freqs.sort();\n        let u = freqs.len() as i32;\n        let to_remove\
        \ = u - k;\n        if to_remove <= 0 {\n            0\n        } else {\n \
        \           freqs.iter().take(to_remove as usize).sum()\n        }\n    }\n}"
      racket: "(define/contract (min-deletion s k)\n  (-> string? exact-integer? exact-integer?)\n\
        \  (let* ([counts (make-hash)]\n         [_ (for ([char (in-string s)])\n  \
        \            (hash-update! counts char add1 0))]\n         [freqs (sort (hash-values\
        \ counts) <)]\n         [u (length freqs)]\n         [to-remove (- u k)])\n\
        \    (if (<= to-remove 0)\n        0\n        (apply + (take freqs to-remove)))))"
      erlang: "-spec min_deletion(S :: unicode:unicode_binary(), K :: integer()) ->\
        \ integer().\nmin_deletion(S, K) ->\n  Chars = binary_to_list(S),\n  CountsMap\
        \ = lists:foldl(fun(C, Acc) -> maps:put(C, maps:get(C, Acc, 0) + 1, Acc) end,\
        \ #{}, Chars),\n  Freqs = lists:sort(maps:values(CountsMap)),\n  U = length(Freqs),\n\
        \  ToRemove = U - K,\n  if\n    ToRemove =< 0 -> 0;\n    true -> lists:sum(lists:sublist(Freqs,\
        \ ToRemove))\n  end."
      elixir: "defmodule Solution do\n  @spec min_deletion(s :: String.t, k :: integer)\
        \ :: integer\n  def min_deletion(s, k) do\n    counts = s |> String.graphemes()\
        \ |> Enum.frequencies()\n    freqs = Map.values(counts) |> Enum.sort()\n   \
        \ u = length(freqs)\n    to_remove = u - k\n    if to_remove <= 0 do\n     \
        \ 0\n    else\n      freqs |> Enum.take(to_remove) |> Enum.sum()\n    end\n\
        \  end\nend"
    approach: 'To minimize the number of deletions required so that at most k distinct
      characters remain, we must eliminate all occurrences of certain characters. If
      the number of distinct characters in the string, denoted as U, is already less
      than or equal to k, no deletions are needed. Otherwise, we must completely remove
      exactly U - k distinct characters from the string.


      To achieve the minimum number of deleted characters, we should greedily choose
      to completely eliminate the characters that appear with the smallest frequencies.
      We first compute the frequency of each character present in the string, sort these
      non-zero frequencies in ascending order, and then sum the first U - k elements
      of this sorted list.'
    time_complexity: O(N + A log A), where N is the length of the string s and A is
      the size of the alphabet (at most 26 for lowercase English letters). Counting
      frequencies takes O(N) time, and sorting at most 26 frequencies takes O(1) time,
      leading to an overall linear time complexity with respect to the string length.
    space_complexity: O(A), where A is the size of the alphabet (at most 26). A constant
      amount of extra space is used to store character frequency counts and the sorted
      non-zero frequencies.
    elapsed_time: 406.8142273426056
    model: gemini-3-flash-preview
    generated_at: 2026-12-22 05:07:08 UTC
---

## Problem #3545: Minimum Deletions for At Most K Distinct Characters

**Difficulty:** Easy

**Topics:** Hash Table, String, Greedy, Sorting, Counting

## Problem Description

<p>You are given a string <code>s</code> consisting of lowercase English letters, and an integer <code>k</code>.</p>

<p>Your task is to delete some (possibly none) of the characters in the string so that the number of <strong>distinct</strong> characters in the resulting string is <strong>at most</strong> <code>k</code>.</p>

<p>Return the <strong>minimum</strong> number of deletions required to achieve this.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = &quot;abc&quot;, k = 2</span></p>

<p><strong>Output:</strong> <span class="example-io">1</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li><code>s</code> has three distinct characters: <code>&#39;a&#39;</code>, <code>&#39;b&#39;</code> and <code>&#39;c&#39;</code>, each with a frequency of 1.</li>
	<li>Since we can have at most <code>k = 2</code> distinct characters, remove all occurrences of any one character from the string.</li>
	<li>For example, removing all occurrences of <code>&#39;c&#39;</code> results in at most <code>k</code> distinct characters. Thus, the answer is 1.</li>
</ul>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = &quot;aabb&quot;, k = 2</span></p>

<p><strong>Output:</strong> <span class="example-io">0</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li><code>s</code> has two distinct characters (<code>&#39;a&#39;</code> and <code>&#39;b&#39;</code>) with frequencies of 2 and 2, respectively.</li>
	<li>Since we can have at most <code>k = 2</code> distinct characters, no deletions are required. Thus, the answer is 0.</li>
</ul>
</div>

<p><strong class="example">Example 3:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = &quot;yyyzz&quot;, k = 1</span></p>

<p><strong>Output:</strong> <span class="example-io">2</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li><code>s</code> has two distinct characters (<code>&#39;y&#39;</code> and <code>&#39;z&#39;</code>) with frequencies of 3 and 2, respectively.</li>
	<li>Since we can have at most <code>k = 1</code> distinct character, remove all occurrences of any one character from the string.</li>
	<li>Removing all <code>&#39;z&#39;</code> results in at most <code>k</code> distinct characters. Thus, the answer is 2.</li>
</ul>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length &lt;= 16</code></li>
	<li><code>1 &lt;= k &lt;= 16</code></li>
	<li><code>s</code> consists only of lowercase English letters.</li>
</ul>

<p> </p>


## Hints

1. Compute the frequency of each character in `s` and collect these into a list `counts`.

2. Sort `counts` in ascending order.

3. Let `d` = (number of distinct characters) – `k`. If `d <= 0`, return 0.

4. Otherwise, the minimum deletions is the sum of the first `d` entries in `counts` (removing the `d` least-frequent characters).

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

To minimize the number of deletions required so that at most k distinct characters remain, we must eliminate all occurrences of certain characters. If the number of distinct characters in the string, denoted as U, is already less than or equal to k, no deletions are needed. Otherwise, we must completely remove exactly U - k distinct characters from the string.

To achieve the minimum number of deleted characters, we should greedily choose to completely eliminate the characters that appear with the smallest frequencies. We first compute the frequency of each character present in the string, sort these non-zero frequencies in ascending order, and then sum the first U - k elements of this sorted list.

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
    int minDeletion(string s, int k) {
        vector<int> count(26, 0);
        for (char c : s) {
            count[c - 'a']++;
        }
        vector<int> freqs;
        for (int c : count) {
            if (c > 0) {
                freqs.push_back(c);
            }
        }
        sort(freqs.begin(), freqs.end());
        int to_remove = (int)freqs.size() - k;
        if (to_remove <= 0) {
            return 0;
        }
        int deletions = 0;
        for (int i = 0; i < to_remove; ++i) {
            deletions += freqs[i];
        }
        return deletions;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public int minDeletion(String s, int k) {
        int[] count = new int[26];
        for (int i = 0; i < s.length(); i++) {
            count[s.charAt(i) - 'a']++;
        }
        List<Integer> freqs = new ArrayList<>();
        for (int c : count) {
            if (c > 0) {
                freqs.add(c);
            }
        }
        Collections.sort(freqs);
        int toRemove = freqs.size() - k;
        if (toRemove <= 0) {
            return 0;
        }
        int deletions = 0;
        for (int i = 0; i < toRemove; i++) {
            deletions += freqs.get(i);
        }
        return deletions;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        counts = {}
        for char in s:
            counts[char] = counts.get(char, 0) + 1
        freqs = sorted(counts.values())
        to_remove = len(freqs) - k
        if to_remove <= 0:
            return 0
        return sum(freqs[:to_remove])
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = {}
        for char in s:
            counts[char] = counts.get(char, 0) + 1
        freqs = sorted(counts.values())
        to_remove = len(freqs) - k
        if to_remove <= 0:
            return 0
        return sum(freqs[:to_remove])
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
int compare(const void* a, const void* b) {
    return (*(int*)a - *(int*)b);
}

int minDeletion(char* s, int k) {
    int count[26] = {0};
    for (int i = 0; s[i] != '\0'; i++) {
        count[s[i] - 'a']++;
    }
    int freqs[26];
    int num_distinct = 0;
    for (int i = 0; i < 26; i++) {
        if (count[i] > 0) {
            freqs[num_distinct++] = count[i];
        }
    }
    qsort(freqs, num_distinct, sizeof(int), compare);
    int to_remove = num_distinct - k;
    if (to_remove <= 0) {
        return 0;
    }
    int deletions = 0;
    for (int i = 0; i < to_remove; i++) {
        deletions += freqs[i];
    }
    return deletions;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public int MinDeletion(string s, int k) {
        int[] count = new int[26];
        foreach (char c in s) {
            count[c - 'a']++;
        }
        List<int> freqs = new List<int>();
        foreach (int c in count) {
            if (c > 0) {
                freqs.Add(c);
            }
        }
        freqs.Sort();
        int toRemove = freqs.Count - k;
        if (toRemove <= 0) {
            return 0;
        }
        int deletions = 0;
        for (int i = 0; i < toRemove; i++) {
            deletions += freqs[i];
        }
        return deletions;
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
 * @param {number} k
 * @return {number}
 */
var minDeletion = function(s, k) {
    const count = {};
    for (const char of s) {
        count[char] = (count[char] || 0) + 1;
    }
    const freqs = Object.values(count).sort((a, b) => a - b);
    const toRemove = freqs.length - k;
    if (toRemove <= 0) {
        return 0;
    }
    let deletions = 0;
    for (let i = 0; i < toRemove; i++) {
        deletions += freqs[i];
    }
    return deletions;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function minDeletion(s: string, k: number): number {
    const counts = new Map<string, number>();
    for (const ch of s) {
        counts.set(ch, (counts.get(ch) || 0) + 1);
    }
    const freqs = Array.from(counts.values()).sort((a, b) => a - b);
    const toRemove = freqs.length - k;
    if (toRemove <= 0) {
        return 0;
    }
    let ans = 0;
    for (let i = 0; i < toRemove; i++) {
        ans += freqs[i];
    }
    return ans;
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
     * @param Integer $k
     * @return Integer
     */
    function minDeletion($s, $k) {
        $counts = count_chars($s, 1);
        sort($counts);
        $toRemove = count($counts) - $k;
        if ($toRemove <= 0) {
            return 0;
        }
        $ans = 0;
        for ($i = 0; $i < $toRemove; $i++) {
            $ans += $counts[$i];
        }
        return $ans;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func minDeletion(_ s: String, _ k: Int) -> Int {
        var counts = [Character: Int]()
        for ch in s {
            counts[ch, default: 0] += 1
        }
        let freqs = counts.values.sorted()
        let toRemove = freqs.count - k
        if toRemove <= 0 {
            return 0
        }
        return freqs.prefix(toRemove).reduce(0, +)
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun minDeletion(s: String, k: Int): Int {
        val counts = mutableMapOf<Char, Int>()
        for (ch in s) {
            counts[ch] = counts.getOrDefault(ch, 0) + 1
        }
        val freqs = counts.values.sorted()
        val toRemove = freqs.size - k
        if (toRemove <= 0) {
            return 0
        }
        return freqs.take(toRemove).sum()
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  int minDeletion(String s, int k) {
    Map<String, int> counts = {};
    for (int i = 0; i < s.length; i++) {
      String ch = s[i];
      counts[ch] = (counts[ch] ?? 0) + 1;
    }
    List<int> freqs = counts.values.toList()..sort();
    int toRemove = freqs.length - k;
    if (toRemove <= 0) {
      return 0;
    }
    int ans = 0;
    for (int i = 0; i < toRemove; i++) {
      ans += freqs[i];
    }
    return ans;
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func minDeletion(s string, k int) int {
    counts := make(map[rune]int)
    for _, ch := range s {
        counts[ch]++BuildConfig: 
    }
    freqs := make([]int, 0, len(counts))
    for _, count := range counts {
        freqs = append(freqs, count)
    }
    sort.Ints(freqs)
    toRemove := len(freqs) - k
    if toRemove <= 0 {
        return 0
    }
    ans := 0
    for i := 0; i < toRemove; i++ {
        ans += freqs[i]
    }
    return ans
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
def min_deletion(s, k)
  counts = Hash.new(0)
  s.each_char { |char| counts[char] += 1 }
  freqs = counts.values.sort
  u = freqs.length
  to_remove = u - k
  if to_remove <= 0
    return 0
  end
  freqs[0...to_remove].sum
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def minDeletion(s: String, k: Int): Int = {
        val counts = s.groupBy(identity).map { case (_, v) => v.length }.toList
        val freqs = counts.sorted
        val u = freqs.size
        val toRemove = u - k
        if (toRemove <= 0) {
            0
        } else {
            freqs.take(toRemove).sum
        }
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
    pub fn min_deletion(s: String, k: i32) -> i32 {
        let mut counts = HashMap::new();
        for c in s.chars() {
            *counts.entry(c).or_insert(0) += 1;
        }
        let mut freqs: Vec<i32> = counts.values().cloned().collect();
        freqs.sort();
        let u = freqs.len() as i32;
        let to_remove = u - k;
        if to_remove <= 0 {
            0
        } else {
            freqs.iter().take(to_remove as usize).sum()
        }
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (min-deletion s k)
  (-> string? exact-integer? exact-integer?)
  (let* ([counts (make-hash)]
         [_ (for ([char (in-string s)])
              (hash-update! counts char add1 0))]
         [freqs (sort (hash-values counts) <)]
         [u (length freqs)]
         [to-remove (- u k)])
    (if (<= to-remove 0)
        0
        (apply + (take freqs to-remove)))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec min_deletion(S :: unicode:unicode_binary(), K :: integer()) -> integer().
min_deletion(S, K) ->
  Chars = binary_to_list(S),
  CountsMap = lists:foldl(fun(C, Acc) -> maps:put(C, maps:get(C, Acc, 0) + 1, Acc) end, #{}, Chars),
  Freqs = lists:sort(maps:values(CountsMap)),
  U = length(Freqs),
  ToRemove = U - K,
  if
    ToRemove =< 0 -> 0;
    true -> lists:sum(lists:sublist(Freqs, ToRemove))
  end.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec min_deletion(s :: String.t, k :: integer) :: integer
  def min_deletion(s, k) do
    counts = s |> String.graphemes() |> Enum.frequencies()
    freqs = Map.values(counts) |> Enum.sort()
    u = length(freqs)
    to_remove = u - k
    if to_remove <= 0 do
      0
    else
      freqs |> Enum.take(to_remove) |> Enum.sum()
    end
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(N + A log A), where N is the length of the string s and A is the size of the alphabet (at most 26 for lowercase English letters). Counting frequencies takes O(N) time, and sorting at most 26 frequencies takes O(1) time, leading to an overall linear time complexity with respect to the string length.
- **Space Complexity:** O(A), where A is the size of the alphabet (at most 26). A constant amount of extra space is used to store character frequency counts and the sorted non-zero frequencies.
