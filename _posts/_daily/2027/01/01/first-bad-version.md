---
layout: post
title: "First Bad Version"
date: 2027-01-01 09:00:00 +0900
categories: [LeetCode, Easy]
tags: ["Binary Search", "Interactive"]
difficulty: Easy
leetcode_url: https://leetcode.com/problems/first-bad-version/
ai_solutions:
  - solutions:
      cpp: "// The API isBadVersion is defined for you.\n// bool isBadVersion(int version);\n\
        \nclass Solution {\npublic:\n    int firstBadVersion(int n) {\n        int left\
        \ = 1;\n        int right = n;\n        while (left < right) {\n           \
        \ int mid = left + (right - left) / 2;\n            if (isBadVersion(mid)) {\n\
        \                right = mid;\n            } else {\n                left =\
        \ mid + 1;\n            }\n        }\n        return left;\n    }\n};"
      java: "/* The isBadVersion API is defined in the parent class VersionControl.\n\
        \      boolean isBadVersion(int version); */\n\npublic class Solution extends\
        \ VersionControl {\n    public int firstBadVersion(int n) {\n        int left\
        \ = 1;\n        int right = n;\n        while (left < right) {\n           \
        \ int mid = left + (right - left) / 2;\n            if (isBadVersion(mid)) {\n\
        \                right = mid;\n            } else {\n                left =\
        \ mid + 1;\n            }\n        }\n        return left;\n    }\n}"
      python: "# The isBadVersion API is already defined for you.\n# @param version,\
        \ an integer\n# @return a bool\n# def isBadVersion(version):\n\nclass Solution(object):\n\
        \    def firstBadVersion(self, n):\n        \"\"\"\n        :type n: int\n \
        \       :rtype: int\n        \"\"\"\n        left = 1\n        right = n\n \
        \       while left < right:\n            mid = left + (right - left) // 2\n\
        \            if isBadVersion(mid):\n                right = mid\n          \
        \  else:\n                left = mid + 1\n        return left"
      python3: "# The isBadVersion API is already defined for you.\n# def isBadVersion(version:\
        \ int) -> bool:\n\nclass Solution:\n    def firstBadVersion(self, n: int) ->\
        \ int:\n        left = 1\n        right = n\n        while left < right:\n \
        \           mid = left + (right - left) // 2\n            if isBadVersion(mid):\n\
        \                right = mid\n            else:\n                left = mid\
        \ + 1\n        return left"
      c: "// The API isBadVersion is defined for you.\n// bool isBadVersion(int version);\n\
        \nint firstBadVersion(int n) {\n    int left = 1;\n    int right = n;\n    while\
        \ (left < right) {\n        int mid = left + (right - left) / 2;\n        if\
        \ (isBadVersion(mid)) {\n            right = mid;\n        } else {\n      \
        \      left = mid + 1;\n        }\n    }\n    return left;\n}"
      csharp: "/* The isBadVersion API is defined in the parent class VersionControl.\n\
        \      bool IsBadVersion(int version); */\n\npublic class Solution : VersionControl\
        \ {\n    public int FirstBadVersion(int n) {\n        int left = 1;\n      \
        \  int right = n;\n        while (left < right) {\n            int mid = left\
        \ + (right - left) / 2;\n            if (IsBadVersion(mid)) {\n            \
        \    right = mid;\n            } else {\n                left = mid + 1;\n \
        \           }\n        }\n        return left;\n    }\n}"
      javascript: "/**\n * Definition for isBadVersion()\n * \n * @param {integer} version\
        \ number\n * @return {boolean} whether the version is bad\n * isBadVersion =\
        \ function(version) {\n *     ...\n * };\n */\n\n/**\n * @param {function} isBadVersion()\n\
        \ * @return {function}\n */\nvar solution = function(isBadVersion) {\n    /**\n\
        \     * @param {integer} n Total versions\n     * @return {integer} The first\
        \ bad version\n     */\n    return function(n) {\n        let left = 1;\n  \
        \      let right = n;\n        while (left < right) {\n            const mid\
        \ = Math.floor(left + (right - left) / 2);\n            if (isBadVersion(mid))\
        \ {\n                right = mid;\n            } else {\n                left\
        \ = mid + 1;\n            }\n        }\n        return left;\n    };\n};"
      typescript: "/**\n * The knows API is defined in the parent class Relation.\n\
        \ * isBadVersion(version: number): boolean {\n *     ...\n * };\n */\n\nvar\
        \ solution = function(isBadVersion: any) {\n\n    return function(n: number):\
        \ number {\n        let left = 1;\n        let right = n;\n        while (left\
        \ < right) {\n            let mid = Math.floor(left + (right - left) / 2);\n\
        \            if (isBadVersion(mid)) {\n                right = mid;\n      \
        \      } else {\n                left = mid + 1;\n            }\n        }\n\
        \        return left;\n    };\n};"
      php: "/* The isBadVersion API is defined in the parent class VersionControl.\n\
        \      public function isBadVersion($version){} */\n\nclass Solution extends\
        \ VersionControl {\n    /**\n     * @param Integer $n\n     * @return Integer\n\
        \     */\n    function firstBadVersion($n) {\n        $left = 1;\n        $right\
        \ = $n;\n        while ($left < $right) {\n            $mid = $left + (int)(($right\
        \ - $left) / 2);\n            if ($this->isBadVersion($mid)) {\n           \
        \     $right = $mid;\n            } else {\n                $left = $mid + 1;\n\
        \            }\n        }\n        return $left;\n    }\n}"
      swift: "/**\n * The knows API is defined in the parent class VersionControl.\n\
        \ *     func isBadVersion(_ version: Int) -> Bool{}\n */\n\nclass Solution :\
        \ VersionControl {\n    func firstBadVersion(_ n: Int) -> Int {\n        var\
        \ left = 1\n        var right = n\n        while left < right {\n          \
        \  let mid = left + (right - left) / 2\n            if isBadVersion(mid) {\n\
        \                right = mid\n            } else {\n                left = mid\
        \ + 1\n            }\n        }\n        return left\n    }\n}"
      kotlin: "/* The isBadVersion API is defined in the parent class VersionControl.\n\
        \      fun isBadVersion(version: Int) : Boolean {} */\n\nclass Solution: VersionControl()\
        \ {\n    override fun firstBadVersion(n: Int) : Int {\n        var left = 1\n\
        \        var right = n\n        while (left < right) {\n            val mid\
        \ = left + (right - left) / 2\n            if (isBadVersion(mid)) {\n      \
        \          right = mid\n            } else {\n                left = mid + 1\n\
        \            }\n        }\n        return left\n\t}\n}"
      dart: "class Solution {\n  int firstBadVersion(int n) {\n    int left = 1;\n \
        \   int right = n;\n    while (left < right) {\n      int mid = left + (right\
        \ - left) ~/ 2;\n      if (isBadVersion(mid)) {\n        right = mid;\n    \
        \  } else {\n        left = mid + 1;\n      }\n    }\n    return left;\n  }\n\
        \n  // isBadVersion is a method provided by the parent class in LeetCode environment\n\
        \  bool isBadVersion(int version) => true;\n}"
      go: "/** \n * Forward declaration of isBadVersion API.\n * @param   version  \
        \ your guess about first bad version\n * @return \t \t      true if current\
        \ version is bad \n *\t\t\t          false if current version is good\n * func\
        \ isBadVersion(version int) bool;\n */\n\nfunc firstBadVersion(n int) int {\n\
        \    left := 1\n    right := n\n    for left < right {\n        mid := left\
        \ + (right-left)/2\n        if isBadVersion(mid) {\n            right = mid\n\
        \        } else {\n            left = mid + 1\n        }\n    }\n    return\
        \ left\n}"
      ruby: "# The is_bad_version API is already defined for you.\n# @param {Integer}\
        \ version\n# @return {boolean} whether the version is bad\n# def is_bad_version(version):\n\
        \n# @param {Integer} n\n# @return {Integer}\ndef first_bad_version(n)\n    left\
        \ = 1\n    right = n\n    while left < right\n        mid = left + (right -\
        \ left) / 2\n        if is_bad_version(mid)\n            right = mid\n     \
        \   else\n            left = mid + 1\n        end\n    end\n    left\nend"
      scala: "/* The isBadVersion API is defined in the parent class VersionControl.\n\
        \      def isBadVersion(version: Int): Boolean = {} */\n\nclass Solution extends\
        \ VersionControl {\n    def firstBadVersion(n: Int): Int = {\n        var left\
        \ = 1\n        var right = n\n        while (left < right) {\n            val\
        \ mid = left + (right - left) / 2\n            if (isBadVersion(mid)) {\n  \
        \              right = mid\n            } else {\n                left = mid\
        \ + 1\n            }\n        }\n        left\n    }\n}"
      rust: "// The API isBadVersion is defined for you.\n// isBadVersion(version:i32)->\
        \ bool;\n// to call it use self.isBadVersion(version)\n\nimpl Solution {\n \
        \   pub fn first_bad_version(&self, n: i32) -> i32 {\n        let mut left =\
        \ 1;\n        let mut right = n;\n        while left < right {\n           \
        \ let mid = left + (right - left) / 2;\n            if self.isBadVersion(mid)\
        \ {\n                right = mid;\n            } else {\n                left\
        \ = mid + 1;\n            }\n        }\n        left\n    }\n}"
      racket: "; The is-bad-version API is already defined for you.\n; @param {integer}\
        \ version\n; @return {boolean} whether the version is bad\n; (define (is-bad-version\
        \ version) ...)\n\n; @param {integer} n\n; @return {integer}\n(define (first-bad-version\
        \ n)\n  (let loop ([left 1]\n             [right n])\n    (if (< left right)\n\
        \        (let ([mid (+ left (quotient (- right left) 2))])\n          (if (is-bad-version\
        \ mid)\n              (loop left mid)\n              (loop (+ mid 1) right)))\n\
        \        left)))"
      erlang: "-module(solution).\n-export([first_bad_version/1]).\n\n%% is_bad_version(Version)\
        \ -> boolean().\n\n-spec first_bad_version(N :: integer()) -> integer().\nfirst_bad_version(N)\
        \ ->\n    search(1, N).\n\nsearch(Left, Right) when Left < Right ->\n    Mid\
        \ = Left + (Right - Left) div 2,\n    case is_bad_version(Mid) of\n        true\
        \ -> search(Left, Mid);\n        false -> search(Mid + 1, Right)\n    end;\n\
        search(Left, _Right) ->\n    Left."
      elixir: "# is_bad_version(version)\n\ndefmodule Solution do\n  @spec first_bad_version(n\
        \ :: integer) :: integer\n  def first_bad_version(n) do\n    search(1, n)\n\
        \  end\n\n  defp search(left, right) when left < right do\n    mid = left +\
        \ div(right - left, 2)\n    if is_bad_version(mid) do\n      search(left, mid)\n\
        \    else\n      search(mid + 1, right)\n    end\n  end\n\n  defp search(left,\
        \ _right) do\n    left\n  end\nend"
    approach: 'The problem presents a monotonic property: all versions prior to the
      first bad version are good, and all versions from the first bad version onward
      are bad. This monotonic nature makes binary search an optimal choice, allowing
      us to find the transition point in logarithmic time rather than linearly inspecting
      each version.


      We initialize the search range with the left boundary at 1 and the right boundary
      at n. In each iteration, we calculate the midpoint using left + (right - left)
      / 2 to avoid potential integer overflow. If the midpoint version is bad, it indicates
      that the first bad version is either at the midpoint or to its left, so we narrow
      the search space by setting the right boundary to mid. Conversely, if the midpoint
      version is good, the first bad version must lie strictly to the right, so we set
      the left boundary to mid + 1. The loop terminates when left equals right, pinpointing
      the first bad version.'
    time_complexity: O(log n) because the search space of size n is halved with each
      API call via binary search.
    space_complexity: O(1) auxiliary space as the algorithm only uses a constant number
      of variables for the pointers.
    elapsed_time: 319.0718331336975
    model: gemini-3-flash-preview
    generated_at: 2027-01-01 04:56:08 UTC
---

## Problem #278: First Bad Version

**Difficulty:** Easy

**Topics:** Binary Search, Interactive

## Problem Description

<p>You are a product manager and currently leading a team to develop a new product. Unfortunately, the latest version of your product fails the quality check. Since each version is developed based on the previous version, all the versions after a bad version are also bad.</p>

<p>Suppose you have <code>n</code> versions <code>[1, 2, ..., n]</code> and you want to find out the first bad one, which causes all the following ones to be bad.</p>

<p>You are given an API <code>bool isBadVersion(version)</code> which returns whether <code>version</code> is bad. Implement a function to find the first bad version. You should minimize the number of calls to the API.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> n = 5, bad = 4
<strong>Output:</strong> 4
<strong>Explanation:</strong>
call isBadVersion(3) -&gt; false
call isBadVersion(5)&nbsp;-&gt; true
call isBadVersion(4)&nbsp;-&gt; true
Then 4 is the first bad version.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> n = 1, bad = 1
<strong>Output:</strong> 1
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= bad &lt;= n &lt;= 2<sup>31</sup> - 1</code></li>
</ul>


## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

The problem presents a monotonic property: all versions prior to the first bad version are good, and all versions from the first bad version onward are bad. This monotonic nature makes binary search an optimal choice, allowing us to find the transition point in logarithmic time rather than linearly inspecting each version.

We initialize the search range with the left boundary at 1 and the right boundary at n. In each iteration, we calculate the midpoint using left + (right - left) / 2 to avoid potential integer overflow. If the midpoint version is bad, it indicates that the first bad version is either at the midpoint or to its left, so we narrow the search space by setting the right boundary to mid. Conversely, if the midpoint version is good, the first bad version must lie strictly to the right, so we set the left boundary to mid + 1. The loop terminates when left equals right, pinpointing the first bad version.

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
// The API isBadVersion is defined for you.
// bool isBadVersion(int version);

class Solution {
public:
    int firstBadVersion(int n) {
        int left = 1;
        int right = n;
        while (left < right) {
            int mid = left + (right - left) / 2;
            if (isBadVersion(mid)) {
                right = mid;
            } else {
                left = mid + 1;
            }
        }
        return left;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
/* The isBadVersion API is defined in the parent class VersionControl.
      boolean isBadVersion(int version); */

public class Solution extends VersionControl {
    public int firstBadVersion(int n) {
        int left = 1;
        int right = n;
        while (left < right) {
            int mid = left + (right - left) / 2;
            if (isBadVersion(mid)) {
                right = mid;
            } else {
                left = mid + 1;
            }
        }
        return left;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        """
        :type n: int
        :rtype: int
        """
        left = 1
        right = n
        while left < right:
            mid = left + (right - left) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1
        return left
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left = 1
        right = n
        while left < right:
            mid = left + (right - left) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1
        return left
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
// The API isBadVersion is defined for you.
// bool isBadVersion(int version);

int firstBadVersion(int n) {
    int left = 1;
    int right = n;
    while (left < right) {
        int mid = left + (right - left) / 2;
        if (isBadVersion(mid)) {
            right = mid;
        } else {
            left = mid + 1;
        }
    }
    return left;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
/* The isBadVersion API is defined in the parent class VersionControl.
      bool IsBadVersion(int version); */

public class Solution : VersionControl {
    public int FirstBadVersion(int n) {
        int left = 1;
        int right = n;
        while (left < right) {
            int mid = left + (right - left) / 2;
            if (IsBadVersion(mid)) {
                right = mid;
            } else {
                left = mid + 1;
            }
        }
        return left;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
/**
 * Definition for isBadVersion()
 * 
 * @param {integer} version number
 * @return {boolean} whether the version is bad
 * isBadVersion = function(version) {
 *     ...
 * };
 */

/**
 * @param {function} isBadVersion()
 * @return {function}
 */
var solution = function(isBadVersion) {
    /**
     * @param {integer} n Total versions
     * @return {integer} The first bad version
     */
    return function(n) {
        let left = 1;
        let right = n;
        while (left < right) {
            const mid = Math.floor(left + (right - left) / 2);
            if (isBadVersion(mid)) {
                right = mid;
            } else {
                left = mid + 1;
            }
        }
        return left;
    };
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
/**
 * The knows API is defined in the parent class Relation.
 * isBadVersion(version: number): boolean {
 *     ...
 * };
 */

var solution = function(isBadVersion: any) {

    return function(n: number): number {
        let left = 1;
        let right = n;
        while (left < right) {
            let mid = Math.floor(left + (right - left) / 2);
            if (isBadVersion(mid)) {
                right = mid;
            } else {
                left = mid + 1;
            }
        }
        return left;
    };
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
/* The isBadVersion API is defined in the parent class VersionControl.
      public function isBadVersion($version){} */

class Solution extends VersionControl {
    /**
     * @param Integer $n
     * @return Integer
     */
    function firstBadVersion($n) {
        $left = 1;
        $right = $n;
        while ($left < $right) {
            $mid = $left + (int)(($right - $left) / 2);
            if ($this->isBadVersion($mid)) {
                $right = $mid;
            } else {
                $left = $mid + 1;
            }
        }
        return $left;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
/**
 * The knows API is defined in the parent class VersionControl.
 *     func isBadVersion(_ version: Int) -> Bool{}
 */

class Solution : VersionControl {
    func firstBadVersion(_ n: Int) -> Int {
        var left = 1
        var right = n
        while left < right {
            let mid = left + (right - left) / 2
            if isBadVersion(mid) {
                right = mid
            } else {
                left = mid + 1
            }
        }
        return left
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
/* The isBadVersion API is defined in the parent class VersionControl.
      fun isBadVersion(version: Int) : Boolean {} */

class Solution: VersionControl() {
    override fun firstBadVersion(n: Int) : Int {
        var left = 1
        var right = n
        while (left < right) {
            val mid = left + (right - left) / 2
            if (isBadVersion(mid)) {
                right = mid
            } else {
                left = mid + 1
            }
        }
        return left
	}
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  int firstBadVersion(int n) {
    int left = 1;
    int right = n;
    while (left < right) {
      int mid = left + (right - left) ~/ 2;
      if (isBadVersion(mid)) {
        right = mid;
      } else {
        left = mid + 1;
      }
    }
    return left;
  }

  // isBadVersion is a method provided by the parent class in LeetCode environment
  bool isBadVersion(int version) => true;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
/** 
 * Forward declaration of isBadVersion API.
 * @param   version   your guess about first bad version
 * @return 	 	      true if current version is bad 
 *			          false if current version is good
 * func isBadVersion(version int) bool;
 */

func firstBadVersion(n int) int {
    left := 1
    right := n
    for left < right {
        mid := left + (right-left)/2
        if isBadVersion(mid) {
            right = mid
        } else {
            left = mid + 1
        }
    }
    return left
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# The is_bad_version API is already defined for you.
# @param {Integer} version
# @return {boolean} whether the version is bad
# def is_bad_version(version):

# @param {Integer} n
# @return {Integer}
def first_bad_version(n)
    left = 1
    right = n
    while left < right
        mid = left + (right - left) / 2
        if is_bad_version(mid)
            right = mid
        else
            left = mid + 1
        end
    end
    left
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
/* The isBadVersion API is defined in the parent class VersionControl.
      def isBadVersion(version: Int): Boolean = {} */

class Solution extends VersionControl {
    def firstBadVersion(n: Int): Int = {
        var left = 1
        var right = n
        while (left < right) {
            val mid = left + (right - left) / 2
            if (isBadVersion(mid)) {
                right = mid
            } else {
                left = mid + 1
            }
        }
        left
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
// The API isBadVersion is defined for you.
// isBadVersion(version:i32)-> bool;
// to call it use self.isBadVersion(version)

impl Solution {
    pub fn first_bad_version(&self, n: i32) -> i32 {
        let mut left = 1;
        let mut right = n;
        while left < right {
            let mid = left + (right - left) / 2;
            if self.isBadVersion(mid) {
                right = mid;
            } else {
                left = mid + 1;
            }
        }
        left
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
; The is-bad-version API is already defined for you.
; @param {integer} version
; @return {boolean} whether the version is bad
; (define (is-bad-version version) ...)

; @param {integer} n
; @return {integer}
(define (first-bad-version n)
  (let loop ([left 1]
             [right n])
    (if (< left right)
        (let ([mid (+ left (quotient (- right left) 2))])
          (if (is-bad-version mid)
              (loop left mid)
              (loop (+ mid 1) right)))
        left)))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-module(solution).
-export([first_bad_version/1]).

%% is_bad_version(Version) -> boolean().

-spec first_bad_version(N :: integer()) -> integer().
first_bad_version(N) ->
    search(1, N).

search(Left, Right) when Left < Right ->
    Mid = Left + (Right - Left) div 2,
    case is_bad_version(Mid) of
        true -> search(Left, Mid);
        false -> search(Mid + 1, Right)
    end;
search(Left, _Right) ->
    Left.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
# is_bad_version(version)

defmodule Solution do
  @spec first_bad_version(n :: integer) :: integer
  def first_bad_version(n) do
    search(1, n)
  end

  defp search(left, right) when left < right do
    mid = left + div(right - left, 2)
    if is_bad_version(mid) do
      search(left, mid)
    else
      search(mid + 1, right)
    end
  end

  defp search(left, _right) do
    left
  end
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(log n) because the search space of size n is halved with each API call via binary search.
- **Space Complexity:** O(1) auxiliary space as the algorithm only uses a constant number of variables for the pointers.
