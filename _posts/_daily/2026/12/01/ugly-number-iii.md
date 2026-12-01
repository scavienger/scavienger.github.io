---
layout: post
title: "Ugly Number III"
date: 2026-12-01 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["Math", "Binary Search", "Combinatorics", "Number Theory", "Least Common Multiple", "Euclidean Algorithm", "Greatest Common Divisor", "Inclusion-Exclusion Principle"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/ugly-number-iii/
ai_solutions:
  - solutions:
      cpp: "class Solution {\n    typedef long long ll;\n    ll gcd(ll a, ll b) {\n\
        \        while (b) {\n            a %= b;\n            std::swap(a, b);\n  \
        \      }\n        return a;\n    }\n    ll lcm(ll a, ll b) {\n        return\
        \ (a / gcd(a, b)) * b;\n    }\npublic:\n    int nthUglyNumber(int n, int a,\
        \ int b, int c) {\n        ll low = 1, high = 2000000000;\n        ll la = a,\
        \ lb = b, lc = c;\n        ll lab = lcm(la, lb);\n        ll lbc = lcm(lb, lc);\n\
        \        ll lac = lcm(la, lc);\n        ll labc = lcm(la, lbc);\n\n        ll\
        \ ans = high;\n        while (low <= high) {\n            ll mid = low + (high\
        \ - low) / 2;\n            ll count = mid / la + mid / lb + mid / lc - mid /\
        \ lab - mid / lbc - mid / lac + mid / labc;\n            if (count >= (ll)n)\
        \ {\n                ans = mid;\n                high = mid - 1;\n         \
        \   } else {\n                low = mid + 1;\n            }\n        }\n   \
        \     return (int)ans;\n    }\n};"
      java: "class Solution {\n    private long gcd(long a, long b) {\n        while\
        \ (b != 0) {\n            a %= b;\n            long temp = a;\n            a\
        \ = b;\n            b = temp;\n        }\n        return a;\n    }\n\n    private\
        \ long lcm(long a, long b) {\n        return (a / gcd(a, b)) * b;\n    }\n\n\
        \    public int nthUglyNumber(int n, int a, int b, int c) {\n        long la\
        \ = a, lb = b, lc = c;\n        long lab = lcm(la, lb);\n        long lbc =\
        \ lcm(lb, lc);\n        long lac = lcm(la, lc);\n        long labc = lcm(la,\
        \ lbc);\n\n        long low = 1, high = 2000000000;\n        long ans = high;\n\
        \        while (low <= high) {\n            long mid = low + (high - low) /\
        \ 2;\n            long count = mid / la + mid / lb + mid / lc - mid / lab -\
        \ mid / lbc - mid / lac + mid / labc;\n            if (count >= (long) n) {\n\
        \                ans = mid;\n                high = mid - 1;\n            }\
        \ else {\n                low = mid + 1;\n            }\n        }\n       \
        \ return (int) ans;\n    }\n}"
      python: "class Solution(object):\n    def nthUglyNumber(self, n, a, b, c):\n \
        \       \"\"\"\n        :type n: int\n        :type a: int\n        :type b:\
        \ int\n        :type c: int\n        :rtype: int\n        \"\"\"\n        def\
        \ gcd(x, y):\n            while y:\n                x, y = y, x % y\n      \
        \      return x\n\n        def lcm(x, y):\n            return (x * y) // gcd(x,\
        \ y)\n\n        lab = lcm(a, b)\n        lbc = lcm(b, c)\n        lac = lcm(a,\
        \ c)\n        labc = lcm(a, lbc)\n\n        low = 1\n        high = 2000000000\n\
        \        ans = high\n\n        while low <= high:\n            mid = low + (high\
        \ - low) // 2\n            count = mid // a + mid // b + mid // c - mid // lab\
        \ - mid // lbc - mid // lac + mid // labc\n            if count >= n:\n    \
        \            ans = mid\n                high = mid - 1\n            else:\n\
        \                low = mid + 1\n        return int(ans)"
      python3: "class Solution:\n    def nthUglyNumber(self, n: int, a: int, b: int,\
        \ c: int) -> int:\n        def gcd(x, y):\n            while y:\n          \
        \      x, y = y, x % y\n            return x\n\n        def lcm(x, y):\n   \
        \         return (x * y) // gcd(x, y)\n\n        lab = lcm(a, b)\n        lbc\
        \ = lcm(b, c)\n        lac = lcm(a, c)\n        labc = lcm(a, lbc)\n\n     \
        \   low = 1\n        high = 2000000000\n        ans = high\n\n        while\
        \ low <= high:\n            mid = low + (high - low) // 2\n            count\
        \ = mid // a + mid // b + mid // c - mid // lab - mid // lbc - mid // lac +\
        \ mid // labc\n            if count >= n:\n                ans = mid\n     \
        \           high = mid - 1\n            else:\n                low = mid + 1\n\
        \        return ans"
      c: "long long gcd(long long a, long long b) {\n    while (b) {\n        long long\
        \ temp = a % b;\n        a = b;\n        b = temp;\n    }\n    return a;\n}\n\
        \nlong long lcm(long long a, long long b) {\n    return (a / gcd(a, b)) * b;\n\
        }\n\nint nthUglyNumber(int n, int a, int b, int c) {\n    long long la = a,\
        \ lb = b, lc = c;\n    long long lab = lcm(la, lb);\n    long long lbc = lcm(lb,\
        \ lc);\n    long long lac = lcm(la, lc);\n    long long labc = lcm(la, lbc);\n\
        \n    long long low = 1, high = 2000000000;\n    long long ans = high;\n   \
        \ while (low <= high) {\n        long long mid = low + (high - low) / 2;\n \
        \       long long count = mid / la + mid / lb + mid / lc - mid / lab - mid /\
        \ lbc - mid / lac + mid / labc;\n        if (count >= (long long)n) {\n    \
        \        ans = mid;\n            high = mid - 1;\n        } else {\n       \
        \     low = mid + 1;\n        }\n    }\n    return (int)ans;\n}"
      csharp: "public class Solution {\n    public int NthUglyNumber(int n, int a, int\
        \ b, int c) {\n        long gcd(long x, long y) {\n            while (y != 0)\
        \ {\n                long temp = y;\n                y = x % y;\n          \
        \      x = temp;\n            }\n            return x;\n        }\n\n      \
        \  long lcm(long x, long y) {\n            return (x * y) / gcd(x, y);\n   \
        \     }\n\n        long la = (long)a;\n        long lb = (long)b;\n        long\
        \ lc = (long)c;\n\n        long lab = lcm(la, lb);\n        long lbc = lcm(lb,\
        \ lc);\n        long lac = lcm(la, lc);\n        long labc = lcm(la, lbc);\n\
        \n        long low = 1;\n        long high = 2000000000;\n        long ans =\
        \ high;\n\n        while (low <= high) {\n            long mid = low + (high\
        \ - low) / 2;\n            long count = mid / la + mid / lb + mid / lc - mid\
        \ / lab - mid / lbc - mid / lac + mid / labc;\n            if (count >= (long)n)\
        \ {\n                ans = mid;\n                high = mid - 1;\n         \
        \   } else {\n                low = mid + 1;\n            }\n        }\n   \
        \     return (int)ans;\n    }\n}"
      javascript: "/**\n * @param {number} n\n * @param {number} a\n * @param {number}\
        \ b\n * @param {number} c\n * @return {number}\n */\nvar nthUglyNumber = function(n,\
        \ a, b, c) {\n    const gcd = (x, y) => {\n        x = BigInt(x);\n        y\
        \ = BigInt(y);\n        while (y !== 0n) {\n            let temp = y;\n    \
        \        y = x % y;\n            x = temp;\n        }\n        return x;\n \
        \   };\n\n    const lcm = (x, y) => {\n        x = BigInt(x);\n        y = BigInt(y);\n\
        \        return (x * y) / gcd(x, y);\n    };\n\n    const bn = BigInt(n);\n\
        \    const ba = BigInt(a);\n    const bb = BigInt(b);\n    const bc = BigInt(c);\n\
        \n    const lab = lcm(ba, bb);\n    const lbc = lcm(bb, bc);\n    const lac\
        \ = lcm(ba, bc);\n    const labc = lcm(ba, lbc);\n\n    let low = 1n;\n    let\
        \ high = 2000000000n;\n    let ans = high;\n\n    while (low <= high) {\n  \
        \      let mid = low + (high - low) / 2n;\n        let count = mid / ba + mid\
        \ / bb + mid / bc - mid / lab - mid / lbc - mid / lac + mid / labc;\n      \
        \  if (count >= bn) {\n            ans = mid;\n            high = mid - 1n;\n\
        \        } else {\n            low = mid + 1n;\n        }\n    }\n    return\
        \ Number(ans);\n};"
      typescript: "function nthUglyNumber(n: number, a: number, b: number, c: number):\
        \ number {\n    const gcd = (x: bigint, y: bigint): bigint => {\n        while\
        \ (y !== 0n) {\n            let temp = y;\n            y = x % y;\n        \
        \    x = temp;\n        }\n        return x;\n    };\n\n    const lcm = (x:\
        \ bigint, y: bigint): bigint => {\n        return (x * y) / gcd(x, y);\n   \
        \ };\n\n    const bn = BigInt(n);\n    const ba = BigInt(a);\n    const bb =\
        \ BigInt(b);\n    const bc = BigInt(c);\n\n    const lab = lcm(ba, bb);\n  \
        \  const lbc = lcm(bb, bc);\n    const lac = lcm(ba, bc);\n    const labc =\
        \ lcm(ba, lbc);\n\n    let low = 1n;\n    let high = 2000000000n;\n    let ans\
        \ = high;\n\n    while (low <= high) {\n        let mid = low + (high - low)\
        \ / 2n;\n        let count = mid / ba + mid / bb + mid / bc - mid / lab - mid\
        \ / lbc - mid / lac + mid / labc;\n        if (count >= bn) {\n            ans\
        \ = mid;\n            high = mid - 1n;\n        } else {\n            low =\
        \ mid + 1n;\n        }\n    }\n    return Number(ans);\n};"
      php: "class Solution {\n\n    /**\n     * @param Integer $n\n     * @param Integer\
        \ $a\n     * @param Integer $b\n     * @param Integer $c\n     * @return Integer\n\
        \     */\n    function nthUglyNumber($n, $a, $b, $c) {\n        $gcd = function($x,\
        \ $y) {\n            while ($y != 0) {\n                $temp = $y;\n      \
        \          $y = $x % $y;\n                $x = $temp;\n            }\n     \
        \       return $x;\n        };\n\n        $lcm = function($x, $y) use ($gcd)\
        \ {\n            return intdiv($x * $y, $gcd($x, $y));\n        };\n\n     \
        \   $lab = $lcm($a, $b);\n        $lbc = $lcm($b, $c);\n        $lac = $lcm($a,\
        \ $c);\n        $labc = $lcm($a, $lbc);\n\n        $low = 1;\n        $high\
        \ = 2000000000;\n        $ans = $high;\n\n        while ($low <= $high) {\n\
        \            $mid = $low + intdiv($high - $low, 2);\n            $count = intdiv($mid,\
        \ $a) + intdiv($mid, $b) + intdiv($mid, $c) \n                   - intdiv($mid,\
        \ $lab) - intdiv($mid, $lbc) - intdiv($mid, $lac) \n                   + intdiv($mid,\
        \ $labc);\n            if ($count >= $n) {\n                $ans = $mid;\n \
        \               $high = $mid - 1;\n            } else {\n                $low\
        \ = $mid + 1;\n            }\n        }\n        return $ans;\n    }\n}"
      swift: "class Solution {\n    func nthUglyNumber(_ n: Int, _ a: Int, _ b: Int,\
        \ _ c: Int) -> Int {\n        func gcd(_ x: Int, _ y: Int) -> Int {\n      \
        \      var a = x\n            var b = y\n            while b != 0 {\n      \
        \          let temp = b\n                b = a % b\n                a = temp\n\
        \            }\n            return a\n        }\n\n        func lcm(_ x: Int,\
        \ _ y: Int) -> Int {\n            return (x * y) / gcd(x, y)\n        }\n\n\
        \        let lab = lcm(a, b)\n        let lbc = lcm(b, c)\n        let lac =\
        \ lcm(a, c)\n        let labc = lcm(a, lbc)\n\n        var low = 1\n       \
        \ var high = 2000000000\n        var ans = high\n\n        while low <= high\
        \ {\n            let mid = low + (high - low) / 2\n            let count = mid\
        \ / a + mid / b + mid / c - mid / lab - mid / lbc - mid / lac + mid / labc\n\
        \            if count >= n {\n                ans = mid\n                high\
        \ = mid - 1\n            } else {\n                low = mid + 1\n         \
        \   }\n        }\n        return ans\n    }\n}"
      kotlin: "class Solution {\n    fun nthUglyNumber(n: Int, a: Int, b: Int, c: Int):\
        \ Int {\n        fun gcd(x: Long, y: Long): Long {\n            var a = x\n\
        \            var b = y\n            while (b > 0L) {\n                val temp\
        \ = b\n                b = a % b\n                a = temp\n            }\n\
        \            return a\n        }\n\n        fun lcm(x: Long, y: Long): Long\
        \ = (x * y) / gcd(x, y)\n\n        val la = a.toLong()\n        val lb = b.toLong()\n\
        \        val lc = c.toLong()\n\n        val lab = lcm(la, lb)\n        val lbc\
        \ = lcm(lb, lc)\n        val lac = lcm(la, lc)\n        val labc = lcm(la, lbc)\n\
        \n        var low = 1L\n        var high = 2000000000L\n        var ans = high\n\
        \n        while (low <= high) {\n            val mid = low + (high - low) /\
        \ 2\n            val count = mid / la + mid / lb + mid / lc - mid / lab - mid\
        \ / lbc - mid / lac + mid / labc\n            if (count >= n) {\n          \
        \      ans = mid\n                high = mid - 1\n            } else {\n   \
        \             low = mid + 1\n            }\n        }\n        return ans.toInt()\n\
        \    }\n}"
      dart: "class Solution {\n  int nthUglyNumber(int n, int a, int b, int c) {\n \
        \   int gcd(int x, int y) {\n      while (y != 0) {\n        int temp = y;\n\
        \        y = x % y;\n        x = temp;\n      }\n      return x;\n    }\n\n\
        \    int lcm(int x, int y) => (x * y) ~/ gcd(x, y);\n\n    int la = a;\n   \
        \ int lb = b;\n    int lc = c;\n\n    int lab = lcm(la, lb);\n    int lbc =\
        \ lcm(lb, lc);\n    int lac = lcm(la, lc);\n    int labc = lcm(la, lbc);\n\n\
        \    int low = 1;\n    int high = 2000000000;\n    int ans = high;\n\n    while\
        \ (low <= high) {\n      int mid = low + (high - low) ~/ 2;\n      int count\
        \ = (mid ~/ la) + (mid ~/ lb) + (mid ~/ lc) - (mid ~/ lab) - (mid ~/ lbc) -\
        \ (mid ~/ lac) + (mid ~/ labc);\n      if (count >= n) {\n        ans = mid;\n\
        \        high = mid - 1;\n      } else {\n        low = mid + 1;\n      }\n\
        \    }\n    return ans;\n  }\n}"
      go: "func nthUglyNumber(n int, a int, b int, c int) int {\n    gcd := func(x,\
        \ y int64) int64 {\n        for y != 0 {\n            x, y = y, x % y\n    \
        \    }\n        return x\n    }\n\n    lcm := func(x, y int64) int64 {\n   \
        \     return (x * y) / gcd(x, y)\n    }\n\n    la, lb, lc := int64(a), int64(b),\
        \ int64(c)\n    lab := lcm(la, lb)\n    lbc := lcm(lb, lc)\n    lac := lcm(la,\
        \ lc)\n    labc := lcm(la, lbc)\n\n    var low int64 = 1\n    var high int64\
        \ = 2000000000\n    ans := high\n\n    for low <= high {\n        mid := low\
        \ + (high-low)/2\n        count := mid/la + mid/lb + mid/lc - mid/lab - mid/lbc\
        \ - mid/lac + mid/labc\n        if count >= int64(n) {\n            ans = mid\n\
        \            high = mid - 1\n        } else {\n            low = mid + 1\n \
        \       }\n    }\n    return int(ans)\n}"
      ruby: "# @param {Integer} n\n# @param {Integer} a\n# @param {Integer} b\n# @param\
        \ {Integer} c\n# @return {Integer}\ndef nth_ugly_number(n, a, b, c)\n    la,\
        \ lb, lc = a, b, c\n    lab = la.lcm(lb)\n    lbc = lb.lcm(lc)\n    lac = la.lcm(lc)\n\
        \    labc = la.lcm(lbc)\n\n    low = 1\n    high = 2000000000\n    ans = high\n\
        \n    while low <= high\n        mid = low + (high - low) / 2\n        count\
        \ = (mid / la) + (mid / lb) + (mid / lc) - (mid / lab) - (mid / lbc) - (mid\
        \ / lac) + (mid / labc)\n        if count >= n\n            ans = mid\n    \
        \        high = mid - 1\n        else\n            low = mid + 1\n        end\n\
        \    end\n    ans\nend"
      scala: "object Solution {\n    def nthUglyNumber(n: Int, a: Int, b: Int, c: Int):\
        \ Int = {\n        def gcd(x: Long, y: Long): Long = {\n            var a =\
        \ x\n            var b = y\n            while (b != 0L) {\n                val\
        \ temp = b\n                b = a % b\n                a = temp\n          \
        \  }\n            a\n        }\n\n        def lcm(x: Long, y: Long): Long =\
        \ (x * y) / gcd(x, y)\n\n        val la = a.toLong\n        val lb = b.toLong\n\
        \        val lc = c.toLong\n\n        val lab = lcm(la, lb)\n        val lbc\
        \ = lcm(lb, lc)\n        val lac = lcm(la, lc)\n        val labc = lcm(la, lbc)\n\
        \n        var low = 1L\n        var high = 2000000000L\n        var ans = high\n\
        \n        while (low <= high) {\n            val mid = low + (high - low) /\
        \ 2\n            val count = mid / la + mid / lb + mid / lc - mid / lab - mid\
        \ / lbc - mid / lac + mid / labc\n            if (count >= n) {\n          \
        \      ans = mid\n                high = mid - 1\n            } else {\n   \
        \             low = mid + 1\n            }\n        }\n        ans.toInt\n \
        \   }\n}"
      rust: "impl Solution {\n    pub fn nth_ugly_number(n: i32, a: i32, b: i32, c:\
        \ i32) -> i32 {\n        fn gcd(mut x: i64, mut y: i64) -> i64 {\n         \
        \   while y != 0 {\n                x %= y;\n                std::mem::swap(&mut\
        \ x, &mut y);\n            }\n            x\n        }\n\n        fn lcm(x:\
        \ i64, y: i64) -> i64 {\n            (x * y) / gcd(x, y)\n        }\n\n    \
        \    let n_i64 = n as i64;\n        let a_i64 = a as i64;\n        let b_i64\
        \ = b as i64;\n        let c_i64 = c as i64;\n\n        let lab = lcm(a_i64,\
        \ b_i64);\n        let lbc = lcm(b_i64, c_i64);\n        let lac = lcm(a_i64,\
        \ c_i64);\n        let labc = lcm(a_i64, lbc);\n\n        let mut low = 1i64;\n\
        \        let mut high = 2000000000i64;\n        let mut ans = 2000000000i64;\n\
        \n        while low <= high {\n            let mid = low + (high - low) / 2;\n\
        \            let count = mid / a_i64 + mid / b_i64 + mid / c_i64 - mid / lab\
        \ - mid / lbc - mid / lac + mid / labc;\n            if count >= n_i64 {\n \
        \               ans = mid;\n                high = mid - 1;\n            } else\
        \ {\n                low = mid + 1;\n            }\n        }\n        ans as\
        \ i32\n    }\n}"
      racket: "(define/contract (nth-ugly-number n a b c)\n  (-> exact-integer? exact-integer?\
        \ exact-integer? exact-integer? exact-integer?)\n  (let* ((lab (lcm a b))\n\
        \         (lbc (lcm b c))\n         (lac (lcm a c))\n         (labc (lcm a b\
        \ c)))\n    (let loop ((low 1) (high 2000000000) (ans 2000000000))\n      (if\
        \ (> low high)\n          ans\n          (let* ((mid (quotient (+ low high)\
        \ 2))\n                 (count (+ (quotient mid a)\n                       \
        \    (quotient mid b)\n                           (quotient mid c)\n       \
        \                    (- (quotient mid lab))\n                           (- (quotient\
        \ mid lbc))\n                           (- (quotient mid lac))\n           \
        \                (quotient mid labc))))\n            (if (>= count n)\n    \
        \            (loop low (- mid 1) mid)\n                (loop (+ mid 1) high\
        \ ans)))))))"
      erlang: "-spec nth_ugly_number(N :: integer(), A :: integer(), B :: integer(),\
        \ C :: integer()) -> integer().\nnth_ugly_number(N, A, B, C) ->\n  Gcd = fun\
        \ G(X, 0) -> X; G(X, Y) -> G(Y, X rem Y) end,\n  Lcm = fun(X, Y) -> (X * Y)\
        \ div Gcd(X, Y) end,\n  Lab = Lcm(A, B),\n  Lbc = Lcm(B, C),\n  Lac = Lcm(A,\
        \ C),\n  Labc = Lcm(A, Lbc),\n  BinarySearch = fun BS(Low, High, Ans) ->\n \
        \   if\n      Low > High -> Ans;\n      true ->\n        Mid = Low + (High -\
        \ Low) div 2,\n        Count = Mid div A + Mid div B + Mid div C - Mid div Lab\
        \ - Mid div Lbc - Mid div Lac + Mid div Labc,\n        if\n          Count >=\
        \ N -> BS(Low, Mid - 1, Mid);\n          true -> BS(Mid + 1, High, Ans)\n  \
        \      end\n    end\n  end,\n  BinarySearch(1, 2000000000, 2000000000)."
      elixir: "defmodule Solution do\n  @spec nth_ugly_number(n :: integer, a :: integer,\
        \ b :: integer, c :: integer) :: integer\n  def nth_ugly_number(n, a, b, c)\
        \ do\n    lab = div(a * b, Integer.gcd(a, b))\n    lbc = div(b * c, Integer.gcd(b,\
        \ c))\n    lac = div(a * c, Integer.gcd(a, c))\n    labc = div(a * lbc, Integer.gcd(a,\
        \ lbc))\n\n    search(1, 2_000_000_000, n, a, b, c, lab, lbc, lac, labc, 2_000_000_000)\n\
        \  end\n\n  defp search(low, high, n, a, b, c, lab, lbc, lac, labc, ans) when\
        \ low <= high do\n    mid = div(low + high, 2)\n    count = div(mid, a) + div(mid,\
        \ b) + div(mid, c) - div(mid, lab) - div(mid, lbc) - div(mid, lac) + div(mid,\
        \ labc)\n    if count >= n do\n      search(low, mid - 1, n, a, b, c, lab, lbc,\
        \ lac, labc, mid)\n    else\n      search(mid + 1, high, n, a, b, c, lab, lbc,\
        \ lac, labc, ans)\n    end\n  end\n\n  defp search(_low, _high, _n, _a, _b,\
        \ _c, _lab, _lbc, _lac, _labc, ans), do: ans\nend"
    approach: 'To find the $n$-th ugly number, we use binary search on the range $[1,
      2 \times 10^9]$. Since the number of integers divisible by $a$, $b$, or $c$ is
      non-decreasing as the value increases, binary search allows us to find the smallest
      integer $x$ for which the count of such divisors is at least $n$. This value $x$
      will be the $n$-th ugly number, because the count only increases at points that
      are multiples of $a$, $b$, or $c$.


      To calculate the count of multiples of $a$, $b$, or $c$ up to $x$, we apply the
      Principle of Inclusion-Exclusion. The total count is calculated as: $f(x) = \lfloor
      x/a \rfloor + \lfloor x/b \rfloor + \lfloor x/c \rfloor - \lfloor x/\text{lcm}(a,b)
      \rfloor - \lfloor x/\text{lcm}(b,c) \rfloor - \lfloor x/\text{lcm}(a,c) \rfloor
      + \lfloor x/\text{lcm}(a,b,c) \rfloor$. This formula ensures we do not overcount
      numbers divisible by more than one of the given integers. Given the constraint
      $a \times b \times c \le 10^{18}$, all LCM values are guaranteed to fit within
      a 64-bit integer.'
    time_complexity: O(\log R) where $R = 2 \times 10^9$ is the search range. The binary
      search takes $\log_2(R)$ iterations, and each iteration involves a constant number
      of arithmetic operations. The GCD calculations are performed once at the beginning
      in $O(\log(\min(a, b, c)))$ time.
    space_complexity: O(1) as the algorithm only requires a constant amount of extra
      space to store long integer variables for binary search bounds and least common
      multiples.
    elapsed_time: 207.41846561431885
    model: gemini-3-flash-preview
    generated_at: '2026-12-01 13:28:13 '
---

## Problem #1201: Ugly Number III

**Difficulty:** Medium

**Topics:** Math, Binary Search, Combinatorics, Number Theory, Least Common Multiple, Euclidean Algorithm, Greatest Common Divisor, Inclusion-Exclusion Principle

## Problem Description

<p>An <strong>ugly number</strong> is a positive integer that is divisible by <code>a</code>, <code>b</code>, or <code>c</code>.</p>

<p>Given four integers <code>n</code>, <code>a</code>, <code>b</code>, and <code>c</code>, return the <code>n<sup>th</sup></code> <strong>ugly number</strong>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> n = 3, a = 2, b = 3, c = 5
<strong>Output:</strong> 4
<strong>Explanation:</strong> The ugly numbers are 2, 3, 4, 5, 6, 8, 9, 10... The 3<sup>rd</sup> is 4.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> n = 4, a = 2, b = 3, c = 4
<strong>Output:</strong> 6
<strong>Explanation:</strong> The ugly numbers are 2, 3, 4, 6, 8, 9, 10, 12... The 4<sup>th</sup> is 6.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> n = 5, a = 2, b = 11, c = 13
<strong>Output:</strong> 10
<strong>Explanation:</strong> The ugly numbers are 2, 4, 6, 8, 10, 11, 12, 13... The 5<sup>th</sup> is 10.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= n, a, b, c &lt;= 10<sup>9</sup></code></li>
	<li><code>1 &lt;= a * b * c &lt;= 10<sup>18</sup></code></li>
	<li>It is guaranteed that the result will be in range <code>[1, 2 * 10<sup>9</sup>]</code>.</li>
</ul>


## Hints

1. Write a function f(k) to determine how many ugly numbers smaller than k. As f(k) is non-decreasing, try binary search.

2. Find all ugly numbers in [1, LCM(a, b, c)] (LCM is Least Common Multiple). Use inclusion-exclusion principle to expand the result.

## ✨ AI-Generated Solution (gemini-3-flash-preview)

### Approach

To find the $n$-th ugly number, we use binary search on the range $[1, 2 \times 10^9]$. Since the number of integers divisible by $a$, $b$, or $c$ is non-decreasing as the value increases, binary search allows us to find the smallest integer $x$ for which the count of such divisors is at least $n$. This value $x$ will be the $n$-th ugly number, because the count only increases at points that are multiples of $a$, $b$, or $c$.

To calculate the count of multiples of $a$, $b$, or $c$ up to $x$, we apply the Principle of Inclusion-Exclusion. The total count is calculated as: $f(x) = \lfloor x/a \rfloor + \lfloor x/b \rfloor + \lfloor x/c \rfloor - \lfloor x/\text{lcm}(a,b) \rfloor - \lfloor x/\text{lcm}(b,c) \rfloor - \lfloor x/\text{lcm}(a,c) \rfloor + \lfloor x/\text{lcm}(a,b,c) \rfloor$. This formula ensures we do not overcount numbers divisible by more than one of the given integers. Given the constraint $a \times b \times c \le 10^{18}$, all LCM values are guaranteed to fit within a 64-bit integer.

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
    typedef long long ll;
    ll gcd(ll a, ll b) {
        while (b) {
            a %= b;
            std::swap(a, b);
        }
        return a;
    }
    ll lcm(ll a, ll b) {
        return (a / gcd(a, b)) * b;
    }
public:
    int nthUglyNumber(int n, int a, int b, int c) {
        ll low = 1, high = 2000000000;
        ll la = a, lb = b, lc = c;
        ll lab = lcm(la, lb);
        ll lbc = lcm(lb, lc);
        ll lac = lcm(la, lc);
        ll labc = lcm(la, lbc);

        ll ans = high;
        while (low <= high) {
            ll mid = low + (high - low) / 2;
            ll count = mid / la + mid / lb + mid / lc - mid / lab - mid / lbc - mid / lac + mid / labc;
            if (count >= (ll)n) {
                ans = mid;
                high = mid - 1;
            } else {
                low = mid + 1;
            }
        }
        return (int)ans;
    }
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Solution {
    private long gcd(long a, long b) {
        while (b != 0) {
            a %= b;
            long temp = a;
            a = b;
            b = temp;
        }
        return a;
    }

    private long lcm(long a, long b) {
        return (a / gcd(a, b)) * b;
    }

    public int nthUglyNumber(int n, int a, int b, int c) {
        long la = a, lb = b, lc = c;
        long lab = lcm(la, lb);
        long lbc = lcm(lb, lc);
        long lac = lcm(la, lc);
        long labc = lcm(la, lbc);

        long low = 1, high = 2000000000;
        long ans = high;
        while (low <= high) {
            long mid = low + (high - low) / 2;
            long count = mid / la + mid / lb + mid / lc - mid / lab - mid / lbc - mid / lac + mid / labc;
            if (count >= (long) n) {
                ans = mid;
                high = mid - 1;
            } else {
                low = mid + 1;
            }
        }
        return (int) ans;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        """
        :type n: int
        :type a: int
        :type b: int
        :type c: int
        :rtype: int
        """
        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x

        def lcm(x, y):
            return (x * y) // gcd(x, y)

        lab = lcm(a, b)
        lbc = lcm(b, c)
        lac = lcm(a, c)
        labc = lcm(a, lbc)

        low = 1
        high = 2000000000
        ans = high

        while low <= high:
            mid = low + (high - low) // 2
            count = mid // a + mid // b + mid // c - mid // lab - mid // lbc - mid // lac + mid // labc
            if count >= n:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1
        return int(ans)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x

        def lcm(x, y):
            return (x * y) // gcd(x, y)

        lab = lcm(a, b)
        lbc = lcm(b, c)
        lac = lcm(a, c)
        labc = lcm(a, lbc)

        low = 1
        high = 2000000000
        ans = high

        while low <= high:
            mid = low + (high - low) // 2
            count = mid // a + mid // b + mid // c - mid // lab - mid // lbc - mid // lac + mid // labc
            if count >= n:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1
        return ans
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
long long gcd(long long a, long long b) {
    while (b) {
        long long temp = a % b;
        a = b;
        b = temp;
    }
    return a;
}

long long lcm(long long a, long long b) {
    return (a / gcd(a, b)) * b;
}

int nthUglyNumber(int n, int a, int b, int c) {
    long long la = a, lb = b, lc = c;
    long long lab = lcm(la, lb);
    long long lbc = lcm(lb, lc);
    long long lac = lcm(la, lc);
    long long labc = lcm(la, lbc);

    long long low = 1, high = 2000000000;
    long long ans = high;
    while (low <= high) {
        long long mid = low + (high - low) / 2;
        long long count = mid / la + mid / lb + mid / lc - mid / lab - mid / lbc - mid / lac + mid / labc;
        if (count >= (long long)n) {
            ans = mid;
            high = mid - 1;
        } else {
            low = mid + 1;
        }
    }
    return (int)ans;
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Solution {
    public int NthUglyNumber(int n, int a, int b, int c) {
        long gcd(long x, long y) {
            while (y != 0) {
                long temp = y;
                y = x % y;
                x = temp;
            }
            return x;
        }

        long lcm(long x, long y) {
            return (x * y) / gcd(x, y);
        }

        long la = (long)a;
        long lb = (long)b;
        long lc = (long)c;

        long lab = lcm(la, lb);
        long lbc = lcm(lb, lc);
        long lac = lcm(la, lc);
        long labc = lcm(la, lbc);

        long low = 1;
        long high = 2000000000;
        long ans = high;

        while (low <= high) {
            long mid = low + (high - low) / 2;
            long count = mid / la + mid / lb + mid / lc - mid / lab - mid / lbc - mid / lac + mid / labc;
            if (count >= (long)n) {
                ans = mid;
                high = mid - 1;
            } else {
                low = mid + 1;
            }
        }
        return (int)ans;
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
/**
 * @param {number} n
 * @param {number} a
 * @param {number} b
 * @param {number} c
 * @return {number}
 */
var nthUglyNumber = function(n, a, b, c) {
    const gcd = (x, y) => {
        x = BigInt(x);
        y = BigInt(y);
        while (y !== 0n) {
            let temp = y;
            y = x % y;
            x = temp;
        }
        return x;
    };

    const lcm = (x, y) => {
        x = BigInt(x);
        y = BigInt(y);
        return (x * y) / gcd(x, y);
    };

    const bn = BigInt(n);
    const ba = BigInt(a);
    const bb = BigInt(b);
    const bc = BigInt(c);

    const lab = lcm(ba, bb);
    const lbc = lcm(bb, bc);
    const lac = lcm(ba, bc);
    const labc = lcm(ba, lbc);

    let low = 1n;
    let high = 2000000000n;
    let ans = high;

    while (low <= high) {
        let mid = low + (high - low) / 2n;
        let count = mid / ba + mid / bb + mid / bc - mid / lab - mid / lbc - mid / lac + mid / labc;
        if (count >= bn) {
            ans = mid;
            high = mid - 1n;
        } else {
            low = mid + 1n;
        }
    }
    return Number(ans);
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
function nthUglyNumber(n: number, a: number, b: number, c: number): number {
    const gcd = (x: bigint, y: bigint): bigint => {
        while (y !== 0n) {
            let temp = y;
            y = x % y;
            x = temp;
        }
        return x;
    };

    const lcm = (x: bigint, y: bigint): bigint => {
        return (x * y) / gcd(x, y);
    };

    const bn = BigInt(n);
    const ba = BigInt(a);
    const bb = BigInt(b);
    const bc = BigInt(c);

    const lab = lcm(ba, bb);
    const lbc = lcm(bb, bc);
    const lac = lcm(ba, bc);
    const labc = lcm(ba, lbc);

    let low = 1n;
    let high = 2000000000n;
    let ans = high;

    while (low <= high) {
        let mid = low + (high - low) / 2n;
        let count = mid / ba + mid / bb + mid / bc - mid / lab - mid / lbc - mid / lac + mid / labc;
        if (count >= bn) {
            ans = mid;
            high = mid - 1n;
        } else {
            low = mid + 1n;
        }
    }
    return Number(ans);
};
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
class Solution {

    /**
     * @param Integer $n
     * @param Integer $a
     * @param Integer $b
     * @param Integer $c
     * @return Integer
     */
    function nthUglyNumber($n, $a, $b, $c) {
        $gcd = function($x, $y) {
            while ($y != 0) {
                $temp = $y;
                $y = $x % $y;
                $x = $temp;
            }
            return $x;
        };

        $lcm = function($x, $y) use ($gcd) {
            return intdiv($x * $y, $gcd($x, $y));
        };

        $lab = $lcm($a, $b);
        $lbc = $lcm($b, $c);
        $lac = $lcm($a, $c);
        $labc = $lcm($a, $lbc);

        $low = 1;
        $high = 2000000000;
        $ans = $high;

        while ($low <= $high) {
            $mid = $low + intdiv($high - $low, 2);
            $count = intdiv($mid, $a) + intdiv($mid, $b) + intdiv($mid, $c) 
                   - intdiv($mid, $lab) - intdiv($mid, $lbc) - intdiv($mid, $lac) 
                   + intdiv($mid, $labc);
            if ($count >= $n) {
                $ans = $mid;
                $high = $mid - 1;
            } else {
                $low = $mid + 1;
            }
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
    func nthUglyNumber(_ n: Int, _ a: Int, _ b: Int, _ c: Int) -> Int {
        func gcd(_ x: Int, _ y: Int) -> Int {
            var a = x
            var b = y
            while b != 0 {
                let temp = b
                b = a % b
                a = temp
            }
            return a
        }

        func lcm(_ x: Int, _ y: Int) -> Int {
            return (x * y) / gcd(x, y)
        }

        let lab = lcm(a, b)
        let lbc = lcm(b, c)
        let lac = lcm(a, c)
        let labc = lcm(a, lbc)

        var low = 1
        var high = 2000000000
        var ans = high

        while low <= high {
            let mid = low + (high - low) / 2
            let count = mid / a + mid / b + mid / c - mid / lab - mid / lbc - mid / lac + mid / labc
            if count >= n {
                ans = mid
                high = mid - 1
            } else {
                low = mid + 1
            }
        }
        return ans
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Solution {
    fun nthUglyNumber(n: Int, a: Int, b: Int, c: Int): Int {
        fun gcd(x: Long, y: Long): Long {
            var a = x
            var b = y
            while (b > 0L) {
                val temp = b
                b = a % b
                a = temp
            }
            return a
        }

        fun lcm(x: Long, y: Long): Long = (x * y) / gcd(x, y)

        val la = a.toLong()
        val lb = b.toLong()
        val lc = c.toLong()

        val lab = lcm(la, lb)
        val lbc = lcm(lb, lc)
        val lac = lcm(la, lc)
        val labc = lcm(la, lbc)

        var low = 1L
        var high = 2000000000L
        var ans = high

        while (low <= high) {
            val mid = low + (high - low) / 2
            val count = mid / la + mid / lb + mid / lc - mid / lab - mid / lbc - mid / lac + mid / labc
            if (count >= n) {
                ans = mid
                high = mid - 1
            } else {
                low = mid + 1
            }
        }
        return ans.toInt()
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Solution {
  int nthUglyNumber(int n, int a, int b, int c) {
    int gcd(int x, int y) {
      while (y != 0) {
        int temp = y;
        y = x % y;
        x = temp;
      }
      return x;
    }

    int lcm(int x, int y) => (x * y) ~/ gcd(x, y);

    int la = a;
    int lb = b;
    int lc = c;

    int lab = lcm(la, lb);
    int lbc = lcm(lb, lc);
    int lac = lcm(la, lc);
    int labc = lcm(la, lbc);

    int low = 1;
    int high = 2000000000;
    int ans = high;

    while (low <= high) {
      int mid = low + (high - low) ~/ 2;
      int count = (mid ~/ la) + (mid ~/ lb) + (mid ~/ lc) - (mid ~/ lab) - (mid ~/ lbc) - (mid ~/ lac) + (mid ~/ labc);
      if (count >= n) {
        ans = mid;
        high = mid - 1;
      } else {
        low = mid + 1;
      }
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
func nthUglyNumber(n int, a int, b int, c int) int {
    gcd := func(x, y int64) int64 {
        for y != 0 {
            x, y = y, x % y
        }
        return x
    }

    lcm := func(x, y int64) int64 {
        return (x * y) / gcd(x, y)
    }

    la, lb, lc := int64(a), int64(b), int64(c)
    lab := lcm(la, lb)
    lbc := lcm(lb, lc)
    lac := lcm(la, lc)
    labc := lcm(la, lbc)

    var low int64 = 1
    var high int64 = 2000000000
    ans := high

    for low <= high {
        mid := low + (high-low)/2
        count := mid/la + mid/lb + mid/lc - mid/lab - mid/lbc - mid/lac + mid/labc
        if count >= int64(n) {
            ans = mid
            high = mid - 1
        } else {
            low = mid + 1
        }
    }
    return int(ans)
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
# @param {Integer} n
# @param {Integer} a
# @param {Integer} b
# @param {Integer} c
# @return {Integer}
def nth_ugly_number(n, a, b, c)
    la, lb, lc = a, b, c
    lab = la.lcm(lb)
    lbc = lb.lcm(lc)
    lac = la.lcm(lc)
    labc = la.lcm(lbc)

    low = 1
    high = 2000000000
    ans = high

    while low <= high
        mid = low + (high - low) / 2
        count = (mid / la) + (mid / lb) + (mid / lc) - (mid / lab) - (mid / lbc) - (mid / lac) + (mid / labc)
        if count >= n
            ans = mid
            high = mid - 1
        else
            low = mid + 1
        end
    end
    ans
end
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
object Solution {
    def nthUglyNumber(n: Int, a: Int, b: Int, c: Int): Int = {
        def gcd(x: Long, y: Long): Long = {
            var a = x
            var b = y
            while (b != 0L) {
                val temp = b
                b = a % b
                a = temp
            }
            a
        }

        def lcm(x: Long, y: Long): Long = (x * y) / gcd(x, y)

        val la = a.toLong
        val lb = b.toLong
        val lc = c.toLong

        val lab = lcm(la, lb)
        val lbc = lcm(lb, lc)
        val lac = lcm(la, lc)
        val labc = lcm(la, lbc)

        var low = 1L
        var high = 2000000000L
        var ans = high

        while (low <= high) {
            val mid = low + (high - low) / 2
            val count = mid / la + mid / lb + mid / lc - mid / lab - mid / lbc - mid / lac + mid / labc
            if (count >= n) {
                ans = mid
                high = mid - 1
            } else {
                low = mid + 1
            }
        }
        ans.toInt
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
impl Solution {
    pub fn nth_ugly_number(n: i32, a: i32, b: i32, c: i32) -> i32 {
        fn gcd(mut x: i64, mut y: i64) -> i64 {
            while y != 0 {
                x %= y;
                std::mem::swap(&mut x, &mut y);
            }
            x
        }

        fn lcm(x: i64, y: i64) -> i64 {
            (x * y) / gcd(x, y)
        }

        let n_i64 = n as i64;
        let a_i64 = a as i64;
        let b_i64 = b as i64;
        let c_i64 = c as i64;

        let lab = lcm(a_i64, b_i64);
        let lbc = lcm(b_i64, c_i64);
        let lac = lcm(a_i64, c_i64);
        let labc = lcm(a_i64, lbc);

        let mut low = 1i64;
        let mut high = 2000000000i64;
        let mut ans = 2000000000i64;

        while low <= high {
            let mid = low + (high - low) / 2;
            let count = mid / a_i64 + mid / b_i64 + mid / c_i64 - mid / lab - mid / lbc - mid / lac + mid / labc;
            if count >= n_i64 {
                ans = mid;
                high = mid - 1;
            } else {
                low = mid + 1;
            }
        }
        ans as i32
    }
}
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define/contract (nth-ugly-number n a b c)
  (-> exact-integer? exact-integer? exact-integer? exact-integer? exact-integer?)
  (let* ((lab (lcm a b))
         (lbc (lcm b c))
         (lac (lcm a c))
         (labc (lcm a b c)))
    (let loop ((low 1) (high 2000000000) (ans 2000000000))
      (if (> low high)
          ans
          (let* ((mid (quotient (+ low high) 2))
                 (count (+ (quotient mid a)
                           (quotient mid b)
                           (quotient mid c)
                           (- (quotient mid lab))
                           (- (quotient mid lbc))
                           (- (quotient mid lac))
                           (quotient mid labc))))
            (if (>= count n)
                (loop low (- mid 1) mid)
                (loop (+ mid 1) high ans)))))))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec nth_ugly_number(N :: integer(), A :: integer(), B :: integer(), C :: integer()) -> integer().
nth_ugly_number(N, A, B, C) ->
  Gcd = fun G(X, 0) -> X; G(X, Y) -> G(Y, X rem Y) end,
  Lcm = fun(X, Y) -> (X * Y) div Gcd(X, Y) end,
  Lab = Lcm(A, B),
  Lbc = Lcm(B, C),
  Lac = Lcm(A, C),
  Labc = Lcm(A, Lbc),
  BinarySearch = fun BS(Low, High, Ans) ->
    if
      Low > High -> Ans;
      true ->
        Mid = Low + (High - Low) div 2,
        Count = Mid div A + Mid div B + Mid div C - Mid div Lab - Mid div Lbc - Mid div Lac + Mid div Labc,
        if
          Count >= N -> BS(Low, Mid - 1, Mid);
          true -> BS(Mid + 1, High, Ans)
        end
    end
  end,
  BinarySearch(1, 2000000000, 2000000000).
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Solution do
  @spec nth_ugly_number(n :: integer, a :: integer, b :: integer, c :: integer) :: integer
  def nth_ugly_number(n, a, b, c) do
    lab = div(a * b, Integer.gcd(a, b))
    lbc = div(b * c, Integer.gcd(b, c))
    lac = div(a * c, Integer.gcd(a, c))
    labc = div(a * lbc, Integer.gcd(a, lbc))

    search(1, 2_000_000_000, n, a, b, c, lab, lbc, lac, labc, 2_000_000_000)
  end

  defp search(low, high, n, a, b, c, lab, lbc, lac, labc, ans) when low <= high do
    mid = div(low + high, 2)
    count = div(mid, a) + div(mid, b) + div(mid, c) - div(mid, lab) - div(mid, lbc) - div(mid, lac) + div(mid, labc)
    if count >= n do
      search(low, mid - 1, n, a, b, c, lab, lbc, lac, labc, mid)
    else
      search(mid + 1, high, n, a, b, c, lab, lbc, lac, labc, ans)
    end
  end

  defp search(_low, _high, _n, _a, _b, _c, _lab, _lbc, _lac, _labc, ans), do: ans
end
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(\log R) where $R = 2 \times 10^9$ is the search range. The binary search takes $\log_2(R)$ iterations, and each iteration involves a constant number of arithmetic operations. The GCD calculations are performed once at the beginning in $O(\log(\min(a, b, c)))$ time.
- **Space Complexity:** O(1) as the algorithm only requires a constant amount of extra space to store long integer variables for binary search bounds and least common multiples.
