(Sec:Series:PowerSeries)=

# Power series

## Introduction

In {numref}`Sec:Series:GeometricSeries` you have encountered geometric series, which are series of the form $\displaystyle\sum_{n=0}^{\infty}ar^n$ for some constants $a$ and $r$. You also have seen in {prf:ref}`Thm:Series:GeometricSeries` that these series converge when $|r|<1$ and diverge when $|r|\geq1$, and in case of convergence, the sum of the series is $\dfrac{a}{1-r}$.

Instead of interpreting $r$ as a real constant, we could see it as a variable. In that case we often write $x$ instead, and we consider a series of the form $\displaystyle\sum_{n=0}^{\infty}ax^n$ which converges if $|x|<1$ and we have $\displaystyle\sum_{n=0}^{\infty}ax^n=\frac{a}{1-x}=f(x)$.

In {numref}`Fig:PowerSeries:Introduction` we have plotted the function $f(x)=\dfrac{1}{1-x}$ and the partial sums $s_N(x)=\displaystyle\sum_{n=0}^N x^n$ of the power series $\displaystyle\sum_{n=0}^{\infty}x^n$ for $N=3$. As you can see in the figure, the function $f$ and the partial sum $s_3$ are close to each other for $x$ close to $0$, but they are not close to each other for $x$ close to $2$, for instance.

:::{applet}
:url: calculus\power_series\power_series_of_f1
:name: Fig:PowerSeries:Introduction
:class: dark-light

The function $f(x)=\dfrac{1}{1-x}$ and the partial sum $s_N(x)$ of the power series $\displaystyle\sum_{n=0}^{\infty}x^n$ with $N=3$ initially. You can change the value of $N$ to see how the partial sums change when $N$ increases.
:::

Now, in the figure increase the value of $N$ yourself to see how the partial sums change when $N$ increases. You should see that the partial sums get closer to the function $f$ between $-1$ and $1$, but they do not get closer to $f$ outside the interval $(-1,1)$. This behaviour is something special and is the subject of this section.

Instead of only focussing on geometric series of the form $\displaystyle\sum_{n=0}^{\infty}ax^n$, we will now consider more general series of the form $\displaystyle\sum_{n=0}^{\infty}c_nx^n$ for some sequence $(c_n)_{n=0}^{\infty}$. These series are called *power series* and they have similar convergence properties as geometric series. Moreover, we can use geometric series to find power series representations of functions.

## Power series and their convergence

We start with a formal definition of what we consider as a power series:

::::::{prf:definition}
:label: Def:Series:PowerSeries

A series of the form

$$
\sum_{n=0}^{\infty}c_nx^n=c_0+c_1x+c_2x^2+\cdots
$$
 
is called a **power series** in $x$. The constants $\{c_n\}_{n=0}^{\infty}$ are called the **coefficients** of the power series.

More generally, a series of the form

$$
\sum_{n=0}^{\infty}c_n(x-a)^n=c_0+c_1(x-a)+c_2(x-a)^2+\cdots
$$
 
is called a **power series in $x-a$** or a **power series centred at $x=a$** or a **power series about $a$**.
::::::

::::::{prf:example}
:label: Ex:Series:GeometricSeries

The power series $\displaystyle\sum_{n=0}^{\infty}x^n$ is a *geometric series* with common ratio $x$.

Hence, this power series is absolutely convergent if $|x|<1$ and is divergent if $|x|\geq1$.

Moreover, for $|x|<1$ the sum of the series is $\dfrac{1}{1-x}$.
::::::

So how would you in general investigate the convergence of a power series $\displaystyle\sum_{n=0}^{\infty}c_n(x-a)^n$?

Well, a possible answer to that question is "by using the ratio test": because power series are a generalisation of geometric series, and in the proof of the ratio test, {prf:ref}`Thm:Series:RatioTest`, we have seen that the ratio test is based on the idea of comparing a series with a geometric series, it is not surprising that the ratio test might be a right tool to investigate the convergence of power series.

The next example illustrates how to use the ratio test to investigate the convergence behaviour of a power series.

::::::{prf:example}
:label: Ex:Series:PowerSeries1

Let us investigate the series $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n}(x-2)^{n-1}$ which is a power series about $2$.

Note that

$$
\sum_{n=1}^{\infty}\frac{1}{n}(x-2)^{n-1}=1+\frac{1}{2}(x-2)+\frac{1}{3}(x-2)^2+\cdots.
$$

So, for $x=2$, the series reduces to $1+0+0+\cdots=1$. This means that the series converges for $x=2$ with sum $1$.

For $x\neq2$ we apply the ratio test: let $a_n=\displaystyle\frac{1}{n}(x-2)^{n-1}=\dfrac{(x-2)^{n-1}}{n}$, then we have:

$$
\begin{align*}
\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|&=\lim\limits_{n\to\infty}\left|\frac{(x-2)^n}{n+1}\cdot\frac{n}{(x-2)^{n-1}}\right|\\
&=\lim\limits_{n\to\infty}\frac{n}{n+1}\cdot|x-2| \\
&=|x-2|.
\end{align*}
$$

Hence, the series is absolutely convergent if $|x-2|<1$ and is divergent if $|x-2|>1$.

The ratio test is inconclusive if  $|x-2|=1$, so we need to investigate the convergence of the series for $x=1$ and for $x=3$ separately.

For $x=1$ the series becomes $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n}$, which is the *alternating harmonic series*, which is conditionally convergent.

For $x=3$ the series becomes $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n}$, which is the *harmonic series*, which is divergent.

We conclude that the series converges if $x\in[1,3)$ and diverges otherwise.
::::::

:::{warning}
If we substitute $x=2$ into $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n}(x-2)^{n-1}$ it seems that the first term is $1\cdot0^0$ which is not well-defined. However, we emphasise that $\displaystyle\sum_{n=0}^{\infty}c_n(x-a)^n$ is just a notation for $c_0+c_1(x-a)+c_2(x-a)^2+\cdots$. So, before we substitute $x=2$ we have to write

$$
\sum_{n=1}^{\infty}\frac{1}{n}(x-2)^{n-1}=1+\frac{1}{2}(x-2)+\frac{1}{3}(x-2)^2+\cdots.
$$

If we now substitute $x=2$ there is no problem ($0^0$ does not appear).
:::

Instead of using the ratio test, it might be useful to use the root test in some cases. Here is an example:

:::::{prf:example}
:label: Ex:Series:PowerSeries2

Consider the power series $\displaystyle\sum_{n=1}^{\infty}\left(\frac{n}{2n+1}\right)^nx^n$.

Let $a_n=\displaystyle\left(\frac{n}{2n+1}\right)^nx^n$, then we have

$$
\lim_{n\to\infty}\sqrt[n]{|a_n|}=\lim_{n\to\infty}\frac{n}{2n+1}|x|=\frac{1}{2}|x|.
$$

This implies that the series absolutely converges if $|x|<2$ and diverges if $|x|>2$.

For $x=2$ the series becomes $\displaystyle\sum_{n=1}^{\infty}\left(\frac{2n}{2n+1}\right)^n$, which diverges by the test for divergence since (compare with {prf:ref}`Thm:Sequences:LimitExp`)

$$
\lim_{n\to\infty}\left(\frac{2n}{2n+1}\right)^n=\lim_{n\to\infty}\left(1-\frac{1}{2n+1}\right)^n=e^{-\frac{1}{2}}=\frac{1}{\sqrt{e}}\neq0.
$$

For $x=-2$ the series becomes $\displaystyle\sum_{n=1}^{\infty}(-1)^n\left(\frac{2n}{2n+1}\right)^n$, which also diverges by the test for diverges since $\displaystyle\lim_{n\to\infty}(-1)^n\left(\frac{2n}{2n+1}\right)^n$ does not exist.

So, we conclude that the series converges if $x\in(-2,2)$, and diverges otherwise.
:::::

The next theorem states the only three possibilities for the convergence of a power series. The proof of this theorem is based on the direct comparison test and is straightforward.

::::::{prf:theorem}
:label: Thm:Series:PowerSeries

For a given power series

$$
\sum_{n=0}^{\infty}c_n(x-a)^n=c_0+c_1(x-a)+c_2(x-a)^2+\cdots,
$$
 
there are only three possibilities:

1) The series only converges for $x=a$;

2) The series converges for all $x\in\mathbb{R}$;

3) There is a positive number $R$ such that the series absolutely converges for $|x-a|<R$ and diverges for $|x-a|>R$.
::::::

::::::{admonition} Proof of {prf:ref}`Thm:Series:PowerSeries`
:class: tudproof, dropdown

If the power series $\displaystyle\sum_{n=0}^{\infty}c_n(x-a)^n$ absolutely converges for $x=b$, then $\displaystyle\sum_{n=0}^{\infty}\left|c_n(b-a)^n\right|$ converges. Then the {prf:ref}`direct comparison test <Thm:Series:DirectComparisonTest>` implies that $\displaystyle\sum_{n=0}^{\infty}\left|c_n(x-a)^n\right|$ converges for all $x$ such that $|x-a|<|b-a|$.

If there are values of $x$ for which the series diverges, then there exists a maximum value of $|b-a|=R$ such that the series absolutely converges for $|x-a|<R$.

This proves the theorem.
::::::

In {prf:ref}`Ex:Series:GeometricSeries` we have seen that the power series $\displaystyle\sum_{n=0}^{\infty}x^n$ is absolutely convergent for $|x|<1$ and divergent for $|x|\geq1$. Unsurprisingly, this even holds if $x$ is a complex number. In that case the condition $|x|<1$ defines the inside of a circle (an open disk) in the complex plane $\mathbb{C}$ with centre $0$ and radius $1$. In {prf:ref}`Ex:Series:PowerSeries1` we have seen that the power series $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n}(x-2)^{n-1}$ is absolutely convergent for $|x-2|<1$ and divergent for $|x-2|>1$. The condition $|x-2|<1$ defines the inside of a circle (an open disk) in the complex plane $\mathbb{C}$ with centre $2$ and radius $1$.

In general, the condition for convergence of a power series[^endpoints] can be written as $|x-a|<R$, which defines the inside of a circle (an open disk) in the complex plane $\mathbb{C}$ with centre $a$ and radius $R$. Because of this link with circles in the complex plane, the number $R$ is called the *radius of convergence* of the power series. The interval containing all $x\in\mathbb{R}$ for which the series converges is called the *interval of convergence* of the power series:

[^endpoints]: Ignoring the behaviour at the endpoints.

::::::{prf:definition}
:label: Def:Series:RadiusOfConvergence

The number $R$ in {prf:ref}`Thm:Series:PowerSeries` is called the **radius of convergence** of the power series. If the series only converges for $x=a$, then $R=0$, and if the series converges for all $x\in\mathbb{R}$, then $R=\infty$.

The interval containing all $x$ for which the series converges is called the **interval of convergence** of the power series.
::::::

We start with an example of a power series with radius of convergence $R=0$.

::::::{prf:example}
:label: Ex:Series:PowerSeries3

The series $\displaystyle\sum_{n=0}^{\infty}n!(x-1)^n$ is a power series about $1$.

The series converges for $x=1$ with sum $1$.

For $x\neq1$ we apply the ratio test: let $a_n=n!(x-1)^n$, then we have:

$$
\begin{align*} 
\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|&=\lim\limits_{n\to\infty}\left|\frac{(n+1)!(x-1)^{n+1}}{n!(x-1)^n}\right| \\
&= \lim\limits_{n\to\infty}(n+1)|x-1| \\
&=\infty, 
\end{align*}
$$
  
since $|x-1| > 0$.

This implies that the series diverges for all $x\neq1$. Hence, the series only converges for $x=1$ and the radius of convergence is $R=0$.

::::::

Next we give an example of a power series with radius of convergence $R=\infty$.

::::::{prf:example}
:label: Ex:Series:PowerSeries4

The series $\displaystyle\sum_{n=0}^{\infty}\frac{(x+2)^n}{n!}$ is a power series about $-2$.

Hence, the series converges for $x=-2$ with sum $1$.

For $x\neq-2$ we set $a_n=\displaystyle\frac{(x+2)^n}{n!}$ and use the ratio test:

$$
\begin{align*} 
\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right| &= \lim\limits_{n\to\infty}\left|\frac{(x+2)^{n+1}}{(n+1)!}\cdot\frac{n!}{(x+2)^n}\right| \\
&=\lim\limits_{n\to\infty}\frac{|x+2|}{n+1} \\
&=0. 
\end{align*}
$$ 
 
This implies that the series converges for all $x\neq-2$ as well. Hence, the series converges for all $x\in\mathbb{R}$ and the radius of convergence is $R=\infty$.

::::::

If the third case in {prf:ref}`Thm:Series:PowerSeries` holds, the power series absolutely converges for all $x$ in the open interval $(a-R,a+R)$. At the endpoints of this interval the power series might be convergent or divergent. In fact, in that case the interval of convergence might be the open interval $(a-R,a+R)$, the closed interval $[a-R,a+R]$, or a half open interval $(a-R,a+R]$ or $[a-R,a+R)$.

In the following examples we will see three different possibilities.

::::::{prf:example}
:label: Ex:Series:PowerSeries5

The series $\displaystyle\sum_{n=1}^{\infty}\frac{x^{n+1}}{n^2}$ is a power series about $0$.

For $x=0$ the series converges with sum $0$.

For $x\neq0$ we turn to the ratio test. We choose $a_n=\displaystyle\frac{x^{n+1}}{n^2}$ and find:

$$
\begin{align*} 
\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|&=\lim\limits_{n\to\infty}\left|\frac{x^{n+2}}{(n+1)^2}\cdot\frac{n^2}{x^{n+1}}\right| \\
&=\lim\limits_{n\to\infty}\left(\frac{n}{n+1}\right)^2|x|\\
&=|x|. 
\end{align*}
$$
 
This implies that the series absolutely converges for $|x| < 1$ and diverges for $|x| > 1$. So the radius of convergence is $R=1$.

For $x=1$ we have $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^2}$ which is a $p$-series with $p=2>1$ and therefore (absolutely) convergent.

For $x=-1$ we have $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n^2}$ which is absolutely convergent as well, as the absolute value series is again a $p$-series with $p=2>1$.

Hence, the interval of convergence is $[-1,1]$.

::::::

::::::{prf:example}
:label: Ex:Series:PowerSeries6

The series $\displaystyle\sum_{n=0}^{\infty}\frac{(3-x)^n}{n+1}$ is a power series about $3$, which converges if $x=3$ with sum $1$.

The ratio test for $x\neq3$ gives with $a_n=\displaystyle\frac{(3-x)^n}{n+1}$:

$$
\begin{align*}
\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|&=\lim\limits_{n\to\infty}\left|\frac{(3-x)^{n+1}}{n+2}\cdot\frac{n+1}{(3-x)^n}\right|\\
&=\lim\limits_{n\to\infty}\frac{n+1}{n+2}\cdot|3-x|\\
&=|3-x|.
\end{align*}
$$

Hence, the series is absolutely convergent if $|3-x| < 1$, is divergent if $|3-x| > 1$ and the radius of convergence is $R=1$.

For $x=2$ the series equals the harmonic series $\displaystyle\sum_{n=0}^{\infty}\frac{1}{n+1}$, which is divergent, and for $x=4$ the series equals the alternating harmonic series $\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{n+1}$, which is conditionally convergent.

Hence, the interval of convergence is $(2,4]$.

::::::

::::::{prf:example}
:label: Ex:Series:PowerSeries7

The series $\displaystyle\sum_{n=1}^{\infty}n\left(\frac{x-5}{2}\right)^n$ is a power series about $5$, which converges if $x=5$ with sum $0$.

For $x\neq5$ we might apply the ratio test: let $a_n=\displaystyle n\left(\frac{x-5}{2}\right)^n$, then we have:

$$
\begin{align*}
\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|&=\lim\limits_{n\to\infty}\left|(n+1)\left(\frac{x-5}{2}\right)^{n+1}\cdot\frac{1}{n}\left(\frac{2}{x-5}\right)^n\right|\\
&=\lim\limits_{n\to\infty}\frac{n+1}{n}\cdot\left|\frac{x-5}{2}\right|\\
&=\left|\frac{x-5}{2}\right|.
\end{align*}
$$

The series is thus absolutely convergent if $\displaystyle\left|\frac{x-5}{2}\right| < 1$ or equivalently $|x-5| < 2$ and is divergent if $\displaystyle\left|\frac{x-5}{2}\right| > 1$ or equivalently $|x-5| > 2$. So the radius of convergence is $R=2$.

For $x=7$ the series reads $\displaystyle\sum_{n=1}^{\infty}n$, which is divergent as $\displaystyle\lim_{n\to\infty}n=\infty$, and for $x=3$ the series reads $\displaystyle\sum_{n=1}^{\infty}n(-1)^n$, which is divergent as well by the same test for divergence.

Hence, the interval of convergence is $(3,7)$.
::::::

## Power series and functions

We started this section with comparing the power series $\displaystyle\sum_{n=0}^{\infty}x^n$ with the function $f(x)=\dfrac{1}{1-x}$, and we have seen that the power series converges to $f(x)$ for $|x|<1$. In general, a power series $\displaystyle\sum_{n=0}^{\infty}c_n(x-a)^n$ defines a function $f$ on the interval of convergence of the power series.

This means that we could also use power series to represent functions:

:::{prf:definition}
:label: Def:Series:PowerSeriesRepresentation

A **power series representation** of a function $f$ is a power series $\displaystyle\sum_{n=0}^{\infty}c_n(x-a)^n$ such that $f(x)=\displaystyle\sum_{n=0}^{\infty}c_n(x-a)^n$ for all $x$ in the interval of convergence of the power series.
:::

In {prf:ref}`Ex:Series:GeometricSeries` we have seen that the power series $\displaystyle\sum_{n=0}^{\infty}x^n$ is absolutely convergent for $|x|<1$ and divergent for $|x|\geq1$. Furthermore, we have

:::{math}
:label: Eq:Series:GeometricSeries
\sum_{n=0}^{\infty}x^n=\frac{1}{1-x},\quad|x|<1.
:::

Hence, for $-1<x<1$ the function $f(x)=\dfrac{1}{1-x}$ can be written as the power series $\displaystyle\sum_{n=0}^{\infty}x^n$. This is called a **power series representation** of $f$.

Using substitutions, this leads to power series representations for other functions. For instance, if we set $-x$ instead of $x$ we obtain

$$
\frac{1}{1+x}=\sum_{n=0}^{\infty}(-x)^n=\sum_{n=0}^{\infty}(-1)^nx^n,
$$

which is valid for $|-x|<1$ or equivalently for $|x|<1$.

The next example illustrates how to use substitutions in the geometric series to find power series representations of functions and to find the interval of convergence of these power series representations.

::::::{prf:example}
:label: Ex:Series:PowerSeriesFunctions1

Consider the function $\dfrac{1}{5+x}$. 

Replacing $x$ by $-x-4$ in Equation {eq}`Eq:Series:GeometricSeries` we obtain

$$
\begin{align*}
\frac{1}{5+x}&=\frac{1}{1-(-x-4)}\\
&=\sum_{n=0}^{\infty}(-x-4)^n\\
&=\sum_{n=0}^{\infty}(-1)^n(x+4)^n,
\end{align*}
$$

which is valid for $|-x-4|<1$ or equivalently for $|x+4|<1$. This is a power series about $-4$ with radius of convergence $R=1$. Note that both for $x=-5$ and $x=-3$ the series diverges. This implies that the interval of convergence is the open interval $(-5,-3)$.
::::::

::::::{prf:example}
:label: Ex:Series:PowerSeriesFunctions2
Instead of using the substitution $-x-4$ for $x$ we could also substitute $-\dfrac{x}{5}$ for $x$ instead in Equation {eq}`Eq:Series:GeometricSeries`. This gives

$$
\begin{align*}
\frac{1}{5+x}&=\frac{1}{5}\cdot\frac{1}{1+\dfrac{x}{5}}\\
&=\frac{1}{5}\sum_{n=0}^{\infty}\left(-\frac{x}{5}\right)^n\\
&=\sum_{n=0}^{\infty}\frac{(-1)^n}{5^{n+1}}x^n,
\end{align*}
$$

which is valid for $\left|-\dfrac{x}{5}\right|<1$ or equivalently for $|x|<5$. This is a power series about $0$ with radius of convergence $R=5$. Note that both for $x=-5$ and for $x=5$ the series diverges. This implies that the interval of convergence is the open interval $(-5,5)$.

::::::

In {prf:ref}`Ex:Series:PowerSeriesFunctions1` we have found a power series representation of $\dfrac{1}{5+x}$ which is valid for $-5<x<-3$, and in {prf:ref}`Ex:Series:PowerSeriesFunctions2` we have found a power series representation of $\dfrac{1}{5+x}$ which is valid for $-5<x<5$. In {numref}`Fig:PowerSeries:PowerSeriesFunctions` we have plotted the function $\dfrac{1}{5+x}$ and the partial sums of the two power series representations for $N=3$. In the figure you can increase the value of $N$ yourself to see how the partial sums change when $N$ increases.

:::{applet}
:url: calculus\power_series\power_series_of_f2
:name: Fig:PowerSeries:PowerSeriesFunctions
:class: dark-light

The function $\dfrac{1}{5+x}$ and the partial sums of the two power series representations from {prf:ref}`Ex:Series:PowerSeriesFunctions1` and {prf:ref}`Ex:Series:PowerSeriesFunctions2`. You can change the value of $N$ to see how the partial sums change when $N$ increases.
:::

:::{note}
As we have seen in {prf:ref}`Ex:Series:PowerSeriesFunctions1` and {prf:ref}`Ex:Series:PowerSeriesFunctions2` a function might have more than one power series representation. The centre of the power series might be different and also the radius of convergence.
:::

::::::{prf:example}
:label: Ex:Series:PowerSeriesFunctions3

We want to find a power series representation of $g(x)=\dfrac{x^2}{5+x}$ about $0$. 

In the previous example we have found that

$$
f(x)=\frac{1}{5+x}=\sum_{n=0}^{\infty}\frac{(-1)^n}{5^{n+1}}x^n,\quad|x|<5.
$$

Our target function is $g(x)=\dfrac{x^2}{5+x}$, which is equal to $x^2f(x)$. Hence, we can find a power series representation of $g$ by multiplying the power series representation of $f$ by $x^2$:

$$
\begin{align*}
g(x) &= \frac{x^2}{5+x} \\
&= x^2f(x) \\
&= x^2\sum_{n=0}^{\infty}\frac{(-1)^n}{5^{n+1}}x^n \\
&= \sum_{n=0}^{\infty}\frac{(-1)^n}{5^{n+1}}x^{n+2},
\end{align*}
$$

provided that $|x|<5$. This is a power series about $0$ with radius of convergence $R=5$. Note that both for $x=-5$ and for $x=5$ the series diverges. This implies that the interval of convergence is the open interval $(-5,5)$.

::::::

::::::{prf:example}
:label: Ex:Series:PowerSeriesFunctions4

Now we turn to a power series representation of $\dfrac{1}{1+x^2}$ about $0$.

If we replace $x$ by $-x^2$ in Equation {eq}`Eq:Series:GeometricSeries` we obtain

$$
\frac{1}{1+x^2}=\sum_{n=0}^{\infty}(-x^2)^n=\sum_{n=0}^{\infty}(-1)^nx^{2n},
$$

which is valid for $\left|-x^2\right|<1$ or equivalently for $|x|<1$. This is a power series about $0$ with radius of convergence $R=1$. Note that the series diverges for both $x=-1$ and for $x=1$. This implies that the interval of convergence is the open interval $(-1,1)$.
::::::

Of course, it might not always be possible to find a power series representation of a function $f$ by using substitutions in the geometric series. For instance, it is not possible to find a power series representation of $\arctan(x)$ by using substitutions in the geometric series.

Note however, that the function $\dfrac{1}{1+x^2}$ in {prf:ref}`Ex:Series:PowerSeriesFunctions4` is the derivative of $\arctan(x)$. So, would it be possible to integrate the power series representation of $\dfrac{1}{1+x^2}$ to find a power series representation of $\arctan(x)$?

But if we could integrate, could we perhaps also differentiate a power series representation of a function $f$ to find a power series representation of the derivative of $f$?

The next theorem states the answers to these questions:

::::::{prf:theorem}
:label: Thm:Series:DifferentiationIntegration

If the power series $\displaystyle\sum_{n=0}^{\infty}c_n(x-a)^n$ has the radius of convergence $R>0$, then the function $f$ defined by

$$
f(x)=c_0+c_1(x-a)+c_2(x-a)^2+\cdots=\sum_{n=0}^{\infty}c_n(x-a)^n
$$

is differentiable (and therefore continuous) on the interval $(a-R,a+R)$ and

$$
f'(x)=c_1+2c_2(x-a)+3c_3(x-a)^2+\cdots=\sum_{n=1}^{\infty}nc_n(x-a)^{n-1}
$$

and

$$
\begin{align*}
\int f(x)\,dx&=C+c_0(x-a)+\frac{1}{2}c_1(x-a)^2+\frac{1}{3}c_2(x-a)^3+\cdots\\
&=C+\sum_{n=0}^{\infty}\frac{c_n}{n+1}(x-a)^{n+1},
\end{align*}
$$

with $C\in\mathbb{R}$ an arbitrary constant. 

The radius of convergence of the power series representation of $f'(x)$ and $\displaystyle\int f(x)\,dx$ is the same as the radius of convergence of the power series representation of $f(x)$.
::::::

::::::{note}
This is called **term-by-term differentiation** and **term-by-term integration**.

We skip the proof of this theorem. The proof, which is outside the scope of this book, can be found in books on advanced calculus or analysis.

We emphasise that if the radius of convergence $R>0$ is finite, the behaviour at the endpoints of the interval of convergence might be different after differentiation or integration.
::::::

::::::{prf:example}
:label: Ex:Series:PowerSeriesExample1

Consider the power series representation $h(x)=\displaystyle\frac{1}{1+x}=\sum_{n=0}^{\infty}(-1)^nx^n$ for $-1<x<1$.

The derivative of $h$ is $h'(x)=-\dfrac{1}{(1+x)^2}$.

Differentiation of the power series representation leads to

$$
-\frac{1}{(1+x)^2}=\sum_{n=1}^{\infty}n(-1)^nx^{n-1}.
$$

We can rewrite this as

$$
\frac{1}{(1+x)^2}=\sum_{n=1}^{\infty}n(-1)^{n-1}x^{n-1}=\sum_{n=0}^{\infty}(n+1)(-1)^nx^n.
$$

Note that this power series is only convergent for $-1<x<1$.

This power series implies that

$$
\sum_{n=0}^{\infty}\frac{n+1}{2^n}=\frac{1}{\left(1-\frac{1}{2}\right)^2}=4\quad\text{and}\quad\sum_{n=0}^{\infty}(-1)^n\frac{n+1}{2^n}=\frac{1}{\left(1+\frac{1}{2}\right)^2}=\frac{4}{9}.
$$

::::::

If the power series $\displaystyle\sum_{n=0}^{\infty}c_n(x-a)^n$ has the radius of convergence $R>0$ and sum $f(x)$, then {prf:ref}`Thm:Series:DifferentiationIntegration` implies that $f$ is differentiable, and therefore continuous, on the open interval $(a-R,a+R)$. If the series converges at an endpoint of the interval of convergence, *Abel's theorem* says how to find its sum.

:::::{prf:theorem} Abel's theorem
:label: Thm:Series:Abel

Let $\displaystyle\sum_{n=0}^{\infty}c_n(x-a)^n$ be a power series representation of a function $f$ with radius of convergence $R>0$, that is

$$
\sum_{n=0}^{\infty}c_n(x-a)^n=f(x)\;\text{for all}\;|x-a|<R.
$$

Then, if the series converges at $x=a+R$, then $\displaystyle\sum_{n=0}^{\infty}c_nR^n=\lim_{x\to R^-}f(x)$ and if the series converges at $x=a-R$, then $\displaystyle\sum_{n=0}^{\infty}c_n(-R)^n=\lim_{x\to -R^+}f(x)$.
:::::

::::::{note}
This is sometimes also called *Abel's continuity theorem*.

We skip the proof of this theorem. The proof, which is outside the scope of this book, can be found in books on advanced calculus or analysis.
::::::

::::::{prf:example}
:label: Ex:Series:PowerSeriesExample2

We again consider the power series representation $h(x)=\displaystyle\frac{1}{1+x}=\sum_{n=0}^{\infty}(-1)^nx^n$ for $-1<x<1$.

Integration of the power series leads to

$$
\int h(x)\,dx=\int\frac{1}{1+x}\,dx=C+\sum_{n=0}^{\infty}\frac{(-1)^n}{n+1}x^{n+1},
$$

with $C\in\mathbb{R}$ an arbitrary constant.

Direct integration of the function $h$ leads to

$$
\int h(x)\,dx=\int\frac{1}{1+x}\,dx=\ln|1+x|+D,
$$

with $D\in\mathbb{R}$ another arbitrary constant.

Comparing both results we obtain 

$$
\ln|1+x|=C-D+\sum_{n=0}^{\infty}\frac{(-1)^n}{n+1}x^{n+1}=E+\sum_{n=0}^{\infty}\frac{(-1)^n}{n+1}x^{n+1},
$$

where $E=C-D$ is an arbitrary constant (because $C$ and $D$ are arbitrary constants).

For $x=0$ this reads: $0=\ln(1)=E+0$ which implies that $E=0$. Hence we have

$$
\ln|x+1|=\sum_{n=0}^{\infty}\frac{(-1)^n}{n+1}x^{n+1},\quad-1<x<1.
$$

For $x=-1$ we obtain the series $\displaystyle-\sum_{n=0}^{\infty}\frac{1}{n+1}$ which is divergent (this is minus the harmonic series). For $x=1$ we obtain the series $\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{n+1}$ which is (conditionally) convergent (this is the alternating harmonic series).

Now, {prf:ref}`Abel's theorem <Thm:Series:Abel>` implies that

$$
\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n}=\sum_{n=0}^{\infty}\frac{(-1)^n}{n+1}=\lim_{x\to1^-}\ln|x+1|=\ln(2).
$$

::::::

:::{prf:remark}
:label: Rem:Series:PowerSeriesConstants

Note that in the previous example we had to introduce two arbitrary constants $C$ and $D$ when we integrated the power series and the function, respectively. However, these two arbitrary constants only lead to one arbitrary constant $E$ in the final result. This is because the difference of two arbitrary constants is again an arbitrary constant.

Because of this we often omit the steps with the two arbitrary constants and directly write one arbitrary constant in the final result when we integrate a power series and a function to find a power series representation of the integral of the function.
:::

::::::{prf:example}
:label: Ex:Series:Arctan

We introduced the idea of integrating a power series representation of a function to find a power series representation of the integral of a function in {prf:ref}`Thm:Series:DifferentiationIntegration`. We will now apply this idea to find a power series representation of $\arctan(x)$.

Integrating the power series representation $\displaystyle\frac{1}{1+x^2}=\sum_{n=0}^{\infty}(-1)^nx^{2n}$ for $-1<x<1$ we obtain

$$
\arctan(x)=C+\sum_{n=0}^{\infty}\frac{(-1)^n}{2n+1}x^{2n+1}.
$$

For $x=0$ this reads $0=\arctan(0)=C+0$ which implies that $C=0$. Hence we have

$$
\arctan(x)=\sum_{n=0}^{\infty}\frac{(-1)^n}{2n+1}x^{2n+1},\quad-1<x<1.
$$

This series is sometimes called **Gregory's series** after the Scottish mathematician [James Gregory (1638-1675)](https://en.wikipedia.org/wiki/James_Gregory_(mathematician)).

Note that this series is also convergent for both $x=-1$ and $x=1$, since $\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{2n+1}$ is convergent due to the {prf:ref}`alternating series test <Thm:Series:AlternatingSeriesTest>`. Hence, by {prf:ref}`Abel's theorem <Thm:Series:Abel>`, we have

$$
\sum_{n=0}^{\infty}\frac{(-1)^n}{2n+1}=\lim_{x\to 1^-}\arctan(x)=\arctan(1)=\frac{1}{4}\pi.
$$

This result

$$
1-\frac{1}{3}+\frac{1}{5}-\frac{1}{7}+\frac{1}{9}-\frac{1}{11}+\cdots=\frac{1}{4}\pi
$$

is known as the **Leibniz formula** for $\pi$, named after the German mathematician [Gottfried Wilhelm Leibniz (1646-1716)](https://en.wikipedia.org/wiki/Gottfried_Wilhelm_Leibniz).
::::::

{prf:ref}`Ex:Series:PowerSeriesExample1`, {prf:ref}`Ex:Series:PowerSeriesExample2` and {prf:ref}`Ex:Series:Arctan` illustrate that although the radius of convergence of a power series representation of a function $f$ is preserved during differentiation and integration, the convergence behaviour at the endpoints of the interval of convergence can change during differentiation and integration.

::::::{prf:example}
Consider the integral $\displaystyle\int_0^{0.5}\frac{x^2}{1+x^8}\,dx$.

Although the integrand $\dfrac{x^2}{1+x^8}$ is a rational function, using the techniques from {numref}`Sec:Integration:RationalFunctions` is complex and not straightforward.

Using a power series representation of the integrand, we can find a power series representation of the indefinite integral $\displaystyle\int\frac{x^2}{1+x^8}\,dx$, which then can be used to find an approximation of the value of the integral.

We start with $\displaystyle\frac{1}{1-x}=\sum_{n=0}^{\infty}x^n$ for $|x|<1$. This implies that

$$
\begin{align*}
&~ & \frac{1}{1+x^8} &= \sum_{n=0}^{\infty}(-1)^nx^{8n} \\
&\Longrightarrow & \frac{x^2}{1+x^8} &= \sum_{n=0}^{\infty}(-1)^nx^{8n+2} \\
&\Longrightarrow & \int\frac{x^2}{1+x^8}\,dx &= C+\sum_{n=0}^{\infty}\frac{(-1)^n}{8n+3}x^{8n+3},\quad |x| < 1. 
\end{align*}
$$

This implies that

$$
\begin{align*}
\int_0^{0.5}\frac{x^2}{1+x^8}\,dx&=\sum_{n=0}^{\infty}\frac{(-1)^n(0.5)^{8n+3}}{8n+3} - \sum_{n=0}^{\infty}\frac{(-1)^n(0)^{8n+3}}{8n+3}\\
&=\frac{(0.5)^3}{3}-\frac{(0.5)^{11}}{11}+\frac{(0.5)^{19}}{19}-\frac{(0.5)^{27}}{27}+\cdots\\
&\approx\frac{(0.5)^3}{3}=0.041666\ldots
\end{align*}
$$
::::::

In the above discussions, we only considered the differentiation and integration of power series representations of functions and sometimes multiplied a power series representation of a function by a power of $x$ to find a power series representation of the product of the function and the power of $x$. But we can also multiply two power series representations of functions to find a power series representation of the product of the two functions. In that case the {prf:ref}`Cauchy product <Thm:Series:CauchyProduct>` might be applied. In the case of two power series we get: if
$\displaystyle\sum_{n=0}^{\infty}a_n(x-c)^n$ and $\displaystyle\sum_{n=0}^{\infty}b_n(x-c)^n$ are two power series about $c$, then the Cauchy product of the two power series equals

$$
\sum_{n=0}^{\infty}c_n(x-c)^n\quad\text{with}\quad c_n=\sum_{k=0}^na_kb_{n-k}.
$$

::::::{prf:example}
:label: Ex:Series:CauchyProduct1

Consider the geometric series $\displaystyle\frac{1}{1-x}=\sum_{n=0}^{\infty}x^n$ for $|x|<1$. Then differentiation leads to

$$
\frac{1}{(1-x)^2}=\sum_{n=1}^{\infty}nx^{n-1},\quad |x|<1.
$$

Alternatively, using the Cauchy product we obtain

$$
\frac{1}{(1-x)^2}=\frac{1}{1-x}\cdot\frac{1}{1-x}=\sum_{n=0}^{\infty}c_nx^n,
$$

with $c_n=\displaystyle\sum_{k=0}^n1=n+1$. Note that

$$
\sum_{n=0}^{\infty}(n+1)x^n=\sum_{n=1}^{\infty}nx^{n-1}.
$$

::::::

::::::{prf:example}
:label: Ex:Series:CauchyProduct2

Consider

$$
\frac{1}{1-x}=\sum_{n=0}^{\infty}x^n\quad\text{and}\quad\frac{1}{(1-x)^2}=\sum_{n=1}^{\infty}nx^{n-1}\quad\text{for}\quad|x|<1.
$$

Then the Cauchy product implies that

$$
\frac{1}{(1-x)^3}=\frac{1}{1-x}\cdot\frac{1}{(1-x)^2}=\sum_{n=0}^{\infty}c_nx^n
$$

with $c_n=\displaystyle\sum_{k=0}^n1\cdot(k+1)=\sum_{k=1}^{n+1}k=\frac{1}{2}(n+1)(n+2)$. Hence we have

$$
\frac{1}{(1-x)^3}=\frac{1}{2}\sum_{n=0}^{\infty}(n+1)(n+2)x^n.
$$

Note that differentiation of $\dfrac12\displaystyle\frac{1}{(1-x)^2}=\dfrac12\sum_{n=1}^{\infty}nx^{n-1}$ also leads to

$$
\frac{1}{(1-x)^3}=\dfrac12\sum_{n=2}^{\infty}n(n-1)x^{n-2}=\dfrac12\sum_{n=0}^{\infty}(n+1)(n+2)x^n,\quad|x|<1.
$$

::::::

:::{question}
:type: short-answer
:variant: blocks
:admonition:
:class: question
:showanswer:

Consider the function $f$ defined by

$$
f(x)=\sum_{n=1}^{\infty}\frac{(x-3)^n}{n^2\,2^n}.
$$
---
M[\lbrack 1,5\rbrack] What is the interval of convergence of the power series for $f$?
= The radius of convergence is $R=2$ and the series converges at both endpoints, so the interval of convergence is $[1,5]$.
> First find the radius of convergence, for instance with the Ratio Test. Then check separately whether the series converges at each of the two endpoints.
M[2] Now consider the power series for $f'$, obtained by term-by-term differentiation. What is its radius of convergence?
= Term-by-term differentiation does not change the radius of convergence, so it is still $R=2$.
> Have another look at {prf:ref}`Thm:Series:DifferentiationIntegration`. What does it say about the radius of convergence of the differentiated series?
M[5] At which endpoint does the series for $f$ converge, while the series for $f'$ diverges? Give the value of $x$.
= At $x=5$ the series for $f'$ becomes $\displaystyle\sum_{n=1}^{\infty}\frac{1}{2n}$, which is a multiple of the harmonic series and therefore diverges. At $x=1$ it becomes an alternating series that still converges.
> Write down the series for $f'$ and substitute each endpoint of the interval of convergence of $f$. Which tests can you use for the resulting series?
---
:::

## Bessel functions

:::::{margin}
::::{figure} Images/Drumhead.png
:name: Fig:PowerSeries:Drumhead

A drum.
::::
:::::

Sometimes, a function might be defined by its power series representation. Then, properties of the power series representation can be used to find properties of the function.

An example of such a function is a so-called _Bessel function_, which can be related to vibrating drumheads, for example.

Consider the drum in {numref}`Fig:PowerSeries:Drumhead`. If we would hit the drum with a drumstick, the membrane that is the drumhead will start vibrating, for example as shown in {numref}`Fig:PowerSeries:VibratingDrumhead`.

:::{applet}
:url: calculus/power_series/vibrating_drumhead
:name: Fig:PowerSeries:VibratingDrumhead
:class: dark-light

The motion of a vibrating drumhead.
:::

In 1966 the Polish-American mathematician [Marc Kac (1914-1984)](https://en.wikipedia.org/wiki/Mark_Kac) published an article entitled ["Can one hear the shape of a drum?"](https://en.wikipedia.org/wiki/Hearing_the_shape_of_a_drum) in the American Mathematical Monthly, which became famous and was awarded the Lester R. Ford Award in 1967 and the Chauvenet Prize in 1968.

The shape of the vibrating drumhead can be described by a function $u$ of _time_ and position, where *polar coordinates*, see {numref}`Sec:CoordinateSystems:PolarCoordinates`, are most commonly used to denote the position. The value $u(r,\theta,t)$ of the function $u$ then describes the (positive or negative) height of the drumhead with respect to its equilibrium position, i.e. in rest, at a position $(x,y)$ with polar coordinates $(r,\theta)$ and time $t$.

The motion of the drumhead can be described by a so-called *partial differential equation* for the function $u$. In {numref}`Sec:PartialDerivatives` we will briefly discuss this. However, it turns out that the function of three variables can be expressed as linear combinations of products of three single-variable functions. Each product consists of one function in the radial variable $r$, one in the angular variable $\theta$ and one in the time variable $t$, all satisfying an *ordinary differential equation*.

The single-variable functions in $\theta$ and $t$ are given by homogeneous second-order linear ordinary differential equations with constant coefficients, which are treated in {numref}`Sec:ODE2:Homogeneous`. For now we ignore these functions, and focus on the function in the radial variable $r$.

The single-variable function in the radial variable is a so-called *Bessel function*. In {numref}`Sec:ODE2:Series` we will see how we can find a series representation for a solution of the differential equation that it satisfies. It turns out that there is no closed-form expression for this function. It can, however, be defined by a power series.

::::::{prf:example}
:label: Ex:Series:Bessel

One of the most commonly used Bessel functions is the **Bessel function** $J_0(x)$ of the first kind of order $0$, which is defined by: 

$$
J_0(x)=\sum_{n=0}^{\infty}\frac{(-1)^nx^{2n}}{2^{2n}(n!)^2}.
$$

Note that this is a power series in $x$ which is convergent for $x=0$. For $x\neq0$ we might apply the ratio test: let $a_n=\displaystyle\frac{(-1)^nx^{2n}}{2^{2n}(n!)^2}$, then we have:

$$
\begin{align*} 
\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|&=\lim\limits_{n\to\infty}\left|\frac{(-1)^{n+1}x^{2n+2}}{2^{2n+2}((n+1)!)^2}\cdot\frac{2^{2n}(n!)^2}{(-1)^nx^{2n}}\right|\\
&=\lim\limits_{n\to\infty}\frac{x^2}{4(n+1)^2}\\
&=0.
\end{align*} 
$$ 
 
Hence, the series converges for all $x\neq0$ as well. We conclude that the power series converges for all $x\in\mathbb{R}$ (the radius of convergence is $R=\infty$). This implies that the domain of the Bessel function $J_0(x)$, the interval of convergence of the series, is $(-\infty,\infty)=\mathbb{R}$.

Using {prf:ref}`Thm:Series:DifferentiationIntegration` we obtain for all $x\in\mathbb{R}$

$$
\begin{align*}
J_0'(x)&=\sum_{n=1}^{\infty}\frac{(-1)^n(2n)x^{2n-1}}{2^{2n}(n!)^2}\\
&=\sum_{n=1}^{\infty}\frac{(-1)^nx^{2n-1}}{2^{2n-1}n!(n-1)!}\\
&=\sum_{n=0}^{\infty}\frac{(-1)^{n+1}x^{2n+1}}{2^{2n+1}(n+1)!n!}. \\
\end{align*}
$$

This last power series is exactly minus the **Bessel function** $J_1(x)$ of the first kind of order $1$, so we have found the relation

$$
J_0'(x) = -J_1(x),
$$

where

$$
J_1(x)=\sum_{n=0}^{\infty}\frac{(-1)^nx^{2n+1}}{2^{2n+1}(n+1)!n!}.
$$

{numref}`Fig:PowerSeries:BesselHalf` shows the graphs of $J_0(x)$ and $J_1(x)$.

:::{applet}
:url: calculus/power_series/Bessel_functions_0_and_1
:name: Fig:PowerSeries:BesselHalf
:class: dark-light

The graphs of the functions $J_0(x)$, the Bessel function of the first kind of order $0$, and $J_1(x)$, the Bessel function of the first kind of order $1$.
:::

::::::

::::{note}
The German mathematician [Friedrich Wilhelm Bessel (1784-1846)](https://en.wikipedia.org/wiki/Friedrich_Wilhelm_Bessel) originally introduced these Bessel functions when solving Kepler's equation for describing planetary motion. Later, the Bessel functions have been applied in many different physical situations, including the temperature distribution in a circular plate and, of course, the shape of a vibrating drumhead.
::::

::::{question} Multiple-choice Single-select
:type: multiple-choice
:variant: single-select
:admonition:
:class: question
:showanswer:
:columns: 1 1 1 1

Simplify $\displaystyle\frac{d}{dx}\left(xJ_1(x)\right)$.

Select the correct answer.
---
[ ] $J_0(x)$.
> Note that the power series for $xJ_1(x)$ has the form $\displaystyle\sum_{n=0}^{\infty}c_nx^{2n+2}$ and the derivative of $x^{2n+2}$ equals $(2n+2)x^{2n+1}$.
[ ] $J_1(x)$.
> Note that the power series for $xJ_1(x)$ has the form $\displaystyle\sum_{n=0}^{\infty}c_nx^{2n+2}$ and the derivative of $x^{2n+2}$ equals $(2n+2)x^{2n+1}$.
[x] $xJ_0(x)$.
> $xJ_1(x)=\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^nx^{2n+2}}{2^{2n+1}(n+1)!n!}$ which has derivative $\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n(2n+2)x^{2n+1}}{2^{2n+1}(n+1)!n!}=\sum_{n=0}^{\infty}\frac{(-1)^nx^{2n+1}}{2^{2n}(n!)^2}=xJ_0(x)$. This can also be written as $\displaystyle\int xJ_0(x)\,dx=xJ_1(x)+C$.
[ ] $xJ_1(x)$.
> Note that the power series for $xJ_1(x)$ has the form $\displaystyle\sum_{n=0}^{\infty}c_nx^{2n+2}$ and the derivative of $x^{2n+2}$ equals $(2n+2)x^{2n+1}$.
---

::::

## Grasple exercises

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/300aabd4-eacd-4f76-8bf9-e88bfca969f6?id=65534
:label: Grasple:65534
:dropdown:
:description: What is the centre of the power series?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/92b1f6b9-1d1f-4782-84d0-d89df49400d5?id=65533
:label: Grasple:65533
:dropdown:
:description: What is the centre of the power series?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/25aeddd0-0af5-41e7-840c-e4ad43859ced?id=65518
:label: Grasple:65518
:dropdown:
:description: Find the centre, the radius of convergence and the interval of convergence of the power series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/73aeba96-c207-4c35-ad5d-e2a2a960381a?id=65525
:label: Grasple:65525
:dropdown:
:description: Find the centre, the radius of convergence and the interval of convergence of the power series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/87853ba6-e687-42e9-b61b-bc7fb0f91352?id=65522
:label: Grasple:65522
:dropdown:
:description: Find the centre, the radius of convergence and the interval of convergence of the power series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/e74750ad-0e4b-4705-b816-19dde5ee258d?id=65528
:label: Grasple:65528
:dropdown:
:description: Find the centre, the radius of convergence and the interval of convergence of the power series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/0678d3a7-506b-463f-a4d2-ff8d731a003e?id=65484
:label: Grasple:65484
:dropdown:
:description: Find the radius of convergence and the interval of convergence of the power series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/d628879f-58b2-4bf6-903c-90e870000f7a?id=79499
:label: Grasple:79499
:dropdown:
:description: Find the radius of convergence and the interval of convergence of the power series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/9bffa7d0-6b51-4811-a85b-c0c23ca4a235?id=65482
:label: Grasple:65482
:dropdown:
:description: Find the radius of convergence and the interval of convergence of the power series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/e2005d6c-2f9c-4081-b868-451b4687a8fb?id=65516
:label: Grasple:65516
:dropdown:
:description: Find the radius of convergence and the interval of convergence of the power series.

::::

:::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/e7081fae-ca52-44fd-91e8-11505ddd55dd?id=65480
:label: Grasple:65480
:dropdown:
:description: Find the radius of convergence and the interval of convergence of the power series.

::::

:::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/67cb1e8c-e37c-49a9-99ab-7ca8e4906a06?id=65388
:label: Grasple:65388
:dropdown:
:description: Find the coefficients and the radius of convergence of the power series.

::::

:::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/447fba48-0dd6-4adc-893a-df82033127e8?id=65582
:label: Grasple:65582
:dropdown:
:description: Find a specific coefficient of the power series.

::::

:::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/93479c83-bcdc-404b-aac4-3c3baa77a5d7?id=65583
:label: Grasple:65583
:dropdown:
:description: Find a specific coefficient of the power series.

::::

:::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/bcb6722e-817f-4675-9650-a77677cb2d39?id=65387
:label: Grasple:65387
:dropdown:
:description: Determine the coefficients of the power series.

::::

:::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/ec3e311e-6b50-4e77-afe5-50e2d3cf8c75?id=79502
:label: Grasple:79502
:dropdown:
:description: Determine the first three coefficients of the power series.

::::

:::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/396f1dc1-431c-45c8-8aff-03b5e853ff49?id=65390
:label: Grasple:65390
:dropdown:
:description: Which function is represented by the power series?

::::

:::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/4e835e1c-6965-475f-bb84-d1375e8ba3d3?id=65395
:label: Grasple:65395
:dropdown:
:description: Find the sum function of the power series.

::::

:::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/c2b155d2-0dbb-4057-a89b-c5f6de003611?id=65400
:label: Grasple:65400
:dropdown:
:description: Find the sum function of the power series.

::::

:::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/1d337056-a4a7-437e-88b8-14d0fabec826?id=65391
:label: Grasple:65391
:dropdown:
:description: Find the sum function of the power series.

::::

:::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/0f1edfce-044a-4bac-a189-d2fa692ed5a7?id=141332
:label: Grasple:141332
:dropdown:
:description: Find the sum of the series $\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)3^n}$.

::::

:::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/9e7b7b55-d459-48e9-801f-476413a6609f?id=65562
:label: Grasple:65562
:dropdown:
:description: Use differentiation to find the sum of several series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/345547a3-748f-4c3c-bf34-bfadf03813b8?id=135083
:label: Grasple:135083
:dropdown:
:description: Use differentiation to find the sum of several series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/c5b5899e-c874-4baa-8642-ae4963c8b228?id=141335
:label: Grasple:141335
:dropdown:
:description: Find the sum of the series $\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{(3n+1)8^n}$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/66254aa7-3c51-446e-adcc-98c4090dac0a?id=141339
:label: Grasple:141339
:dropdown:
:description: Find the sums of the series $\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)(n+1)3^n}$ and $\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)(n+1)}$.

::::
