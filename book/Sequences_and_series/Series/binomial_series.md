(Sec:Series:BinomialSeries)=
# Binomial series

## Introduction

In this section we will investigate functions of the form $f(x)=(1+x)^{\alpha}$ where $\alpha\in\mathbb{R}$. We will find that such functions can be represented by a power series, called a **binomial series**. The coefficients of the terms in a binomial series are called **binomial coefficients**. If $\alpha$ denotes an integer, these coincide with the binomial coefficients appearing in Pascal's triangle and the binomial theorem. In that case they are related to permutations and combinations. That is why we will start with the latter subjects.

## Permutations and combinations

Recall from {prf:ref}`Def:SumsAndProducts:Factorial` that *factorials* are defined as $0!=1$ and $n!=n(n-1)!$ for $n=1,2,3,\ldots$.

Factorials are used to indicate the number of ways to order $n$ distinct objects in a row.

:::{prf:example}
:label: Ex:Series:PermutationsExample1

Consider the set $\{a,b,c\}$, then there are $3!=6$ ways to arrange the elements in a so-called *$3$-tuple* (a finite sequence or ordered list of $3$ elements):

$$
(a,b,c), (a,c,b), \;\; (b,a,c), (b,c,a), \;\; (c,a,b), (c,b,a).
$$

:::

If we want to select $k$ elements from a set of $n$ distinct elements and the order matters, the number of possible arrangements $P(n,k)$ is given by multiplying the number of options for the first choice with the number of options for the second choice, etcetera, until we have made $k$ choices. This leads to

$$
\begin{align*}
P(n,k) &= n(n-1)(n-2)\cdots(n-k+1) \\
&= n(n-1)(n-2)\cdots(n-k+1) \\
&{}\quad\quad\times\frac{(n-k)(n-k-1)(n-k-2)\cdots1}{(n-k)(n-k-1)(n-k-2)\cdots1} \\
&= \frac{n(n-1)(n-2)\cdots1}{(n-k)(n-k-1)(n-k-2)\cdots1} \\
&= \frac{n!}{(n-k)!}.
\end{align*}
$$

This leads to the following definition:

:::{prf:definition}
:label: Def:Series:Permutations

The number of **permutations** of $n$ distinct objects into $k$-tuples with $k\leq n$ is given by

$$
P(n,k)=\frac{n!}{(n-k)!},\quad k=1,2,3,\ldots,n.
$$

For $k=0$ we use the convention that $P(n,0)=1$.

If $k>n$, then we define $P(n,k)=0$.
::::

If the order does not matter, then we have to divide $P(n,k)$ by the number of ways to order $k$ distinct objects in a row, which is $k!$. This leads to

$$
C(n,k)=\frac{P(n,k)}{k!}=\frac{n!}{k!\,(n-k)!}.
$$

This number $C(n,k)$ is called the number of **combinations** of $n$ distinct objects into $k$-tuples:

::::{prf:definition}
:label: Def:Series:Combinations

The number of **combinations** of $n$ distinct objects into $k$-tuples with $k\leq n$ is given by

:::{math}
:label: Eq:Series:BinomialCoefficient

C(n,k)=\frac{n!}{k!\,(n-k)!},\quad k=0,1,2,\ldots,n.
:::

The number $C(n,k)$ is also denoted by $\displaystyle\binom{n}{k}$ and is called a **binomial coefficient**.

If $k>n$, then we define $C(n,k)=0$.
::::

::::::{prf:example}
:label: Ex:Series:PermutationsExample2

Consider the set $\{a,b,c,d\}$, then choosing two elements leads to 

$$
P(4,2)=\frac{4!}{(4-2)!}=\frac{4!}{2!}=12,
$$

where the order matters:

$$
\begin{align*}
&~ (a,b), (a,c), (a,d), \;\; (b,a), (b,c), (b,d),\\[2.5mm]
&~ (c,a), (c,b), (c,d), \;\; (d,a), (d,b), (d,c).
\end{align*}
$$

If the order does not matter, then we have 

$$
C(4,2)=\binom{4}{2}=\frac{4!}{2!\,2!}=\frac{3\cdot4}{1\cdot2}=6
$$ 

combinations:

$$
\{a,b\}, \{a,c\}, \{a,d\}, \;\; \{b,c\}, \{b,d\}, \;\; \{c,d\}.
$$

::::::

## Pascal's triangle and the binomial theorem

Let us investigate the binomial coefficients $\displaystyle\binom{n}{k}$ for $n\in\{0,1,2,\ldots\}$ and $k=0,1,2,\ldots,n$ in a little more detail.

For $n=0$ we only have $k=0$ leading to $\displaystyle\binom{0}{0}=1$ by definition.

For $n=1$ we have $k=0$ and $k=1$ leading to $\displaystyle\binom{1}{0}=1=\displaystyle\binom{1}{1}$.

For $n=2$ we have $k=0$, $k=1$ and $k=2$ leading to $\displaystyle\binom{2}{0}=1$, $\displaystyle\binom{2}{1}=2$ and $\displaystyle\binom{2}{2}=1$.

Etcetera. Note that $\displaystyle\binom{n}{k}=\binom{n}{n-k}$ for $k=0,1,2,\ldots,n$.

This leads the triangular table shown in {numref}`Fig:Series:PascalsTriangle`.

:::{applet}
:url: calculus/binomial_series/Pascal’s_triangle
:name: Fig:Series:PascalsTriangle
:class: dark-light

The first $N$ rows of Pascal's triangle. The numbers between brackets on the left indicate the value of $n$. Use the slider to generate more or less rows.
:::

This triangle is called **Pascal's triangle**, named after the French mathematician [Blaise Pascal (1623-1662)](https://en.wikipedia.org/wiki/Blaise_Pascal).

If you inspect Pascal's triangle, you should notice that from the third row ($n=2$) onwards, each number is the sum of the two nearest numbers in the row directly above it. For example, the numbers $15$ in the seventh row ($n=6$) are the sum of the two nearest numbers $5$ and $10$ in the sixth row ($n=5$). The same holds for all other numbers in Pascal's triangle, except for the numbers at the left and right edge of each row which are all equal to $1$.

In terms of *binomial coefficients* this property can be given as a theorem:

::::{prf:theorem} Pascal's identity
:label: Thm:Series:Pascal

For an integer $n\geq1$ and $k=1,2,3,\ldots,n$ we have

$$
\binom{n+1}{k}=\binom{n}{k-1}+\binom{n}{k}.
$$

This relation is called **Pascal's identity**, named after the French mathematician [Blaise Pascal (1623-1662)](https://en.wikipedia.org/wiki/Blaise_Pascal).
::::

:::{admonition} Proof of {prf:ref}`Thm:Series:Pascal`
:class: tudproof, dropdown

$$
\begin{align*}
\binom{n}{k-1}+\binom{n}{k}&=\frac{n!}{(k-1)!\,(n-k+1)!}+\frac{n!}{k!\,(n-k)!}\\
&=\frac{n!}{k!\,(n-k+1)!}\left[k+(n-k+1)\right]\\
&=\frac{n!\,(n+1)}{k!\,(n-k+1)!}\\
&=\frac{(n+1)!}{k!\,(n-k+1)!}\\
&=\binom{n+1}{k}.
\end{align*}
$$
:::

We can also give an elegant combinatorial proof of Pascal's identity.

:::{admonition} A combinatorial proof of {prf:ref}`Thm:Series:Pascal`
:class: tudproof, dropdown

Consider a society with a chair person and $n$ other members. They have decided to hold an election of a committee consisting of $k$ members. Then there are $\displaystyle\binom{n+1}{k}$ possibilities to select those $k$ members out of the $n+1$ members (including the chair person) of the society.

Now we distinguish two cases: the chair person is selected to be part of the committee or not. If the chair person will be a member of the committee, the other $k-1$ members should be elected from the other $n$ members. If the chair person will not be a member of the committee, all $k$ members of the committee should be elected from the other $n$ members. Therefore, the number of possibilities equals $\displaystyle\binom{n}{k-1}+\binom{n}{k}$.

This proves that $\displaystyle\binom{n+1}{k}=\binom{n}{k-1}+\binom{n}{k}$.
:::

So, what do the binomial coefficients and Pascal's triangle have to do with series?

Well consider the expansion of $(a+b)^n$ for $n=0,1,2,\ldots$:

$$
\begin{align*}
(a+b)^0&=1,\\[2.5mm]
(a+b)^1&=a+b,\\[2.5mm]
(a+b)^2&=a^2+2ab+b^2,\\[2.5mm]
(a+b)^3&=a^3+3a^2b+3ab^2+b^3,\\[2.5mm]
(a+b)^4&=a^4+4a^3b+6a^2b^2+4ab^3+b^4,\\[2.5mm]
\text{etcetera.}
\end{align*}
$$

As you may notice, each term in the expansion of $(a+b)^n$ has a coefficient which is a binomial coefficient occurring in Pascal's triangle. For example, the coefficient of the term $a^2b^2$ in the expansion of $(a+b)^4$ is $6$, which is equal to $\displaystyle\binom{4}{2}$, and corresponds with the third number ($k=2$) in the fifth row ($n=4$) of Pascal's triangle.

Pascal's triangle can thus be used to find the coefficients of the terms in the expansion of $(a+b)^n$ for $n=0,1,2,\ldots$.

In general, the expansion of the binomial $(a+b)^n$ is given by the **binomial theorem**:

::::::{prf:theorem} Binomial theorem
:label: Thm:Series:BinomialTheorem

$$
(a+b)^n=\sum_{k=0}^n\binom{n}{k}a^{n-k}b^k=\sum_{k=0}^n\binom{n}{k}a^kb^{n-k},\quad n=0,1,2,\ldots
$$

::::::

:::{admonition} Proof of {prf:ref}`Thm:Series:BinomialTheorem`
:class: tudproof, dropdown

We use {prf:ref}`induction <Thm:Algebra:Induction>`.

For $n=0$ the formula reads $(a+b)^0=1=\displaystyle\binom{0}{0}a^0b^0$ which is true by definition. 

Now, suppose that the formula is true for a certain value of $n$, then we have:

$$
\begin{align*}
(a+b)^{n+1}&=(a+b)(a+b)^n \\
&=(a+b)\sum_{k=0}^n\binom{n}{k}a^{n-k}b^k\\
&=\sum_{k=0}^n\binom{n}{k}a^{n-k+1}b^k+\sum_{k=0}^n\binom{n}{k}a^{n-k}b^{k+1}\\
&=\sum_{k=0}^n\binom{n}{k}a^{n-k+1}b^k+\sum_{k=1}^{n+1}\binom{n}{k-1}a^{n-k+1}b^k\\
&=a^{n+1}+\sum_{k=1}^n\left(\binom{n}{k}+\binom{n}{k-1}\right)a^{n-k+1}b^k+b^{n+1}\\
&=a^{n+1}+\sum_{k=1}^n\binom{n+1}{k}a^{n+1-k}b^k+b^{n+1} \\
&=\sum_{k=0}^{n+1}\binom{n+1}{k}a^{n+1-k}b^k.
\end{align*}
$$
Since this is exactly the formula with $n$ replaced by $n+1$, this proves the theorem.
:::

::::::{prf:example}
:label: Ex:Series:BinomialTheorem

To expand $(1+x)^7$ we can use the binomial theorem with $a=1$, $b=x$ and $n=7$, which gives

$$
\begin{align*}
(1+x)^7 &= \sum_{k=0}^7\binom{7}{k}(1)^{7-k}x^k \\
&= \binom{7}{0}+\binom{7}{1}x+\binom{7}{2}x^2+\binom{7}{3}x^3\\
&{}\quad{}+\binom{7}{4}x^4+\binom{7}{5}x^5+\binom{7}{6}x^6+\binom{7}{7}x^7.
\end{align*}
$$

Using the eighth row ($n=7$) of Pascal's triangle, see {numref}`Fig:Series:PascalsTriangle`, we can find the binomial coefficients $\binom{7}{0}=1$, $\binom{7}{1}=7$, $\binom{7}{2}=21$, $\binom{7}{3}=35$, $\binom{7}{4}=35$, $\binom{7}{5}=21$, $\binom{7}{6}=7$ and $\binom{7}{7}=1$. This gives

$$
(1+x)^7=1+7x+21x^2+35x^3+35x^4+21x^5+7x^6+x^7.
$$

::::::

::::::::{admonition} Fibonacci numbers and Pascal's triangle
:class: bonus, dropdown

The {prf:ref}`Fibonacci numbers <Def:Sequences:FibonacciSequence>` appear in Pascal's triangle as follows:

:::{applet}
:url: calculus/binomial_series/Pascal’s_triangle_and_the_Fibonacci_numbers
:name: Fig:Series:FibonacciPascal
:class: dark-light
:nonumber:

The Fibonacci numbers appearing in the first $N$ rows of Pascal's triangle. The numbers between brackets on the left indicate the value of $n$. Use the slider to generate more or less rows.
:::

The finite summations leading to a Fibonacci number can be written as $F_n=\displaystyle\sum_{k=0}^{\lfloor\frac{n-1}{2}\rfloor}\binom{n-k-1}{k}$ for $n=1,2,3,\ldots$. Here $\lfloor{\alpha}\rfloor$ denotes the greatest integer less than or equal to $\alpha$. This is equivalent to

:::{math}
:label: Eq:Series:FibonacciPascal1

F_{2n-1}=\sum_{k=0}^{n-1}\binom{2n-k-2}{k}\quad\text{and}\quad F_{2n}=\sum_{k=0}^n\binom{2n-k-1}{k}

:::

for $n=1,2,3,\ldots$. The proof is by {prf:ref}`induction <Thm:Algebra:Induction>`. For $n=1$ we have 

$$
F_1=\displaystyle\binom{0}{0}=1\quad\text{and}\quad F_2=\displaystyle\sum_{k=0}^1\binom{1-k}{k}=\binom{1}{0}+\binom{0}{1}=1.
$$

Now we assume that Equation {eq}`Eq:Series:FibonacciPascal1` holds for a certain value of $n$. Then we have using {prf:ref}`Thm:Series:Pascal`

$$
\begin{align*}
F_{2n+1}&=F_{2n}+F_{2n-1}\\
&=\sum_{k=0}^n\binom{2n-k-1}{k}+\sum_{k=0}^{n-1}\binom{2n-k-2}{k} \\
&=1+\sum_{k=1}^n\binom{2n-k-1}{k}+\sum_{k=1}^n\binom{2n-k-1}{k-1}\\
&=1+\sum_{k=1}^n\left(\binom{2n-k-1}{k}+\binom{2n-k-1}{k-1}\right)\\
&=1+\sum_{k=1}^n\binom{2n-k}{k}\\
&=\sum_{k=0}^n\binom{2n-k}{k}
\end{align*}
$$

and

$$
\begin{align*}
F_{2n+2}&=F_{2n+1}+F_{2n} \\
&=\sum_{k=0}^{n+1}\binom{2n-k}{k}+\sum_{k=0}^n\binom{2n-k-1}{k} \\
&=1+\sum_{k=1}^{n+1}\binom{2n-k}{k}+\sum_{k=1}^{n+1}\binom{2n-k}{k-1}\\
&=1+\sum_{k=1}^{n+1}\left(\binom{2n-k}{k}+\binom{2n-k}{k-1}\right)\\
&=1+\sum_{k=1}^{n+1}\binom{2n-k+1}{k}\\
&=\sum_{k=0}^{n+1}\binom{2n-k+1}{k}.
\end{align*}
$$

Note that these formulas equal those in Equation {eq}`Eq:Series:FibonacciPascal1` with $n$ replaced by $n+1$. This proves that Equation {eq}`Eq:Series:FibonacciPascal1` holds for all $n=1,2,3,\ldots$.

Using these results, we can also prove that for each $m\in\mathbb{N}$ we have

:::{math}
:label: Eq:Series:FibonacciPascal2

F_{m+2n}=\sum_{k=0}^n\binom{n}{k}F_{m+k},\quad n=1,2,3,\ldots.

:::

Again we use {prf:ref}`induction <Thm:Algebra:Induction>`. For $n=1$ we have: $F_{m+2}=\displaystyle\sum_{k=0}^1\binom{1}{k}F_{m+k}=F_m+F_{m+1}$ which is true. Now we assume that Equation {eq}`Eq:Series:FibonacciPascal2` holds for a certain value of $n$ and each $m\in\mathbb{N}$. Then we have

$$
\begin{align*}
F_{m+2n+2}&=F_{m+2n}+F_{m+2n+1}\\
&=\sum_{k=0}^n\binom{n}{k}F_{m+k}+\sum_{k=0}^n\binom{n}{k}F_{m+k+1}\\
&=F_m+\sum_{k=1}^n\binom{n}{k}F_{m+k}+\sum_{k=1}^{n+1}\binom{n}{k-1}F_{m+k}\\
&=F_m+\sum_{k=1}^n\binom{n}{k}F_{m+k}+\sum_{k=1}^n\binom{n}{k-1}F_{m+k}+F_{m+n+1}\\
&=F_m+\sum_{k=1}^n\left(\binom{n}{k}+\binom{n}{k-1}\right)F_{m+k}+F_{m+n+1}\\
&=F_m+\sum_{k=1}^n\binom{n+1}{k}F_{m+k}+F_{m+n+1}\\
&=\sum_{k=0}^{n+1}\binom{n+1}{k}F_{m+k}.
\end{align*}
$$

This is the original formula with $n$ replaced by $n+1$, which proves that Equation {eq}`Eq:Series:FibonacciPascal2` holds for all $n=1,2,3,\ldots$.
:::

The special case $m=0$ of Equation {eq}`Eq:Series:FibonacciPascal2` reads

$$
F_{2n}=\displaystyle\sum_{k=0}^n\binom{n}{k}F_k,\quad n=1,2,3,\ldots.
$$

::::::::

## Binomial series

In {prf:ref}`Ex:Series:BinomialTheorem` we have seen that the binomial theorem can be used to expand $(1+x)^7$. In that case we achieve a _finite_ expansion of $(1+x)^7$. If we set $f(x)=(1+x)^7$, and derive the Taylor series expansion of $f$ around $x=0$, the first step is determining the derivatives of $f$:

$$
\begin{align*}
f(x) &= (1+x)^7,\\[2.5mm]
f'(x) &= 7(1+x)^6,\\[2.5mm]
f''(x) &= 7\cdot6(1+x)^5,\\[2.5mm]
f^{(3)}(x) &= 7\cdot6\cdot5(1+x)^4,\\[2.5mm]
f^{(4)}(x) &= 7\cdot6\cdot5\cdot4(1+x)^3,\\[2.5mm]
f^{(5)}(x) &= 7\cdot6\cdot5\cdot4\cdot3(1+x)^2,\\[2.5mm]
f^{(6)}(x) &= 7\cdot6\cdot5\cdot4\cdot3\cdot2(1+x),\\[2.5mm]
f^{(7)}(x) &= 7\cdot6\cdot5\cdot4\cdot3\cdot2\cdot1,\\[2.5mm]
f^{(n)}(x) &= 0\quad\text{for }n=8,9,10,\ldots.
\end{align*}
$$

Substituting $x=0$ gives 

$$
\begin{align*}
f(0) &= 1 = \dfrac{7!}{7!} ,\\
f'(0) &= 7 = \dfrac{7!}{6!} ,\\
f''(0) &= 7\cdot6 = \dfrac{7!}{5!} ,\\
f^{(3)}(0) &= 7\cdot6\cdot5 = \dfrac{7!}{4!} ,\\
f^{(4)}(0) &= 7\cdot6\cdot5\cdot4 = \dfrac{7!}{3!} ,\\
f^{(5)}(0) &= 7\cdot6\cdot5\cdot4\cdot3 = \dfrac{7!}{2!} ,\\
f^{(6)}(0) &= 7\cdot6\cdot5\cdot4\cdot3\cdot2 = \dfrac{7!}{1!} ,\\
f^{(7)}(0) &= 7\cdot6\cdot5\cdot4\cdot3\cdot2\cdot1 = \dfrac{7!}{0!} ,\\
f^{(n)}(0) &= 0\quad\text{for }n=8,9,10,\ldots.
\end{align*}
$$

This means that the Taylor series expansion of $f$ around $x=0$ is given by

$$
\sum_{n=0}^{\infty}\frac{f^{(n)}(0)}{n!}x^n=\sum_{n=0}^7\frac{7!}{(7-n)!\,n!}x^n=\sum_{n=0}^7\binom{7}{n}x^n,
$$

which is exactly the same as the expansion of $(1+x)^7$ given by the binomial theorem in {prf:ref}`Ex:Series:BinomialTheorem`.

Now, what happens if we replace the exponent $7$ by an arbitrary real number $\alpha$? Can we still find a Taylor series expansion of the function $f(x)=(1+x)^{\alpha}$ around $x=0$?

To that end, consider the function $f(x)=(1+x)^{\alpha}$ with $\alpha\in\mathbb{R}$. then we have

$$
\begin{align*}
f(x) &= (1+x)^{\alpha},\\[2.5mm]
f'(x) &= \alpha(1+x)^{\alpha-1}, \\[2.5mm]
f''(x) &= \alpha(\alpha-1)(1+x)^{\alpha-2}, \\[2.5mm]
f^{(3)}(x) &= \alpha(\alpha-1)(\alpha-2)(1+x)^{\alpha-3}, \\[2.5mm]
&\text{etcetera.}
\end{align*}
$$

This implies that $f(0)=1$ and 

$$
f^{(n)}(0)=\alpha(\alpha-1)(\alpha-2)\cdots(\alpha-n+1)\quad\text{for }n=1,2,3,\ldots
$$

As a consequence, the Taylor series expansion $\displaystyle\sum_{n=0}^{\infty}c_nx^n$ of $f$ around $x=0$ is given by the coefficients $c_0=1$ and 

$$
c_n=\frac{f^{(n)}(0)}{n!}=\frac{\alpha(\alpha-1)(\alpha-2)\cdots(\alpha-n+1)}{n!}\quad\text{for }n=1,2,3,\ldots
$$

If $\alpha$ would be a nonnegative integer, then we can write

$$
c_n = \frac{\alpha!}{n!\,(n-\alpha)!} = \binom{\alpha}{n}\quad\text{for }n=0,1,2,\ldots,\alpha.
$$

However, if $\alpha$ is not a nonnegative integer, then the coefficients $c_n$ are not given by the binomial coefficients $\displaystyle\binom{\alpha}{n}$ defined in Equation {eq}`Eq:Series:BinomialCoefficient` as these binomial coefficients are only defined for nonnegative integers. However, we can generalise the definition of the binomial coefficients to arbitrary real numbers $\alpha$ as follows:

:::{math}
:label: Eq:Series:BinomialCoefficients

\binom{\alpha}{0}=1,\quad\binom{\alpha}{n}=\frac{\alpha(\alpha-1)(\alpha-2)\cdots(\alpha-n+1)}{n!},\quad n=1,2,3,\ldots,
:::

In that case, we have a short and precise form for the Taylor series expansion of $(1+x)^{\alpha}$ around $x=0$:

::::::{prf:theorem} Binomial series
:label: Thm:Series:BinomialSeries

If $\alpha\in\mathbb{R}$, then we have for $|x| < 1$

$$
\begin{align*}
(1+x)^{\alpha}&=\sum_{n=0}^{\infty}\binom{\alpha}{n}x^n\\
&=1+\frac{\alpha}{1!}x+\frac{\alpha(\alpha-1)}{2!}x^2+\frac{\alpha(\alpha-1)(\alpha-2)}{3!}x^3+\cdots.
\end{align*}
$$

This Taylor series expansion of $(1+x)^{\alpha}$ around $x=0$ is called a **binomial series**.

::::::

:::{admonition} Proof of {prf:ref}`Thm:Series:BinomialSeries`
:class: tudproof, dropdown, full-width-dropdown

The proof of this theorem is by construction of the Taylor series expansion of $f(x)=(1+x)^{\alpha}$ around $x=0$ as we have done above. Then it remains to show that the radius of convergence of this Taylor series expansion equals $R=1$ and that its sum equals $(1+x)^{\alpha}$.

In order to see that the radius of convergence equals $R=1$, we apply the ratio test. For $x\neq0$ let $a_n=\displaystyle\binom{\alpha}{n}x^n$, then we have:

$$
\begin{align*}
\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|&=\lim\limits_{n\to\infty}\left|\binom{\alpha}{n+1}x^{n+1}\Big/\binom{\alpha}{n}x^n\right|\\
&=\lim\limits_{n\to\infty}\left|\frac{\alpha(\alpha-1)(\alpha-2)\cdots(\alpha-n+1)(\alpha-n)}{\alpha(\alpha-1)(\alpha-2)\cdots(\alpha-n+1)}\frac{n!}{(n+1)!}x\right|\\
&=\lim\limits_{n\to\infty}\left|\frac{\alpha-n}{n+1}x\right|\\
&=|x|.
\end{align*}
$$

This shows that the radius of convergence equals $R=1$.

It is not easy to show that the binomial series converges to $(1+x)^{\alpha}$ using {prf:ref}`Taylor's theorem <Thm:Series:TaylorSum>`. Instead we define for $|x| < 1$

$$
f(x)=\sum_{n=0}^{\infty}\binom{\alpha}{n}x^n=1+\frac{\alpha}{1!}x+\frac{\alpha(\alpha-1)}{2!}x^2+\frac{\alpha(\alpha-1)(\alpha-2)}{3!}x^3+\cdots.
$$

Then, we use {prf:ref}`Thm:Series:DifferentiationIntegration` to obtain that

$$
f'(x)=\sum_{n=1}^{\infty}\binom{\alpha}{n}nx^{n-1}.
$$

Now we have

$$
\begin{align*}
(1+x)f'(x)&=\sum_{n=1}^{\infty}\binom{\alpha}{n}nx^{n-1}+\sum_{n=1}^{\infty}\binom{\alpha}{n}nx^n\\
&=\sum_{n=0}^{\infty}\binom{\alpha}{n+1}(n+1)x^n+\sum_{n=1}^{\infty}\binom{\alpha}{n}nx^n.
\end{align*}
$$

Using Equation {eq}`Eq:Series:BinomialCoefficients` we find that

$$
(n+1)\binom{\alpha}{n+1}=\frac{\alpha(\alpha-1)(\alpha-2)\cdots(\alpha-n)}{n!}=(\alpha-n)\binom{\alpha}{n},
$$

which implies that

$$
(1+x)f'(x)=\alpha+\sum_{n=1}^{\infty}\left((\alpha-n)\binom{\alpha}{n}+n\binom{\alpha}{n}\right)x^n=\alpha+\sum_{n=1}^{\infty}\alpha\binom{\alpha}{n}x^n=\alpha\sum_{n=0}^{\infty}\binom{\alpha}{n}x^n=\alpha f(x).
$$

Hence, we have: $(1+x)f'(x)=\alpha f(x)$.

Now we define $g(x)=\dfrac{f(x)}{(1+x)^{\alpha}}$ for $|x| < 1$. Then we have

$$
g'(x)=\frac{(1+x)^{\alpha}f'(x)-f(x)\cdot\alpha(1+x)^{\alpha-1}}{(1+x)^{2\alpha}}=\frac{(1+x)^{\alpha-1}\left((1+x)f'(x)-\alpha f(x)\right)}{(1+x)^{2\alpha}}=0.
$$

This implies that $g(x)$ is equal to a constant $C$. Now $f(0)=1$ implies that

$$
C=g(0)=\frac{f(0)}{(1+0)^{\alpha}}=\frac{1}{1}=1.
$$

We conclude that $g(x)=1$ for $|x| < 1$, which implies that $\dfrac{f(x)}{(1+x)^{\alpha}}=1$ and therefore $f(x)=(1+a)^{\alpha}$ for $|x| < 1$.
:::

:::{prf:remark}
:label: Rmk:Series:BinomialSeries

Note that if $\alpha$ is a nonnegative integer, the series equals the polynomial $(1+x)^{\alpha}$ and converges for all $x\in\mathhb{R}$. In that case the radius of convergence is $R=\infty$.

For other values of $\alpha$ the series absolutely converges for $|x|<1$.

The convergence for $|x|=1$ depends on the value of $\alpha$. Without further proof, the following results hold:

- At $x=1$ the binomial series converges absolutely if $\alpha>0$, converges conditionally if $-1<\alpha\leq0$, and diverges if $\alpha\leq-1$.

- At $x=-1$ the binomial series converges absolutely if $\alpha>0$ and diverges if $\alpha\leq0$.

:::

::::{prf:example}
:label: Ex:Series:BinomialSeriesSqrt

Consider $\displaystyle\sqrt{1+x}=(1+x)^{\frac{1}{2}}=\sum_{n=0}^{\infty}\binom{\frac{1}{2}}{n}x^n$ for $|x|<1$. Then we have

$$
\begin{align*}
\binom{\frac{1}{2}}{0} &=1, \\
\binom{\frac{1}{2}}{1} &= \frac{1}{2}, \\
\binom{\frac{1}{2}}{2} &= \frac{\frac{1}{2}\left(\frac{1}{2}-1\right)}{2!}=-\frac{1}{8},\\
\binom{\frac{1}{2}}{3} &= \frac{\frac{1}{2}\left(\frac{1}{2}-1\right)\left(\frac{1}{2}-2\right)}{3!}=\frac{1}{16},\\
\binom{\frac{1}{2}}{4} &= \frac{\frac{1}{2}\left(\frac{1}{2}-1\right)\left(\frac{1}{2}-2\right)\left(\frac{1}{2}-3\right)}{4!}=-\frac{5}{128},\\
\end{align*}
$$

and so on. Therefore:

$$
\begin{align*}
\sqrt{1+x}&=(1+x)^{\frac{1}{2}} \\
&=\sum_{n=0}^{\infty}\binom{\frac{1}{2}}{n}x^n\\
&=1+\frac{1}{2}x-\frac{1}{8}x^2+\frac{1}{16}x^3-\frac{5}{128}x^4+\cdots,
\end{align*}
$$

provided that $|x|<1$.

::::

::::{prf:example}
:label: Ex:Series:BinomialSeriesSqrtInverse

Consider $\displaystyle\frac{1}{\sqrt{1+x}}=(1+x)^{-\frac{1}{2}}=\sum_{n=0}^{\infty}\binom{-\frac{1}{2}}{n}x^n$ for $|x|<1$. Then we have

$$
\begin{align*}
\binom{-\frac{1}{2}}{0} &= 1, \\
\binom{-\frac{1}{2}}{1} &= -\frac{1}{2}, \\
\binom{-\frac{1}{2}}{2} &= \frac{-\frac{1}{2}\left(-\frac{1}{2}-1\right)}{2!}=\frac{3}{8},\\
\binom{-\frac{1}{2}}{3} &= \frac{-\frac{1}{2}\left(-\frac{1}{2}-1\right)\left(-\frac{1}{2}-2\right)}{3!}=-\frac{5}{16},\\
\end{align*}
$$

and so on. Therefore

$$
\begin{align*}
\frac{1}{\sqrt{1+x}} &= (1+x)^{-\frac{1}{2}} \\
&= \sum_{n=0}^{\infty}\binom{-\frac{1}{2}}{n}x^n \\
&= 1-\frac{1}{2}x+\frac{3}{8}x^2-\frac{5}{16}x^3+\cdots,
\end{align*}
$$

provided that $|x|<1$.

::::

:::{prf:example}
:label: Ex:Series:BinomialSeriesArcsinArccos

Replacing $x$ by $-x^2$ in the {prf:ref}`Ex:Series:BinomialSeriesSqrtInverse` we find that 

$$
\frac{1}{\sqrt{1-x^2}}=\sum_{n=0}^{\infty}(-1)^n\binom{-\frac{1}{2}}{n}x^{2n}=1+\frac{1}{2}x^2+\frac{3}{8}x^4+\frac{5}{16}x^6+\cdots
$$

for $|-x^2| < 1\;\;\Longleftrightarrow\;\;|x| < 1$. Using {prf:ref}`term-by-term integration <Thm:Series:DifferentiationIntegration>`, we obtain:

$$
\arcsin(x)=\int\frac{1}{\sqrt{1-x^2}}\,dx=C+\sum_{n=0}^{\infty}(-1)^n\binom{-\frac{1}{2}}{n}\frac{x^{2n+1}}{2n+1}
$$ 
 
for $|x| < 1$ and since $\arcsin(0)=0$ we conclude that $C=0$.

Similarly, we obtain:

$$
\arccos(x)=-\int\frac{1}{\sqrt{1-x^2}}\,dx=K-\sum_{n=0}^{\infty}(-1)^n\binom{-\frac{1}{2}}{n}\frac{x^{2n+1}}{2n+1}
$$ 
 
for $|x| < 1$ and since $\arccos(0)=\frac{1}{2}\pi$ we conclude that $K=\frac{1}{2}\pi$.

Hence we have

$$
\arcsin(x)=\sum_{n=0}^{\infty}(-1)^n\binom{-\frac{1}{2}}{n}\frac{x^{2n+1}}{2n+1},\quad|x| < 1
$$

and

$$
\arccos(x)=\frac{1}{2}\pi-\sum_{n=0}^{\infty}(-1)^n\binom{-\frac{1}{2}}{n}\frac{x^{2n+1}}{2n+1},\quad|x| < 1.
$$ 

:::

:::{note}
The results of {prf:ref}`Ex:Series:BinomialSeriesArcsinArccos` imply that

$$
\arcsin(x)+\arccos(x)=\frac{1}{2}\pi
$$

for $|x| < 1$. You can easily check that it also holds for $|x|=1$.
:::

The binomial series can be used to evaluate limits as we show in the following example.

::::::{prf:example}
:label: Ex:Series:BinomialSeriesApplication1

Using $\displaystyle\sqrt{1+x^2}=\sum_{n=0}^{\infty}\binom{\frac{1}{2}}{n}x^{2n}=1+\tfrac{1}{2}x^2-\tfrac{1}{8}x^4+\tfrac{1}{16}x^6+\cdots$ for $|x|<1$ we find that

$$
\begin{align*}
\lim\limits_{x\to 0}\frac{\sqrt{1+x^2}-1-\frac{1}{2}x^2}{x^4} &= \lim\limits_{x\to 0}\frac{1+\frac{1}{2}x^2-\frac{1}{8}x^4+\frac{1}{16}x^6+\cdots-1-\frac{1}{2}x^2}{x^4} \\
&= \lim\limits_{x\to 0}\frac{-\frac{1}{8}x^4+\frac{1}{16}x^6+\cdots}{x^4} \\
&= \lim\limits_{x\to 0}\left(-\frac{1}{8}+\frac{1}{16}x^2+\cdots\right)\\
&=-\frac{1}{8}.
\end{align*}
$$

::::::

The binomial series can also be used to approximate certain integrals as we show in the following example.

::::::{prf:example}
:label: Ex:Series:BinomialSeriesApplication2

Using $\displaystyle\sqrt{1+x^3}=\sum_{n=0}^{\infty}\binom{\frac{1}{2}}{n}x^{3n}$ for $|x|<1$ we find that

$$
\begin{align*}
\int_0^{\frac{1}{2}}\sqrt{1+x^3}\,dx &= \int_0^{\frac{1}{2}}\sum_{n=0}^{\infty}\binom{\frac{1}{2}}{n}x^{3n}\,dx \\
&= \sum_{n=0}^{\infty}\int_0^{\frac{1}{2}}\binom{\frac{1}{2}}{n}x^{3n}\,dx \\
&= \sum_{n=0}^{\infty}\binom{\frac{1}{2}}{n}\int_0^{\frac{1}{2}}x^{3n}\,dx \\
&= \sum_{n=0}^{\infty}\binom{\frac{1}{2}}{n}\frac{(\frac{1}{2})^{3n+1}}{3n+1} \\
&= \frac{1}{2}+\frac{1}{128}-\frac{1}{7168}+\cdots \\
&= 0.507678\ldots
\end{align*}
$$

::::::

::::{question}
:type: multiple-choice
:variant: single-select
:admonition:
:class: question
:showanswer:
:columns: 1 1 1 1

For which values of $\alpha$ does the binomial series $\displaystyle\sum_{n=0}^{\infty}\binom{\alpha}{n}x^n$ of $(1+x)^{\alpha}$ consist of only finitely many nonzero terms?
---
[ ] For every real number $\alpha$.
> For example, for $\alpha=\frac{1}{2}$ none of the coefficients $\binom{\frac{1}{2}}{n}$ is zero, so the series does not terminate.
[x] Only for $\alpha=0,1,2,3,\ldots$
> For a nonnegative integer $\alpha$, the coefficient $\binom{\alpha}{n}$ contains the factor $\alpha-\alpha=0$ as soon as $n>\alpha$, so the series reduces to the polynomial from the binomial theorem.
[ ] Only for $\alpha>0$.
> For $\alpha=\frac{1}{2}$ we have $\alpha>0$, but the series still has infinitely many nonzero terms.
[ ] Only for $\alpha<0$.
> For negative $\alpha$, such as $\alpha=-1$, we obtain $\sum_{n=0}^{\infty}(-1)^nx^n$, which is an infinite series.
---
Take a moment to reflect: why does the binomial series for a non-integer $\alpha$ have radius of convergence $1$?
::::

## Grasple exercises

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/ff04d62c-f8f6-45e5-82ac-de382a0a5a79?id=65013
:label: Grasple:65013
:dropdown:
:description: Find the first coefficients of the Taylor series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/f16ac366-f182-4c88-b864-0fc0d7c1c236?id=65010
:label: Grasple:65010
:dropdown:
:description: Find the first coefficients of the Taylor series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/8b6cae8a-9b60-4ea1-8c4e-bb941ddd81db?id=64950
:label: Grasple:64950
:dropdown:
:description: Find specific coefficients of the Taylor series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/a8bfcb89-2b55-4e42-a778-f40737569b71?id=65016
:label: Grasple:65016
:dropdown:
:description: Find the first coefficients of the Taylor series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/e1a9ecda-90c1-4b89-bf2c-148bdedc2357?id=65021
:label: Grasple:65021
:dropdown:
:description: Find the first coefficients of the Taylor series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/7e0a06f2-33e9-4508-816d-f3d748807a99?id=79710
:label: Grasple:79710
:dropdown:
:description: Find the sixth-order Taylor polynomial of $f(x)$ and $f^6(0)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/beb5d365-c36f-4a31-8d3c-5f995649d903?id=79706
:label: Grasple:79706
:dropdown:
:description: Find the first coefficients of the Taylor series of $\displaystyle\frac{1}{\sqrt{1-t^2}}$ and $\arcsin(x)$.

::::

### Applications of binomial series

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/8c15e950-28b9-44e7-85c8-9931a9f8ca16?id=65023
:label: Grasple:65023
:dropdown:
:description: Use Taylor series to evaluate the limit.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/be6504b0-059c-4d80-9ff3-16941cd4b2de?id=64946
:label: Grasple:64946
:dropdown:
:description: Use a binomial series to approximate an integral.

::::
