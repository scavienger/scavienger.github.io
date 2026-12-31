---
layout: post
title: "Find Center of Star Graph"
date: 2026-12-31 09:00:00 +0900
categories: [LeetCode, Easy]
tags: ["Graph Theory"]
difficulty: Easy
leetcode_url: https://leetcode.com/problems/find-center-of-star-graph/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    int findCenter(vector<vector<int>>& edges)\
        \ {\n        if (edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]) {\n\
        \            return edges[0][0];\n        }\n        return edges[0][1];\n \
        \   }\n};"
      java: "class Solution {\n    public int findCenter(int[][] edges) {\n        if\
        \ (edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]) {\n           \
        \ return edges[0][0];\n        }\n        return edges[0][1];\n    }\n}"
      python: "class Solution(object):\n    def findCenter(self, edges):\n        \"\
        \"\"\n        :type edges: List[List[int]]\n        :rtype: int\n        \"\"\
        \"\n        if edges[0][0] == edges[1][0] or edges[0][0] == edges[1][1]:\n \
        \           return edges[0][0]\n        return edges[0][1]"
      python3: "class Solution:\n    def findCenter(self, edges: list[list[int]]) ->\
        \ int:\n        if edges[0][0] == edges[1][0] or edges[0][0] == edges[1][1]:\n\
        \            return edges[0][0]\n        return edges[0][1]"
      c: "int findCenter(int** edges, int edgesSize, int* edgesColSize) {\n    if (edges[0][0]\
        \ == edges[1][0] || edges[0][0] == edges[1][1]) {\n        return edges[0][0];\n\
        \    }\n    return edges[0][1];\n}"
      csharp: "public class Solution {\n    public int FindCenter(int[][] edges) {\n\
        \        if (edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]) {\n \
        \           return edges[0][0];\n        }\n        return edges[0][1];\n  \
        \  }\n}"
      javascript: "/**\n * @param {number[][]} edges\n * @return {number}\n */\nvar\
        \ findCenter = function(edges) {\n    if (edges[0][0] === edges[1][0] || edges[0][0]\
        \ === edges[1][1]) {\n        return edges[0][0];\n    }\n    return edges[0][1];\n\
        };"
      typescript: "function findCenter(edges: number[][]): number {\n    if (edges[0][0]\
        \ === edges[1][0] || edges[0][0] === edges[1][1]) {\n        return edges[0][0];\n\
        \    }\n    return edges[0][1];\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer[][] $edges\n     * @return\
        \ Integer\n     */\n    function findCenter($edges) {\n        if ($edges[0][0]\
        \ == $edges[1][0] || $edges[0][0] == $edges[1][1]) {\n            return $edges[0][0];\n\
        \        }\n        return $edges[0][1];\n    }\n}"
      swift: "class Solution {\n    func findCenter(_ edges: [[Int]]) -> Int {\n   \
        \     if edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1] {\n      \
        \      return edges[0][0]\n        }\n        return edges[0][1]\n    }\n}"
      kotlin: "class Solution {\n    fun findCenter(edges: Array<IntArray>): Int {\n\
        \        if (edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]) {\n \
        \           return edges[0][0]\n        }\n        return edges[0][1]\n    }\n\
        }"
      dart: "class Solution {\n  int findCenter(List<List<int>> edges) {\n    if (edges[0][0]\
        \ == edges[1][0] || edges[0][0] == edges[1][1]) {\n      return edges[0][0];\n\
        \    }\n    return edges[0][1];\n  }\n}"
      go: "func findCenter(edges [][]int) int {\n    if edges[0][0] == edges[1][0] ||\
        \ edges[0][0] == edges[1][1] {\n        return edges[0][0]\n    }\n    return\
        \ edges[0][1]\n}"
      ruby: "# @param {Integer[][]} edges\n# @return {Integer}\ndef find_center(edges)\n\
        \    if edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]\n        edges[0][0]\n\
        \    else\n        edges[0][1]\n    end\nend"
      scala: "object Solution {\n    def findCenter(edges: Array[Array[Int]]): Int =\
        \ {\n        if (edges(0)(0) == edges(1)(0) || edges(0)(0) == edges(1)(1)) {\n\
        \            edges(0)(0)\n        } else {\n            edges(0)(1)\n      \
        \  }\n    }\n}"
      rust: "impl Solution {\n    pub fn find_center(edges: Vec<Vec<i32>>) -> i32 {\n\
        \        if edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1] {\n   \
        \         edges[0][0]\n        } else {\n            edges[0][1]\n        }\n\
        \    }\n}"
      racket: "(define/contract (find-center edges)\n  (-> (listof (listof exact-integer?))\
        \ exact-integer?)\n  (let* ([edge1 (car edges)]\n         [edge2 (cadr edges)]\n\
        \         [u1 (car edge1)]\n         [v1 (cadr edge1)]\n         [u2 (car edge2)]\n\
        \         [v2 (cadr edge2)])\n    (if (or (= u1 u2) (= u1 v2))\n        u1\n\
        \        v1)))"
      erlang: "-spec find_center(Edges :: [[integer()]]) -> integer().\nfind_center(Edges)\
        \ ->\n  [[U1, V1], [U2, V2] | _Rest] = Edges,\n  if\n    U1 == U2; U1 == V2\
        \ -> U1;\n    true -> V1\n  end."
      elixir: "defmodule Solution do\n  @spec find_center(edges :: [[integer]]) :: integer\n\
        \  def find_center(edges) do\n    [[u1, v1], [u2, v2] | _tail] = edges\n   \
        \ if u1 == u2 or u1 == v2 do\n      u1\n    else\n      v1\n    end\n  end\n\
        end"
    approach: 'In a star graph with n nodes, one central node is connected to every
      other node, while each of the n-1 leaf nodes is connected only to the central
      node. By definition, every single edge in the graph must include the center node
      as one of its two endpoints. This makes the center node the only node that appears
      in more than one edge (specifically, it appears in all n-1 edges), whereas all
      other nodes appear exactly once.


      Because the center node is part of every edge, we only need to inspect the first
      two edges to identify it. The node that is common to both the first edge and the
      second edge is guaranteed to be the center. This allows us to simply compare the
      nodes in the first edge (u1, v1) with the nodes in the second edge (u2, v2); the
      value that appears in both pairs is our result. This results in an extremely efficient
      constant-time solution.'
    time_complexity: O(1) with one-paragraph explanation. The algorithm only examines
      the first two edges of the input list, regardless of the number of nodes or edges
      in the graph. Since the work performed is independent of the size of the input,
      the time complexity is constant.
    space_complexity: O(1) with one-paragraph explanation. The algorithm uses a fixed
      amount of additional space to store or compare the nodes from the first two edges.
      No extra data structures are created that scale with the input size.
    elapsed_time: 24.85698628425598
    model: gemini-3-flash-preview
    generated_at: 2026-12-31 04:35:29 UTC
---

## Problem #1791: Find Center of Star Graph

**Difficulty:** Easy

**Topics:** Graph Theory

## Problem Description

<p>There is an undirected <strong>star</strong> graph consisting of <code>n</code> nodes labeled from <code>1</code> to <code>n</code>. A star graph is a graph where there is one <strong>center</strong> node and <strong>exactly</strong> <code>n - 1</code> edges that connect the center node with every other node.</p>

<p>You are given a 2D integer array <code>edges</code> where each <code>edges[i] = [u<sub>i</sub>, v<sub>i</sub>]</code> indicates that there is an edge between the nodes <code>u<sub>i</sub></code> and <code>v<sub>i</sub></code>. Return the center of the given star graph.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/02/24/star_graph.png" style="width: 331px; height: 321px;" />
<pre>
<strong>Input:</strong> edges = [[1,2],[2,3],[4,2]]
<strong>Output:</strong> 2
<strong>Explanation:</strong> As shown in the figure above, node 2 is connected to every other node, so 2 is the center.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> edges = [[1,2],[5,1],[1,3],[1,4]]
<strong>Output:</strong> 1
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>3 &lt;= n &lt;= 10<sup>5</sup></code></li>
	<li><code>edges.length == n - 1</code></li>
	<li><code>edges[i].length == 2</code></li>
	<li><code>1 &lt;= u<sub>i,</sub> v<sub>i</sub> &lt;= n</code></li>
	<li><code>u<sub>i</sub> != v<sub>i</sub></code></li>
	<li>The given <code>edges</code> represent a valid star graph.</li>
</ul>


## Hints

1. The center is the only node that has more than one edge.

2. The center is also connected to all other nodes.

3. Any two edges must have a common node, which is the center.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

In a star graph with n nodes, one central node is connected to every other node, while each of the n-1 leaf nodes is connected only to the central node. By definition, every single edge in the graph must include the center node as one of its two endpoints. This makes the center node the only node that appears in more than one edge (specifically, it appears in all n-1 edges), whereas all other nodes appear exactly once.

Because the center node is part of every edge, we only need to inspect the first two edges to identify it. The node that is common to both the first edge and the second edge is guaranteed to be the center. This allows us to simply compare the nodes in the first edge (u1, v1) with the nodes in the second edge (u2, v2); the value that appears in both pairs is our result. This results in an extremely efficient constant-time solution.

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
    int findCenter(vector<vector<int>>& edges) {
        if (edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]) {
            return edges[0][0];
        }
        return edges[0][1];
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public int findCenter(int[][] edges) {
        if (edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]) {
            return edges[0][0];
        }
        return edges[0][1];
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        if edges[0][0] == edges[1][0] or edges[0][0] == edges[1][1]:
            return edges[0][0]
        return edges[0][1]
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        if edges[0][0] == edges[1][0] or edges[0][0] == edges[1][1]:
            return edges[0][0]
        return edges[0][1]
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
int findCenter(int** edges, int edgesSize, int* edgesColSize) {
    if (edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]) {
        return edges[0][0];
    }
    return edges[0][1];
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public int FindCenter(int[][] edges) {
        if (edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]) {
            return edges[0][0];
        }
        return edges[0][1];
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
/**
 * @param {number[][]} edges
 * @return {number}
 */
var findCenter = function(edges) {
    if (edges[0][0] === edges[1][0] || edges[0][0] === edges[1][1]) {
        return edges[0][0];
    }
    return edges[0][1];
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function findCenter(edges: number[][]): number {
    if (edges[0][0] === edges[1][0] || edges[0][0] === edges[1][1]) {
        return edges[0][0];
    }
    return edges[0][1];
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
class Solution {

    /**
     * @param Integer[][] $edges
     * @return Integer
     */
    function findCenter($edges) {
        if ($edges[0][0] == $edges[1][0] || $edges[0][0] == $edges[1][1]) {
            return $edges[0][0];
        }
        return $edges[0][1];
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func findCenter(_ edges: [[Int]]) -> Int {
        if edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1] {
            return edges[0][0]
        }
        return edges[0][1]
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun findCenter(edges: Array<IntArray>): Int {
        if (edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]) {
            return edges[0][0]
        }
        return edges[0][1]
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  int findCenter(List<List<int>> edges) {
    if (edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]) {
      return edges[0][0];
    }
    return edges[0][1];
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func findCenter(edges [][]int) int {
    if edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1] {
        return edges[0][0]
    }
    return edges[0][1]
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer[][]} edges
# @return {Integer}
def find_center(edges)
    if edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]
        edges[0][0]
    else
        edges[0][1]
    end
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def findCenter(edges: Array[Array[Int]]): Int = {
        if (edges(0)(0) == edges(1)(0) || edges(0)(0) == edges(1)(1)) {
            edges(0)(0)
        } else {
            edges(0)(1)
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
    pub fn find_center(edges: Vec<Vec<i32>>) -> i32 {
        if edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1] {
            edges[0][0]
        } else {
            edges[0][1]
        }
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (find-center edges)
  (-> (listof (listof exact-integer?)) exact-integer?)
  (let* ([edge1 (car edges)]
         [edge2 (cadr edges)]
         [u1 (car edge1)]
         [v1 (cadr edge1)]
         [u2 (car edge2)]
         [v2 (cadr edge2)])
    (if (or (= u1 u2) (= u1 v2))
        u1
        v1)))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec find_center(Edges :: [[integer()]]) -> integer().
find_center(Edges) ->
  [[U1, V1], [U2, V2] | _Rest] = Edges,
  if
    U1 == U2; U1 == V2 -> U1;
    true -> V1
  end.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec find_center(edges :: [[integer]]) :: integer
  def find_center(edges) do
    [[u1, v1], [u2, v2] | _tail] = edges
    if u1 == u2 or u1 == v2 do
      u1
    else
      v1
    end
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(1) with one-paragraph explanation. The algorithm only examines the first two edges of the input list, regardless of the number of nodes or edges in the graph. Since the work performed is independent of the size of the input, the time complexity is constant.
- **Space Complexity:** O(1) with one-paragraph explanation. The algorithm uses a fixed amount of additional space to store or compare the nodes from the first two edges. No extra data structures are created that scale with the input size.
