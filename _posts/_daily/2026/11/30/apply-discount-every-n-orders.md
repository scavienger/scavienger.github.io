---
layout: post
title: "Apply Discount Every n Orders"
date: 2026-11-30 09:00:00 +0900
categories: [LeetCode, Medium]
tags: ["Array", "Hash Table", "Design"]
difficulty: Medium
leetcode_url: https://leetcode.com/problems/apply-discount-every-n-orders/
ai_solutions:
  - solutions:
      cpp: "class Cashier {\nprivate:\n    int n;\n    int discount;\n    int count;\n\
        \    int priceMap[201];\n\npublic:\n    Cashier(int n, int discount, vector<int>&\
        \ products, vector<int>& prices) {\n        this->n = n;\n        this->discount\
        \ = discount;\n        this->count = 0;\n        for (size_t i = 0; i < products.size();\
        \ ++i) {\n            priceMap[products[i]] = prices[i];\n        }\n    }\n\
        \n    double getBill(vector<int> product, vector<int> amount) {\n        count++;\n\
        \        long long subtotal = 0;\n        for (size_t i = 0; i < product.size();\
        \ ++i) {\n            subtotal += (long long)priceMap[product[i]] * amount[i];\n\
        \        }\n        if (count == n) {\n            count = 0;\n            return\
        \ subtotal * (100.0 - discount) / 100.0;\n        }\n        return (double)subtotal;\n\
        \    }\n};\n\n/**\n * Your Cashier object will be instantiated and called as\
        \ such:\n * Cashier* obj = new Cashier(n, discount, products, prices);\n * double\
        \ param_1 = obj->getBill(product,amount);\n */"
      java: "class Cashier {\n    private int n;\n    private int discount;\n    private\
        \ int count;\n    private int[] priceMap;\n\n    public Cashier(int n, int discount,\
        \ int[] products, int[] prices) {\n        this.n = n;\n        this.discount\
        \ = discount;\n        this.count = 0;\n        this.priceMap = new int[201];\n\
        \        for (int i = 0; i < products.length; i++) {\n            this.priceMap[products[i]]\
        \ = prices[i];\n        }\n    }\n\n    public double getBill(int[] product,\
        \ int[] amount) {\n        count++;\n        long subtotal = 0;\n        for\
        \ (int i = 0; i < product.length; i++) {\n            subtotal += (long) priceMap[product[i]]\
        \ * amount[i];\n        }\n        if (count == n) {\n            count = 0;\n\
        \            return subtotal * (100.0 - discount) / 100.0;\n        }\n    \
        \    return (double) subtotal;\n    }\n}\n\n/**\n * Your Cashier object will\
        \ be instantiated and called as such:\n * Cashier obj = new Cashier(n, discount,\
        \ products, prices);\n * double param_1 = obj.getBill(product,amount);\n */"
      python: "class Cashier(object):\n\n    def __init__(self, n, discount, products,\
        \ prices):\n        \"\"\"\n        :type n: int\n        :type discount: int\n\
        \        :type products: List[int]\n        :type prices: List[int]\n      \
        \  \"\"\"\n        self.n = n\n        self.discount = discount\n        self.count\
        \ = 0\n        self.price_map = dict(zip(products, prices))\n\n    def getBill(self,\
        \ product, amount):\n        \"\"\"\n        :type product: List[int]\n    \
        \    :type amount: List[int]\n        :rtype: float\n        \"\"\"\n      \
        \  self.count += 1\n        subtotal = sum(self.price_map[p] * a for p, a in\
        \ zip(product, amount))\n        if self.count == self.n:\n            self.count\
        \ = 0\n            return subtotal * (100.0 - self.discount) / 100.0\n     \
        \   return float(subtotal)\n\n\n# Your Cashier object will be instantiated and\
        \ called as such:\n# obj = Cashier(n, discount, products, prices)\n# param_1\
        \ = obj.getBill(product,amount)"
      python3: "class Cashier:\n\n    def __init__(self, n: int, discount: int, products:\
        \ list[int], prices: list[int]):\n        self.n = n\n        self.discount\
        \ = discount\n        self.count = 0\n        self.price_map = dict(zip(products,\
        \ prices))\n\n    def getBill(self, product: list[int], amount: list[int]) ->\
        \ float:\n        self.count += 1\n        subtotal = sum(self.price_map[p]\
        \ * a for p, a in zip(product, amount))\n        if self.count == self.n:\n\
        \            self.count = 0\n            return subtotal * (100.0 - self.discount)\
        \ / 100.0\n        return float(subtotal)\n\n\n# Your Cashier object will be\
        \ instantiated and called as such:\n# obj = Cashier(n, discount, products, prices)\n\
        # param_1 = obj.getBill(product,amount)"
      c: "#include <stdlib.h>\n\ntypedef struct {\n    int n;\n    int discount;\n \
        \   int count;\n    int priceMap[201];\n} Cashier;\n\n\nCashier* cashierCreate(int\
        \ n, int discount, int* products, int productsSize, int* prices, int pricesSize)\
        \ {\n    Cashier* obj = (Cashier*)malloc(sizeof(Cashier));\n    obj->n = n;\n\
        \    obj->discount = discount;\n    obj->count = 0;\n    for (int i = 0; i <\
        \ productsSize; i++) {\n        obj->priceMap[products[i]] = prices[i];\n  \
        \  }\n    return obj;\n}\n\ndouble cashierGetBill(Cashier* obj, int* product,\
        \ int productSize, int* amount, int amountSize) {\n    obj->count++;\n    long\
        \ long subtotal = 0;\n    for (int i = 0; i < productSize; i++) {\n        subtotal\
        \ += (long long)obj->priceMap[product[i]] * amount[i];\n    }\n    if (obj->count\
        \ == obj->n) {\n        obj->count = 0;\n        return subtotal * (100.0 -\
        \ obj->discount) / 100.0;\n    }\n    return (double)subtotal;\n}\n\nvoid cashierFree(Cashier*\
        \ obj) {\n    free(obj);\n}\n\n/**\n * Your Cashier struct will be instantiated\
        \ and called as such:\n * Cashier* obj = cashierCreate(n, discount, products,\
        \ productsSize, prices, pricesSize);\n * double param_1 = cashierGetBill(obj,\
        \ product, productSize, amount, amountSize);\n\n * cashierFree(obj);\n*/"
      csharp: "public class Cashier {\n    private readonly int n;\n    private readonly\
        \ int discount;\n    private int count;\n    private readonly int[] priceLookup;\n\
        \n    public Cashier(int n, int discount, int[] products, int[] prices) {\n\
        \        this.n = n;\n        this.discount = discount;\n        this.count\
        \ = 0;\n        this.priceLookup = new int[201];\n        for (int i = 0; i\
        \ < products.Length; i++) {\n            this.priceLookup[products[i]] = prices[i];\n\
        \        }\n    }\n\n    public double GetBill(int[] product, int[] amount)\
        \ {\n        this.count++;\n        double subtotal = 0;\n        for (int i\
        \ = 0; i < product.Length; i++) {\n            subtotal += this.priceLookup[product[i]]\
        \ * amount[i];\n        }\n        if (this.count == this.n) {\n           \
        \ this.count = 0;\n            return subtotal * (100.0 - this.discount) / 100.0;\n\
        \        }\n        return subtotal;\n    }\n}\n\n/**\n * Your Cashier object\
        \ will be instantiated and called as such:\n * Cashier obj = new Cashier(n,\
        \ discount, products, prices);\n * double param_1 = obj.GetBill(product,amount);\n\
        \ */"
      javascript: "/**\n * @param {number} n\n * @param {number} discount\n * @param\
        \ {number[]} products\n * @param {number[]} prices\n */\nvar Cashier = function(n,\
        \ discount, products, prices) {\n    this.n = n;\n    this.discount = discount;\n\
        \    this.count = 0;\n    this.priceLookup = new Int32Array(201);\n    for (let\
        \ i = 0; i < products.length; i++) {\n        this.priceLookup[products[i]]\
        \ = prices[i];\n    }\n};\n\n/** \n * @param {number[]} product \n * @param\
        \ {number[]} amount\n * @return {number}\n */\nCashier.prototype.getBill = function(product,\
        \ amount) {\n    this.count++;\n    let subtotal = 0;\n    for (let i = 0; i\
        \ < product.length; i++) {\n        subtotal += this.priceLookup[product[i]]\
        \ * amount[i];\n    }\n    if (this.count === this.n) {\n        this.count\
        \ = 0;\n        return subtotal * (100.0 - this.discount) / 100.0;\n    }\n\
        \    return subtotal;\n};\n\n/** \n * Your Cashier object will be instantiated\
        \ and called as such:\n * var obj = new Cashier(n, discount, products, prices)\n\
        \ * var param_1 = obj.getBill(product,amount)\n */"
      typescript: "class Cashier {\n    private n: number;\n    private discount: number;\n\
        \    private count: number;\n    private priceLookup: Int32Array;\n\n    constructor(n:\
        \ number, discount: number, products: number[], prices: number[]) {\n      \
        \  this.n = n;\n        this.discount = discount;\n        this.count = 0;\n\
        \        this.priceLookup = new Int32Array(201);\n        for (let i = 0; i\
        \ < products.length; i++) {\n            this.priceLookup[products[i]] = prices[i];\n\
        \        }\n    }\n\n    getBill(product: number[], amount: number[]): number\
        \ {\n        this.count++;\n        let subtotal = 0;\n        for (let i =\
        \ 0; i < product.length; i++) {\n            subtotal += this.priceLookup[product[i]]\
        \ * amount[i];\n        }\n        if (this.count === this.n) {\n          \
        \  this.count = 0;\n            return subtotal * (100.0 - this.discount) /\
        \ 100.0;\n        }\n        return subtotal;\n    }\n}\n\n/**\n * Your Cashier\
        \ object will be instantiated and called as such:\n * var obj = new Cashier(n,\
        \ discount, products, prices)\n * var param_1 = obj.getBill(product,amount)\n\
        \ */"
      php: "class Cashier {\n    private $n;\n    private $discount;\n    private $count;\n\
        \    private $priceMap;\n\n    /**\n     * @param Integer $n\n     * @param\
        \ Integer $discount\n     * @param Integer[] $products\n     * @param Integer[]\
        \ $prices\n     */\n    function __construct($n, $discount, $products, $prices)\
        \ {\n        $this->n = $n;\n        $this->discount = $discount;\n        $this->count\
        \ = 0;\n        $this->priceMap = array_combine($products, $prices);\n    }\n\
        \n    /**\n     * @param Integer[] $product\n     * @param Integer[] $amount\n\
        \     * @return Float\n     */\n    function getBill($product, $amount) {\n\
        \        $this->count++;\n        $subtotal = 0;\n        $len = count($product);\n\
        \        for ($i = 0; $i < $len; $i++) {\n            $subtotal += $this->priceMap[$product[$i]]\
        \ * $amount[$i];\n        }\n        if ($this->count === $this->n) {\n    \
        \        $this->count = 0;\n            return $subtotal * (100.0 - $this->discount)\
        \ / 100.0;\n        }\n        return (float)$subtotal;\n    }\n}\n\n/**\n *\
        \ Your Cashier object will be instantiated and called as such:\n * $obj = Cashier($n,\
        \ $discount, $products, $prices);\n * $ret_1 = $obj->getBill($product, $amount);\n\
        \ */"
      swift: "class Cashier {\n    private let n: Int\n    private let discount: Int\n\
        \    private var count: Int\n    private var priceLookup: [Int]\n\n    init(_\
        \ n: Int, _ discount: Int, _ products: [Int], _ prices: [Int]) {\n        self.n\
        \ = n\n        self.discount = discount\n        self.count = 0\n        self.priceLookup\
        \ = [Int](repeating: 0, count: 201)\n        for i in 0..<products.count {\n\
        \            self.priceLookup[products[i]] = prices[i]\n        }\n    }\n\n\
        \    func getBill(_ product: [Int], _ amount: [Int]) -> Double {\n        self.count\
        \ += 1\n        var subtotal = 0\n        for i in 0..<product.count {\n   \
        \         subtotal += self.priceLookup[product[i]] * amount[i]\n        }\n\
        \        if self.count == self.n {\n            self.count = 0\n           \
        \ return Double(subtotal) * Double(100 - self.discount) / 100.0\n        }\n\
        \        return Double(subtotal)\n    }\n}\n\n/**\n * Your Cashier object will\
        \ be instantiated and called as such:\n * let obj = Cashier(n, discount, products,\
        \ prices)\n * let ret_1: Double = obj.getBill(product, amount)\n */"
      kotlin: "class Cashier(private val n: Int, private val discount: Int, products:\
        \ IntArray, prices: IntArray) {\n    private val priceLookup = IntArray(201)\n\
        \    private var count = 0\n\n    init {\n        for (i in products.indices)\
        \ {\n            priceLookup[products[i]] = prices[i]\n        }\n    }\n\n\
        \    fun getBill(product: IntArray, amount: IntArray): Double {\n        count++\n\
        \        var subtotal = 0L\n        for (i in product.indices) {\n         \
        \   subtotal += priceLookup[product[i]].toLong() * amount[i]\n        }\n  \
        \      if (count == n) {\n            count = 0\n            return subtotal\
        \ * (100.0 - discount) / 100.0\n        }\n        return subtotal.toDouble()\n\
        \    }\n\n}\n\n/**\n * Your Cashier object will be instantiated and called as\
        \ such:\n * var obj = Cashier(n, discount, products, prices)\n * var param_1\
        \ = obj.getBill(product,amount)\n */"
      dart: "class Cashier {\n  late final int _n;\n  late final int _discount;\n  final\
        \ List<int> _priceLookup = List<int>.filled(201, 0);\n  int _count = 0;\n\n\
        \  Cashier(int n, int discount, List<int> products, List<int> prices) {\n  \
        \  _n = n;\n    _discount = discount;\n    for (int i = 0; i < products.length;\
        \ i++) {\n      _priceLookup[products[i]] = prices[i];\n    }\n  }\n\n  double\
        \ getBill(List<int> product, List<int> amount) {\n    _count++;\n    int subtotal\
        \ = 0;\n    for (int i = 0; i < product.length; i++) {\n      subtotal += _priceLookup[product[i]]\
        \ * amount[i];\n    }\n    if (_count == _n) {\n      _count = 0;\n      return\
        \ subtotal * (100.0 - _discount) / 100.0;\n    }\n    return subtotal.toDouble();\n\
        \  }\n}\n\n/**\n * Your Cashier object will be instantiated and called as such:\n\
        \ * Cashier obj = Cashier(n, discount, products, prices);\n * double param1\
        \ = obj.getBill(product,amount);\n */"
      go: "type Cashier struct {\n    n           int\n    discount    int\n    count\
        \       int\n    priceLookup [201]int\n}\n\n\nfunc Constructor(n int, discount\
        \ int, products []int, prices []int) Cashier {\n    c := Cashier{\n        n:\
        \        n,\n        discount: discount,\n    }\n    for i, p := range products\
        \ {\n        c.priceLookup[p] = prices[i]\n    }\n    return c\n}\n\n\nfunc\
        \ (this *Cashier) GetBill(product []int, amount []int) float64 {\n    this.count++\n\
        \    subtotal := 0\n    for i, p := range product {\n        subtotal += this.priceLookup[p]\
        \ * amount[i]\n    }\n    if this.count == this.n {\n        this.count = 0\n\
        \        return float64(subtotal) * float64(100-this.discount) / 100.0\n   \
        \ }\n    return float64(subtotal)\n}\n\n\n/**\n * Your Cashier object will be\
        \ instantiated and called as such:\n * obj := Constructor(n, discount, products,\
        \ prices);\n * param_1 := obj.GetBill(product,amount);\n */"
      ruby: "class Cashier\n\n=begin\n    :type n: Integer\n    :type discount: Integer\n\
        \    :type products: Integer[]\n    :type prices: Integer[]\n=end\n    def initialize(n,\
        \ discount, products, prices)\n        @n = n\n        @discount = discount\n\
        \        @count = 0\n        @price_lookup = Array.new(201, 0)\n        products.each_with_index\
        \ do |p, i|\n            @price_lookup[p] = prices[i]\n        end\n    end\n\
        \n\n=begin\n    :type product: Integer[]\n    :type amount: Integer[]\n    :rtype:\
        \ Float\n=end\n    def get_bill(product, amount)\n        @count += 1\n    \
        \    subtotal = 0\n        product.each_with_index do |p, i|\n            subtotal\
        \ += @price_lookup[p] * amount[i]\n        end\n        if @count == @n\n  \
        \          @count = 0\n            return subtotal * (100.0 - @discount) / 100.0\n\
        \        end\n        subtotal.to_f\n    end\n\n\nend\n\n# Your Cashier object\
        \ will be instantiated and called as such:\n# obj = Cashier.new(n, discount,\
        \ products, prices)\n# param_1 = obj.get_bill(product, amount)"
      scala: "class Cashier(_n: Int, _discount: Int, _products: Array[Int], _prices:\
        \ Array[Int]) {\n    private val priceLookup = new Array[Int](201)\n    private\
        \ var count = 0\n    for (i <- _products.indices) {\n        priceLookup(_products(i))\
        \ = _prices(i)\n    }\n\n    def getBill(product: Array[Int], amount: Array[Int]):\
        \ Double = {\n        count += 1\n        var subtotal = 0L\n        for (i\
        \ <- product.indices) {\n            subtotal += priceLookup(product(i)).toLong\
        \ * amount(i)\n        }\n        if (count == _n) {\n            count = 0\n\
        \            subtotal * (100.0 - _discount) / 100.0\n        } else {\n    \
        \        subtotal.toDouble\n        }\n    }\n\n}\n\n/**\n * Your Cashier object\
        \ will be instantiated and called as such:\n * val obj = new Cashier(n, discount,\
        \ products, prices)\n * val param_1 = obj.getBill(product,amount)\n */"
      rust: "struct Cashier {\n    n: i32,\n    discount: i32,\n    count: i32,\n  \
        \  prices: [i32; 201],\n}\n\n\n/** \n * `&self` means the method takes an immutable\
        \ reference.\n * If you need a mutable reference, change it to `&mut self` instead.\n\
        \ */\nimpl Cashier {\n\n    fn new(n: i32, discount: i32, products: Vec<i32>,\
        \ prices: Vec<i32>) -> Self {\n        let mut price_arr = [0; 201];\n     \
        \   for (p, pr) in products.into_iter().zip(prices.into_iter()) {\n        \
        \    price_arr[p as usize] = pr;\n        }\n        Cashier {\n           \
        \ n,\n            discount,\n            count: 0,\n            prices: price_arr,\n\
        \        }\n    }\n\n    fn get_bill(&mut self, product: Vec<i32>, amount: Vec<i32>)\
        \ -> f64 {\n        self.count += 1;\n        let subtotal: i64 = product\n\
        \            .into_iter()\n            .zip(amount.into_iter())\n          \
        \  .map(|(p, a)| (self.prices[p as usize] as i64) * (a as i64))\n          \
        \  .sum();\n        let bill = subtotal as f64;\n        if self.count == self.n\
        \ {\n            self.count = 0;\n            bill * (100.0 - self.discount\
        \ as f64) / 100.0\n        } else {\n            bill\n        }\n    }\n}\n\
        \n/**\n * Your Cashier object will be instantiated and called as such:\n * let\
        \ obj = Cashier::new(n, discount, products, prices);\n * let ret_1: f64 = obj.get_bill(product,\
        \ amount);\n */"
      racket: "(define cashier%\n  (class object%\n    (super-new)\n\n    ; n : exact-integer?\n\
        \    ; discount : exact-integer?\n    ; products : (listof exact-integer?)\n\
        \    ; prices : (listof exact-integer?)\n    (init-field\n      n\n      discount\n\
        \      products\n      prices)\n\n    (define count 0)\n    (define price-vec\
        \ (make-vector 201 0))\n    (for ([p (in-list products)]\n          [pr (in-list\
        \ prices)])\n      (vector-set! price-vec p pr))\n\n    ; get-bill : (listof\
        \ exact-integer?) (listof exact-integer?) -> flonum?\n    (define/public (get-bill\
        \ product amount)\n      (set! count (+ count 1))\n      (define subtotal\n\
        \        (for/sum ([p (in-list product)]\n                  [a (in-list amount)])\n\
        \          (* (vector-ref price-vec p) a)))\n      (if (= count n)\n       \
        \   (begin\n            (set! count 0)\n            (* (exact->inexact subtotal)\
        \ (/ (- 100.0 (exact->inexact discount)) 100.0)))\n          (exact->inexact\
        \ subtotal)))))\n\n;; Your cashier% object will be instantiated and called as\
        \ such:\n;; (define obj (new cashier% [n n] [discount discount] [products products]\
        \ [prices prices]))\n;; (define param_1 (send obj get-bill product amount))"
      erlang: "-spec cashier_init_(N :: integer(), Discount :: integer(), Products ::\
        \ [integer()], Prices :: [integer()]) -> any().\ncashier_init_(N, Discount,\
        \ Products, Prices) ->\n  PriceMap = maps:from_list(lists:zip(Products, Prices)),\n\
        \  put(cashier_state, {N, Discount, 0, PriceMap}),\n  ok.\n\n-spec cashier_get_bill(Product\
        \ :: [integer()], Amount :: [integer()]) -> float().\ncashier_get_bill(Product,\
        \ Amount) ->\n  {N, Discount, Count, PriceMap} = get(cashier_state),\n  NewCount\
        \ = Count + 1,\n  Subtotal = lists:foldl(\n    fun({P, A}, Acc) -> Acc + maps:get(P,\
        \ PriceMap) * A end,\n    0,\n    lists:zip(Product, Amount)\n  ),\n  case NewCount\
        \ =:= N of\n    true ->\n      put(cashier_state, {N, Discount, 0, PriceMap}),\n\
        \      Subtotal * (100.0 - Discount) / 100.0;\n    false ->\n      put(cashier_state,\
        \ {N, Discount, NewCount, PriceMap}),\n      Subtotal * 1.0\n  end.\n\n\n%%\
        \ Your functions will be called as such:\n%% cashier_init_(N, Discount, Products,\
        \ Prices),\n%% Param_1 = cashier_get_bill(Product, Amount),\n\n%% cashier_init_\
        \ will be called before every test case, in which you can do some necessary\
        \ initializations."
      elixir: "defmodule Cashier do\n  @spec init_(n :: integer, discount :: integer,\
        \ products :: [integer], prices :: [integer]) :: any\n  def init_(n, discount,\
        \ products, prices) do\n    price_map = Enum.zip(products, prices) |> Map.new()\n\
        \    Process.put(:cashier_state, {n, discount, 0, price_map})\n    :ok\n  end\n\
        \n  @spec get_bill(product :: [integer], amount :: [integer]) :: float\n  def\
        \ get_bill(product, amount) do\n    {n, discount, count, price_map} = Process.get(:cashier_state)\n\
        \    new_count = count + 1\n    subtotal =\n      Enum.zip(product, amount)\n\
        \      |> Enum.reduce(0, fn {p, a}, acc -> acc + Map.fetch!(price_map, p) *\
        \ a end)\n\n    if new_count == n do\n      Process.put(:cashier_state, {n,\
        \ discount, 0, price_map})\n      subtotal * (100.0 - discount) / 100.0\n  \
        \  else\n      Process.put(:cashier_state, {n, discount, new_count, price_map})\n\
        \      subtotal * 1.0\n    end\n  end\nend\n\n# Your functions will be called\
        \ as such:\n# Cashier.init_(n, discount, products, prices)\n# param_1 = Cashier.get_bill(product,\
        \ amount)\n\n# Cashier.init_ will be called before every test case, in which\
        \ you can do some necessary initializations."
    approach: 'To efficiently process customer bills, we store the price of each product
      in a direct-access array or hash map during initialization. Since product IDs
      are strictly bounded between 1 and 200, an integer array of size 201 provides
      constant-time O(1) lookups without hashing overhead. Alongside this price lookup
      structure, we store the discount interval n, the discount percentage, and a customer
      counter initialized to zero.


      Whenever getBill is called, we increment the customer counter and compute the
      subtotal by iterating through the purchased product IDs and multiplying their
      corresponding prices by the purchased quantities. Finally, we check whether the
      customer counter is divisible by n (or reset the counter to zero upon reaching
      n). If the current customer qualifies for the sale, we multiply the subtotal by
      (100.0 - discount) / 100.0 before returning the final floating-point bill.'
    time_complexity: O(P) for initialization, where P is the number of products in the
      supermarket, to populate the price lookup structure. Each getBill call runs in
      O(K) time, where K is the number of distinct products purchased by the customer,
      as each price lookup and arithmetic operation takes O(1) time.
    space_complexity: O(M) or O(P), where M = 201 is the maximum product ID and P is
      the number of products. Using a fixed-size array of length 201 or a dictionary
      mapping P products requires minimal auxiliary memory.
    elapsed_time: 70.25485181808472
    model: gemini-4-carbon-low
    generated_at: 2026-12-14 08:17:48 UTC
---

## Problem #1357: Apply Discount Every n Orders

**Difficulty:** Medium

**Topics:** Array, Hash Table, Design

## Problem Description

<p>There is a supermarket that is frequented by many customers. The products sold at the supermarket are represented as two parallel integer arrays <code>products</code> and <code>prices</code>, where the <code>i<sup>th</sup></code> product has an ID of <code>products[i]</code> and a price of <code>prices[i]</code>.</p>

<p>When a customer is paying, their bill is represented as two parallel integer arrays <code>product</code> and <code>amount</code>, where the <code>j<sup>th</sup></code> product they purchased has an ID of <code>product[j]</code>, and <code>amount[j]</code> is how much of the product they bought. Their subtotal is calculated as the sum of each <code>amount[j] * (price of the j<sup>th</sup> product)</code>.</p>

<p>The supermarket decided to have a sale. Every <code>n<sup>th</sup></code> customer paying for their groceries will be given a <strong>percentage discount</strong>. The discount amount is given by <code>discount</code>, where they will be given <code>discount</code> percent off their subtotal. More formally, if their subtotal is <code>bill</code>, then they would actually pay <code>bill * ((100 - discount) / 100)</code>.</p>

<p>Implement the <code>Cashier</code> class:</p>

<ul>
	<li><code>Cashier(int n, int discount, int[] products, int[] prices)</code> Initializes the object with <code>n</code>, the <code>discount</code>, and the <code>products</code> and their <code>prices</code>.</li>
	<li><code>double getBill(int[] product, int[] amount)</code> Returns the final total of the bill with the discount applied (if any). Answers within <code>10<sup>-5</sup></code> of the actual value will be accepted.</li>
</ul>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input</strong>
[&quot;Cashier&quot;,&quot;getBill&quot;,&quot;getBill&quot;,&quot;getBill&quot;,&quot;getBill&quot;,&quot;getBill&quot;,&quot;getBill&quot;,&quot;getBill&quot;]
[[3,50,[1,2,3,4,5,6,7],[100,200,300,400,300,200,100]],[[1,2],[1,2]],[[3,7],[10,10]],[[1,2,3,4,5,6,7],[1,1,1,1,1,1,1]],[[4],[10]],[[7,3],[10,10]],[[7,5,3,1,6,4,2],[10,10,10,9,9,9,7]],[[2,3,5],[5,3,2]]]
<strong>Output</strong>
[null,500.0,4000.0,800.0,4000.0,4000.0,7350.0,2500.0]
<strong>Explanation</strong>
Cashier cashier = new Cashier(3,50,[1,2,3,4,5,6,7],[100,200,300,400,300,200,100]);

cashier.getBill([1,2],[1,2]);
// return 500.0. 1<sup>st</sup> customer, no discount.
// bill = 1 * 100 + 2 * 200 = 500.

cashier.getBill([3,7],[10,10]);
// return 4000.0. 2<sup>nd</sup> customer, no discount.
// bill = 10 * 300 + 10 * 100 = 4000.

cashier.getBill([1,2,3,4,5,6,7],[1,1,1,1,1,1,1]);
// return 800.0. 3<sup>rd</sup> customer, 50% discount.
// Original bill = 1600
// Actual bill = 1600 * ((100 - 50) / 100) = 800.

cashier.getBill([4],[10]);
// return 4000.0. 4<sup>th</sup> customer, no discount.

cashier.getBill([7,3],[10,10]);
// return 4000.0. 5<sup>th</sup> customer, no discount.

cashier.getBill([7,5,3,1,6,4,2],[10,10,10,9,9,9,7]);
// return 7350.0. 6<sup>th</sup> customer, 50% discount.
// Original bill = 14700
// Actual bill = 14700 * ((100 - 50) / 100) = 7350.

cashier.getBill([2,3,5],[5,3,2]);
// return 2500.0.  7<sup>th</sup> customer, no discount.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= n &lt;= 10<sup>4</sup></code></li>
	<li><code>0 &lt;= discount &lt;= 100</code></li>
	<li><code>1 &lt;= products.length &lt;= 200</code></li>
	<li><code>prices.length == products.length</code></li>
	<li><code>1 &lt;= products[i] &lt;= 200</code></li>
	<li><code>1 &lt;= prices[i] &lt;= 1000</code></li>
	<li>The elements in <code>products</code> are <strong>unique</strong>.</li>
	<li><code>1 &lt;= product.length &lt;= products.length</code></li>
	<li><code>amount.length == product.length</code></li>
	<li><code>product[j]</code> exists in <code>products</code>.</li>
	<li><code>1 &lt;= amount[j] &lt;= 1000</code></li>
	<li>The elements of <code>product</code> are <strong>unique</strong>.</li>
	<li>At most <code>1000</code> calls will be made to <code>getBill</code>.</li>
	<li>Answers within <code>10<sup>-5</sup></code> of the actual value will be accepted.</li>
</ul>


## Hints

1. Keep track of the count of the customers.

2. Check if the count of the customers is divisible by n then apply the discount formula.

## ✨ AI-Generated Solution (gemini-4-carbon-low)

### Approach

To efficiently process customer bills, we store the price of each product in a direct-access array or hash map during initialization. Since product IDs are strictly bounded between 1 and 200, an integer array of size 201 provides constant-time O(1) lookups without hashing overhead. Alongside this price lookup structure, we store the discount interval n, the discount percentage, and a customer counter initialized to zero.

Whenever getBill is called, we increment the customer counter and compute the subtotal by iterating through the purchased product IDs and multiplying their corresponding prices by the purchased quantities. Finally, we check whether the customer counter is divisible by n (or reset the counter to zero upon reaching n). If the current customer qualifies for the sale, we multiply the subtotal by (100.0 - discount) / 100.0 before returning the final floating-point bill.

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
class Cashier {
private:
    int n;
    int discount;
    int count;
    int priceMap[201];

public:
    Cashier(int n, int discount, vector<int>& products, vector<int>& prices) {
        this->n = n;
        this->discount = discount;
        this->count = 0;
        for (size_t i = 0; i < products.size(); ++i) {
            priceMap[products[i]] = prices[i];
        }
    }

    double getBill(vector<int> product, vector<int> amount) {
        count++;
        long long subtotal = 0;
        for (size_t i = 0; i < product.size(); ++i) {
            subtotal += (long long)priceMap[product[i]] * amount[i];
        }
        if (count == n) {
            count = 0;
            return subtotal * (100.0 - discount) / 100.0;
        }
        return (double)subtotal;
    }
};

/**
 * Your Cashier object will be instantiated and called as such:
 * Cashier* obj = new Cashier(n, discount, products, prices);
 * double param_1 = obj->getBill(product,amount);
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="java">

{% highlight java %}
{% raw %}
class Cashier {
    private int n;
    private int discount;
    private int count;
    private int[] priceMap;

    public Cashier(int n, int discount, int[] products, int[] prices) {
        this.n = n;
        this.discount = discount;
        this.count = 0;
        this.priceMap = new int[201];
        for (int i = 0; i < products.length; i++) {
            this.priceMap[products[i]] = prices[i];
        }
    }

    public double getBill(int[] product, int[] amount) {
        count++;
        long subtotal = 0;
        for (int i = 0; i < product.length; i++) {
            subtotal += (long) priceMap[product[i]] * amount[i];
        }
        if (count == n) {
            count = 0;
            return subtotal * (100.0 - discount) / 100.0;
        }
        return (double) subtotal;
    }
}

/**
 * Your Cashier object will be instantiated and called as such:
 * Cashier obj = new Cashier(n, discount, products, prices);
 * double param_1 = obj.getBill(product,amount);
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python">

{% highlight python %}
{% raw %}
class Cashier(object):

    def __init__(self, n, discount, products, prices):
        """
        :type n: int
        :type discount: int
        :type products: List[int]
        :type prices: List[int]
        """
        self.n = n
        self.discount = discount
        self.count = 0
        self.price_map = dict(zip(products, prices))

    def getBill(self, product, amount):
        """
        :type product: List[int]
        :type amount: List[int]
        :rtype: float
        """
        self.count += 1
        subtotal = sum(self.price_map[p] * a for p, a in zip(product, amount))
        if self.count == self.n:
            self.count = 0
            return subtotal * (100.0 - self.discount) / 100.0
        return float(subtotal)


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="python3">

{% highlight python %}
{% raw %}
class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.count = 0
        self.price_map = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        subtotal = sum(self.price_map[p] * a for p, a in zip(product, amount))
        if self.count == self.n:
            self.count = 0
            return subtotal * (100.0 - self.discount) / 100.0
        return float(subtotal)


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="c">

{% highlight c %}
{% raw %}
#include <stdlib.h>

typedef struct {
    int n;
    int discount;
    int count;
    int priceMap[201];
} Cashier;


Cashier* cashierCreate(int n, int discount, int* products, int productsSize, int* prices, int pricesSize) {
    Cashier* obj = (Cashier*)malloc(sizeof(Cashier));
    obj->n = n;
    obj->discount = discount;
    obj->count = 0;
    for (int i = 0; i < productsSize; i++) {
        obj->priceMap[products[i]] = prices[i];
    }
    return obj;
}

double cashierGetBill(Cashier* obj, int* product, int productSize, int* amount, int amountSize) {
    obj->count++;
    long long subtotal = 0;
    for (int i = 0; i < productSize; i++) {
        subtotal += (long long)obj->priceMap[product[i]] * amount[i];
    }
    if (obj->count == obj->n) {
        obj->count = 0;
        return subtotal * (100.0 - obj->discount) / 100.0;
    }
    return (double)subtotal;
}

void cashierFree(Cashier* obj) {
    free(obj);
}

/**
 * Your Cashier struct will be instantiated and called as such:
 * Cashier* obj = cashierCreate(n, discount, products, productsSize, prices, pricesSize);
 * double param_1 = cashierGetBill(obj, product, productSize, amount, amountSize);

 * cashierFree(obj);
*/
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="csharp">

{% highlight csharp %}
{% raw %}
public class Cashier {
    private readonly int n;
    private readonly int discount;
    private int count;
    private readonly int[] priceLookup;

    public Cashier(int n, int discount, int[] products, int[] prices) {
        this.n = n;
        this.discount = discount;
        this.count = 0;
        this.priceLookup = new int[201];
        for (int i = 0; i < products.Length; i++) {
            this.priceLookup[products[i]] = prices[i];
        }
    }

    public double GetBill(int[] product, int[] amount) {
        this.count++;
        double subtotal = 0;
        for (int i = 0; i < product.Length; i++) {
            subtotal += this.priceLookup[product[i]] * amount[i];
        }
        if (this.count == this.n) {
            this.count = 0;
            return subtotal * (100.0 - this.discount) / 100.0;
        }
        return subtotal;
    }
}

/**
 * Your Cashier object will be instantiated and called as such:
 * Cashier obj = new Cashier(n, discount, products, prices);
 * double param_1 = obj.GetBill(product,amount);
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="javascript">

{% highlight javascript %}
{% raw %}
/**
 * @param {number} n
 * @param {number} discount
 * @param {number[]} products
 * @param {number[]} prices
 */
var Cashier = function(n, discount, products, prices) {
    this.n = n;
    this.discount = discount;
    this.count = 0;
    this.priceLookup = new Int32Array(201);
    for (let i = 0; i < products.length; i++) {
        this.priceLookup[products[i]] = prices[i];
    }
};

/** 
 * @param {number[]} product 
 * @param {number[]} amount
 * @return {number}
 */
Cashier.prototype.getBill = function(product, amount) {
    this.count++;
    let subtotal = 0;
    for (let i = 0; i < product.length; i++) {
        subtotal += this.priceLookup[product[i]] * amount[i];
    }
    if (this.count === this.n) {
        this.count = 0;
        return subtotal * (100.0 - this.discount) / 100.0;
    }
    return subtotal;
};

/** 
 * Your Cashier object will be instantiated and called as such:
 * var obj = new Cashier(n, discount, products, prices)
 * var param_1 = obj.getBill(product,amount)
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="typescript">

{% highlight typescript %}
{% raw %}
class Cashier {
    private n: number;
    private discount: number;
    private count: number;
    private priceLookup: Int32Array;

    constructor(n: number, discount: number, products: number[], prices: number[]) {
        this.n = n;
        this.discount = discount;
        this.count = 0;
        this.priceLookup = new Int32Array(201);
        for (let i = 0; i < products.length; i++) {
            this.priceLookup[products[i]] = prices[i];
        }
    }

    getBill(product: number[], amount: number[]): number {
        this.count++;
        let subtotal = 0;
        for (let i = 0; i < product.length; i++) {
            subtotal += this.priceLookup[product[i]] * amount[i];
        }
        if (this.count === this.n) {
            this.count = 0;
            return subtotal * (100.0 - this.discount) / 100.0;
        }
        return subtotal;
    }
}

/**
 * Your Cashier object will be instantiated and called as such:
 * var obj = new Cashier(n, discount, products, prices)
 * var param_1 = obj.getBill(product,amount)
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="php">

{% highlight php %}
{% raw %}
class Cashier {
    private $n;
    private $discount;
    private $count;
    private $priceMap;

    /**
     * @param Integer $n
     * @param Integer $discount
     * @param Integer[] $products
     * @param Integer[] $prices
     */
    function __construct($n, $discount, $products, $prices) {
        $this->n = $n;
        $this->discount = $discount;
        $this->count = 0;
        $this->priceMap = array_combine($products, $prices);
    }

    /**
     * @param Integer[] $product
     * @param Integer[] $amount
     * @return Float
     */
    function getBill($product, $amount) {
        $this->count++;
        $subtotal = 0;
        $len = count($product);
        for ($i = 0; $i < $len; $i++) {
            $subtotal += $this->priceMap[$product[$i]] * $amount[$i];
        }
        if ($this->count === $this->n) {
            $this->count = 0;
            return $subtotal * (100.0 - $this->discount) / 100.0;
        }
        return (float)$subtotal;
    }
}

/**
 * Your Cashier object will be instantiated and called as such:
 * $obj = Cashier($n, $discount, $products, $prices);
 * $ret_1 = $obj->getBill($product, $amount);
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="swift">

{% highlight swift %}
{% raw %}
class Cashier {
    private let n: Int
    private let discount: Int
    private var count: Int
    private var priceLookup: [Int]

    init(_ n: Int, _ discount: Int, _ products: [Int], _ prices: [Int]) {
        self.n = n
        self.discount = discount
        self.count = 0
        self.priceLookup = [Int](repeating: 0, count: 201)
        for i in 0..<products.count {
            self.priceLookup[products[i]] = prices[i]
        }
    }

    func getBill(_ product: [Int], _ amount: [Int]) -> Double {
        self.count += 1
        var subtotal = 0
        for i in 0..<product.count {
            subtotal += self.priceLookup[product[i]] * amount[i]
        }
        if self.count == self.n {
            self.count = 0
            return Double(subtotal) * Double(100 - self.discount) / 100.0
        }
        return Double(subtotal)
    }
}

/**
 * Your Cashier object will be instantiated and called as such:
 * let obj = Cashier(n, discount, products, prices)
 * let ret_1: Double = obj.getBill(product, amount)
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="kotlin">

{% highlight kotlin %}
{% raw %}
class Cashier(private val n: Int, private val discount: Int, products: IntArray, prices: IntArray) {
    private val priceLookup = IntArray(201)
    private var count = 0

    init {
        for (i in products.indices) {
            priceLookup[products[i]] = prices[i]
        }
    }

    fun getBill(product: IntArray, amount: IntArray): Double {
        count++
        var subtotal = 0L
        for (i in product.indices) {
            subtotal += priceLookup[product[i]].toLong() * amount[i]
        }
        if (count == n) {
            count = 0
            return subtotal * (100.0 - discount) / 100.0
        }
        return subtotal.toDouble()
    }

}

/**
 * Your Cashier object will be instantiated and called as such:
 * var obj = Cashier(n, discount, products, prices)
 * var param_1 = obj.getBill(product,amount)
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="dart">

{% highlight dart %}
{% raw %}
class Cashier {
  late final int _n;
  late final int _discount;
  final List<int> _priceLookup = List<int>.filled(201, 0);
  int _count = 0;

  Cashier(int n, int discount, List<int> products, List<int> prices) {
    _n = n;
    _discount = discount;
    for (int i = 0; i < products.length; i++) {
      _priceLookup[products[i]] = prices[i];
    }
  }

  double getBill(List<int> product, List<int> amount) {
    _count++;
    int subtotal = 0;
    for (int i = 0; i < product.length; i++) {
      subtotal += _priceLookup[product[i]] * amount[i];
    }
    if (_count == _n) {
      _count = 0;
      return subtotal * (100.0 - _discount) / 100.0;
    }
    return subtotal.toDouble();
  }
}

/**
 * Your Cashier object will be instantiated and called as such:
 * Cashier obj = Cashier(n, discount, products, prices);
 * double param1 = obj.getBill(product,amount);
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="go">

{% highlight go %}
{% raw %}
type Cashier struct {
    n           int
    discount    int
    count       int
    priceLookup [201]int
}


func Constructor(n int, discount int, products []int, prices []int) Cashier {
    c := Cashier{
        n:        n,
        discount: discount,
    }
    for i, p := range products {
        c.priceLookup[p] = prices[i]
    }
    return c
}


func (this *Cashier) GetBill(product []int, amount []int) float64 {
    this.count++
    subtotal := 0
    for i, p := range product {
        subtotal += this.priceLookup[p] * amount[i]
    }
    if this.count == this.n {
        this.count = 0
        return float64(subtotal) * float64(100-this.discount) / 100.0
    }
    return float64(subtotal)
}


/**
 * Your Cashier object will be instantiated and called as such:
 * obj := Constructor(n, discount, products, prices);
 * param_1 := obj.GetBill(product,amount);
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="ruby">

{% highlight ruby %}
{% raw %}
class Cashier

=begin
    :type n: Integer
    :type discount: Integer
    :type products: Integer[]
    :type prices: Integer[]
=end
    def initialize(n, discount, products, prices)
        @n = n
        @discount = discount
        @count = 0
        @price_lookup = Array.new(201, 0)
        products.each_with_index do |p, i|
            @price_lookup[p] = prices[i]
        end
    end


=begin
    :type product: Integer[]
    :type amount: Integer[]
    :rtype: Float
=end
    def get_bill(product, amount)
        @count += 1
        subtotal = 0
        product.each_with_index do |p, i|
            subtotal += @price_lookup[p] * amount[i]
        end
        if @count == @n
            @count = 0
            return subtotal * (100.0 - @discount) / 100.0
        end
        subtotal.to_f
    end


end

# Your Cashier object will be instantiated and called as such:
# obj = Cashier.new(n, discount, products, prices)
# param_1 = obj.get_bill(product, amount)
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="scala">

{% highlight scala %}
{% raw %}
class Cashier(_n: Int, _discount: Int, _products: Array[Int], _prices: Array[Int]) {
    private val priceLookup = new Array[Int](201)
    private var count = 0
    for (i <- _products.indices) {
        priceLookup(_products(i)) = _prices(i)
    }

    def getBill(product: Array[Int], amount: Array[Int]): Double = {
        count += 1
        var subtotal = 0L
        for (i <- product.indices) {
            subtotal += priceLookup(product(i)).toLong * amount(i)
        }
        if (count == _n) {
            count = 0
            subtotal * (100.0 - _discount) / 100.0
        } else {
            subtotal.toDouble
        }
    }

}

/**
 * Your Cashier object will be instantiated and called as such:
 * val obj = new Cashier(n, discount, products, prices)
 * val param_1 = obj.getBill(product,amount)
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="rust">

{% highlight rust %}
{% raw %}
struct Cashier {
    n: i32,
    discount: i32,
    count: i32,
    prices: [i32; 201],
}


/** 
 * `&self` means the method takes an immutable reference.
 * If you need a mutable reference, change it to `&mut self` instead.
 */
impl Cashier {

    fn new(n: i32, discount: i32, products: Vec<i32>, prices: Vec<i32>) -> Self {
        let mut price_arr = [0; 201];
        for (p, pr) in products.into_iter().zip(prices.into_iter()) {
            price_arr[p as usize] = pr;
        }
        Cashier {
            n,
            discount,
            count: 0,
            prices: price_arr,
        }
    }

    fn get_bill(&mut self, product: Vec<i32>, amount: Vec<i32>) -> f64 {
        self.count += 1;
        let subtotal: i64 = product
            .into_iter()
            .zip(amount.into_iter())
            .map(|(p, a)| (self.prices[p as usize] as i64) * (a as i64))
            .sum();
        let bill = subtotal as f64;
        if self.count == self.n {
            self.count = 0;
            bill * (100.0 - self.discount as f64) / 100.0
        } else {
            bill
        }
    }
}

/**
 * Your Cashier object will be instantiated and called as such:
 * let obj = Cashier::new(n, discount, products, prices);
 * let ret_1: f64 = obj.get_bill(product, amount);
 */
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="racket">

{% highlight racket %}
{% raw %}
(define cashier%
  (class object%
    (super-new)

    ; n : exact-integer?
    ; discount : exact-integer?
    ; products : (listof exact-integer?)
    ; prices : (listof exact-integer?)
    (init-field
      n
      discount
      products
      prices)

    (define count 0)
    (define price-vec (make-vector 201 0))
    (for ([p (in-list products)]
          [pr (in-list prices)])
      (vector-set! price-vec p pr))

    ; get-bill : (listof exact-integer?) (listof exact-integer?) -> flonum?
    (define/public (get-bill product amount)
      (set! count (+ count 1))
      (define subtotal
        (for/sum ([p (in-list product)]
                  [a (in-list amount)])
          (* (vector-ref price-vec p) a)))
      (if (= count n)
          (begin
            (set! count 0)
            (* (exact->inexact subtotal) (/ (- 100.0 (exact->inexact discount)) 100.0)))
          (exact->inexact subtotal)))))

;; Your cashier% object will be instantiated and called as such:
;; (define obj (new cashier% [n n] [discount discount] [products products] [prices prices]))
;; (define param_1 (send obj get-bill product amount))
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="erlang">

{% highlight erlang %}
{% raw %}
-spec cashier_init_(N :: integer(), Discount :: integer(), Products :: [integer()], Prices :: [integer()]) -> any().
cashier_init_(N, Discount, Products, Prices) ->
  PriceMap = maps:from_list(lists:zip(Products, Prices)),
  put(cashier_state, {N, Discount, 0, PriceMap}),
  ok.

-spec cashier_get_bill(Product :: [integer()], Amount :: [integer()]) -> float().
cashier_get_bill(Product, Amount) ->
  {N, Discount, Count, PriceMap} = get(cashier_state),
  NewCount = Count + 1,
  Subtotal = lists:foldl(
    fun({P, A}, Acc) -> Acc + maps:get(P, PriceMap) * A end,
    0,
    lists:zip(Product, Amount)
  ),
  case NewCount =:= N of
    true ->
      put(cashier_state, {N, Discount, 0, PriceMap}),
      Subtotal * (100.0 - Discount) / 100.0;
    false ->
      put(cashier_state, {N, Discount, NewCount, PriceMap}),
      Subtotal * 1.0
  end.


%% Your functions will be called as such:
%% cashier_init_(N, Discount, Products, Prices),
%% Param_1 = cashier_get_bill(Product, Amount),

%% cashier_init_ will be called before every test case, in which you can do some necessary initializations.
{% endraw %}
{% endhighlight %}

  </div>

  <div class="tab-panel" data-lang="elixir">

{% highlight elixir %}
{% raw %}
defmodule Cashier do
  @spec init_(n :: integer, discount :: integer, products :: [integer], prices :: [integer]) :: any
  def init_(n, discount, products, prices) do
    price_map = Enum.zip(products, prices) |> Map.new()
    Process.put(:cashier_state, {n, discount, 0, price_map})
    :ok
  end

  @spec get_bill(product :: [integer], amount :: [integer]) :: float
  def get_bill(product, amount) do
    {n, discount, count, price_map} = Process.get(:cashier_state)
    new_count = count + 1
    subtotal =
      Enum.zip(product, amount)
      |> Enum.reduce(0, fn {p, a}, acc -> acc + Map.fetch!(price_map, p) * a end)

    if new_count == n do
      Process.put(:cashier_state, {n, discount, 0, price_map})
      subtotal * (100.0 - discount) / 100.0
    else
      Process.put(:cashier_state, {n, discount, new_count, price_map})
      subtotal * 1.0
    end
  end
end

# Your functions will be called as such:
# Cashier.init_(n, discount, products, prices)
# param_1 = Cashier.get_bill(product, amount)

# Cashier.init_ will be called before every test case, in which you can do some necessary initializations.
{% endraw %}
{% endhighlight %}

  </div>

</div>

### Complexity Analysis

- **Time Complexity:** O(P) for initialization, where P is the number of products in the supermarket, to populate the price lookup structure. Each getBill call runs in O(K) time, where K is the number of distinct products purchased by the customer, as each price lookup and arithmetic operation takes O(1) time.
- **Space Complexity:** O(M) or O(P), where M = 201 is the maximum product ID and P is the number of products. Using a fixed-size array of length 201 or a dictionary mapping P products requires minimal auxiliary memory.
