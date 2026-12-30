(Sec:Series:GeneratingFunctions)=
# Generating functions

## Introduction

For every sequence we may define a corresponding power series for which the coefficients are the terms of the sequence. Such a series is called a *generating series*. If this power series has a positive radius of convergence, then the sum is called a *generating function*.

::::::{prf:definition} Generating function
:label: Def:Series:GeneratingFunction

If $(a_n)_{n=p}^{\infty}$ denotes a sequence, then a series of the form $\displaystyle\sum_{n=p}^{\infty}a_nx^n$ is called a **generating series** for the sequence. If the series converges for $x\in I$ for some nonempty interval $I$ with sum $f(x)$, then

$$
f(x)=\sum_{n=p}^{\infty}a_nx^n
$$

is called a **generating function** for the sequence.
::::::

Note that the series $\displaystyle\sum_{n=p}^{\infty}a_nx^n$ is a power series in $x$. Using the ratio test, for instance, we might be able to find the radius of convergence and therefore the interval of convergence $I$. For $x\in I$ the value of $f(x)$ might give rise to interesting properties of the corresponding sequence.

:::{prf:example}
:label: Ex:Series:GeneratingFunctionsExample

1) The sequence $(1,1,1,\ldots)$ has the generating series $\displaystyle\sum_{n=0}^{\infty}x^n$ which converges for $|x|<1$ with sum $\dfrac{1}{1-x}$. We have

$$
\frac{1}{1-x}=\sum_{n=0}^{\infty}x^n=1+x+x^2+\cdots,\quad |x|<1.
$$

2) A generating series for the natural numbers $(n)_{n=0}^{\infty}$ is $\displaystyle\sum_{n=0}^{\infty}nx^n$. Applying the ratio test,

$$
\lim\limits_{n\to\infty}\left|\frac{n+1}{n}\right|=1,
$$

we conclude that the series absolutely converges for $|x|<1$. Note that $\displaystyle\frac{1}{1-x}=\sum_{n=0}^{\infty}x^n$ for $|x|<1$. Differentiating (see {prf:ref}`Thm:Series:DifferentiationIntegration`) we obtain that $\displaystyle\frac{1}{(1-x)^2}=\sum_{n=1}^{\infty}nx^{n-1}$ for $|x|<1$. We conclude that for $|x|<1$

$$
\frac{x}{(1-x)^2}=\sum_{n=0}^{\infty}nx^n=0+x+2x^2+3x^3+\cdots
$$

is a generating function for the sequence of the natural numbers $(n)_{n=0}^{\infty}$.

3) The generating function for the sequence $\left(\frac{1}{n!}\right)_{n=0}^{\infty}$ equals

$$
1+x+\frac{1}{2}x^2+\frac{1}{6}x^3+\cdots=\sum_{n=0}^{\infty}\frac{1}{n!}x^n=e^x,\quad x\in\mathbb{R}.
$$

:::

Later in this section we will study the sequence of {prf:ref}`Fibonacci numbers <Def:Sequences:FibonacciSequence>`, but we will start with the sequence of the so-called *harmonic numbers*.

## The harmonic numbers

In {prf:ref}`Ex:Series:HarmonicSeries` we have seen the *harmonic series* $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n}$ as an example of a divergent series although the general term tends to zero. The partial sums,

$$
H_n=\sum_{k=1}^n\frac{1}{k},\quad n=1,2,3,\ldots,
$$

are called the **harmonic numbers**. The first ten are

$$
\begin{align*}
&H_1=1,\quad H_2=1+\tfrac{1}{2}=\tfrac{3}{2},\quad H_3=\tfrac{3}{2}+\tfrac{1}{3}=\tfrac{11}{6},\quad H_4=\tfrac{11}{6}+\tfrac{1}{4}=\tfrac{25}{12},\\
&\quad H_5=\tfrac{25}{12}+\tfrac{1}{5}=\tfrac{137}{60},\quad H_6=\tfrac{137}{60}+\tfrac{1}{6}=\tfrac{49}{20},\quad H_7=\tfrac{49}{20}+\tfrac{1}{7}=\tfrac{363}{140},\\
&\quad\quad H_8=\tfrac{363}{140}+\tfrac{1}{8}=\tfrac{761}{280},\quad H_9=\tfrac{761}{280}+\tfrac{1}{9}=\tfrac{7129}{2520},\quad H_{10}=\tfrac{7129}{2520}+\tfrac{1}{10}=\tfrac{7381}{2520}.
\end{align*}
$$

Note that

:::{math}
:label: Eq:GeneratingFunctions:BeforeChange

\sum_{n=1}^{\infty}\frac{H_n}{n^2}=\sum_{n=1}^{\infty}\frac{1}{n^2}\sum_{k=1}^n\frac{1}{k}=\sum_{n=1}^{\infty}\sum_{k=1}^n\frac{1}{kn^2}.
:::

Before we continue, we visualised which pairs $(n,k)$ are used in Equation {eq}`Eq:GeneratingFunctions:BeforeChange` in {numref}`Fig:GeneratingFunctions:ChangeOrderOfSummation`. For every integer $n\in[1,\infty)$ we must take all pairs $(n,k)$ with integer $k\in[1,n]$, which is represented by the vertical lines.

Changing the order of summation here means that we want an inner sum that runs over all allowed integer values of $n$ for a given integer $k$ and an outer sum that runs over all allowed integer values for $k$ _without_ changing the indicated pairs in {numref}`Fig:GeneratingFunctions:ChangeOrderOfSummation`. From the figure we see that the allowed values for $k$ are all integers in $[1,\infty)$ and for a given $k$ the summation over $n$ runs over integers in $[k,\infty)$. Use the switch in the image to see this order visualised by horizontal lines.

:::{applet}
:url: calculus/generating_functions/change_order_of_summation
:name: Fig:GeneratingFunctions:ChangeOrderOfSummation
:class: dark-light

The pairs $(n,k)$ that are used in Equation {eq}`Eq:GeneratingFunctions:BeforeChange`. The vertical lines represent the order of summation $\displaystyle\sum_{n=1}^{\infty}\sum_{k=1}^n$. Use the switch to change the order of summation to $\sum_{k=1}^{\infty}\sum_{n=k}^{\infty}$ and to change the vertical lines to the corresponding horizontal lines.
:::

Now we change the order of summation to obtain in Equation {eq}`Eq:GeneratingFunctions:BeforeChange`, in combination with using the shift $n\to n+k$,

$$
\begin{align*}
\sum_{n=1}^{\infty}\frac{H_n}{n^2}&=\sum_{k=1}^{\infty}\sum_{n=k}^{\infty}\frac{1}{kn^2}\\
&=\sum_{k=1}^{\infty}\sum_{n=0}^{\infty}\frac{1}{k(n+k)^2}\\
&=\sum_{k=1}^{\infty}\frac{1}{k^3}+\sum_{k=1}^{\infty}\sum_{n=1}^{\infty}\frac{1}{k(n+k)^2}.
\end{align*}
$$

Now we use the symmetry

$$
\sum_{k=1}^{\infty}\sum_{n=1}^{\infty}\frac{1}{k(n+k)^2}=\sum_{k=1}^{\infty}\sum_{n=1}^{\infty}\frac{1}{n(k+n)^2}
$$

to obtain that

$$
\begin{align*}
\sum_{k=1}^{\infty}\sum_{n=1}^{\infty}\frac{1}{k(n+k)^2}
&=\frac{1}{2}\sum_{k=1}^{\infty}\sum_{n=1}^{\infty}\left(\frac{1}{k(n+k)^2}+\frac{1}{n(k+n)^2}\right)\\
&=\frac{1}{2}\sum_{k=1}^{\infty}\sum_{n=1}^{\infty}\frac{n+k}{kn(k+n)^2}\\
&=\frac{1}{2}\sum_{k=1}^{\infty}\sum_{n=1}^{\infty}\frac{1}{kn(k+n)}.
\end{align*}
$$

Now we use the partial fraction decomposition

$$
\frac{1}{k(k+n)}=\frac{1}{n}\left(\frac{1}{k}-\frac{1}{k+n}\right)
$$

to find that

$$
\begin{align*}
\sum_{k=1}^{\infty}\sum_{n=1}^{\infty}\frac{1}{k(n+k)^2}
&=\frac{1}{2}\sum_{k=1}^{\infty}\sum_{n=1}^{\infty}\frac{1}{n^2}\left(\frac{1}{k}-\frac{1}{k+n}\right)\\
&=\frac{1}{2}\sum_{n=1}^{\infty}\frac{1}{n^2}\sum_{k=1}^{\infty}\left(\frac{1}{k}-\frac{1}{k+n}\right)\\
&=\frac{1}{2}\sum_{n=1}^{\infty}\frac{1}{n^2}\sum_{k=1}^n\frac{1}{k}\\
&=\frac{1}{2}\sum_{n=1}^{\infty}\frac{H_n}{n^2}.
\end{align*}
$$

So we conclude that $\displaystyle\sum_{n=1}^{\infty}\frac{H_n}{n^2}=\sum_{k=1}^{\infty}\frac{1}{k^3}+\frac{1}{2}\sum_{n=1}^{\infty}\frac{H_n}{n^2}$, which implies that

$$
\displaystyle\sum_{n=1}^{\infty}\frac{H_n}{n^2}=2\sum_{k=1}^{\infty}\frac{1}{k^3}=2\zeta(3).
$$

Here $\zeta(s)$ denotes the *Riemann zeta function* (see {numref}`Sec:Series:RiemannZetaFunction`), named after the German mathematician [Georg Friedrich Bernhard Riemann (1826-1866)](https://en.wikipedia.org/wiki/Bernhard_Riemann). The value of $\zeta(3)\approx1.20206$ is also known as *Apéry's constant*, named after the Greek-French mathematician [Roger Apéry (1916-1994)](https://en.wikipedia.org/wiki/Roger_Ap%C3%A9ry), who proved its irrationality.

The harmonic numbers satisfy the recurrence relation $H_1=1$ and 

:::{math}
:label: Eq:Series:Harmonic1

H_{n+1}=H_n+\frac{1}{n+1},\quad n=1,2,3,\ldots.
:::

If we multiply by $x^{n+1}$ and sum over $n=1,2,3,\ldots$ we obtain

:::{math}
:label: Eq:Series:Harmonic2

\sum_{n=1}^{\infty}H_{n+1}x^{n+1}=\sum_{n=1}^{\infty}H_nx^{n+1}+\sum_{n=1}^{\infty}\frac{x^{n+1}}{n+1}.
:::

Let $g(x)=\displaystyle\sum_{n=1}^{\infty}H_nx^n$ be a *generating function* for the harmonic numbers, then we have

$$
\sum_{n=1}^{\infty}H_{n+1}x^{n+1}=\sum_{n=2}^{\infty}H_nx^n=g(x)-H_1x=g(x)-x.
$$

Furthermore, we have by integration of $\displaystyle\frac{1}{1-x}=\sum_{n=0}^{\infty}x^n$ for $|x|<1$ that

$$
-\ln(1-x)=C+\sum_{n=0}^{\infty}\frac{x^{n+1}}{n+1},\quad|x|<1.
$$

For $x=0$ this reads $0=-\ln(1)=C+0$ which implies that $C=0$. Hence, we have

$$
\sum_{n=1}^{\infty}\frac{x^{n+1}}{n+1}=\sum_{n=0}^{\infty}\frac{x^{n+1}}{n+1}-x=-\ln(1-x)-x.
$$

Finally, Equation {eq}`Eq:Series:Harmonic2` leads to

$$
g(x)-x=xg(x)-\ln(1-x)-x\quad\Longleftrightarrow\quad (1-x)g(x)=-\ln(1-x).
$$

This implies that $g(x)=\displaystyle-\frac{\ln(1-x)}{1-x}$. Using Equation {eq}`Eq:Series:Harmonic1` and the fact that $H_n\geq1$, we obtain

$$
\lim_{n\to\infty}\left|\frac{H_{n+1}x^{n+1}}{H_nx^n}\right|=\lim_{n\to\infty}\frac{H_{n+1}}{H_n}|x|=\lim_{n\to\infty}\left(1+\frac{1}{(n+1)H_n}\right)|x|=|x|.
$$

So, the ratio test implies that the radius of convergence is $R=1$. For instance, this implies that

$$
\sum_{n=1}^{\infty}\frac{H_n}{2^n}=g(\tfrac{1}{2})=-\frac{\ln\left(1-\frac{1}{2}\right)}{1-\frac{1}{2}}=-2\ln(\tfrac{1}{2})=2\ln(2).
$$

Differentiation of $\displaystyle\sum_{n=1}^{\infty}H_nx^n=g(x)=-\frac{\ln(1-x)}{1-x}$ for $|x|<1$ leads to

$$
\sum_{n=1}^{\infty}nH_nx^{n-1}=\frac{1}{(1-x)^2}-\frac{\ln(1-x)}{(1-x)^2}=\frac{1-\ln(1-x)}{(1-x)^2},\quad|x| < 1.
$$

For instance, this implies that $\displaystyle\sum_{n=1}^{\infty}\frac{nH_n}{2^n}=\frac{1}{2}\cdot\frac{1-\ln(\frac{1}{2})}{(\frac{1}{2})^2}=2+2\ln(2)$.

Differentiating once more, we obtain

$$
\begin{align*}
\sum_{n=2}^{\infty}n(n-1)H_nx^{n-2}&=\frac{1-x+2(1-x)\left(1-\ln(1-x)\right)}{(1-x)^4}\\
&=\frac{1+2\left(1-\ln(1-x)\right)}{(1-x)^3}\\
&=\frac{3-2\ln(1-x)}{(1-x)^3},\quad|x|<1.
\end{align*}
$$

For instance, this implies that $\displaystyle\sum_{n=2}^{\infty}\frac{n(n-1)H_n}{2^n}=\frac{1}{4}\cdot\frac{3-2\ln(\frac{1}{2})}{(\frac{1}{2})^3}=6+4\ln(2)$.

## A generating function for the Fibonacci numbers

Earlier we have seen that the sequence of {prf:ref}`Fibonacci numbers <Def:Sequences:FibonacciSequence>` 

$$
1,1,2,3,5,8,13,21,34,55,89,\ldots
$$

is defined by $F_{n+2}=F_n+F_{n+1}$ for $n=1,2,3,\ldots$ with $F_1=F_2=1$.

For computational reasons we also define $F_0=0$.

Now we consider the *generating function* $f(x)=\displaystyle\sum_{n=1}^{\infty}F_nx^n=\sum_{n=0}^{\infty}F_nx^n$, then we have, using the definition,

$$
\begin{align*}
x^2f(x)&=\sum_{n=0}^{\infty}F_nx^{n+2}\\
&=\sum_{n=0}^{\infty}F_{n+2}x^{n+2}-\sum_{n=0}^{\infty}F_{n+1}x^{n+2}\\
&=\sum_{n=1}^{\infty}F_nx^n-F_1x-x\sum_{n=1}^{\infty}F_nx^n\\
&=f(x)-x-xf(x). 
\end{align*}
$$

This implies that

$$
(1-x-x^2)f(x)=x\quad\Longrightarrow\quad f(x)=\frac{x}{1-x-x^2}.
$$
 
In order to find the radius of convergence we apply the ratio test: for $x\neq0$, let $a_n=F_nx^n$, then we have using {prf:ref}`Thm:Sequences:FibonacciSpiral`

$$ 
\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|=\lim\limits_{n\to\infty}\left|\frac{F_{n+1}x^{n+1}}{F_nx^n}\right|=\lim\limits_{n\to\infty}\frac{F_{n+1}}{F_n}|x|=\varphi|x|, 
$$ 
 
where $\displaystyle\lim\limits_{n\to\infty}\frac{F_{n+1}}{F_n}=\varphi=\frac{1+\sqrt{5}}{2}\approx1.618$ denotes the *golden ratio*.

Now the ratio test implies that the generating series is absolutely convergent if $|x| < \displaystyle\frac{1}{\varphi}=\varphi-1\approx0.618$.

For instance, this implies that $\displaystyle\sum_{n=1}^{\infty}\frac{F_n}{2^n}=f(\tfrac{1}{2})=\frac{\frac{1}{2}}{1-\frac{1}{2}-\frac{1}{4}}=2$.

Differentiation leads to

$$
\sum_{n=1}^{\infty}nF_nx^{n-1}=f'(x)=\frac{1-x-x^2+x+2x^2}{(1-x-x^2)^2}=\frac{1+x^2}{(1-x-x^2)^2}.
$$

For instance, this implies that $\displaystyle\sum_{n=1}^{\infty}\frac{nF_n}{2^n}=\tfrac{1}{2}G'(\tfrac{1}{2})=\frac{1+\frac{1}{4}}{2\left(1-\frac{1}{2}-\frac{1}{4}\right)^2}=10$.

Differentiating once more, we obtain

$$
\begin{align*}
\sum_{n=2}^{\infty}n(n-1)F_nx^{n-2}&=f''(x)\\
&=\frac{2x(1-x-x^2)^2-2(1-x-x^2)(-1-2x)(1+x^2)}{(1-x-x^2)^4}\\
&=\frac{2(x-x^2-x^3+1+x^2+2x+2x^3)}{(1-x-x^2)^3}\\
&=\frac{2(1+3x+x^3)}{(1-x-x^2)^3}.
\end{align*}
$$

For instance, this implies that $\displaystyle\sum_{n=2}^{\infty}\frac{n(n-1)F_n}{2^n}=\tfrac{1}{4}f''(\tfrac{1}{2})=\frac{2\left(1+\frac{3}{2}+\frac{1}{8}\right)}{4\left(1-\frac{1}{2}-\frac{1}{4}\right)^3}=84$.

Finally, let's try to solve $f(x)=1$ with $\displaystyle|x|<\frac{1}{\varphi}=\varphi-1\approx0.618$:

$$
\begin{align*}
\frac{x}{1-x-x^2}=1&\quad\Longleftrightarrow\quad x=1-x-x^2\\
&\quad\Longleftrightarrow\quad(x+1)^2=2\\
&\quad\Longleftrightarrow\quad x=-1\pm\sqrt{2}.
\end{align*}
$$
Since $\sqrt{2}-1\approx0.414$ this leads to the remarkable result that $\displaystyle\sum_{n=1}^{\infty}\left(\sqrt{2}-1\right)^nF_n=1$.

:::{question}
:type: short-answer
:variant: blocks
:admonition:
:class: question
:showanswer:

---
M[-\frac{1}{3}] What is the value of $\displaystyle\sum_{n=1}^{\infty}(1-\sqrt{2})^nF_n$?
= Note that $\displaystyle\sum_{n=1}^{\infty}F_nx^n=f(x)=\frac{x}{1-x-x^2}$ for $|x|<\varphi$. Substitution of $1-\sqrt{2}\approx-0.414$ we obtain that $\displaystyle\sum_{n=1}^{\infty}(1-\sqrt{2})^nF_n=\frac{1-\sqrt{2}}{1-(1-\sqrt{2})-(1-\sqrt{2})^2}=-\frac{1}{3}$.
> Use the generating function $\displaystyle\sum_{n=1}^{\infty}F_nx^n=f(x)=\frac{x}{1-x-x^2}$ for $|x|<\varphi$.
---
:::

## Grasple exercises

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/89fbd87a-ca87-42d5-ab41-a3d754547409?id=134431
:label: Grasple:134431
:dropdown:
:description: Find the sums of series involving harmonic numbers.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/12b9a446-60d0-498a-9a94-63d7d2cb84d3?id=134421
:label: Grasple:134421
:dropdown:
:description: Show that $\displaystyle\int_0^1\frac{1-x^{n}}{1-x}\,dx=H_{n}$ for $n=1,2,3,\ldots$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/ed07b2f7-e13f-4a10-af5c-9aa3e1f89a36?id=134427
:label: Grasple:134427
:dropdown:
:description: Show that $\displaystyle\int_0^1x^{n-1}\ln\left(1-x\right)\,dx=-\frac{H_{n}}{n}$ for $n=1,2,3,\ldots$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/c705fc0a-6e9b-4b6a-ad11-a5a412b62e1d?id=134401
:label: Grasple:134401
:dropdown:
:description: Find the sums of $\displaystyle\sum_{n=1}^{\infty}\left(-1\right)^{n-1}\frac{F_{n}}{2^{n}}$, $\displaystyle\sum_{n=1}^{\infty}\left(-1\right)^{n-1}\frac{nF_{n}}{2^{n}}$ and $\displaystyle\sum_{n=2}^{\infty}\left(-1\right)^{n}\frac{n\left(n-1\right)F_{n}}{2^{n}}$.

::::

Consider the sequence of *Lucas numbers* 

$$
1,3,4,7,11,18,29,47,76,123,199,\ldots,
$$

which is defined by 

$$
L_{n+2}=L_n+L_{n+1}\quad\text{for}\quad n=1,2,3,\ldots
$$ 

with $L_1=1$ and $L_2=3$. For computational reasons we also define $L_0=2$.

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/2b5073ca-075a-4ae3-8b39-61021941b19f?id=134404
:label: Grasple:134404
:dropdown:
:description: Find and apply the generating function $F(x)=\displaystyle\sum_{n=0}^{\infty}L_nx^n$ for the Lucas numbers.

::::
