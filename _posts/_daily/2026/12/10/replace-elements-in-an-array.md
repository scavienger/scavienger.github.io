---
layout: post
title: "Replace Elements in an Array"
date: 2026-12-10 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["Array", "Hash Table", "Simulation"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/replace-elements-in-an-array/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    vector<int> arrayChange(vector<int>& nums,\
        \ vector<vector<int>>& operations) {\n        unordered_map<int, int> pos;\n\
        \        for (int i = 0; i < nums.size(); ++i) {\n            pos[nums[i]] =\
        \ i;\n        }\n        for (const auto& op : operations) {\n            int\
        \ oldVal = op[0];\n            int newVal = op[1];\n            int idx = pos[oldVal];\n\
        \            nums[idx] = newVal;\n            pos.erase(oldVal);\n         \
        \   pos[newVal] = idx;\n        }\n        return nums;\n    }\n};"
      java: "class Solution {\n    public int[] arrayChange(int[] nums, int[][] operations)\
        \ {\n        Map<Integer, Integer> pos = new HashMap<>();\n        for (int\
        \ i = 0; i < nums.length; i++) {\n            pos.put(nums[i], i);\n       \
        \ }\n        for (int[] op : operations) {\n            int oldVal = op[0];\n\
        \            int newVal = op[1];\n            int idx = pos.get(oldVal);\n \
        \           nums[idx] = newVal;\n            pos.remove(oldVal);\n         \
        \   pos.put(newVal, idx);\n        }\n        return nums;\n    }\n}"
      python: "class Solution(object):\n    def arrayChange(self, nums, operations):\n\
        \        \"\"\"\n        :type nums: List[int]\n        :type operations: List[List[int]]\n\
        \        :rtype: List[int]\n        \"\"\"\n        pos = {val: i for i, val\
        \ in enumerate(nums)}\n        for old_val, new_val in operations:\n       \
        \     idx = pos[old_val]\n            nums[idx] = new_val\n            del pos[old_val]\n\
        \            pos[new_val] = idx\n        return nums"
      python3: "class Solution:\n    def arrayChange(self, nums: list[int], operations:\
        \ list[list[int]]) -> list[int]:\n        pos = {val: i for i, val in enumerate(nums)}\n\
        \        for old_val, new_val in operations:\n            idx = pos[old_val]\n\
        \            nums[idx] = new_val\n            del pos[old_val]\n           \
        \ pos[new_val] = idx\n        return nums"
      c: "/**\n * Note: The returned array must be malloced, assume caller calls free().\n\
        \ */\nint* arrayChange(int* nums, int numsSize, int** operations, int operationsSize,\
        \ int* operationsColSize, int* returnSize) {\n    int* res = (int*)malloc(numsSize\
        \ * sizeof(int));\n    for (int i = 0; i < numsSize; i++) {\n        res[i]\
        \ = nums[i];\n    }\n\n    int* pos = (int*)malloc(1000001 * sizeof(int));\n\
        \    for (int i = 0; i < numsSize; i++) {\n        pos[res[i]] = i;\n    }\n\
        \n    for (int i = 0; i < operationsSize; i++) {\n        int oldVal = operations[i][0];\n\
        \        int newVal = operations[i][1];\n        int idx = pos[oldVal];\n  \
        \      res[idx] = newVal;\n        pos[newVal] = idx;\n    }\n\n    free(pos);\n\
        \    *returnSize = numsSize;\n    return res;\n}"
      csharp: "public class Solution {\n    public int[] ArrayChange(int[] nums, int[][]\
        \ operations) {\n        Dictionary<int, int> pos = new Dictionary<int, int>();\n\
        \        for (int i = 0; i < nums.Length; i++) {\n            pos[nums[i]] =\
        \ i;\n        }\n\n        foreach (int[] operation in operations) {\n     \
        \       int oldVal = operation[0];\n            int newVal = operation[1];\n\
        \n            int idx = pos[oldVal];\n            nums[idx] = newVal;\n\n  \
        \          pos.Remove(oldVal);\n            pos[newVal] = idx;\n        }\n\n\
        \        return nums;\n    }\n}"
      javascript: "/**\n * @param {number[]} nums\n * @param {number[][]} operations\n\
        \ * @return {number[]}\n */\nvar arrayChange = function(nums, operations) {\n\
        \    const pos = new Map();\n    for (let i = 0; i < nums.length; i++) {\n \
        \       pos.set(nums[i], i);\n    }\n\n    for (let i = 0; i < operations.length;\
        \ i++) {\n        const [oldVal, newVal] = operations[i];\n        const idx\
        \ = pos.get(oldVal);\n\n        nums[idx] = newVal;\n        pos.delete(oldVal);\n\
        \        pos.set(newVal, idx);\n    }\n\n    return nums;\n};"
      typescript: "function arrayChange(nums: number[], operations: number[][]): number[]\
        \ {\n    const pos = new Map<number, number>();\n    for (let i = 0; i < nums.length;\
        \ i++) {\n        pos.set(nums[i], i);\n    }\n\n    for (let i = 0; i < operations.length;\
        \ i++) {\n        const oldVal = operations[i][0];\n        const newVal = operations[i][1];\n\
        \n        const idx = pos.get(oldVal)!;\n        nums[idx] = newVal;\n\n   \
        \     pos.delete(oldVal);\n        pos.set(newVal, idx);\n    }\n\n    return\
        \ nums;\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer[] $nums\n     * @param\
        \ Integer[][] $operations\n     * @return Integer[]\n     */\n    function arrayChange($nums,\
        \ $operations) {\n        $pos = [];\n        foreach ($nums as $idx => $num)\
        \ {\n            $pos[$num] = $idx;\n        }\n\n        foreach ($operations\
        \ as $op) {\n            $oldVal = $op[0];\n            $newVal = $op[1];\n\n\
        \            $idx = $pos[$oldVal];\n            $nums[$idx] = $newVal;\n\n \
        \           unset($pos[$oldVal]);\n            $pos[$newVal] = $idx;\n     \
        \   }\n\n        return $nums;\n    }\n}"
      swift: "class Solution {\n    func arrayChange(_ nums: [Int], _ operations: [[Int]])\
        \ -> [Int] {\n        var nums = nums\n        var pos = [Int: Int]()\n\n  \
        \      for (i, num) in nums.enumerated() {\n            pos[num] = i\n     \
        \   }\n\n        for operation in operations {\n            let oldVal = operation[0]\n\
        \            let newVal = operation[1]\n\n            if let idx = pos[oldVal]\
        \ {\n                nums[idx] = newVal\n                pos.removeValue(forKey:\
        \ oldVal)\n                pos[newVal] = idx\n            }\n        }\n\n \
        \       return nums\n    }\n}"
      kotlin: "class Solution {\n    fun arrayChange(nums: IntArray, operations: Array<IntArray>):\
        \ IntArray {\n        val pos = mutableMapOf<Int, Int>()\n        for (i in\
        \ nums.indices) {\n            pos[nums[i]] = i\n        }\n        for (op\
        \ in operations) {\n            val oldVal = op[0]\n            val newVal =\
        \ op[1]\n            val idx = pos[oldVal]!!\n            nums[idx] = newVal\n\
        \            pos.remove(oldVal)\n            pos[newVal] = idx\n        }\n\
        \        return nums\n    }\n}"
      dart: "class Solution {\n  List<int> arrayChange(List<int> nums, List<List<int>>\
        \ operations) {\n    Map<int, int> pos = {};\n    for (int i = 0; i < nums.length;\
        \ i++) {\n      pos[nums[i]] = i;\n    }\n    for (var op in operations) {\n\
        \      int oldVal = op[0];\n      int newVal = op[1];\n      int idx = pos[oldVal]!;\n\
        \      nums[idx] = newVal;\n      pos.remove(oldVal);\n      pos[newVal] = idx;\n\
        \    }\n    return nums;\n  }\n}"
      go: "func arrayChange(nums []int, operations [][]int) []int {\n    pos := make(map[int]int)\n\
        \    for i, val := range nums {\n        pos[val] = i\n    }\n    for _, op\
        \ := range operations {\n        oldVal := op[0]\n        newVal := op[1]\n\
        \        idx := pos[oldVal]\n        nums[idx] = newVal\n        delete(pos,\
        \ oldVal)\n        pos[newVal] = idx\n    }\n    return nums\n}"
      ruby: "# @param {Integer[]} nums\n# @param {Integer[][]} operations\n# @return\
        \ {Integer[]}\ndef array_change(nums, operations)\n    pos = {}\n    nums.each_with_index\
        \ do |val, i|\n        pos[val] = i\n    end\n    operations.each do |old_val,\
        \ new_val|\n        idx = pos[old_val]\n        nums[idx] = new_val\n      \
        \  pos.delete(old_val)\n        pos[new_val] = idx\n    end\n    nums\nend"
      scala: "import scala.collection.mutable\n\nobject Solution {\n    def arrayChange(nums:\
        \ Array[Int], operations: Array[Array[Int]]): Array[Int] = {\n        val pos\
        \ = mutable.Map[Int, Int]()\n        for (i <- nums.indices) {\n           \
        \ pos(nums(i)) = i\n        }\n        for (op <- operations) {\n          \
        \  val oldVal = op(0)\n            val newVal = op(1)\n            val idx =\
        \ pos(oldVal)\n            nums(idx) = newVal\n            pos.remove(oldVal)\n\
        \            pos(newVal) = idx\n        }\n        nums\n    }\n}"
      rust: "use std::collections::HashMap;\n\nimpl Solution {\n    pub fn array_change(nums:\
        \ Vec<i32>, operations: Vec<Vec<i32>>) -> Vec<i32> {\n        let mut nums =\
        \ nums;\n        let mut pos: HashMap<i32, usize> = nums\n            .iter()\n\
        \            .enumerate()\n            .map(|(i, &v)| (v, i))\n            .collect();\n\
        \n        for op in operations {\n            let old_val = op[0];\n       \
        \     let new_val = op[1];\n            if let Some(idx) = pos.remove(&old_val)\
        \ {\n                nums[idx] = new_val;\n                pos.insert(new_val,\
        \ idx);\n            }\n        }\n        nums\n    }\n}"
      racket: "(define/contract (array-change nums operations)\n  (-> (listof exact-integer?)\
        \ (listof (listof exact-integer?)) (listof exact-integer?))\n  (let* ([vec (list->vector\
        \ nums)]\n         [pos (make-hash)])\n    (for ([i (in-range (vector-length\
        \ vec))])\n      (hash-set! pos (vector-ref vec i) i))\n    (for ([op (in-list\
        \ operations)])\n      (let* ([old-val (car op)]\n             [new-val (cadr\
        \ op)]\n             [idx (hash-ref pos old-val)])\n        (vector-set! vec\
        \ idx new-val)\n        (hash-remove! pos old-val)\n        (hash-set! pos new-val\
        \ idx)))\n    (vector->list vec)))"
      erlang: "-spec array_change(Nums :: [integer()], Operations :: [[integer()]])\
        \ -> [integer()].\narray_change(Nums, Operations) ->\n  {_, InitialMap} = lists:foldl(fun(X,\
        \ {Idx, Acc}) ->\n                                    {Idx + 1, maps:put(X,\
        \ Idx, Acc)}\n                                end, {0, #{}}, Nums),\n  FinalValToIdxMap\
        \ = lists:foldl(fun([Old, New], Acc) ->\n                                  \
        \   Idx = maps:get(Old, Acc),\n                                     maps:put(New,\
        \ Idx, maps:remove(Old, Acc))\n                                 end, InitialMap,\
        \ Operations),\n  IdxToValMap = maps:fold(fun(Val, Idx, Acc) ->\n          \
        \                    maps:put(Idx, Val, Acc)\n                          end,\
        \ #{}, FinalValToIdxMap),\n  N = length(Nums),\n  [maps:get(I, IdxToValMap)\
        \ || I <- lists:seq(0, N - 1)]."
      elixir: "defmodule Solution do\n  @spec array_change(nums :: [integer], operations\
        \ :: [[integer]]) :: [integer]\n  def array_change(nums, operations) do\n  \
        \  val_to_idx = nums\n    |> Enum.with_index()\n    |> Map.new()\n\n    final_val_to_idx\
        \ = Enum.reduce(operations, val_to_idx, fn [old_v, new_v], acc ->\n      idx\
        \ = Map.get(acc, old_v)\n      acc\n      |> Map.delete(old_v)\n      |> Map.put(new_v,\
        \ idx)\n    end)\n\n    idx_to_val = Map.new(final_val_to_idx, fn {v, i} ->\
        \ {i, v} end)\n\n    n = length(nums)\n    Enum.map(0..(n - 1), fn i -> Map.get(idx_to_val,\
        \ i) end)\n  end\nend"
    approach: The problem asks us to perform a series of replacement operations on an
      array of distinct integers. To do this efficiently, we must avoid searching for
      the target value's index in each step, which would result in an $O(n \times m)$
      complexity. Instead, we use a hash map (or a direct-address table since values
      are bounded) to store the mapping from each current value in the array to its
      specific index. This allows us to locate any value in the array in constant time.
    time_complexity: O(n + m) where n is the size of the array and m is the number of
      operations. Initializing the index map takes O(n) time, and each of the m operations
      is performed in O(1) average time by updating the value at the mapped index and
      refreshing the map with the new value.
    space_complexity: O(n + V) or O(n) depending on the implementation. A hash map requires
      O(n) space to store indices for the existing elements, while a direct-address
      table for values up to $10^6$ requires O(V) space. We also need $O(n)$ space for
      the output array.
    elapsed_time: 68.65270709991455
    model: gemini-3-flash-preview
    generated_at: '2026-12-10 12:22:34 '
---

## Problem #2295: Replace Elements in an Array

**Difficulty:** Medium

**Topics:** Array, Hash Table, Simulation

## Problem Description

<p>You are given a <strong>0-indexed</strong> array <code>nums</code> that consists of <code>n</code> <strong>distinct</strong> positive integers. Apply <code>m</code> operations to this array, where in the <code>i<sup>th</sup></code> operation you replace the number <code>operations[i][0]</code> with <code>operations[i][1]</code>.</p>

<p>It is guaranteed that in the <code>i<sup>th</sup></code> operation:</p>

<ul>
	<li><code>operations[i][0]</code> <strong>exists</strong> in <code>nums</code>.</li>
	<li><code>operations[i][1]</code> does <strong>not</strong> exist in <code>nums</code>.</li>
</ul>

<p>Return <em>the array obtained after applying all the operations</em>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> nums = [1,2,4,6], operations = [[1,3],[4,7],[6,1]]
<strong>Output:</strong> [3,2,7,1]
<strong>Explanation:</strong> We perform the following operations on nums:
- Replace the number 1 with 3. nums becomes [<u><strong>3</strong></u>,2,4,6].
- Replace the number 4 with 7. nums becomes [3,2,<u><strong>7</strong></u>,6].
- Replace the number 6 with 1. nums becomes [3,2,7,<u><strong>1</strong></u>].
We return the final array [3,2,7,1].
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> nums = [1,2], operations = [[1,3],[2,1],[3,2]]
<strong>Output:</strong> [2,1]
<strong>Explanation:</strong> We perform the following operations to nums:
- Replace the number 1 with 3. nums becomes [<u><strong>3</strong></u>,2].
- Replace the number 2 with 1. nums becomes [3,<u><strong>1</strong></u>].
- Replace the number 3 with 2. nums becomes [<u><strong>2</strong></u>,1].
We return the array [2,1].
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>n == nums.length</code></li>
	<li><code>m == operations.length</code></li>
	<li><code>1 &lt;= n, m &lt;= 10<sup>5</sup></code></li>
	<li>All the values of <code>nums</code> are <strong>distinct</strong>.</li>
	<li><code>operations[i].length == 2</code></li>
	<li><code>1 &lt;= nums[i], operations[i][0], operations[i][1] &lt;= 10<sup>6</sup></code></li>
	<li><code>operations[i][0]</code> will exist in <code>nums</code> when applying the <code>i<sup>th</sup></code> operation.</li>
	<li><code>operations[i][1]</code> will not exist in <code>nums</code> when applying the <code>i<sup>th</sup></code> operation.</li>
</ul>


## Hints

1. Can you think of a data structure that will allow you to store the position of each number?

2. Use that data structure to instantly replace a number with its new value.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The problem asks us to perform a series of replacement operations on an array of distinct integers. To do this efficiently, we must avoid searching for the target value's index in each step, which would result in an $O(n \times m)$ complexity. Instead, we use a hash map (or a direct-address table since values are bounded) to store the mapping from each current value in the array to its specific index. This allows us to locate any value in the array in constant time.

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
    vector<int> arrayChange(vector<int>& nums, vector<vector<int>>& operations) {
        unordered_map<int, int> pos;
        for (int i = 0; i < nums.size(); ++i) {
            pos[nums[i]] = i;
        }
        for (const auto& op : operations) {
            int oldVal = op[0];
            int newVal = op[1];
            int idx = pos[oldVal];
            nums[idx] = newVal;
            pos.erase(oldVal);
            pos[newVal] = idx;
        }
        return nums;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public int[] arrayChange(int[] nums, int[][] operations) {
        Map<Integer, Integer> pos = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            pos.put(nums[i], i);
        }
        for (int[] op : operations) {
            int oldVal = op[0];
            int newVal = op[1];
            int idx = pos.get(oldVal);
            nums[idx] = newVal;
            pos.remove(oldVal);
            pos.put(newVal, idx);
        }
        return nums;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        pos = {val: i for i, val in enumerate(nums)}
        for old_val, new_val in operations:
            idx = pos[old_val]
            nums[idx] = new_val
            del pos[old_val]
            pos[new_val] = idx
        return nums
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {val: i for i, val in enumerate(nums)}
        for old_val, new_val in operations:
            idx = pos[old_val]
            nums[idx] = new_val
            del pos[old_val]
            pos[new_val] = idx
        return nums
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* arrayChange(int* nums, int numsSize, int** operations, int operationsSize, int* operationsColSize, int* returnSize) {
    int* res = (int*)malloc(numsSize * sizeof(int));
    for (int i = 0; i < numsSize; i++) {
        res[i] = nums[i];
    }

    int* pos = (int*)malloc(1000001 * sizeof(int));
    for (int i = 0; i < numsSize; i++) {
        pos[res[i]] = i;
    }

    for (int i = 0; i < operationsSize; i++) {
        int oldVal = operations[i][0];
        int newVal = operations[i][1];
        int idx = pos[oldVal];
        res[idx] = newVal;
        pos[newVal] = idx;
    }

    free(pos);
    *returnSize = numsSize;
    return res;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public int[] ArrayChange(int[] nums, int[][] operations) {
        Dictionary<int, int> pos = new Dictionary<int, int>();
        for (int i = 0; i < nums.Length; i++) {
            pos[nums[i]] = i;
        }

        foreach (int[] operation in operations) {
            int oldVal = operation[0];
            int newVal = operation[1];

            int idx = pos[oldVal];
            nums[idx] = newVal;

            pos.Remove(oldVal);
            pos[newVal] = idx;
        }

        return nums;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
/**
 * @param {number[]} nums
 * @param {number[][]} operations
 * @return {number[]}
 */
var arrayChange = function(nums, operations) {
    const pos = new Map();
    for (let i = 0; i < nums.length; i++) {
        pos.set(nums[i], i);
    }

    for (let i = 0; i < operations.length; i++) {
        const [oldVal, newVal] = operations[i];
        const idx = pos.get(oldVal);

        nums[idx] = newVal;
        pos.delete(oldVal);
        pos.set(newVal, idx);
    }

    return nums;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function arrayChange(nums: number[], operations: number[][]): number[] {
    const pos = new Map<number, number>();
    for (let i = 0; i < nums.length; i++) {
        pos.set(nums[i], i);
    }

    for (let i = 0; i < operations.length; i++) {
        const oldVal = operations[i][0];
        const newVal = operations[i][1];

        const idx = pos.get(oldVal)!;
        nums[idx] = newVal;

        pos.delete(oldVal);
        pos.set(newVal, idx);
    }

    return nums;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
class Solution {

    /**
     * @param Integer[] $nums
     * @param Integer[][] $operations
     * @return Integer[]
     */
    function arrayChange($nums, $operations) {
        $pos = [];
        foreach ($nums as $idx => $num) {
            $pos[$num] = $idx;
        }

        foreach ($operations as $op) {
            $oldVal = $op[0];
            $newVal = $op[1];

            $idx = $pos[$oldVal];
            $nums[$idx] = $newVal;

            unset($pos[$oldVal]);
            $pos[$newVal] = $idx;
        }

        return $nums;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func arrayChange(_ nums: [Int], _ operations: [[Int]]) -> [Int] {
        var nums = nums
        var pos = [Int: Int]()

        for (i, num) in nums.enumerated() {
            pos[num] = i
        }

        for operation in operations {
            let oldVal = operation[0]
            let newVal = operation[1]

            if let idx = pos[oldVal] {
                nums[idx] = newVal
                pos.removeValue(forKey: oldVal)
                pos[newVal] = idx
            }
        }

        return nums
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun arrayChange(nums: IntArray, operations: Array<IntArray>): IntArray {
        val pos = mutableMapOf<Int, Int>()
        for (i in nums.indices) {
            pos[nums[i]] = i
        }
        for (op in operations) {
            val oldVal = op[0]
            val newVal = op[1]
            val idx = pos[oldVal]!!
            nums[idx] = newVal
            pos.remove(oldVal)
            pos[newVal] = idx
        }
        return nums
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  List<int> arrayChange(List<int> nums, List<List<int>> operations) {
    Map<int, int> pos = {};
    for (int i = 0; i < nums.length; i++) {
      pos[nums[i]] = i;
    }
    for (var op in operations) {
      int oldVal = op[0];
      int newVal = op[1];
      int idx = pos[oldVal]!;
      nums[idx] = newVal;
      pos.remove(oldVal);
      pos[newVal] = idx;
    }
    return nums;
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func arrayChange(nums []int, operations [][]int) []int {
    pos := make(map[int]int)
    for i, val := range nums {
        pos[val] = i
    }
    for _, op := range operations {
        oldVal := op[0]
        newVal := op[1]
        idx := pos[oldVal]
        nums[idx] = newVal
        delete(pos, oldVal)
        pos[newVal] = idx
    }
    return nums
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer[]} nums
# @param {Integer[][]} operations
# @return {Integer[]}
def array_change(nums, operations)
    pos = {}
    nums.each_with_index do |val, i|
        pos[val] = i
    end
    operations.each do |old_val, new_val|
        idx = pos[old_val]
        nums[idx] = new_val
        pos.delete(old_val)
        pos[new_val] = idx
    end
    nums
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
import scala.collection.mutable

object Solution {
    def arrayChange(nums: Array[Int], operations: Array[Array[Int]]): Array[Int] = {
        val pos = mutable.Map[Int, Int]()
        for (i <- nums.indices) {
            pos(nums(i)) = i
        }
        for (op <- operations) {
            val oldVal = op(0)
            val newVal = op(1)
            val idx = pos(oldVal)
            nums(idx) = newVal
            pos.remove(oldVal)
            pos(newVal) = idx
        }
        nums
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
    pub fn array_change(nums: Vec<i32>, operations: Vec<Vec<i32>>) -> Vec<i32> {
        let mut nums = nums;
        let mut pos: HashMap<i32, usize> = nums
            .iter()
            .enumerate()
            .map(|(i, &v)| (v, i))
            .collect();

        for op in operations {
            let old_val = op[0];
            let new_val = op[1];
            if let Some(idx) = pos.remove(&old_val) {
                nums[idx] = new_val;
                pos.insert(new_val, idx);
            }
        }
        nums
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (array-change nums operations)
  (-> (listof exact-integer?) (listof (listof exact-integer?)) (listof exact-integer?))
  (let* ([vec (list->vector nums)]
         [pos (make-hash)])
    (for ([i (in-range (vector-length vec))])
      (hash-set! pos (vector-ref vec i) i))
    (for ([op (in-list operations)])
      (let* ([old-val (car op)]
             [new-val (cadr op)]
             [idx (hash-ref pos old-val)])
        (vector-set! vec idx new-val)
        (hash-remove! pos old-val)
        (hash-set! pos new-val idx)))
    (vector->list vec)))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec array_change(Nums :: [integer()], Operations :: [[integer()]]) -> [integer()].
array_change(Nums, Operations) ->
  {_, InitialMap} = lists:foldl(fun(X, {Idx, Acc}) ->
                                    {Idx + 1, maps:put(X, Idx, Acc)}
                                end, {0, #{}}, Nums),
  FinalValToIdxMap = lists:foldl(fun([Old, New], Acc) ->
                                     Idx = maps:get(Old, Acc),
                                     maps:put(New, Idx, maps:remove(Old, Acc))
                                 end, InitialMap, Operations),
  IdxToValMap = maps:fold(fun(Val, Idx, Acc) ->
                              maps:put(Idx, Val, Acc)
                          end, #{}, FinalValToIdxMap),
  N = length(Nums),
  [maps:get(I, IdxToValMap) || I <- lists:seq(0, N - 1)].
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec array_change(nums :: [integer], operations :: [[integer]]) :: [integer]
  def array_change(nums, operations) do
    val_to_idx = nums
    |> Enum.with_index()
    |> Map.new()

    final_val_to_idx = Enum.reduce(operations, val_to_idx, fn [old_v, new_v], acc ->
      idx = Map.get(acc, old_v)
      acc
      |> Map.delete(old_v)
      |> Map.put(new_v, idx)
    end)

    idx_to_val = Map.new(final_val_to_idx, fn {v, i} -> {i, v} end)

    n = length(nums)
    Enum.map(0..(n - 1), fn i -> Map.get(idx_to_val, i) end)
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(n + m) where n is the size of the array and m is the number of operations. Initializing the index map takes O(n) time, and each of the m operations is performed in O(1) average time by updating the value at the mapped index and refreshing the map with the new value.
- **Space Complexity:** O(n + V) or O(n) depending on the implementation. A hash map requires O(n) space to store indices for the existing elements, while a direct-address table for values up to $10^6$ requires O(V) space. We also need $O(n)$ space for the output array.
