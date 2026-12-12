---
layout: post
title: "Maximum Product of Three Elements After One Replacement"
date: 2026-12-12 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["Array", "Math", "Greedy", "Sorting"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/
ai_solutions:
  - solutions:
      cpp: "class Solution {\npublic:\n    long long maxProduct(vector<int>& nums) {\n\
        \        long long maxAbs1 = 0, maxAbs2 = 0;\n        for (int x : nums) {\n\
        \            long long val = (x < 0) ? -(long long)x : (long long)x;\n     \
        \       if (val > maxAbs1) {\n                maxAbs2 = maxAbs1;\n         \
        \       maxAbs1 = val;\n            } else if (val > maxAbs2) {\n          \
        \      maxAbs2 = val;\n            }\n        }\n        return maxAbs1 * maxAbs2\
        \ * 100000LL;\n    }\n};"
      java: "class Solution {\n    public long maxProduct(int[] nums) {\n        long\
        \ maxAbs1 = 0, maxAbs2 = 0;\n        for (int x : nums) {\n            long\
        \ val = Math.abs((long) x);\n            if (val > maxAbs1) {\n            \
        \    maxAbs2 = maxAbs1;\n                maxAbs1 = val;\n            } else\
        \ if (val > maxAbs2) {\n                maxAbs2 = val;\n            }\n    \
        \    }\n        return maxAbs1 * maxAbs2 * 100000L;\n    }\n}"
      python: "class Solution(object):\n    def maxProduct(self, nums):\n        \"\"\
        \"\n        :type nums: List[int]\n        :rtype: int\n        \"\"\"\n   \
        \     max_abs1, max_abs2 = 0, 0\n        for x in nums:\n            val = abs(x)\n\
        \            if val > max_abs1:\n                max_abs2 = max_abs1\n     \
        \           max_abs1 = val\n            elif val > max_abs2:\n             \
        \   max_abs2 = val\n        return max_abs1 * max_abs2 * 100000"
      python3: "class Solution:\n    def maxProduct(self, nums: List[int]) -> int:\n\
        \        max_abs1, max_abs2 = 0, 0\n        for x in nums:\n            val\
        \ = abs(x)\n            if val > max_abs1:\n                max_abs2 = max_abs1\n\
        \                max_abs1 = val\n            elif val > max_abs2:\n        \
        \        max_abs2 = val\n        return max_abs1 * max_abs2 * 100000"
      c: "long long maxProduct(int* nums, int numsSize) {\n    long long maxAbs1 = 0,\
        \ maxAbs2 = 0;\n    for (int i = 0; i < numsSize; ++i) {\n        long long\
        \ val = (nums[i] < 0) ? -(long long)nums[i] : (long long)nums[i];\n        if\
        \ (val > maxAbs1) {\n            maxAbs2 = maxAbs1;\n            maxAbs1 = val;\n\
        \        } else if (val > maxAbs2) {\n            maxAbs2 = val;\n        }\n\
        \    }\n    return maxAbs1 * maxAbs2 * 100000LL;\n}"
      csharp: "public class Solution {\n    public long MaxProduct(int[] nums) {\n \
        \       long maxAbs1 = 0;\n        long maxAbs2 = 0;\n        foreach (int num\
        \ in nums) {\n            long val = System.Math.Abs((long)num);\n         \
        \   if (val > maxAbs1) {\n                maxAbs2 = maxAbs1;\n             \
        \   maxAbs1 = val;\n            } else if (val > maxAbs2) {\n              \
        \  maxAbs2 = val;\n            }\n        }\n        return maxAbs1 * maxAbs2\
        \ * 100000L;\n    }\n}"
      javascript: "/**\n * @param {number[]} nums\n * @return {number}\n */\nvar maxProduct\
        \ = function(nums) {\n    let maxAbs1 = 0;\n    let maxAbs2 = 0;\n    for (let\
        \ i = 0; i < nums.length; i++) {\n        let val = Math.abs(nums[i]);\n   \
        \     if (val > maxAbs1) {\n            maxAbs2 = maxAbs1;\n            maxAbs1\
        \ = val;\n        } else if (val > maxAbs2) {\n            maxAbs2 = val;\n\
        \        }\n    }\n    return maxAbs1 * maxAbs2 * 100000;\n};"
      typescript: "function maxProduct(nums: number[]): number {\n    let maxAbs1: number\
        \ = 0;\n    let maxAbs2: number = 0;\n    for (let i = 0; i < nums.length; i++)\
        \ {\n        let val: number = Math.abs(nums[i]);\n        if (val > maxAbs1)\
        \ {\n            maxAbs2 = maxAbs1;\n            maxAbs1 = val;\n        } else\
        \ if (val > maxAbs2) {\n            maxAbs2 = val;\n        }\n    }\n    return\
        \ maxAbs1 * maxAbs2 * 100000;\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer[] $nums\n     * @return\
        \ Integer\n     */\n    function maxProduct($nums) {\n        $maxAbs1 = 0;\n\
        \        $maxAbs2 = 0;\n        foreach ($nums as $num) {\n            $val\
        \ = abs($num);\n            if ($val > $maxAbs1) {\n                $maxAbs2\
        \ = $maxAbs1;\n                $maxAbs1 = $val;\n            } else if ($val\
        \ > $maxAbs2) {\n                $maxAbs2 = $val;\n            }\n        }\n\
        \        return $maxAbs1 * $maxAbs2 * 100000;\n    }\n}"
      swift: "class Solution {\n    func maxProduct(_ nums: [Int]) -> Int {\n      \
        \  var maxAbs1: Int = 0\n        var maxAbs2: Int = 0\n        for num in nums\
        \ {\n            let val = abs(num)\n            if val > maxAbs1 {\n      \
        \          maxAbs2 = maxAbs1\n                maxAbs1 = val\n            } else\
        \ if val > maxAbs2 {\n                maxAbs2 = val\n            }\n       \
        \ }\n        return maxAbs1 * maxAbs2 * 100000\n    }\n}"
      kotlin: "class Solution {\n    fun maxProduct(nums: IntArray): Long {\n      \
        \  var maxAbs1: Long = 0\n        var maxAbs2: Long = 0\n        for (n in nums)\
        \ {\n            val v = Math.abs(n.toLong())\n            if (v > maxAbs1)\
        \ {\n                maxAbs2 = maxAbs1\n                maxAbs1 = v\n      \
        \      } else if (v > maxAbs2) {\n                maxAbs2 = v\n            }\n\
        \        }\n        return maxAbs1 * maxAbs2 * 100000L\n    }\n}"
      dart: "class Solution {\n  int maxProduct(List<int> nums) {\n    int maxAbs1 =\
        \ 0;\n    int maxAbs2 = 0;\n    for (int n in nums) {\n      int v = n.abs();\n\
        \      if (v > maxAbs1) {\n        maxAbs2 = maxAbs1;\n        maxAbs1 = v;\n\
        \      } else if (v > maxAbs2) {\n        maxAbs2 = v;\n      }\n    }\n   \
        \ return maxAbs1 * maxAbs2 * 100000;\n  }\n}"
      go: "func maxProduct(nums []int) int64 {\n    var maxAbs1 int64 = 0\n    var maxAbs2\
        \ int64 = 0\n    for _, n := range nums {\n        v := int64(n)\n        if\
        \ v < 0 {\n            v = -v\n        }\n        if v > maxAbs1 {\n       \
        \     maxAbs2 = maxAbs1\n            maxAbs1 = v\n        } else if v > maxAbs2\
        \ {\n            maxAbs2 = v\n        }\n    }\n    return maxAbs1 * maxAbs2\
        \ * 100000\n}"
      ruby: "# @param {Integer[]} nums\n# @return {Integer}\ndef max_product(nums)\n\
        \  max_abs1 = 0\n  max_abs2 = 0\n  nums.each do |n|\n    v = n.abs\n    if v\
        \ > max_abs1\n      max_abs2 = max_abs1\n      max_abs1 = v\n    elsif v > max_abs2\n\
        \      max_abs2 = v\n    end\n  end\n  max_abs1 * max_abs2 * 100000\nend"
      scala: "object Solution {\n    def maxProduct(nums: Array[Int]): Long = {\n  \
        \      var maxAbs1: Long = 0\n        var maxAbs2: Long = 0\n        var i =\
        \ 0\n        while (i < nums.length) {\n            val v = math.abs(nums(i).toLong)\n\
        \            if (v > maxAbs1) {\n                maxAbs2 = maxAbs1\n       \
        \         maxAbs1 = v\n            } else if (v > maxAbs2) {\n             \
        \   maxAbs2 = v\n            }\n            i += 1\n        }\n        maxAbs1\
        \ * maxAbs2 * 100000L\n    }\n}"
      rust: "impl Solution {\n    pub fn max_product(nums: Vec<i32>) -> i64 {\n    \
        \    let mut max_abs1: i64 = 0;\n        let mut max_abs2: i64 = 0;\n      \
        \  for &x in nums.iter() {\n            let val = (x as i64).abs();\n      \
        \      if val > max_abs1 {\n                max_abs2 = max_abs1;\n         \
        \       max_abs1 = val;\n            } else if val > max_abs2 {\n          \
        \      max_abs2 = val;\n            }\n        }\n        max_abs1 * max_abs2\
        \ * 100000\n    }\n}"
      racket: "(define/contract (max-product nums)\n  (-> (listof exact-integer?) exact-integer?)\n\
        \  (let-values ([(m1 m2) (for/fold ([max1 0] [max2 0])\n                   \
        \              ([x nums])\n                          (let ([val (abs x)])\n\
        \                            (cond\n                              [(> val max1)\
        \ (values val max1)]\n                              [(> val max2) (values max1\
        \ val)]\n                              [else (values max1 max2)])))])\n    (*\
        \ m1 m2 100000)))"
      erlang: "-spec max_product(Nums :: [integer()]) -> integer().\nmax_product(Nums)\
        \ ->\n  {Max1, Max2} = lists:foldl(fun(X, {M1, M2}) ->\n    Val = abs(X),\n\
        \    if\n      Val > M1 -> {Val, M1};\n      Val > M2 -> {M1, Val};\n      true\
        \ -> {M1, M2}\n    end\n  end, {0, 0}, Nums),\n  Max1 * Max2 * 100000."
      elixir: "defmodule Solution do\n  @spec max_product(nums :: [integer]) :: integer\n\
        \  def max_product(nums) do\n    {max1, max2} = Enum.reduce(nums, {0, 0}, fn\
        \ x, {m1, m2} ->\n      val = abs(x)\n      cond do\n        val > m1 -> {val,\
        \ m1}\n        val > m2 -> {m1, val}\n        true -> {m1, m2}\n      end\n\
        \    end)\n    max1 * max2 * 100000\n  end\nend"
    approach: 'The core objective is to maximize the product of any three elements in
      the array after replacing exactly one element with a value $X$ in the range $[-10^5,
      10^5]$. For any chosen pair of original elements $a$ and $b$, we can maximize
      their product with a third element by replacing some other element in the array
      with $X = 10^5$ if $a \cdot b \ge 0$, or $X = -10^5$ if $a \cdot b < 0$. In either
      case, the maximum possible product for that pair $(a, b)$ becomes $|a \cdot b|
      \cdot 10^5$. Because $10^5$ is the maximum possible absolute value in the modified
      array, this product will always be greater than or equal to any product that doesn''t
      involve the replacement value (which only occurs if $n > 3$).


      Consequently, the problem simplifies to finding the maximum absolute product of
      any two elements in the original array and multiplying it by $10^5$. The maximum
      absolute product of any two elements is achieved by selecting the two elements
      with the largest absolute values in the input array. We find these two largest
      absolute values in a single linear pass through the array to ensure an efficient
      $O(n)$ solution. This approach correctly handles positive numbers, negative numbers,
      and zeros by ensuring the magnitude of the product is maximized while the replacement
      value $X$ adjusts its sign to ensure the result is positive.'
    time_complexity: O(n) where $n$ is the number of elements in the input array. We
      perform a single pass through the array to identify the two elements with the
      largest absolute values.
    space_complexity: O(1) because we only use a constant amount of extra space to store
      the two largest absolute values found during the iteration.
    elapsed_time: 181.21198749542236
    model: gemini-3-flash-preview
    generated_at: '2026-12-12 13:13:36 '
---

## Problem #3732: Maximum Product of Three Elements After One Replacement

**Difficulty:** Medium

**Topics:** Array, Math, Greedy, Sorting

## Problem Description

<p>You are given an integer array <code>nums</code>.</p>

<p>You <strong>must</strong> replace <strong>exactly one</strong> element in the array with <strong>any</strong> integer value in the range <code>[-10<sup>5</sup>, 10<sup>5</sup>]</code> (inclusive).</p>

<p>After performing this single replacement, determine the <strong>maximum possible product</strong> of <strong>any three</strong> elements at <strong>distinct indices</strong> from the modified array.</p>

<p>Return an integer denoting the <strong>maximum product</strong> achievable.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [-5,7,0]</span></p>

<p><strong>Output:</strong> <span class="example-io">3500000</span></p>

<p><strong>Explanation:</strong></p>

<p>Replacing 0 with -10<sup>5</sup> gives the array <code>[-5, 7, -10<sup>5</sup>]</code>, which has a product <code>(-5) * 7 * (-10<sup>5</sup>) = 3500000</code>. The maximum product is 3500000.</p>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [-4,-2,-1,-3]</span></p>

<p><strong>Output:</strong> <span class="example-io">1200000</span></p>

<p><strong>Explanation:</strong></p>

<p>Two ways to achieve the maximum product include:</p>

<ul>
	<li><code>[-4, -2, -3]</code> &rarr; replace -2 with 10<sup>5</sup> &rarr; product = <code>(-4) * 10<sup>5</sup> * (-3) = 1200000</code>.</li>
	<li><code>[-4, -1, -3]</code> &rarr; replace -1 with 10<sup>5</sup> &rarr; product = <code>(-4) * 10<sup>5</sup> * (-3) = 1200000</code>.</li>
</ul>
The maximum product is 1200000.</div>

<p><strong class="example">Example 3:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [0,10,0]</span></p>

<p><strong>Output:</strong> <span class="example-io">0</span></p>

<p><strong>Explanation:</strong></p>

<p>There is no way to replace an element with another integer and not have a 0 in the array. Hence, the product of all three elements will always be 0, and the maximum product is 0.</p>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>3 &lt;= nums.length &lt;= 10<sup>5</sup></code></li>
	<li><code>-10<sup>5</sup> &lt;= nums[i] &lt;= 10<sup>5</sup></code></li>
</ul>


## Hints

1. The answer is the product of the two largest values in `nums` and `10^5`.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The core objective is to maximize the product of any three elements in the array after replacing exactly one element with a value $X$ in the range $[-10^5, 10^5]$. For any chosen pair of original elements $a$ and $b$, we can maximize their product with a third element by replacing some other element in the array with $X = 10^5$ if $a \cdot b \ge 0$, or $X = -10^5$ if $a \cdot b < 0$. In either case, the maximum possible product for that pair $(a, b)$ becomes $|a \cdot b| \cdot 10^5$. Because $10^5$ is the maximum possible absolute value in the modified array, this product will always be greater than or equal to any product that doesn't involve the replacement value (which only occurs if $n > 3$).

Consequently, the problem simplifies to finding the maximum absolute product of any two elements in the original array and multiplying it by $10^5$. The maximum absolute product of any two elements is achieved by selecting the two elements with the largest absolute values in the input array. We find these two largest absolute values in a single linear pass through the array to ensure an efficient $O(n)$ solution. This approach correctly handles positive numbers, negative numbers, and zeros by ensuring the magnitude of the product is maximized while the replacement value $X$ adjusts its sign to ensure the result is positive.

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
    long long maxProduct(vector<int>& nums) {
        long long maxAbs1 = 0, maxAbs2 = 0;
        for (int x : nums) {
            long long val = (x < 0) ? -(long long)x : (long long)x;
            if (val > maxAbs1) {
                maxAbs2 = maxAbs1;
                maxAbs1 = val;
            } else if (val > maxAbs2) {
                maxAbs2 = val;
            }
        }
        return maxAbs1 * maxAbs2 * 100000LL;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    public long maxProduct(int[] nums) {
        long maxAbs1 = 0, maxAbs2 = 0;
        for (int x : nums) {
            long val = Math.abs((long) x);
            if (val > maxAbs1) {
                maxAbs2 = maxAbs1;
                maxAbs1 = val;
            } else if (val > maxAbs2) {
                maxAbs2 = val;
            }
        }
        return maxAbs1 * maxAbs2 * 100000L;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max_abs1, max_abs2 = 0, 0
        for x in nums:
            val = abs(x)
            if val > max_abs1:
                max_abs2 = max_abs1
                max_abs1 = val
            elif val > max_abs2:
                max_abs2 = val
        return max_abs1 * max_abs2 * 100000
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_abs1, max_abs2 = 0, 0
        for x in nums:
            val = abs(x)
            if val > max_abs1:
                max_abs2 = max_abs1
                max_abs1 = val
            elif val > max_abs2:
                max_abs2 = val
        return max_abs1 * max_abs2 * 100000
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
long long maxProduct(int* nums, int numsSize) {
    long long maxAbs1 = 0, maxAbs2 = 0;
    for (int i = 0; i < numsSize; ++i) {
        long long val = (nums[i] < 0) ? -(long long)nums[i] : (long long)nums[i];
        if (val > maxAbs1) {
            maxAbs2 = maxAbs1;
            maxAbs1 = val;
        } else if (val > maxAbs2) {
            maxAbs2 = val;
        }
    }
    return maxAbs1 * maxAbs2 * 100000LL;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public long MaxProduct(int[] nums) {
        long maxAbs1 = 0;
        long maxAbs2 = 0;
        foreach (int num in nums) {
            long val = System.Math.Abs((long)num);
            if (val > maxAbs1) {
                maxAbs2 = maxAbs1;
                maxAbs1 = val;
            } else if (val > maxAbs2) {
                maxAbs2 = val;
            }
        }
        return maxAbs1 * maxAbs2 * 100000L;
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
 * @return {number}
 */
var maxProduct = function(nums) {
    let maxAbs1 = 0;
    let maxAbs2 = 0;
    for (let i = 0; i < nums.length; i++) {
        let val = Math.abs(nums[i]);
        if (val > maxAbs1) {
            maxAbs2 = maxAbs1;
            maxAbs1 = val;
        } else if (val > maxAbs2) {
            maxAbs2 = val;
        }
    }
    return maxAbs1 * maxAbs2 * 100000;
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function maxProduct(nums: number[]): number {
    let maxAbs1: number = 0;
    let maxAbs2: number = 0;
    for (let i = 0; i < nums.length; i++) {
        let val: number = Math.abs(nums[i]);
        if (val > maxAbs1) {
            maxAbs2 = maxAbs1;
            maxAbs1 = val;
        } else if (val > maxAbs2) {
            maxAbs2 = val;
        }
    }
    return maxAbs1 * maxAbs2 * 100000;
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
     * @return Integer
     */
    function maxProduct($nums) {
        $maxAbs1 = 0;
        $maxAbs2 = 0;
        foreach ($nums as $num) {
            $val = abs($num);
            if ($val > $maxAbs1) {
                $maxAbs2 = $maxAbs1;
                $maxAbs1 = $val;
            } else if ($val > $maxAbs2) {
                $maxAbs2 = $val;
            }
        }
        return $maxAbs1 * $maxAbs2 * 100000;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Solution {
    func maxProduct(_ nums: [Int]) -> Int {
        var maxAbs1: Int = 0
        var maxAbs2: Int = 0
        for num in nums {
            let val = abs(num)
            if val > maxAbs1 {
                maxAbs2 = maxAbs1
                maxAbs1 = val
            } else if val > maxAbs2 {
                maxAbs2 = val
            }
        }
        return maxAbs1 * maxAbs2 * 100000
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun maxProduct(nums: IntArray): Long {
        var maxAbs1: Long = 0
        var maxAbs2: Long = 0
        for (n in nums) {
            val v = Math.abs(n.toLong())
            if (v > maxAbs1) {
                maxAbs2 = maxAbs1
                maxAbs1 = v
            } else if (v > maxAbs2) {
                maxAbs2 = v
            }
        }
        return maxAbs1 * maxAbs2 * 100000L
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  int maxProduct(List<int> nums) {
    int maxAbs1 = 0;
    int maxAbs2 = 0;
    for (int n in nums) {
      int v = n.abs();
      if (v > maxAbs1) {
        maxAbs2 = maxAbs1;
        maxAbs1 = v;
      } else if (v > maxAbs2) {
        maxAbs2 = v;
      }
    }
    return maxAbs1 * maxAbs2 * 100000;
  }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
func maxProduct(nums []int) int64 {
    var maxAbs1 int64 = 0
    var maxAbs2 int64 = 0
    for _, n := range nums {
        v := int64(n)
        if v < 0 {
            v = -v
        }
        if v > maxAbs1 {
            maxAbs2 = maxAbs1
            maxAbs1 = v
        } else if v > maxAbs2 {
            maxAbs2 = v
        }
    }
    return maxAbs1 * maxAbs2 * 100000
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer[]} nums
# @return {Integer}
def max_product(nums)
  max_abs1 = 0
  max_abs2 = 0
  nums.each do |n|
    v = n.abs
    if v > max_abs1
      max_abs2 = max_abs1
      max_abs1 = v
    elsif v > max_abs2
      max_abs2 = v
    end
  end
  max_abs1 * max_abs2 * 100000
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def maxProduct(nums: Array[Int]): Long = {
        var maxAbs1: Long = 0
        var maxAbs2: Long = 0
        var i = 0
        while (i < nums.length) {
            val v = math.abs(nums(i).toLong)
            if (v > maxAbs1) {
                maxAbs2 = maxAbs1
                maxAbs1 = v
            } else if (v > maxAbs2) {
                maxAbs2 = v
            }
            i += 1
        }
        maxAbs1 * maxAbs2 * 100000L
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn max_product(nums: Vec<i32>) -> i64 {
        let mut max_abs1: i64 = 0;
        let mut max_abs2: i64 = 0;
        for &x in nums.iter() {
            let val = (x as i64).abs();
            if val > max_abs1 {
                max_abs2 = max_abs1;
                max_abs1 = val;
            } else if val > max_abs2 {
                max_abs2 = val;
            }
        }
        max_abs1 * max_abs2 * 100000
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (max-product nums)
  (-> (listof exact-integer?) exact-integer?)
  (let-values ([(m1 m2) (for/fold ([max1 0] [max2 0])
                                 ([x nums])
                          (let ([val (abs x)])
                            (cond
                              [(> val max1) (values val max1)]
                              [(> val max2) (values max1 val)]
                              [else (values max1 max2)])))])
    (* m1 m2 100000)))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec max_product(Nums :: [integer()]) -> integer().
max_product(Nums) ->
  {Max1, Max2} = lists:foldl(fun(X, {M1, M2}) ->
    Val = abs(X),
    if
      Val > M1 -> {Val, M1};
      Val > M2 -> {M1, Val};
      true -> {M1, M2}
    end
  end, {0, 0}, Nums),
  Max1 * Max2 * 100000.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec max_product(nums :: [integer]) :: integer
  def max_product(nums) do
    {max1, max2} = Enum.reduce(nums, {0, 0}, fn x, {m1, m2} ->
      val = abs(x)
      cond do
        val > m1 -> {val, m1}
        val > m2 -> {m1, val}
        true -> {m1, m2}
      end
    end)
    max1 * max2 * 100000
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(n) where $n$ is the number of elements in the input array. We perform a single pass through the array to identify the two elements with the largest absolute values.
- **Space Complexity:** O(1) because we only use a constant amount of extra space to store the two largest absolute values found during the iteration.
