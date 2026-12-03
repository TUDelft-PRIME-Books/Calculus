(Sec:Series:TestsForGeneralSeries)=
# Tests for general series

## Introduction

With the exception of the {prf:ref}`test for divergence <Thm:Series:GeneralTermCorollary>`, all tests that we have seen so far have limited applicability.

In this section we will give some tests that can be used to determine whether a general series is absolutely convergent or divergent. These tests work for all series, but they are not always conclusive.

Because taking the absolute value of the terms of a series creates a new series with only positive terms, we can apply the tests for positive series from {numref}`Sec:Series:PositiveSeries` to determine whether the original series is absolutely convergent.

However, we cannot conclude that the original series is divergent if the series created by taking the absolute value of the terms is divergent. This is shown in the next example.

:::{prf:example}
:label: Ex:Series:NoConclusionFromAbsoluteValue

Consider the series $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n}$.

If we take the absolute value of the terms of the series $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n}$, we get the *harmonic series* $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n}$, which is a divergent $p$-series with $p=1$ by {prf:ref}`Thm:Series:pSeries`. So we conclude that the series $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n}$ is not absolutely convergent.

It would be false to conclude at this moment that the series $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n}$ is divergent, because it may be conditionally convergent.

Note that the series $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n}$ is an alternating series. Using {prf:ref}`Thm:Series:AlternatingSeriesTest` with $b_n=\dfrac{1}{n}$, we conclude that the series $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n}$ is convergent.

This means, by {prf:ref}`Def:Series:RelativeConvergence`, that the series $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n}$ is conditionally convergent, and not divergent.
:::

In conclusion:

:::{prf:remark}
If the series $\displaystyle\sum|a_n|$ is divergent, then the series $\displaystyle\sum a_n$ is not absolutely convergent, but it might still be convergent or divergent.
:::

This means that you have to be careful when you apply a test from {numref}`Sec:Series:SpecialSeries` or {numref}`Sec:Series:PositiveSeries` to determine whether a series is absolutely convergent. If the test concludes that the series $\displaystyle\sum|a_n|$ is divergent, then you cannot conclude that the original series $\displaystyle\sum a_n$ is divergent, since it might still be conditionally convergent. This means you might have to apply other tests to make conclusions.

Luckily, there are some tests that can be applied to determine whether a series is absolutely convergent or divergent, and only in some special cases you have to use a test from {numref}`Sec:Series:SpecialSeries` or {numref}`Sec:Series:PositiveSeries` to determine whether a series is absolutely convergent. These tests are the ratio test and the root test, which we will discuss in the next two subsections. 

## The ratio test

We start with the *ratio test*:

::::::{prf:Theorem} Ratio test
:label: Thm:Series:RatioTest

Consider the series $\displaystyle\sum a_n$. Then

1) If $\displaystyle\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|=L<1$, then the series $\displaystyle\sum a_n$ is absolutely convergent;

2) If $\displaystyle\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|=L>1$ or $\displaystyle\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|=\infty$, then the series $\displaystyle\sum a_n$ is divergent.

::::::

:::{prf:remark}
In all other cases, such as $\displaystyle\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|=1$ the test is inconclusive: the series $\displaystyle\sum a_n$ might be absolutely convergent, conditionally convergent, or divergent. See {prf:ref}`Ex:Series:RatioTest3` and {prf:ref}`Ex:Series:RatioTest4`.
:::

::::::{note}
Sometimes the ratio test is called **d'Alembert's criterion**, named after the French mathematician  [Jean-Baptiste le Rond d'Alembert (1717-1783)](https://en.wikipedia.org/wiki/Jean_le_Rond_d%27Alembert).
::::::

:::{admonition} Proof of {prf:ref}`Thm:Series:RatioTest`
:class: tudproof, dropdown

1) If $\displaystyle\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|=L<1$ we can choose a number $r$ such that $L<r<1$. Then $\displaystyle\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|=L$ implies that there exists an integer $N$ such that $\displaystyle\left|\frac{a_{n+1}}{a_n}\right| < r$ for all $n\geq N$ or equivalently $|a_{n+1}| < |a_n|r$ for all $n\geq N$. Hence we have:

   $$
   \begin{align*}
   &|a_{N+1}| < |a_N|r,\quad |a_{N+2}| < |a_{N+1}|r < |a_N|r^2,\\
   &{}\quad|a_{N+3}| < |a_{N+2}|r < |a_N|r^3,\quad\ldots
   \end{align*}
   $$
  
   So we have: $|a_{N+k}| < |a_N|r^k$ for $k=1,2,3,\ldots$. Now the series $\displaystyle\sum_{k=1}^{\infty}|a_N|r^k$ is convergent because it is a geometric series with common ratio $r$ and $0 < r < 1$. This implies that the series $\displaystyle\sum_{n=N+1}^{\infty}|a_n|=\sum_{k=1}^{\infty}|a_{N+k}|$ is convergent by the {prf:ref}`comparison test <Thm:Series:DirectComparisonTest>`. Hence the series $\displaystyle\sum|a_n|$ is convergent.

2) If $\displaystyle\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|=L>1$ or $\displaystyle\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|=\infty$, then the ratio $\displaystyle\left|\frac{a_{n+1}}{a_n}\right|$ will eventually be greater than $1$, that is: there exists an integer $N$ such that $\displaystyle\left|\frac{a_{n+1}}{a_n}\right|>1$ for all $n\geq N$. This implies $|a_{n+1}|>|a_n|$ for all $n\geq N$ and therefore $\lim\limits_{n\to\infty}a_n\neq0$. This implies that the series $\displaystyle\sum|a_n|$ is convergent by the {prf:ref}`test for divergence <Thm:Series:GeneralTermCorollary>`.

:::

After the neat proof above, we turn to some examples to show how to apply the ratio test in practice. Note that the ratio test can be applied to all series, but it is not always conclusive, so you might have to apply other tests if the ratio test is inconclusive.

:::{prf:example}
:label: Ex:Series:RatioTest1

Consider the alternating series $\displaystyle\sum_{n=0}^{\infty}(-1)^n\frac{2n+1}{2^n}$.

Let $a_n=\displaystyle(-1)^n\frac{2n+1}{2^n}$, then we have:

$$
\begin{align*}
\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|&=\lim\limits_{n\to\infty}\left|(-1)^{n+1}\frac{2n+3}{2^{n+1}}\cdot(-1)^n\frac{2^n}{2n+1}\right|\\
&=\lim\limits_{n\to\infty}\frac{2n+3}{2n+1}\cdot\frac{1}{2} \\
&=\frac{1}{2} \\
&<1.
\end{align*}
$$

This implies that the series is absolutely convergent.

:::

:::{prf:example}
:label: Ex:Series:RatioTest2
Consider the series $\displaystyle\sum_{n=0}^{\infty}\frac{n!}{5^n}$.

Let $a_n=\displaystyle\frac{n!}{5^n}$, then we have:

$$
\begin{align*}
\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right| &= \lim\limits_{n\to\infty}\left|\frac{(n+1)!}{5^{n+1}}\cdot\frac{5^n}{n!}\right| \\
&=\lim\limits_{n\to\infty}\frac{1}{5}(n+1) \\
&=\infty.
\end{align*}
$$
 
This implies that the series is divergent.
::::::

:::{prf:example}
:label: Ex:Series:RatioTest3

In order to show that the ratio test cannot be conclusive if $\displaystyle\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|=1$, consider the divergent series $\displaystyle\sum_{n=1}^{\infty}a_n$ with $a_n=\dfrac{1}{n}$ and the convergent series $\displaystyle\sum_{n=1}^{\infty}b_n$ with $b_n=\dfrac{1}{n^2}$. Note that

$$
\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|=\lim\limits_{n\to\infty}\frac{\dfrac{1}{n+1}}{\dfrac{1}{n}}=\lim\limits_{n\to\infty}\frac{n}{n+1}=1
$$

and

$$
\lim\limits_{n\to\infty}\left|\frac{b_{n+1}}{b_n}\right|=\lim\limits_{n\to\infty}\frac{\dfrac{1}{(n+1)^2}}{\dfrac{1}{n^2}}=\lim\limits_{n\to\infty}\frac{n^2}{(n+1)^2}=\lim\limits_{n\to\infty}\left(\frac{n}{n+1}\right)^2=1.
$$

This shows that the test is inconclusive if $\displaystyle\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|=1$.
:::

:::{prf:example}
:label: Ex:Series:RatioTest4

In order to show that the ratio test is inconclusive if $\displaystyle\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|$ does not exist and does not equal $\infty$, consider the series $\displaystyle\sum_{n=1}^{\infty}a_n$ and the series $\displaystyle\sum_{n=1}^{\infty}b_n$ with

$$
a_n = \begin{cases}
2^{-n} & \text{if }n\text{ is odd},\\
2^{-n+2} & \text{if }n\text{ is even},
\end{cases}
\quad\text{and}\quad
b_n = \begin{cases}
2^{n-1} & \text{if }n\text{ is odd},\\
2^{n-3} & \text{if }n\text{ is even}.
\end{cases}
$$

We first consider the series $\displaystyle\sum_{n=1}^{\infty}a_n$. If $n$ is odd, so $n=2m-1$ for some positive integer $m$, then we have

$$
\left|\frac{a_{n+1}}{a_n}\right|=\frac{a_{2m}}{a_{2m-1}}=\frac{2^{-2m+2}}{2^{-2m+1}}=2.
$$

If, however, $n$ is even, so $n=2m$ for some positive integer $m$, then we have

$$
\left|\frac{a_{n+1}}{a_n}\right|=\frac{a_{2m+1}}{a_{2m}}=\frac{2^{-2m-1}}{2^{-2m+2}}=\frac{1}{8}.
$$


This means that the ratio $\displaystyle\left|\frac{a_{n+1}}{a_n}\right|$ does not have a limit as $n$ tends to infinity, since for odd $n$ the ratio equals $2$ and for even $n$ the ratio equals $\dfrac{1}{8}$.

Similarly, we can show that the ratio $\displaystyle\left|\frac{b_{n+1}}{b_n}\right|$ satisfies

$$
\left|\frac{b_{n+1}}{b_n}\right|=\begin{cases}
\frac12 & \text{if }n\text{ is odd},\\
8 & \text{if }n\text{ is even},
\end{cases}
$$

so the ratio $\displaystyle\left|\frac{b_{n+1}}{b_n}\right|$ also does not have a limit as $n$ tends to infinity, since for odd $n$ the ratio is equal to $\dfrac{1}{2}$ and for even $n$ the ratio is equal to $8$.

For the series $\displaystyle\sum_{n=1}^{\infty}b_n$ we have

$$
\lim_{n\to\infty}b_{n}=\infty,
$$

so by the {prf:ref}`divergence test <Thm:Series:GeneralTermCorollary>`, the series $\displaystyle\sum_{n=1}^{\infty}b_n$ is divergent.

However, for the series $\displaystyle\sum_{n=1}^{\infty}a_n$ we have

$$
\begin{align*}
\sum_{n=1}^{\infty}a_n&=\sum_{m=1}^{\infty}a_{2m-1}+\sum_{m=1}^{\infty}a_{2m}\\
&=\sum_{m=1}^{\infty}2^{-2m+1}+\sum_{m=1}^{\infty}2^{-2m+2}\\
&=\sum_{m=1}^{\infty}\frac{1}{2^{2m-1}}+\sum_{m=1}^{\infty}\frac{1}{2^{2m-2}} \\
&=\sum_{m=1}^{\infty}2\left(\frac{1}{4}\right)^{m}+\sum_{m=1}^{\infty}4\left(\frac{1}{4}\right)^{m} \\
&=\sum_{m=1}^{\infty}\frac{1}{2}\left(\frac{1}{4}\right)^{m-1}+\sum_{m=1}^{\infty}\left(\frac{1}{4}\right)^{m-1} \\
&= \frac{\frac{1}{2}}{1-\frac{1}{4}}+\frac{1}{1-\frac{1}{4}} \\
&=\frac{2}{3}+\frac{4}{3} \\
&=2.
\end{align*}
$$

This shows that the series $\displaystyle\sum_{n=1}^{\infty}a_n$ is (absolutely) convergent, while the series $\displaystyle\sum_{n=1}^{\infty}b_n$ is divergent, even though the ratios $\displaystyle\left|\frac{a_{n+1}}{a_n}\right|$ and $\displaystyle\left|\frac{b_{n+1}}{b_n}\right|$ do not have a limit as $n$ tends to infinity.

This shows that the ratio test is inconclusive if $\displaystyle\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|$ does not exist.

:::

::::{question}
:columns: 1 1 1 1
:type: multiple-choice
:variant: single-select
:admonition:
:class: question
:showanswer:

Consider the graph in {numref}`Fig:Series:RatioTestPoll`.

What is the most likely conclusion you can draw about the series $\displaystyle\sum_{n=1}^{\infty}a_n$?
---
[x] The series $\displaystyle\sum_{n=1}^{\infty}a_n$ is absolutely convergent.
> Since the graph suggest $\displaystyle\lim_{n\rightarrow\infty}r_n=0.75<1$, the ratio test most likely guarantees that the series is _absolute convergent_.
[ ] The series $\displaystyle\sum_{n=1}^{\infty}a_n$ is conditionally convergent.
> A conditionally convergent series is possible only when absolute convergence has not been established. Here the ratio test does establish most likely absolute convergence.
[ ] The series $\displaystyle\sum_{n=1}^{\infty}a_n$ is divergent.
> A ratio limit below $1$ indicates most likely (absolute) convergence, not divergence.
[ ] There is not enough information to conclude about $\displaystyle\sum_{n=1}^{\infty}a_n$.
> The exact formula is not needed. The ratio test depends only on the limiting value of the ratios.
---
::::

:::{applet}
:url: calculus/tests_for_general_series/ratio_test
:name: Fig:Series:RatioTestPoll
:class: dark-light

A graph of $\left(r_n\right)_{n=1}^{\infty}$ with $r_n=\left|\dfrac{a_{n+1}}{a_{n}}\right|$ for some series $\displaystyle\sum_{n=1}^{\infty}a_n$.
:::

## The root test

In {prf:ref}`Ex:Series:RatioTest4` we used the series $\displaystyle\sum_{n=1}^{\infty}a_n$ with

$$
a_n = \begin{cases}
2^{-n} & \text{if }n\text{ is odd},\\
2^{-n+2} & \text{if }n\text{ is even},
\end{cases}
$$

and showed that it converges by splitting the series into two subseries, one with the odd terms and one with the even terms. These two series were both geometric series, so we could easily determine whether they were convergent or divergent.

For the geometric series $\displaystyle\sum_{n=0}^{\infty}r^{n}$, each term satisfies

$$
\sqrt[n]{|r^{n}|}=\sqrt[n]{|r|^n}=|r|^{\frac{n}{n}}=|r|.
$$

This also means that

$$
\lim_{n\to\infty}\sqrt[n]{|r^{n}|}=\lim_{n\to\infty}|r|=|r|.
$$

By {prf:ref}`Thm:Series:GeometricSeries` we know that the series $\displaystyle\sum_{n=0}^{\infty}r^{n}$ is convergent if $|r|<1$ and divergent if $|r|\geq 1$. This means that the limit $\displaystyle\lim\limits_{n\to\infty}\sqrt[n]{|r^{n}|}$ can be used to determine whether the series $\displaystyle\sum_{n=0}^{\infty}r^{n}$ is convergent or divergent.

The _root test_ is a generalisation of this idea, where we use the limit $\displaystyle\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}$ to determine whether the series $\displaystyle\sum a_n$ is absolutely convergent or divergent.

::::::{prf:Theorem} Root test
:label: Thm:Series:RootTest

Consider the series $\displaystyle\sum a_n$. Then

1) If $\displaystyle\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}=L<1$, then the series $\displaystyle\sum a_n$ is absolutely convergent;

2) If $\displaystyle\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}=L>1$ or $\displaystyle\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}=\infty$, then the series $\displaystyle\sum a_n$ is divergent.

::::::

:::{prf:remark}
In all other cases, such as $\displaystyle\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}=1$ the test is inconclusive: the series $\displaystyle\sum a_n$ might be absolutely convergent, conditionally convergent, or divergent. See {prf:ref}`Ex:Series:RootTest3` and {prf:ref}`Ex:Series:RootTest4`.
:::

::::::{note}
Sometimes the root test is called **Cauchy's criterion**, named after the French mathematician  [Augustin-Louis Cauchy (1789-1857)](https://en.wikipedia.org/wiki/Augustin-Louis_Cauchy).
::::::

:::{admonition} Proof of {prf:ref}`Thm:Series:RootTest`
:class: tudproof, dropdown

1) If $\displaystyle\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}=L<1$ we can choose a number $r$ such that $L<r<1$. Then $\displaystyle\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}=L$ implies that there exists an integer $N$ such that $\displaystyle\sqrt[n]{|a_n|} < r$ for all $n\geq N$. This implies that

   $$
   \sqrt[N+k]{|a_{N+k}|} < r\quad\Longrightarrow\quad |a_{N+k}| < r^{N+k},\quad k=0,1,2,\ldots
   $$

   This implies that $\displaystyle\sum_{k=0}^{\infty}|a_{N+k}|$ is convergent, since $\displaystyle\sum_{k=0}^{\infty}r^{N+k}$ is a geometric series with common ratio $r$ with $0 < r < 1$ which is convergent.

2) If $\displaystyle\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}=L>1$ or $\displaystyle\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}=\infty$, we can choose a number $r$ such that $1<r<L$. Then $\displaystyle\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}=L$ implies that $\displaystyle\sqrt[n]{|a_n|}$ will eventually be greater than $r$, that is: there exists an integer $N$ such that $\displaystyle\sqrt[n]{|a_n|}>r$ for all $n\geq N$. This implies that $\displaystyle|a_n|>r^n$ for all $n\geq N$ and therefore, since $r>1$, $\lim\limits_{n\to\infty}a_n\neq0$. This implies that the series $\displaystyle\sum|a_n|$ is convergent by the {prf:ref}`test for divergence <Thm:Series:GeneralTermCorollary>`.

:::

:::{prf:example}
:label: Ex:Series:RootTest1

Consider the series $\displaystyle\sum_{n=0}^{\infty}\left(\frac{2n+1}{3n+4}\right)^n$. Let $a_n=\displaystyle\left(\frac{2n+1}{3n+4}\right)^n$, then we have:

$$ 
\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}=\lim\limits_{n\to\infty}\left|\frac{2n+1}{3n+4}\right|=\frac{2}{3}<1.
$$ 
 
This implies that the series is absolutely convergent.
:::

:::{prf:example}
:label: Ex:Series:RootTest2

Consider the series $\displaystyle\sum_{n=1}^{\infty}\left(\frac{2n+1}{n}\right)^n$. Let $a_n=\displaystyle\left(\frac{2n+1}{n}\right)^n$, then we have:

$$
\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}=\lim\limits_{n\to\infty}\left|\frac{2n+1}{n}\right|=2.
$$ 
 
This implies that the series is divergent.
:::

:::{prf:example}
:label: Ex:Series:RootTest3

In order to show that the root test cannot be conclusive if $\displaystyle\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}=1$, we consider the series $\displaystyle\sum_{n=1}^{\infty}a_n$ with $a_n=e^{-\sqrt{n}}$ and the series $\displaystyle\sum_{n=1}^{\infty}b_n$ with $b_n=e^{\sqrt{n}}$. Then we have

$$
\lim_{n\to\infty}\sqrt[n]{|a_n|}=\lim_{n\to\infty}e^{-\frac{1}{\sqrt{n}}}=e^0=1
$$

and

$$
\lim_{n\to\infty}\sqrt[n]{|b_n|}=\lim_{n\to\infty}e^{\frac{1}{\sqrt{n}}}=e^0=1.
$$

The series $\displaystyle\sum a_n$ is convergent by the integral test. Using the substitution $t=\sqrt{x}$ and integration by parts, we find

$$
\begin{align*}
\int_0^{\infty}e^{-\sqrt{x}}\,dx&=\int_0^{\infty}e^{-t}\,2t\,dt\\
&=-2te^{-t}\bigg|_0^{\infty}+2\int_0^{\infty}e^{-t}\,dt \\
&=0-2e^{-t}\bigg|_0^{\infty}\\
&=2.
\end{align*}
$$

The series $\displaystyle\sum b_n$ is divergent by the {prf:ref}`divergence test <Thm:Series:GeneralTermCorollary>`, since $\lim\limits_{n\to\infty}b_n\neq 0$.

:::

:::{prf:example}
:label: Ex:Series:RootTest4

Consider the series $\displaystyle\sum_{n=1}^{\infty}a_n$ and the series $\displaystyle\sum_{n=1}^{\infty}b_n$ with

$$
a_n = \begin{cases}
2^{-n} & \text{if }n\text{ is odd},\\
0 & \text{if }n\text{ is even},
\end{cases}
\quad\text{and}\quad
b_n = \begin{cases}
2^{n} & \text{if }n\text{ is odd},\\
0 & \text{if }n\text{ is even}.
\end{cases}
$$

The series $\displaystyle\sum_{n=1}^{\infty}a_n$ is convergent, since

$$
\begin{align*}
\sum_{n=1}^{\infty}a_n&=\sum_{m=1}^{\infty}a_{2m-1}+\sum_{m=1}^{\infty}a_{2m}\\
&=\sum_{m=1}^{\infty}2^{-2m+1}+\sum_{m=1}^{\infty}0 \\
&=\sum_{m=1}^{\infty}\frac{1}{2^{2m-1}} + 0 \\
&=\sum_{m=1}^{\infty}\frac{1}{2}\left(\frac{1}{4}\right)^{m-1} \\
&=\frac{\frac{1}{2}}{1-\frac{1}{4}} \\
&=\frac{2}{3}.
\end{align*}
$$

The series $\displaystyle\sum_{n=1}^{\infty}b_n$ is divergent, since $\lim\limits_{n\to\infty}b_n$ does not exist.

However, we have

$$
\sqrt[n]{|a_n|} = \begin{cases}
\frac{1}{2} & \text{if }n\text{ is odd},\\
0 & \text{if }n\text{ is even},
\end{cases}
\quad\text{and}\quad
\sqrt[n]{|b_n|} = \begin{cases}
2 & \text{if }n\text{ is odd},\\
0 & \text{if }n\text{ is even}.
\end{cases}
$$

So the limits $\displaystyle\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}$ and $\displaystyle\lim\limits_{n\to\infty}\sqrt[n]{|b_n|}$ do not exist.

This shows that the root test is inconclusive if $\displaystyle\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}$ does not exist.

:::

## Grasple exercises

### The ratio test

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/d2726367-e95f-4bd5-8d2a-e26ed3fef001?id=65295
:label: Grasple:65295
:dropdown:
:description: Is the series convergent or divergent?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/92eeeb64-d5d7-43e0-81d8-82e43342c655?id=65296
:label: Grasple:65296
:dropdown:
:description: Is the series convergent or divergent?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/7d279b80-09d5-4324-a09b-122c82adabd2?id=65378
:label: Grasple:65378
:dropdown:
:description: What can be concluded from the ratio test?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/8f637b34-fe53-4d93-beba-e4d510c1c514?id=65289
:label: Grasple:65289
:dropdown:
:description: What can be concluded from the ratio test?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/0742e05f-0c2f-4e60-96f3-50eba9e8c933?id=65384
:label: Grasple:65384
:dropdown:
:description: What can be concluded from the ratio test?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/a15c151a-8943-4b0e-8ff8-fa628511b6c8?id=65374
:label: Grasple:65374
:dropdown:
:description: What can be concluded from the ratio test?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/8f17c704-8ccd-4ee1-9ee2-924358d7f888?id=65380
:label: Grasple:65380
:dropdown:
:description: What can be concluded from the ratio test?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/c4c0f464-0b97-41b5-a376-d989b0bfa89c?id=65370
:label: Grasple:65370
:dropdown:
:description: What can be concluded from the ratio test?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/1726676a-cb97-4cd0-9cd6-498fffe90b2f?id=65376
:label: Grasple:65376
:dropdown:
:description: What can be concluded from the ratio test?

::::

### The root test

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/e27d9e13-20d9-40b7-89ae-f2ecf0a1976f?id=65291
:label: Grasple:65291
:dropdown:
:description: What can be concluded from the root test?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/d0f8775e-9a35-4543-9bbc-c8d72fbc9356?id=65293
:label: Grasple:65293
:dropdown:
:description: What can be concluded from the root test?

::::

### Which tests can be applied?

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/c34ab0c1-8e5e-4a8c-adc1-8c7bc8ef4c46?id=79313
:label: Grasple:79313
:dropdown:
:description: Which tests can be applied?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/3293e904-3cba-4d65-8982-c1d499b7037e?id=79314
:label: Grasple:79314
:dropdown:
:description: Which tests can be applied?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/985bcf49-08f8-4adb-98d6-0bab8ec675ff?id=79315
:label: Grasple:79315
:dropdown:
:description: Which tests can be applied?

::::
