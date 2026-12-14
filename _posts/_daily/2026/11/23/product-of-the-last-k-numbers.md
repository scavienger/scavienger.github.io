---
layout: post
title: "Product of the Last K Numbers"
date: 2026-11-23 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["Array", "Math", "Design", "Data Stream", "Prefix Sum"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/product-of-the-last-k-numbers/
ai_solutions:
  - solutions:
      cpp: "class ProductOfNumbers {\nprivate:\n    vector<int> prefix;\npublic:\n \
        \   ProductOfNumbers() {\n        prefix = {1};\n    }\n\n    void add(int num)\
        \ {\n        if (num == 0) {\n            prefix = {1};\n        } else {\n\
        \            prefix.push_back(prefix.back() * num);\n        }\n    }\n\n  \
        \  int getProduct(int k) {\n        if (k >= prefix.size()) {\n            return\
        \ 0;\n        }\n        return prefix.back() / prefix[prefix.size() - 1 - k];\n\
        \    }\n};\n\n/**\n * Your ProductOfNumbers object will be instantiated and\
        \ called as such:\n * ProductOfNumbers* obj = new ProductOfNumbers();\n * obj->add(num);\n\
        \ * int param_2 = obj->getProduct(k);\n */"
      java: "class ProductOfNumbers {\n    private List<Integer> prefix;\n\n    public\
        \ ProductOfNumbers() {\n        prefix = new ArrayList<>();\n        prefix.add(1);\n\
        \    }\n\n    public void add(int num) {\n        if (num == 0) {\n        \
        \    prefix = new ArrayList<>();\n            prefix.add(1);\n        } else\
        \ {\n            prefix.add(prefix.get(prefix.size() - 1) * num);\n        }\n\
        \    }\n\n    public int getProduct(int k) {\n        int n = prefix.size();\n\
        \        if (k >= n) {\n            return 0;\n        }\n        return prefix.get(n\
        \ - 1) / prefix.get(n - 1 - k);\n    }\n}\n\n/**\n * Your ProductOfNumbers object\
        \ will be instantiated and called as such:\n * ProductOfNumbers obj = new ProductOfNumbers();\n\
        \ * obj.add(num);\n * int param_2 = obj.getProduct(k);\n */"
      python: "class ProductOfNumbers(object):\n\n    def __init__(self):\n        self.prefix\
        \ = [1]\n\n    def add(self, num):\n        \"\"\"\n        :type num: int\n\
        \        :rtype: None\n        \"\"\"\n        if num == 0:\n            self.prefix\
        \ = [1]\n        else:\n            self.prefix.append(self.prefix[-1] * num)\n\
        \n    def getProduct(self, k):\n        \"\"\"\n        :type k: int\n     \
        \   :rtype: int\n        \"\"\"\n        if k >= len(self.prefix):\n       \
        \     return 0\n        return self.prefix[-1] // self.prefix[-1 - k]\n\n\n\
        # Your ProductOfNumbers object will be instantiated and called as such:\n# obj\
        \ = ProductOfNumbers()\n# obj.add(num)\n# param_2 = obj.getProduct(k)"
      python3: "class ProductOfNumbers:\n\n    def __init__(self):\n        self.prefix\
        \ = [1]\n\n    def add(self, num: int) -> None:\n        if num == 0:\n    \
        \        self.prefix = [1]\n        else:\n            self.prefix.append(self.prefix[-1]\
        \ * num)\n\n    def getProduct(self, k: int) -> int:\n        if k >= len(self.prefix):\n\
        \            return 0\n        return self.prefix[-1] // self.prefix[-1 - k]\n\
        \n\n# Your ProductOfNumbers object will be instantiated and called as such:\n\
        # obj = ProductOfNumbers()\n# obj.add(num)\n# param_2 = obj.getProduct(k)"
      c: "#include <stdlib.h>\n\ntypedef struct {\n    int* prefix;\n    int size;\n\
        \    int capacity;\n} ProductOfNumbers;\n\n\nProductOfNumbers* productOfNumbersCreate()\
        \ {\n    ProductOfNumbers* obj = (ProductOfNumbers*)malloc(sizeof(ProductOfNumbers));\n\
        \    obj->capacity = 40005;\n    obj->prefix = (int*)malloc(sizeof(int) * obj->capacity);\n\
        \    obj->prefix[0] = 1;\n    obj->size = 1;\n    return obj;\n}\n\nvoid productOfNumbersAdd(ProductOfNumbers*\
        \ obj, int num) {\n    if (num == 0) {\n        obj->size = 1;\n        obj->prefix[0]\
        \ = 1;\n    } else {\n        if (obj->size == obj->capacity) {\n          \
        \  obj->capacity *= 2;\n            obj->prefix = (int*)realloc(obj->prefix,\
        \ sizeof(int) * obj->capacity);\n        }\n        obj->prefix[obj->size] =\
        \ obj->prefix[obj->size - 1] * num;\n        obj->size++;\n    }\n}\n\nint productOfNumbersGetProduct(ProductOfNumbers*\
        \ obj, int k) {\n    if (k >= obj->size) {\n        return 0;\n    }\n    return\
        \ obj->prefix[obj->size - 1] / obj->prefix[obj->size - 1 - k];\n}\n\nvoid productOfNumbersFree(ProductOfNumbers*\
        \ obj) {\n    free(obj->prefix);\n    free(obj);\n}\n\n/**\n * Your ProductOfNumbers\
        \ struct will be instantiated and called as such:\n * ProductOfNumbers* obj\
        \ = productOfNumbersCreate();\n * productOfNumbersAdd(obj, num);\n\n * int param_2\
        \ = productOfNumbersGetProduct(obj, k);\n\n * productOfNumbersFree(obj);\n*/"
      csharp: "using System.Collections.Generic;\n\npublic class ProductOfNumbers {\n\
        \    private List<int> prefix;\n\n    public ProductOfNumbers() {\n        prefix\
        \ = new List<int> { 1 };\n    }\n\n    public void Add(int num) {\n        if\
        \ (num == 0) {\n            prefix = new List<int> { 1 };\n        } else {\n\
        \            prefix.Add(prefix[prefix.Count - 1] * num);\n        }\n    }\n\
        \n    public int GetProduct(int k) {\n        if (k >= prefix.Count) {\n   \
        \         return 0;\n        }\n        return prefix[prefix.Count - 1] / prefix[prefix.Count\
        \ - 1 - k];\n    }\n}\n\n/**\n * Your ProductOfNumbers object will be instantiated\
        \ and called as such:\n * ProductOfNumbers obj = new ProductOfNumbers();\n *\
        \ obj.Add(num);\n * int param_2 = obj.GetProduct(k);\n */"
      javascript: "var ProductOfNumbers = function() {\n    this.prefix = [1];\n};\n\
        \n/** \n * @param {number} num\n * @return {void}\n */\nProductOfNumbers.prototype.add\
        \ = function(num) {\n    if (num === 0) {\n        this.prefix = [1];\n    }\
        \ else {\n        this.prefix.push(this.prefix[this.prefix.length - 1] * num);\n\
        \    }\n};\n\n/** \n * @param {number} k\n * @return {number}\n */\nProductOfNumbers.prototype.getProduct\
        \ = function(k) {\n    if (k >= this.prefix.length) {\n        return 0;\n \
        \   }\n    return this.prefix[this.prefix.length - 1] / this.prefix[this.prefix.length\
        \ - 1 - k];\n};\n\n/** \n * Your ProductOfNumbers object will be instantiated\
        \ and called as such:\n * var obj = new ProductOfNumbers()\n * obj.add(num)\n\
        \ * var param_2 = obj.getProduct(k)\n */"
      typescript: "class ProductOfNumbers {\n    private prefix: number[];\n\n    constructor()\
        \ {\n        this.prefix = [1];\n    }\n\n    add(num: number): void {\n   \
        \     if (num === 0) {\n            this.prefix = [1];\n        } else {\n \
        \           this.prefix.push(this.prefix[this.prefix.length - 1] * num);\n \
        \       }\n    }\n\n    getProduct(k: number): number {\n        if (k >= this.prefix.length)\
        \ {\n            return 0;\n        }\n        return this.prefix[this.prefix.length\
        \ - 1] / this.prefix[this.prefix.length - 1 - k];\n    }\n}\n\n/**\n * Your\
        \ ProductOfNumbers object will be instantiated and called as such:\n * var obj\
        \ = new ProductOfNumbers()\n * obj.add(num)\n * var param_2 = obj.getProduct(k)\n\
        \ */"
      php: "class ProductOfNumbers {\n    private $prefix;\n\n    /**\n     */\n   \
        \ function __construct() {\n        $this->prefix = [1];\n    }\n\n    /**\n\
        \     * @param Integer $num\n     * @return NULL\n     */\n    function add($num)\
        \ {\n        if ($num === 0) {\n            $this->prefix = [1];\n        }\
        \ else {\n            $this->prefix[] = $this->prefix[count($this->prefix) -\
        \ 1] * $num;\n        }\n    }\n\n    /**\n     * @param Integer $k\n     *\
        \ @return Integer\n     */\n    function getProduct($k) {\n        $n = count($this->prefix);\n\
        \        if ($k >= $n) {\n            return 0;\n        }\n        return intdiv($this->prefix[$n\
        \ - 1], $this->prefix[$n - 1 - $k]);\n    }\n}\n\n/**\n * Your ProductOfNumbers\
        \ object will be instantiated and called as such:\n * $obj = ProductOfNumbers();\n\
        \ * $obj->add($num);\n * $ret_2 = $obj->getProduct($k);\n */"
      swift: "class ProductOfNumbers {\n    private var prefix: [Int]\n\n    init()\
        \ {\n        self.prefix = [1]\n    }\n\n    func add(_ num: Int) {\n      \
        \  if num == 0 {\n            self.prefix = [1]\n        } else {\n        \
        \    self.prefix.append(self.prefix[self.prefix.count - 1] * num)\n        }\n\
        \    }\n\n    func getProduct(_ k: Int) -> Int {\n        if k >= self.prefix.count\
        \ {\n            return 0\n        }\n        return self.prefix[self.prefix.count\
        \ - 1] / self.prefix[self.prefix.count - 1 - k]\n    }\n}\n\n/**\n * Your ProductOfNumbers\
        \ object will be instantiated and called as such:\n * let obj = ProductOfNumbers()\n\
        \ * obj.add(num)\n * let ret_2: Int = obj.getProduct(k)\n */"
      kotlin: "class ProductOfNumbers() {\n\n    private val prefix = ArrayList<Int>().apply\
        \ { add(1) }\n\n    fun add(num: Int) {\n        if (num == 0) {\n         \
        \   prefix.clear()\n            prefix.add(1)\n        } else {\n          \
        \  prefix.add(prefix[prefix.size - 1] * num)\n        }\n    }\n\n    fun getProduct(k:\
        \ Int): Int {\n        if (k >= prefix.size) {\n            return 0\n     \
        \   }\n        return prefix[prefix.size - 1] / prefix[prefix.size - 1 - k]\n\
        \    }\n\n}\n\n/**\n * Your ProductOfNumbers object will be instantiated and\
        \ called as such:\n * var obj = ProductOfNumbers()\n * obj.add(num)\n * var\
        \ param_2 = obj.getProduct(k)\n */"
      dart: "class ProductOfNumbers {\n  List<int> _prefix = [1];\n\n  ProductOfNumbers()\
        \ {\n    _prefix = [1];\n  }\n\n  void add(int num) {\n    if (num == 0) {\n\
        \      _prefix = [1];\n    } else {\n      _prefix.add(_prefix.last * num);\n\
        \    }\n  }\n\n  int getProduct(int k) {\n    if (k >= _prefix.length) {\n \
        \     return 0;\n    }\n    return _prefix.last ~/ _prefix[_prefix.length -\
        \ 1 - k];\n  }\n}\n\n/**\n * Your ProductOfNumbers object will be instantiated\
        \ and called as such:\n * ProductOfNumbers obj = ProductOfNumbers();\n * obj.add(num);\n\
        \ * int param2 = obj.getProduct(k);\n */"
      go: "type ProductOfNumbers struct {\n    prefix []int\n}\n\n\nfunc Constructor()\
        \ ProductOfNumbers {\n    return ProductOfNumbers{\n        prefix: []int{1},\n\
        \    }\n}\n\n\nfunc (this *ProductOfNumbers) Add(num int)  {\n    if num ==\
        \ 0 {\n        this.prefix = []int{1}\n    } else {\n        this.prefix = append(this.prefix,\
        \ this.prefix[len(this.prefix)-1]*num)\n    }\n}\n\n\nfunc (this *ProductOfNumbers)\
        \ GetProduct(k int) int {\n    if k >= len(this.prefix) {\n        return 0\n\
        \    }\n    n := len(this.prefix)\n    return this.prefix[n-1] / this.prefix[n-1-k]\n\
        }\n\n\n/**\n * Your ProductOfNumbers object will be instantiated and called\
        \ as such:\n * obj := Constructor();\n * obj.Add(num);\n * param_2 := obj.GetProduct(k);\n\
        \ */"
      ruby: "class ProductOfNumbers\n    def initialize()\n        @prefix = [1]\n \
        \   end\n\n\n=begin\n    :type num: Integer\n    :rtype: Void\n=end\n    def\
        \ add(num)\n        if num == 0\n            @prefix = [1]\n        else\n \
        \           @prefix << (@prefix[-1] * num)\n        end\n    end\n\n\n=begin\n\
        \    :type k: Integer\n    :rtype: Integer\n=end\n    def get_product(k)\n \
        \       return 0 if k >= @prefix.length\n        @prefix[-1] / @prefix[-1 -\
        \ k]\n    end\n\n\nend\n\n# Your ProductOfNumbers object will be instantiated\
        \ and called as such:\n# obj = ProductOfNumbers.new()\n# obj.add(num)\n# param_2\
        \ = obj.get_product(k)"
      scala: "import scala.collection.mutable.ArrayBuffer\n\nclass ProductOfNumbers()\
        \ {\n\n    private val prefix = ArrayBuffer[Int](1)\n\n    def add(num: Int):\
        \ Unit = {\n        if (num == 0) {\n            prefix.clear()\n          \
        \  prefix.append(1)\n        } else {\n            prefix.append(prefix.last\
        \ * num)\n        }\n    }\n\n    def getProduct(k: Int): Int = {\n        if\
        \ (k >= prefix.length) {\n            0\n        } else {\n            prefix.last\
        \ / prefix(prefix.length - 1 - k)\n        }\n    }\n\n}\n\n/**\n * Your ProductOfNumbers\
        \ object will be instantiated and called as such:\n * val obj = new ProductOfNumbers()\n\
        \ * obj.add(num)\n * val param_2 = obj.getProduct(k)\n */"
      rust: "struct ProductOfNumbers {\n    prefix: Vec<i32>,\n}\n\n\n/** \n * `&self`\
        \ means the method takes an immutable reference.\n * If you need a mutable reference,\
        \ change it to `&mut self` instead.\n */\nimpl ProductOfNumbers {\n\n    fn\
        \ new() -> Self {\n        ProductOfNumbers {\n            prefix: vec![1],\n\
        \        }\n    }\n\n    fn add(&mut self, num: i32) {\n        if num == 0\
        \ {\n            self.prefix.clear();\n            self.prefix.push(1);\n  \
        \      } else {\n            let last = *self.prefix.last().unwrap();\n    \
        \        self.prefix.push(last * num);\n        }\n    }\n\n    fn get_product(&self,\
        \ k: i32) -> i32 {\n        let k = k as usize;\n        let n = self.prefix.len();\n\
        \        if k >= n {\n            0\n        } else {\n            self.prefix[n\
        \ - 1] / self.prefix[n - 1 - k]\n        }\n    }\n}\n\n/**\n * Your ProductOfNumbers\
        \ object will be instantiated and called as such:\n * let obj = ProductOfNumbers::new();\n\
        \ * obj.add(num);\n * let ret_2: i32 = obj.get_product(k);\n */"
      racket: "(require data/gvector)\n\n(define product-of-numbers%\n  (class object%\n\
        \    (super-new)\n\n    (init-field)\n\n    (define prefix (gvector 1))\n\n\
        \    ; add : exact-integer? -> void?\n    (define/public (add num)\n      (if\
        \ (= num 0)\n          (set! prefix (gvector 1))\n          (let ([last-val\
        \ (gvector-ref prefix (- (gvector-count prefix) 1))])\n            (gvector-add!\
        \ prefix (* last-val num)))))\n    ; get-product : exact-integer? -> exact-integer?\n\
        \    (define/public (get-product k)\n      (let ([len (gvector-count prefix)])\n\
        \        (if (>= k len)\n            0\n            (quotient (gvector-ref prefix\
        \ (- len 1))\n                      (gvector-ref prefix (- len 1 k))))))))\n\
        \n;; Your product-of-numbers% object will be instantiated and called as such:\n\
        ;; (define obj (new product-of-numbers%))\n;; (send obj add num)\n;; (define\
        \ param_2 (send obj get-product k))"
      erlang: "-spec product_of_numbers_init_() -> any().\nproduct_of_numbers_init_()\
        \ ->\n  put(pon_epoch, 0),\n  put(pon_size, 1),\n  put({pon_prefix, 0, 0}, 1),\n\
        \  ok.\n\n-spec product_of_numbers_add(Num :: integer()) -> any().\nproduct_of_numbers_add(Num)\
        \ ->\n  Epoch = get(pon_epoch),\n  if\n    Num =:= 0 ->\n      NewEpoch = Epoch\
        \ + 1,\n      put(pon_epoch, NewEpoch),\n      put(pon_size, 1),\n      put({pon_prefix,\
        \ NewEpoch, 0}, 1),\n      ok;\n    true ->\n      Size = get(pon_size),\n \
        \     Last = get({pon_prefix, Epoch, Size - 1}),\n      put({pon_prefix, Epoch,\
        \ Size}, Last * Num),\n      put(pon_size, Size + 1),\n      ok\n  end.\n\n\
        -spec product_of_numbers_get_product(K :: integer()) -> integer().\nproduct_of_numbers_get_product(K)\
        \ ->\n  Size = get(pon_size),\n  if\n    K >= Size ->\n      0;\n    true ->\n\
        \      Epoch = get(pon_epoch),\n      Last = get({pon_prefix, Epoch, Size -\
        \ 1}),\n      Prev = get({pon_prefix, Epoch, Size - 1 - K}),\n      Last div\
        \ Prev\n  end.\n\n\n%% Your functions will be called as such:\n%% product_of_numbers_init_(),\n\
        %% product_of_numbers_add(Num),\n%% Param_2 = product_of_numbers_get_product(K),\n\
        \n%% product_of_numbers_init_ will be called before every test case, in which\
        \ you can do some necessary initializations."
      elixir: "defmodule ProductOfNumbers do\n  @spec init_() :: any\n  def init_()\
        \ do\n    Process.put(:pon_state, {1, %{0 => 1}})\n    :ok\n  end\n\n  @spec\
        \ add(num :: integer) :: any\n  def add(num) do\n    if num == 0 do\n      Process.put(:pon_state,\
        \ {1, %{0 => 1}})\n    else\n      {size, map} = Process.get(:pon_state)\n \
        \     last = Map.fetch!(map, size - 1)\n      Process.put(:pon_state, {size\
        \ + 1, Map.put(map, size, last * num)})\n    end\n    :ok\n  end\n\n  @spec\
        \ get_product(k :: integer) :: integer\n  def get_product(k) do\n    {size,\
        \ map} = Process.get(:pon_state)\n    if k >= size do\n      0\n    else\n \
        \     div(Map.fetch!(map, size - 1), Map.fetch!(map, size - 1 - k))\n    end\n\
        \  end\nend\n\n# Your functions will be called as such:\n# ProductOfNumbers.init_()\n\
        # ProductOfNumbers.add(num)\n# param_2 = ProductOfNumbers.get_product(k)\n\n\
        # ProductOfNumbers.init_ will be called before every test case, in which you\
        \ can do some necessary initializations."
    approach: 'We maintain a prefix product array initialized with a single element
      1, representing the empty product before any numbers are added. When a positive
      integer is appended to the stream, we multiply it by the last element in our prefix
      product array and append the result. This allows us to compute the product of
      any contiguous subarray of recent non-zero numbers in constant time by dividing
      the last prefix product by the prefix product k steps prior.


      Zeros require special handling because multiplying by zero permanently zeroes
      out all subsequent prefix products and prohibits division. Whenever a 0 is added
      to the stream, we simply reset the prefix product array back to containing just
      `[1]`. Consequently, the current length of the prefix product array minus one
      equals the number of elements added since the last zero. When `getProduct(k)`
      is called, if k is greater than or equal to the size of the prefix product array,
      it means at least one zero lies within the last k elements, so we immediately
      return 0; otherwise, we return `prefix.back() / prefix[prefix.size() - 1 - k]`.'
    time_complexity: O(1) per call for both add and getProduct. Appending an element
      to a dynamic array or resetting its logical size to 1 takes amortized O(1) time,
      and computing the ratio of two array elements by index takes O(1) time.
    space_complexity: O(N) where N is the maximum number of calls to add (up to 40,000).
      In the worst case where no zeros are added, the prefix product array stores N
      + 1 integers.
    elapsed_time: 95.96382164955139
    model: gemini-4-carbon-low
    generated_at: 2026-12-14 08:19:28 UTC
---

## Problem #1352: Product of the Last K Numbers

**Difficulty:** Medium

**Topics:** Array, Math, Design, Data Stream, Prefix Sum

## Problem Description

<p>Design an algorithm that accepts a stream of integers and retrieves the product of the last <code>k</code> integers of the stream.</p>

<p>Implement the <code>ProductOfNumbers</code> class:</p>

<ul>
	<li><code>ProductOfNumbers()</code> Initializes the object with an empty stream.</li>
	<li><code>void add(int num)</code> Appends the integer <code>num</code> to the stream.</li>
	<li><code>int getProduct(int k)</code> Returns the product of the last <code>k</code> numbers in the current list. You can assume that always the current list has at least <code>k</code> numbers.</li>
</ul>

<p>The test cases are generated so that, at any time, the product of any contiguous sequence of numbers will fit into a single 32-bit integer without overflowing.</p>

<p>&nbsp;</p>
<p><strong class="example">Example:</strong></p>

<pre>
<strong>Input</strong>
[&quot;ProductOfNumbers&quot;,&quot;add&quot;,&quot;add&quot;,&quot;add&quot;,&quot;add&quot;,&quot;add&quot;,&quot;getProduct&quot;,&quot;getProduct&quot;,&quot;getProduct&quot;,&quot;add&quot;,&quot;getProduct&quot;]
[[],[3],[0],[2],[5],[4],[2],[3],[4],[8],[2]]

<strong>Output</strong>
[null,null,null,null,null,null,20,40,0,null,32]

<strong>Explanation</strong>
ProductOfNumbers productOfNumbers = new ProductOfNumbers();
productOfNumbers.add(3);        // [3]
productOfNumbers.add(0);        // [3,0]
productOfNumbers.add(2);        // [3,0,2]
productOfNumbers.add(5);        // [3,0,2,5]
productOfNumbers.add(4);        // [3,0,2,5,4]
productOfNumbers.getProduct(2); // return 20. The product of the last 2 numbers is 5 * 4 = 20
productOfNumbers.getProduct(3); // return 40. The product of the last 3 numbers is 2 * 5 * 4 = 40
productOfNumbers.getProduct(4); // return 0. The product of the last 4 numbers is 0 * 2 * 5 * 4 = 0
productOfNumbers.add(8);        // [3,0,2,5,4,8]
productOfNumbers.getProduct(2); // return 32. The product of the last 2 numbers is 4 * 8 = 32 
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>0 &lt;= num &lt;= 100</code></li>
	<li><code>1 &lt;= k &lt;= 4 * 10<sup>4</sup></code></li>
	<li>At most <code>4 * 10<sup>4</sup></code> calls will be made to <code>add</code> and <code>getProduct</code>.</li>
	<li>The product of the stream at any point in time will fit in a <strong>32-bit</strong> integer.</li>
</ul>

<p>&nbsp;</p>
<strong>Follow-up: </strong>Can you implement <strong>both</strong> <code>GetProduct</code> and <code>Add</code> to work in <code>O(1)</code> time complexity instead of <code>O(k)</code> time complexity?

## Hints

1. Keep all prefix products of numbers in an array, then calculate the product of last K elements in O(1) complexity.

2. When a zero number is added, clean the array of prefix products.

## ✨ AI-Generated Solution (gemini-4-carbon-low)

### Approach

We maintain a prefix product array initialized with a single element 1, representing the empty product before any numbers are added. When a positive integer is appended to the stream, we multiply it by the last element in our prefix product array and append the result. This allows us to compute the product of any contiguous subarray of recent non-zero numbers in constant time by dividing the last prefix product by the prefix product k steps prior.

Zeros require special handling because multiplying by zero permanently zeroes out all subsequent prefix products and prohibits division. Whenever a 0 is added to the stream, we simply reset the prefix product array back to containing just `[1]`. Consequently, the current length of the prefix product array minus one equals the number of elements added since the last zero. When `getProduct(k)` is called, if k is greater than or equal to the size of the prefix product array, it means at least one zero lies within the last k elements, so we immediately return 0; otherwise, we return `prefix.back() / prefix[prefix.size() - 1 - k]`.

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
class ProductOfNumbers {
private:
    vector<int> prefix;
public:
    ProductOfNumbers() {
        prefix = {1};
    }

    void add(int num) {
        if (num == 0) {
            prefix = {1};
        } else {
            prefix.push_back(prefix.back() * num);
        }
    }

    int getProduct(int k) {
        if (k >= prefix.size()) {
            return 0;
        }
        return prefix.back() / prefix[prefix.size() - 1 - k];
    }
};

/**
 * Your ProductOfNumbers object will be instantiated and called as such:
 * ProductOfNumbers* obj = new ProductOfNumbers();
 * obj->add(num);
 * int param_2 = obj->getProduct(k);
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class ProductOfNumbers {
    private List<Integer> prefix;

    public ProductOfNumbers() {
        prefix = new ArrayList<>();
        prefix.add(1);
    }

    public void add(int num) {
        if (num == 0) {
            prefix = new ArrayList<>();
            prefix.add(1);
        } else {
            prefix.add(prefix.get(prefix.size() - 1) * num);
        }
    }

    public int getProduct(int k) {
        int n = prefix.size();
        if (k >= n) {
            return 0;
        }
        return prefix.get(n - 1) / prefix.get(n - 1 - k);
    }
}

/**
 * Your ProductOfNumbers object will be instantiated and called as such:
 * ProductOfNumbers obj = new ProductOfNumbers();
 * obj.add(num);
 * int param_2 = obj.getProduct(k);
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class ProductOfNumbers(object):

    def __init__(self):
        self.prefix = [1]

    def add(self, num):
        """
        :type num: int
        :rtype: None
        """
        if num == 0:
            self.prefix = [1]
        else:
            self.prefix.append(self.prefix[-1] * num)

    def getProduct(self, k):
        """
        :type k: int
        :rtype: int
        """
        if k >= len(self.prefix):
            return 0
        return self.prefix[-1] // self.prefix[-1 - k]


# Your ProductOfNumbers object will be instantiated and called as such:
# obj = ProductOfNumbers()
# obj.add(num)
# param_2 = obj.getProduct(k)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class ProductOfNumbers:

    def __init__(self):
        self.prefix = [1]

    def add(self, num: int) -> None:
        if num == 0:
            self.prefix = [1]
        else:
            self.prefix.append(self.prefix[-1] * num)

    def getProduct(self, k: int) -> int:
        if k >= len(self.prefix):
            return 0
        return self.prefix[-1] // self.prefix[-1 - k]


# Your ProductOfNumbers object will be instantiated and called as such:
# obj = ProductOfNumbers()
# obj.add(num)
# param_2 = obj.getProduct(k)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
#include <stdlib.h>

typedef struct {
    int* prefix;
    int size;
    int capacity;
} ProductOfNumbers;


ProductOfNumbers* productOfNumbersCreate() {
    ProductOfNumbers* obj = (ProductOfNumbers*)malloc(sizeof(ProductOfNumbers));
    obj->capacity = 40005;
    obj->prefix = (int*)malloc(sizeof(int) * obj->capacity);
    obj->prefix[0] = 1;
    obj->size = 1;
    return obj;
}

void productOfNumbersAdd(ProductOfNumbers* obj, int num) {
    if (num == 0) {
        obj->size = 1;
        obj->prefix[0] = 1;
    } else {
        if (obj->size == obj->capacity) {
            obj->capacity *= 2;
            obj->prefix = (int*)realloc(obj->prefix, sizeof(int) * obj->capacity);
        }
        obj->prefix[obj->size] = obj->prefix[obj->size - 1] * num;
        obj->size++;
    }
}

int productOfNumbersGetProduct(ProductOfNumbers* obj, int k) {
    if (k >= obj->size) {
        return 0;
    }
    return obj->prefix[obj->size - 1] / obj->prefix[obj->size - 1 - k];
}

void productOfNumbersFree(ProductOfNumbers* obj) {
    free(obj->prefix);
    free(obj);
}

/**
 * Your ProductOfNumbers struct will be instantiated and called as such:
 * ProductOfNumbers* obj = productOfNumbersCreate();
 * productOfNumbersAdd(obj, num);

 * int param_2 = productOfNumbersGetProduct(obj, k);

 * productOfNumbersFree(obj);
*/
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
using System.Collections.Generic;

public class ProductOfNumbers {
    private List<int> prefix;

    public ProductOfNumbers() {
        prefix = new List<int> { 1 };
    }

    public void Add(int num) {
        if (num == 0) {
            prefix = new List<int> { 1 };
        } else {
            prefix.Add(prefix[prefix.Count - 1] * num);
        }
    }

    public int GetProduct(int k) {
        if (k >= prefix.Count) {
            return 0;
        }
        return prefix[prefix.Count - 1] / prefix[prefix.Count - 1 - k];
    }
}

/**
 * Your ProductOfNumbers object will be instantiated and called as such:
 * ProductOfNumbers obj = new ProductOfNumbers();
 * obj.Add(num);
 * int param_2 = obj.GetProduct(k);
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
var ProductOfNumbers = function() {
    this.prefix = [1];
};

/** 
 * @param {number} num
 * @return {void}
 */
ProductOfNumbers.prototype.add = function(num) {
    if (num === 0) {
        this.prefix = [1];
    } else {
        this.prefix.push(this.prefix[this.prefix.length - 1] * num);
    }
};

/** 
 * @param {number} k
 * @return {number}
 */
ProductOfNumbers.prototype.getProduct = function(k) {
    if (k >= this.prefix.length) {
        return 0;
    }
    return this.prefix[this.prefix.length - 1] / this.prefix[this.prefix.length - 1 - k];
};

/** 
 * Your ProductOfNumbers object will be instantiated and called as such:
 * var obj = new ProductOfNumbers()
 * obj.add(num)
 * var param_2 = obj.getProduct(k)
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
class ProductOfNumbers {
    private prefix: number[];

    constructor() {
        this.prefix = [1];
    }

    add(num: number): void {
        if (num === 0) {
            this.prefix = [1];
        } else {
            this.prefix.push(this.prefix[this.prefix.length - 1] * num);
        }
    }

    getProduct(k: number): number {
        if (k >= this.prefix.length) {
            return 0;
        }
        return this.prefix[this.prefix.length - 1] / this.prefix[this.prefix.length - 1 - k];
    }
}

/**
 * Your ProductOfNumbers object will be instantiated and called as such:
 * var obj = new ProductOfNumbers()
 * obj.add(num)
 * var param_2 = obj.getProduct(k)
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
class ProductOfNumbers {
    private $prefix;

    /**
     */
    function __construct() {
        $this->prefix = [1];
    }

    /**
     * @param Integer $num
     * @return NULL
     */
    function add($num) {
        if ($num === 0) {
            $this->prefix = [1];
        } else {
            $this->prefix[] = $this->prefix[count($this->prefix) - 1] * $num;
        }
    }

    /**
     * @param Integer $k
     * @return Integer
     */
    function getProduct($k) {
        $n = count($this->prefix);
        if ($k >= $n) {
            return 0;
        }
        return intdiv($this->prefix[$n - 1], $this->prefix[$n - 1 - $k]);
    }
}

/**
 * Your ProductOfNumbers object will be instantiated and called as such:
 * $obj = ProductOfNumbers();
 * $obj->add($num);
 * $ret_2 = $obj->getProduct($k);
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class ProductOfNumbers {
    private var prefix: [Int]

    init() {
        self.prefix = [1]
    }

    func add(_ num: Int) {
        if num == 0 {
            self.prefix = [1]
        } else {
            self.prefix.append(self.prefix[self.prefix.count - 1] * num)
        }
    }

    func getProduct(_ k: Int) -> Int {
        if k >= self.prefix.count {
            return 0
        }
        return self.prefix[self.prefix.count - 1] / self.prefix[self.prefix.count - 1 - k]
    }
}

/**
 * Your ProductOfNumbers object will be instantiated and called as such:
 * let obj = ProductOfNumbers()
 * obj.add(num)
 * let ret_2: Int = obj.getProduct(k)
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class ProductOfNumbers() {

    private val prefix = ArrayList<Int>().apply { add(1) }

    fun add(num: Int) {
        if (num == 0) {
            prefix.clear()
            prefix.add(1)
        } else {
            prefix.add(prefix[prefix.size - 1] * num)
        }
    }

    fun getProduct(k: Int): Int {
        if (k >= prefix.size) {
            return 0
        }
        return prefix[prefix.size - 1] / prefix[prefix.size - 1 - k]
    }

}

/**
 * Your ProductOfNumbers object will be instantiated and called as such:
 * var obj = ProductOfNumbers()
 * obj.add(num)
 * var param_2 = obj.getProduct(k)
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class ProductOfNumbers {
  List<int> _prefix = [1];

  ProductOfNumbers() {
    _prefix = [1];
  }

  void add(int num) {
    if (num == 0) {
      _prefix = [1];
    } else {
      _prefix.add(_prefix.last * num);
    }
  }

  int getProduct(int k) {
    if (k >= _prefix.length) {
      return 0;
    }
    return _prefix.last ~/ _prefix[_prefix.length - 1 - k];
  }
}

/**
 * Your ProductOfNumbers object will be instantiated and called as such:
 * ProductOfNumbers obj = ProductOfNumbers();
 * obj.add(num);
 * int param2 = obj.getProduct(k);
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
type ProductOfNumbers struct {
    prefix []int
}


func Constructor() ProductOfNumbers {
    return ProductOfNumbers{
        prefix: []int{1},
    }
}


func (this *ProductOfNumbers) Add(num int)  {
    if num == 0 {
        this.prefix = []int{1}
    } else {
        this.prefix = append(this.prefix, this.prefix[len(this.prefix)-1]*num)
    }
}


func (this *ProductOfNumbers) GetProduct(k int) int {
    if k >= len(this.prefix) {
        return 0
    }
    n := len(this.prefix)
    return this.prefix[n-1] / this.prefix[n-1-k]
}


/**
 * Your ProductOfNumbers object will be instantiated and called as such:
 * obj := Constructor();
 * obj.Add(num);
 * param_2 := obj.GetProduct(k);
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
class ProductOfNumbers
    def initialize()
        @prefix = [1]
    end


=begin
    :type num: Integer
    :rtype: Void
=end
    def add(num)
        if num == 0
            @prefix = [1]
        else
            @prefix << (@prefix[-1] * num)
        end
    end


=begin
    :type k: Integer
    :rtype: Integer
=end
    def get_product(k)
        return 0 if k >= @prefix.length
        @prefix[-1] / @prefix[-1 - k]
    end


end

# Your ProductOfNumbers object will be instantiated and called as such:
# obj = ProductOfNumbers.new()
# obj.add(num)
# param_2 = obj.get_product(k)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
import scala.collection.mutable.ArrayBuffer

class ProductOfNumbers() {

    private val prefix = ArrayBuffer[Int](1)

    def add(num: Int): Unit = {
        if (num == 0) {
            prefix.clear()
            prefix.append(1)
        } else {
            prefix.append(prefix.last * num)
        }
    }

    def getProduct(k: Int): Int = {
        if (k >= prefix.length) {
            0
        } else {
            prefix.last / prefix(prefix.length - 1 - k)
        }
    }

}

/**
 * Your ProductOfNumbers object will be instantiated and called as such:
 * val obj = new ProductOfNumbers()
 * obj.add(num)
 * val param_2 = obj.getProduct(k)
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
struct ProductOfNumbers {
    prefix: Vec<i32>,
}


/** 
 * `&self` means the method takes an immutable reference.
 * If you need a mutable reference, change it to `&mut self` instead.
 */
impl ProductOfNumbers {

    fn new() -> Self {
        ProductOfNumbers {
            prefix: vec![1],
        }
    }

    fn add(&mut self, num: i32) {
        if num == 0 {
            self.prefix.clear();
            self.prefix.push(1);
        } else {
            let last = *self.prefix.last().unwrap();
            self.prefix.push(last * num);
        }
    }

    fn get_product(&self, k: i32) -> i32 {
        let k = k as usize;
        let n = self.prefix.len();
        if k >= n {
            0
        } else {
            self.prefix[n - 1] / self.prefix[n - 1 - k]
        }
    }
}

/**
 * Your ProductOfNumbers object will be instantiated and called as such:
 * let obj = ProductOfNumbers::new();
 * obj.add(num);
 * let ret_2: i32 = obj.get_product(k);
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(require data/gvector)

(define product-of-numbers%
  (class object%
    (super-new)

    (init-field)

    (define prefix (gvector 1))

    ; add : exact-integer? -> void?
    (define/public (add num)
      (if (= num 0)
          (set! prefix (gvector 1))
          (let ([last-val (gvector-ref prefix (- (gvector-count prefix) 1))])
            (gvector-add! prefix (* last-val num)))))
    ; get-product : exact-integer? -> exact-integer?
    (define/public (get-product k)
      (let ([len (gvector-count prefix)])
        (if (>= k len)
            0
            (quotient (gvector-ref prefix (- len 1))
                      (gvector-ref prefix (- len 1 k))))))))

;; Your product-of-numbers% object will be instantiated and called as such:
;; (define obj (new product-of-numbers%))
;; (send obj add num)
;; (define param_2 (send obj get-product k))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec product_of_numbers_init_() -> any().
product_of_numbers_init_() ->
  put(pon_epoch, 0),
  put(pon_size, 1),
  put({pon_prefix, 0, 0}, 1),
  ok.

-spec product_of_numbers_add(Num :: integer()) -> any().
product_of_numbers_add(Num) ->
  Epoch = get(pon_epoch),
  if
    Num =:= 0 ->
      NewEpoch = Epoch + 1,
      put(pon_epoch, NewEpoch),
      put(pon_size, 1),
      put({pon_prefix, NewEpoch, 0}, 1),
      ok;
    true ->
      Size = get(pon_size),
      Last = get({pon_prefix, Epoch, Size - 1}),
      put({pon_prefix, Epoch, Size}, Last * Num),
      put(pon_size, Size + 1),
      ok
  end.

-spec product_of_numbers_get_product(K :: integer()) -> integer().
product_of_numbers_get_product(K) ->
  Size = get(pon_size),
  if
    K >= Size ->
      0;
    true ->
      Epoch = get(pon_epoch),
      Last = get({pon_prefix, Epoch, Size - 1}),
      Prev = get({pon_prefix, Epoch, Size - 1 - K}),
      Last div Prev
  end.


%% Your functions will be called as such:
%% product_of_numbers_init_(),
%% product_of_numbers_add(Num),
%% Param_2 = product_of_numbers_get_product(K),

%% product_of_numbers_init_ will be called before every test case, in which you can do some necessary initializations.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule ProductOfNumbers do
  @spec init_() :: any
  def init_() do
    Process.put(:pon_state, {1, %{0 => 1}})
    :ok
  end

  @spec add(num :: integer) :: any
  def add(num) do
    if num == 0 do
      Process.put(:pon_state, {1, %{0 => 1}})
    else
      {size, map} = Process.get(:pon_state)
      last = Map.fetch!(map, size - 1)
      Process.put(:pon_state, {size + 1, Map.put(map, size, last * num)})
    end
    :ok
  end

  @spec get_product(k :: integer) :: integer
  def get_product(k) do
    {size, map} = Process.get(:pon_state)
    if k >= size do
      0
    else
      div(Map.fetch!(map, size - 1), Map.fetch!(map, size - 1 - k))
    end
  end
end

# Your functions will be called as such:
# ProductOfNumbers.init_()
# ProductOfNumbers.add(num)
# param_2 = ProductOfNumbers.get_product(k)

# ProductOfNumbers.init_ will be called before every test case, in which you can do some necessary initializations.
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(1) per call for both add and getProduct. Appending an element to a dynamic array or resetting its logical size to 1 takes amortized O(1) time, and computing the ratio of two array elements by index takes O(1) time.
- **Space Complexity:** O(N) where N is the maximum number of calls to add (up to 40,000). In the worst case where no zeros are added, the prefix product array stores N + 1 integers.
