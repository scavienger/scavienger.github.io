---
layout: post
title: "Toggle Light Bulbs"
date: 2026-12-26 09:00:00 +0900
categories: [LeetCode, Easy]
tags: ["Array", "Hash Table", "Sorting", "Simulation"]
difficulty: Easy
leetcode_url: https://leetcode.com/problems/toggle-light-bulbs/
ai_solutions:
  - solutions:
      cpp: "#include <vector>\n\nusing namespace std;\n\nclass Solution {\npublic:\n\
        \    vector<int> toggleLightBulbs(vector<int>& bulbs) {\n        vector<bool>\
        \ state(101, false);\n        for (int b : bulbs) {\n            state[b] =\
        \ !state[b];\n        }\n        vector<int> result;\n        for (int i = 1;\
        \ i <= 100; ++i) {\n            if (state[i]) {\n                result.push_back(i);\n\
        \            }\n        }\n        return result;\n    }\n};"
      java: "import java.util.*;\n\nclass Solution {\n    public List<Integer> toggleLightBulbs(List<Integer>\
        \ bulbs) {\n        boolean[] state = new boolean[101];\n        for (int b\
        \ : bulbs) {\n            state[b] = !state[b];\n        }\n        List<Integer>\
        \ result = new ArrayList<>();\n        for (int i = 1; i <= 100; i++) {\n  \
        \          if (state[i]) {\n                result.add(i);\n            }\n\
        \        }\n        return result;\n    }\n}"
      python: "class Solution(object):\n    def toggleLightBulbs(self, bulbs):\n   \
        \     \"\"\"\n        :type bulbs: List[int]\n        :rtype: List[int]\n  \
        \      \"\"\"\n        state = [False] * 101\n        for b in bulbs:\n    \
        \        state[b] = not state[b]\n        res = []\n        for i in range(1,\
        \ 101):\n            if state[i]:\n                res.append(i)\n        return\
        \ res"
      python3: "class Solution:\n    def toggleLightBulbs(self, bulbs: list[int]) ->\
        \ list[int]:\n        state = [False] * 101\n        for b in bulbs:\n     \
        \       state[b] = not state[b]\n        res = []\n        for i in range(1,\
        \ 101):\n            if state[i]:\n                res.append(i)\n        return\
        \ res"
      c: "#include <stdlib.h>\n\n/**\n * Note: The returned array must be malloced,\
        \ assume caller calls free().\n */\nint* toggleLightBulbs(int* bulbs, int bulbsSize,\
        \ int* returnSize) {\n    int state[101] = {0};\n    for (int i = 0; i < bulbsSize;\
        \ i++) {\n        state[bulbs[i]] = 1 - state[bulbs[i]];\n    }\n    int* result\
        \ = (int*)malloc(100 * sizeof(int));\n    int count = 0;\n    for (int i = 1;\
        \ i <= 100; i++) {\n        if (state[i] == 1) {\n            result[count++]\
        \ = i;\n        }\n    }\n    *returnSize = count;\n    return result;\n}"
      csharp: "using System.Collections.Generic;\n\npublic class Solution {\n    public\
        \ IList<int> ToggleLightBulbs(IList<int> bulbs) {\n        bool[] state = new\
        \ bool[101];\n        foreach (int b in bulbs) {\n            state[b] = !state[b];\n\
        \        }\n        List<int> result = new List<int>();\n        for (int i\
        \ = 1; i <= 100; i++) {\n            if (state[i]) {\n                result.Add(i);\n\
        \            }\n        }\n        return result;\n    }\n}"
      javascript: "/**\n * @param {number[]} bulbs\n * @return {number[]}\n */\nvar\
        \ toggleLightBulbs = function(bulbs) {\n    const state = new Array(101).fill(false);\n\
        \    for (let b of bulbs) {\n        state[b] = !state[b];\n    }\n    const\
        \ result = [];\n    for (let i = 1; i <= 100; i++) {\n        if (state[i])\
        \ {\n            result.push(i);\n        }\n    }\n    return result;\n};"
      typescript: "function toggleLightBulbs(bulbs: number[]): number[] {\n    const\
        \ state: boolean[] = new Array(101).fill(false);\n    for (const b of bulbs)\
        \ {\n        state[b] = !state[b];\n    }\n    const res: number[] = [];\n \
        \   for (let i = 1; i <= 100; i++) {\n        if (state[i]) {\n            res.push(i);\n\
        \        }\n    }\n    return res;\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer[] $bulbs\n     * @return\
        \ Integer[]\n     */\n    function toggleLightBulbs($bulbs) {\n        $state\
        \ = array_fill(0, 101, false);\n        foreach ($bulbs as $b) {\n         \
        \   $state[$b] = !$state[$b];\n        }\n        $res = [];\n        for ($i\
        \ = 1; $i <= 100; $i++) {\n            if ($state[$i]) {\n                $res[]\
        \ = $i;\n            }\n        }\n        return $res;\n    }\n}"
      swift: "class Solution {\n    func toggleLightBulbs(_ bulbs: [Int]) -> [Int] {\n\
        \        var state = [Bool](repeating: false, count: 101)\n        for b in\
        \ bulbs {\n            state[b].toggle()\n        }\n        var res = [Int]()\n\
        \        for i in 1...100 {\n            if state[i] {\n                res.append(i)\n\
        \            }\n        }\n        return res\n    }\n}"
      kotlin: "class Solution {\n    fun toggleLightBulbs(bulbs: List<Int>): List<Int>\
        \ {\n        val state = BooleanArray(101)\n        for (b in bulbs) {\n   \
        \         state[b] = !state[b]\n        }\n        val res = mutableListOf<Int>()\n\
        \        for (i in 1..100) {\n            if (state[i]) {\n                res.add(i)\n\
        \            }\n        }\n        return res\n    }\n}"
      dart: "class Solution {\n  List<int> toggleLightBulbs(List<int> bulbs) {\n   \
        \ List<bool> state = List<bool>.filled(101, false);\n    for (var b in bulbs)\
        \ {\n      state[b] = !state[b];\n    }\n    List<int> res = [];\n    for (int\
        \ i = 1; i <= 100; i++) {\n      if (state[i]) {\n        res.add(i);\n    \
        \  }\n    }\n    return res;\n  }\n}"
      go: "func toggleLightBulbs(bulbs []int) []int {\n    state := make([]bool, 101)\n\
        \    for _, b := range bulbs {\n        state[b] = !state[b]\n    }\n    res\
        \ := []int{}\n    for i := 1; i <= 100; i++ {\n        if state[i] {\n     \
        \       res = append(res, i)\n        }\n    }\n    return res\n}"
      ruby: "# @param {Integer[]} bulbs\n# @return {Integer[]}\ndef toggle_light_bulbs(bulbs)\n\
        \  state = Array.new(101, false)\n  bulbs.each do |b|\n    state[b] = !state[b]\n\
        \  end\n  (1..100).select { |i| state[i] }\nend"
      scala: "object Solution {\n    def toggleLightBulbs(bulbs: List[Int]): List[Int]\
        \ = {\n        val state = Array.fill(101)(false)\n        for (b <- bulbs)\
        \ {\n            state(b) = !state(b)\n        }\n        (1 to 100).filter(i\
        \ => state(i)).toList\n    }\n}"
      rust: "impl Solution {\n    pub fn toggle_light_bulbs(bulbs: Vec<i32>) -> Vec<i32>\
        \ {\n        let mut state = [false; 101];\n        for b in bulbs {\n     \
        \       let idx = b as usize;\n            state[idx] = !state[idx];\n     \
        \   }\n        let mut res = Vec::new();\n        for i in 1..101 {\n      \
        \      if state[i] {\n                res.push(i as i32);\n            }\n \
        \       }\n        res\n    }\n}"
      racket: "(define/contract (toggle-light-bulbs bulbs)\n  (-> (listof exact-integer?)\
        \ (listof exact-integer?))\n  (let ([state (make-vector 101 #f)])\n    (for\
        \ ([b bulbs])\n      (vector-set! state b (not (vector-ref state b))))\n   \
        \ (for/list ([i (in-range 1 101)] #:when (vector-ref state i))\n      i)))"
      erlang: "-spec toggle_light_bulbs(Bulbs :: [integer()]) -> [integer()].\ntoggle_light_bulbs(Bulbs)\
        \ ->\n  State = lists:foldl(fun(B, Acc) ->\n      Current = maps:get(B, Acc,\
        \ false),\n      maps:put(B, not Current, Acc)\n  end, #{}, Bulbs),\n  [I ||\
        \ I <- lists:seq(1, 100), maps:get(I, State, false)]."
      elixir: "defmodule Solution do\n  @spec toggle_light_bulbs(bulbs :: [integer])\
        \ :: [integer]\n  def toggle_light_bulbs(bulbs) do\n    state = Enum.reduce(bulbs,\
        \ %{}, fn b, acc ->\n      Map.update(acc, b, true, fn val -> !val end)\n  \
        \  end)\n    Enum.filter(1..100, fn i -> Map.get(state, i, false) end)\n  end\n\
        end"
    approach: 'The algorithm simulates the toggling process by maintaining the current
      state of each light bulb in a boolean array of size 101. For every integer in
      the input list, we access the corresponding index in the state array and flip
      its value, effectively switching a bulb from off to on or vice versa. This simulation
      accurately reflects the problem statement where bulbs are initially off and toggled
      multiple times based on their occurrences in the input list.


      After all toggle operations are completed, the state array contains the final
      condition of each bulb. We then perform a single pass through the array from index
      1 to 100 and collect every index whose corresponding boolean value is true. Because
      the traversal of indices is done in numerical order, the resulting list of ''on''
      bulbs is naturally sorted, satisfying the output requirements while handling the
      empty case automatically.'
    time_complexity: O(N + K), where $N$ is the number of elements in the input array
      and $K$ is the fixed number of light bulbs (100). The first pass processes each
      toggle command in the input array exactly once, and the second pass scans the
      fixed range of bulbs to determine which ones remain active.
    space_complexity: O(K), where $K$ is the number of potential light bulbs. We use
      a fixed-size auxiliary array of size 101 to keep track of the bulbs' states, and
      the resulting list can contain up to $K$ integers in the worst case.
    elapsed_time: 74.96390962600708
    model: gemini-3-flash-preview
    generated_at: 2026-12-26 04:01:20 UTC
---

## Problem #3842: Toggle Light Bulbs

**Difficulty:** Easy

**Topics:** Array, Hash Table, Sorting, Simulation

## Problem Description

<p>You are given an array <code>bulbs</code> of integers between 1 and 100.</p>

<p>There are 100 light bulbs numbered from 1 to 100. All of them are switched off initially.</p>

<p>For each element <code>bulbs[i]</code> in the array <code>bulbs</code>:</p>

<ul>
	<li>If the <code>bulbs[i]<sup>th</sup></code> light bulb is currently off, switch it on.</li>
	<li>Otherwise, switch it off.</li>
</ul>

<p>Return the list of integers denoting the light bulbs that are on in the end, <strong>sorted</strong> in <strong>ascending</strong> order. If no bulb is on, return an empty list.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> bulbs<span class="example-io"> = [10,30,20,10]</span></p>

<p><strong>Output:</strong> <span class="example-io">[20,30]</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li>The <code>bulbs[0] = 10<sup>th</sup></code> light bulb is currently off. We switch it on.</li>
	<li>The <code>bulbs[1] = 30<sup>th</sup></code> light bulb is currently off. We switch it on.</li>
	<li>The <code>bulbs[2] = 20<sup>th</sup></code> light bulb is currently off. We switch it on.</li>
	<li>The <code>bulbs[3] = 10<sup>th</sup></code> light bulb is currently on. We switch it off.</li>
	<li>In the end, the 20<sup>th</sup> and the 30<sup>th</sup> light bulbs are on.</li>
</ul>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> bulbs<span class="example-io"> = [100,100]</span></p>

<p><strong>Output:</strong> <span class="example-io">[]</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li>The <code>bulbs[0] = 100<sup>th</sup></code> light bulb is currently off. We switch it on.</li>
	<li>The <code>bulbs[1] = 100<sup>th</sup></code> light bulb is currently on. We switch it off.</li>
	<li>In the end, no light bulb is on.</li>
</ul>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= bulbs.length &lt;= 100</code></li>
	<li><code>1 &lt;= bulbs[i] &lt;= 100</code></li>
</ul>


## Hints

1. Simulate as described

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The algorithm simulates the toggling process by maintaining the current state of each light bulb in a boolean array of size 101. For every integer in the input list, we access the corresponding index in the state array and flip its value, effectively switching a bulb from off to on or vice versa. This simulation accurately reflects the problem statement where bulbs are initially off and toggled multiple times based on their occurrences in the input list.

After all toggle operations are completed, the state array contains the final condition of each bulb. We then perform a single pass through the array from index 1 to 100 and collect every index whose corresponding boolean value is true. Because the traversal of indices is done in numerical order, the resulting list of 'on' bulbs is naturally sorted, satisfying the output requirements while handling the empty case automatically.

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
#include <vector>

using namespace std;

class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) {
        vector<bool> state(101, false);
        for (int b : bulbs) {
            state[b] = !state[b];
        }
        vector<int> result;
        for (int i = 1; i <= 100; ++i) {
            if (state[i]) {
                result.push_back(i);
            }
        }
        return result;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
import java.util.*;

class Solution {
    public List<Integer> toggleLightBulbs(List<Integer> bulbs) {
        boolean[] state = new boolean[101];
        for (int b : bulbs) {
            state[b] = !state[b];
        }
        List<Integer> result = new ArrayList<>();
        for (int i = 1; i <= 100; i++) {
            if (state[i]) {
                result.add(i);
            }
        }
        return result;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        state = [False] * 101
        for b in bulbs:
            state[b] = not state[b]
        res = []
        for i in range(1, 101):
            if state[i]:
                res.append(i)
        return res
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        state = [False] * 101
        for b in bulbs:
            state[b] = not state[b]
        res = []
        for i in range(1, 101):
            if state[i]:
                res.append(i)
        return res
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
#include <stdlib.h>

/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* toggleLightBulbs(int* bulbs, int bulbsSize, int* returnSize) {
    int state[101] = {0};
    for (int i = 0; i < bulbsSize; i++) {
        state[bulbs[i]] = 1 - state[bulbs[i]];
    }
    int* result = (int*)malloc(100 * sizeof(int));
    int count = 0;
    for (int i = 1; i <= 100; i++) {
        if (state[i] == 1) {
            result[count++] = i;
        }
    }
    *returnSize = count;
    return result;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
using System.Collections.Generic;

public class Solution {
    public IList<int> ToggleLightBulbs(IList<int> bulbs) {
        bool[] state = new bool[101];
        foreach (int b in bulbs) {
            state[b] = !state[b];
        }
        List<int> result = new List<int>();
        for (int i = 1; i <= 100; i++) {
            if (state[i]) {
                result.Add(i);
            }
        }
        return result;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
/**
 * @param {number[]} bulbs
 * @return {number[]}
 */
var toggleLightBulbs = function(bulbs) {
    const state = new Array(101).fill(false);
    for (let b of bulbs) {
        state[b] = !state[b];
    }
    const result = [];
    for (let i = 1; i <= 100; i++) {
        if (state[i]) {
            result.push(i);
        }
    }
    return result;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function toggleLightBulbs(bulbs: number[]): number[] {
    const state: boolean[] = new Array(101).fill(false);
    for (const b of bulbs) {
        state[b] = !state[b];
    }
    const res: number[] = [];
    for (let i = 1; i <= 100; i++) {
        if (state[i]) {
            res.push(i);
        }
    }
    return res;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
class Solution {

    /**
     * @param Integer[] $bulbs
     * @return Integer[]
     */
    function toggleLightBulbs($bulbs) {
        $state = array_fill(0, 101, false);
        foreach ($bulbs as $b) {
            $state[$b] = !$state[$b];
        }
        $res = [];
        for ($i = 1; $i <= 100; $i++) {
            if ($state[$i]) {
                $res[] = $i;
            }
        }
        return $res;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func toggleLightBulbs(_ bulbs: [Int]) -> [Int] {
        var state = [Bool](repeating: false, count: 101)
        for b in bulbs {
            state[b].toggle()
        }
        var res = [Int]()
        for i in 1...100 {
            if state[i] {
                res.append(i)
            }
        }
        return res
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun toggleLightBulbs(bulbs: List<Int>): List<Int> {
        val state = BooleanArray(101)
        for (b in bulbs) {
            state[b] = !state[b]
        }
        val res = mutableListOf<Int>()
        for (i in 1..100) {
            if (state[i]) {
                res.add(i)
            }
        }
        return res
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  List<int> toggleLightBulbs(List<int> bulbs) {
    List<bool> state = List<bool>.filled(101, false);
    for (var b in bulbs) {
      state[b] = !state[b];
    }
    List<int> res = [];
    for (int i = 1; i <= 100; i++) {
      if (state[i]) {
        res.add(i);
      }
    }
    return res;
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func toggleLightBulbs(bulbs []int) []int {
    state := make([]bool, 101)
    for _, b := range bulbs {
        state[b] = !state[b]
    }
    res := []int{}
    for i := 1; i <= 100; i++ {
        if state[i] {
            res = append(res, i)
        }
    }
    return res
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer[]} bulbs
# @return {Integer[]}
def toggle_light_bulbs(bulbs)
  state = Array.new(101, false)
  bulbs.each do |b|
    state[b] = !state[b]
  end
  (1..100).select { |i| state[i] }
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def toggleLightBulbs(bulbs: List[Int]): List[Int] = {
        val state = Array.fill(101)(false)
        for (b <- bulbs) {
            state(b) = !state(b)
        }
        (1 to 100).filter(i => state(i)).toList
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn toggle_light_bulbs(bulbs: Vec<i32>) -> Vec<i32> {
        let mut state = [false; 101];
        for b in bulbs {
            let idx = b as usize;
            state[idx] = !state[idx];
        }
        let mut res = Vec::new();
        for i in 1..101 {
            if state[i] {
                res.push(i as i32);
            }
        }
        res
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (toggle-light-bulbs bulbs)
  (-> (listof exact-integer?) (listof exact-integer?))
  (let ([state (make-vector 101 #f)])
    (for ([b bulbs])
      (vector-set! state b (not (vector-ref state b))))
    (for/list ([i (in-range 1 101)] #:when (vector-ref state i))
      i)))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec toggle_light_bulbs(Bulbs :: [integer()]) -> [integer()].
toggle_light_bulbs(Bulbs) ->
  State = lists:foldl(fun(B, Acc) ->
      Current = maps:get(B, Acc, false),
      maps:put(B, not Current, Acc)
  end, #{}, Bulbs),
  [I || I <- lists:seq(1, 100), maps:get(I, State, false)].
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec toggle_light_bulbs(bulbs :: [integer]) :: [integer]
  def toggle_light_bulbs(bulbs) do
    state = Enum.reduce(bulbs, %{}, fn b, acc ->
      Map.update(acc, b, true, fn val -> !val end)
    end)
    Enum.filter(1..100, fn i -> Map.get(state, i, false) end)
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(N + K), where $N$ is the number of elements in the input array and $K$ is the fixed number of light bulbs (100). The first pass processes each toggle command in the input array exactly once, and the second pass scans the fixed range of bulbs to determine which ones remain active.
- **Space Complexity:** O(K), where $K$ is the number of potential light bulbs. We use a fixed-size auxiliary array of size 101 to keep track of the bulbs' states, and the resulting list can contain up to $K$ integers in the worst case.
