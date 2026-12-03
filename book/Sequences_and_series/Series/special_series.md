(Sec:Series:SpecialSeries)=
# Special types of series

## Introduction

In this section we consider several special types of series. These types of series are important because they often appear in applications. We find out under which conditions they converge or diverge. In later sections these can be used to find out the convergence behaviour of other series.

(Sec:Series:GeometricSeries)=
## Geometric series

Among the most important examples of infinite series is the geometric series, which is the summation of the terms of a geometric sequence (compare with {prf:ref}`Ex:SumsAndProducts:IntroductionFiniteGeometric`):

:::{prf:definition}
:label: Def:Series:GeometricSeries

A **geometric series** is a series of the form $\displaystyle\sum_{n=1}^{\infty}ar^{n-1}=a+ar+ar^2+\cdots$, where $a$ is the first term and $r$ is the **common ratio**.
:::

:::{note}
Note that we could also write 

$$
\sum_{n=0}^{\infty}ar^n=a+ar+ar^2+\cdots.
$$

This notation will often be used in the sections starting with {numref}`Sec:Series:PowerSeries`.
:::

::::::{prf:example} 
:label: Ex:Series:GeometricSeries1

Consider the geometric series

$$
\sum_{n=1}^{\infty}\left(\frac{1}{2}\right)^n=\frac{1}{2}+\frac{1}{4}+\frac{1}{8}+\frac{1}{16}+\frac{1}{32}+\cdots.
$$

The $n$th partial sum of this series is, using $a=r=\frac{1}{2}$ in {prf:ref}`Ex:SumsAndProducts:IntroductionFiniteGeometric`:

$$
\begin{align*}
s_n &= \sum_{k=1}^n\left(\frac{1}{2}\right)^k \\
&= \frac{\frac{1}{2}\left(1-\left(\frac{1}{2}\right)^n\right)}{1-\frac{1}{2}} \\
&= 1-\left(\frac{1}{2}\right)^n.
\end{align*}
$$

This means that

$$
\lim_{n\to\infty}s_n=\lim_{n\to\infty}\left(1-\left(\frac{1}{2}\right)^n\right)=1,
$$

and so the geometric series $\displaystyle\sum_{n=1}^{\infty}\left(\frac{1}{2}\right)^n$ converges and its sum equals $1$. In other words, we have

$$
\sum_{n=1}^{\infty}\left(\frac{1}{2}\right)^n=\frac{1}{2}+\frac{1}{4}+\frac{1}{8}+\frac{1}{16}+\frac{1}{32}+\cdots=1.
$$

Compare with {prf:ref}`Ex:Series:GeometricSeriesExample`.
::::::

The result of {prf:ref}`Ex:SumsAndProducts:IntroductionFiniteGeometric` can be used to find the sum of any convergent geometric series:

::::::{prf:theorem} Geometric series
:label: Thm:Series:GeometricSeries

A *geometric series* $\displaystyle\sum_{n=1}^{\infty}ar^{n-1}=a+ar+ar^2+\cdots$ with $a\neq0$ and *common ratio* $r$ is convergent if $|r|<1$ and divergent if $|r|\geq1$.

For $|r|<1$ the sum of the series equals $\displaystyle\frac{a}{1-r}$.
::::::

::::::{admonition} Proof of {prf:ref}`Thm:Series:GeometricSeries`
:class: tudproof, dropdown
For $r=1$ the series trivially diverges. For $r\neq1$ consider the $n$th partial sum

$$
s_n=\displaystyle\sum_{k=1}^nar^{k-1}=a+ar+ar^2+\cdots+ar^{n-1}.
$$

Then we have (compare with {prf:ref}`Ex:SumsAndProducts:IntroductionFiniteGeometric`)

$$
\htmlClass{compact}{
\begin{array}{rllllllllllllllllllll}
 s_n & = & a & + & ar & + & ar^2 & + & \cdots & + & ar^{n-2} & + & ar^{n-1} \\
rs_n & = &   &   & ar & + & ar^2 & + & \cdots & + & ar^{n-2} & + & ar^{n-1} & + & ar^n.
\end{array}
}
$$

Subtracting the two equations we obtain

$$
(1-r)s_n=a-ar^n=a(1-r^n)\quad\Longrightarrow\quad s_n=\frac{a(1-r^n)}{1-r},\quad r\neq1.
$$

In {prf:ref}`Thm:Sequences:ConvergenceGeometric` we have seen that $\lim\limits_{n\to\infty}r^n$ only converges for $-1<r\leq1$ and 

$$
\lim\limits_{n\to\infty}r^n=\begin{cases}0, &-1<r<1\\1, &r=1.\end{cases}
$$

We conclude that the series $\displaystyle\sum_{n=1}^{\infty}ar^{n-1}$ converges for $|r|<1$ and diverges for $|r|\geq1$.

Furthermore, for $|r|<1$ the sum of the series equals $\displaystyle\lim_{n\to\infty}s_n=\frac{a}{1-r}$.
::::::

::::::{important}
Note that the series should have starting index $1$ and the power of the common ratio should be $n-1$ for the formula in {prf:ref}`Thm:Series:GeometricSeries` to work. If the series does not have this form, then you can always use the properties of series to rewrite the series in a form that does have this form, and then apply the formula.

Alternatively, a nice way to remember the sum of a convergent geometric series is

$$
\text{sum}=\frac{\text{first term}}{1-\text{common ratio}}.
$$

::::::

::::::{note}
:name: Note:Series:GeometricSeries

The special case $a=1$ with starting index $n=0$ reads

$$
\sum_{n=0}^{\infty}r^n=1+r+r^2+\cdots=\frac{1}{1-r},\quad|r|<1.
$$

In {numref}`Sec:Series:PowerSeries` on power series we will often make use of this result.
::::::

::::{prf:example}
:label: Ex:Series:GeometricSeriesExample1

Consider the following infinite sequence:

$$
\frac{1}{5},-\frac{2}{25},\frac{4}{125},-\frac{8}{625},\ldots
$$

In this sequence each subsequent term is $-\frac{2}{5}$ times its predecessor, so the common ratio is $r=-\frac{2}{5}$. The first term of the sequence is $a=\frac{1}{5}$, so we can write the series related to this sequence as

$$
\frac{1}{5}-\frac{2}{25}+\frac{4}{125}-\frac{8}{625}+\cdots = \sum_{n=1}^{\infty}\frac{1}{5}\left(-\frac{2}{5}\right)^{n-1}.
$$

Because the common ratio $r=-\frac{2}{5}$ satisfies $|r|<1$, the geometric series $\displaystyle\sum_{n=1}^{\infty}\frac{1}{5}\left(-\frac{2}{5}\right)^{n-1}$ converges and its sum equals

$$
\frac{\frac{1}{5}}{1-\left(-\frac{2}{5}\right)} = \frac{\frac{1}{5}}{1+\frac{2}{5}} = \frac{\frac{1}{5}}{\frac{7}{5}} = \frac{1}{7},
$$

so we can conclude that

$$
\frac{1}{5}-\frac{2}{25}+\frac{4}{125}-\frac{8}{625}+\cdots=\frac{1}{7}.
$$

::::

In {numref}`Sec:Decimals` we introduced the notation $0.\overline{12}=0.1212121212\ldots$ to represent the number that has $12$ repeated indefinitely after the decimal point. We can convert this number into a quotient of integers by using the sum of a corresponding geometric series:

::::::{prf:example}
:label: Ex:Series:GeometricSeriesExample2

Notice that $0.\overline{12}$ can be written as:

$$
\begin{align*}
0.\overline{12} &= 0.12121212\ldots \\
&= 0.12 + 0.0012 + 0.000012 + 0.00000012 \cdots \\
&= \frac{12}{100} + \frac{12}{100^2} + \frac{12}{100^3} + \frac{12}{100^4} + \cdots \\
&= \sum_{n=1}^{\infty}\frac{12}{100}\left(\frac{1}{100}\right)^{n-1}.
\end{align*}
$$

By {prf:ref}`Thm:Series:GeometricSeries` the geometric series $\displaystyle\sum_{n=1}^{\infty}\frac{12}{100}\left(\frac{1}{100}\right)^{n-1}$ converges and we conclude that

$$
0.\overline{12}= \frac{\dfrac{12}{100}}{1-\dfrac{1}{100}}= \frac{\dfrac{12}{100}}{\dfrac{99}{100}}= \frac{12}{99}= \frac{4}{33}.
$$

Although this shows the power of geometric series, it is a bit of an overkill to use the formula for the sum of a geometric series to find a fraction for $0.\overline{12}$. The method used in {numref}`Sec:Decimals` is much more straightforward: if $p=0.\overline{12}$, then

$$
\begin{align*}
&100p=12.\overline{12}=12+0.\overline{12}=12+p\\
&\quad\Longrightarrow\quad99p=12\quad\Longleftrightarrow\quad p=\frac{12}{99}=\frac{4}{33}.
\end{align*}
$$

::::::

(Sec:Series:pSeries)=
## $p$-series

Another type of series is a _$p$-series_:

:::{prf:definition}
:label: Def:Series:pSeries

A **$p$-series** is a series of the form $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^p}$ for some real number $p$.

If $p=1$, the $p$-series is called the **harmonic series**.
:::

 The _harmonic series_, which you have already seen to be divergent in {prf:ref}`Ex:Series:HarmonicSeries`, is the special case $p=1$. You also have seen a $p$-series, which is convergent, with $p=2$ in {prf:ref}`Ex:Series:AbsoluteConvergence1`.

The next theorem gives a complete characterisation of the convergence behaviour of $p$-series:

::::{prf:theorem} $p$-series
:label: Thm:Series:pSeries

The $p$-series $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^p}$ is convergent if $p>1$ and divergent if $p\leq1$.
::::

The proof of this theorem relies again on the use of integrals:

::::::{admonition} Proof of {prf:ref}`Thm:Series:pSeries`
:class: tudproof, dropdown

For $p\leq0$ the general term of the series $\dfrac{1}{n^p}$ does not approach zero as $n\to\infty$, so by the {prf:ref}`test for divergence <Thm:Series:GeneralTermCorollary>` the series is divergent for $p\leq0$.

For $p=1$ the series is the harmonic series, which we have already shown to be divergent in {prf:ref}`Ex:Series:HarmonicSeries`.

For $0<p<1$ we start with a visualisation of the $N$th partial sum of the $p$-series $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^p}$, which is given in the figure below.

:::{applet}
:url: calculus/special_types_of_series/lower_bound_for_p-series
:name: Fig:Series:pSeries1
:nonumber:
:class: dark-light

Visualisation of the partial sum $s_{N}$ of a $p$-series for $0<p<1$. For comparison the graph of $f(x)=\dfrac{1}{x^p}$ is also given. The denominators in the figure are the values of $n^p$ rounded to two decimals (without showing trailing zeros).
:::

The area of the $n$th rectangle is $\dfrac{1}{n^p}$, so the area of all the rectangles is exactly the $N$th partial sum of the $p$-series. The graph of $f(x)=\dfrac{1}{x^p}$ is also given for comparison. The area of the $n$th rectangle is also larger than the integral of $f(x)=\dfrac{1}{x^p}$ between $x=n$ and $x=n+1$. From this we find:

$$
\begin{align*}
s_N &= \sum_{n=1}^{N}\dfrac{1}{n^p} \\
&> \sum_{n=1}^{N}\int_{n}^{n+1} \dfrac{1}{x^p}\,dx \\
&= \int_{1}^{N+1} \dfrac{1}{x^p}\,dx \\
&= \bigg[\frac{1}{1-p}\frac{1}{x^{p-1}}\bigg]_1^{N+1} \\
&= \frac{1}{1-p}\frac{1}{(N+1)^{p-1}} - \frac{1}{1-p}\frac{1}{1^{p-1}} \\
&= \frac{1}{1-p}\left(\frac{1}{(N+1)^{p-1}} - 1\right).
\end{align*}
$$

However, because $0<p<1$ we have $p-1<0$, so $\displaystyle\lim_{N\to\infty}\frac{1}{(N+1)^{p-1}}=\infty$. Hence, since $1-p>0$, the partial sums also diverge and the $p$-series is divergent for $0<p<1$.

For $p>1$ we start with observing that we can still compare with the graph of $f(x)=\dfrac{1}{x^p}$ to find a lower bound for the $N$th partial sum:

$$
s_N > \frac{1}{1-p}\left(\frac{1}{(n+1)^{p-1}} - 1\right).
$$

Because $p>1$, we have $p-1>0$, so $\displaystyle\lim_{N\to\infty}\frac{1}{(N+1)^{p-1}}=0$. Hence, we have

$$
\lim_{N\to\infty}\frac{1}{1-p}\left(\frac{1}{(N+1)^{p-1}} - 1\right) = \frac{1}{1-p}(0-1) = \frac{1}{p-1},
$$

and so

$$
\lim_{N\to\infty}s_N > \frac{1}{p-1}.
$$

:::{applet}
:url: calculus/special_types_of_series/upper_bound_for_p-series
:name: Fig:Series:pSeries2
:nonumber:
:class: dark-light

Visualisation of the $N$th partial sum of a $p$-series for $p>1$. For comparison the graph of $f(x)=\dfrac{1}{x^p}$ is also given. The denominators in the figure are the values of $n^p$ rounded to two decimals (without showing trailing zeros).
:::

On the other hand, see the figure above, we can also find an upper bound for the $N$th partial sum: 

$$
\begin{align*}
s_N &= \sum_{n=1}^N\frac{1}{n^p} \\
&= \frac{1}{1^p} + \sum_{n=2}^{N}\frac{1}{n^p} \\
&< 1 + \sum_{n=2}^N\int_{n-1}^n\frac{1}{x^p}dx \\
&= 1 + \int_1^N\frac{1}{x^p}dx \\
&= 1 + \bigg[\frac{1}{1-p}\frac{1}{x^{p-1}}\bigg]_1^N \\
&= 1 + \frac{1}{1-p}\frac{1}{N^{p-1}} - \frac{1}{1-p}\frac{1}{1^{p-1}} \\
&= 1 + \frac{1}{1-p}\left(\frac{1}{N^{p-1}} - 1\right).
\end{align*}
$$

Again we take the limit as $N$ approaches infinity and we find

$$
\lim_{N\to\infty}s_N \leq 1 + \frac{1}{1-p}(0-1) = 1-\frac{1}{1-p} = \frac{p}{p-1}.
$$

Since we now have found

$$
\frac{1}{p-1}<\lim\limits_{N\to\infty}s_N<\frac{p}{p-1},
$$

the partial sums of the $p$-series are bounded and therefore the series is convergent. Moreover, the sum of the series is a number between $\frac{1}{p-1}$ and $\frac{p}{p-1}$, but we cannot find the exact value of the sum using this method.

This proves that the $p$-series $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^p}$ is convergent if $p>1$ and divergent if $p\leq1$.
::::::

Later we will see that for $p=2$ the $p$-series evaluates to $\displaystyle\frac{1}{6}\pi^2$.

:::::{prf:theorem} Basel problem
:label: Thm:Series:BaselProblem

$$
\sum_{n=1}^{\infty}\frac{1}{n^2}=\frac{1}{6}\pi^2\approx1.64493.
$$ 

:::::

The problem of finding the sum of the series $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^2}$ is called the **Basel problem**, named after the hometown of the Swiss mathematician [Leonhard Euler (1707-1783)](https://en.wikipedia.org/wiki/Leonhard_Euler), who solved the problem in 1734.

We wil do this in {numref}`Sec:Series:Taylor` and in {numref}`Sec:Series:Fourier` (see {prf:ref}`Ex:Series:FourierExample2` and {prf:ref}`Ex:Series:FourierExample3`). In {numref}`Sec:MultivariableIntegration:BaselProblem` we will give two other proofs. 

## Telescoping series

:::::{margin}
::::{figure} Images/telescope.png
:name: Fig:Series:Telescope

A pirate using a telescope.
::::
:::::

In {prf:ref}`Def:SumsAndProducts:TelescopingSum` we already encountered finite summations with a _telescoping property_. We now extend that concept to infinite series, which are called _telescoping series_:

::::{prf:definition}
:label: Def:Series:TelescopingSeries

An infinite series $\displaystyle\sum_{n=p}^{\infty}a_n$ is called a **telescoping series** if there exists a sequence $(b_n)_{n=p}^{\infty}$ and a positive integer $q$ such that $a_n=b_{n}-b_{n+q}$ for all $n\in\{p,p+1,p+2,\ldots\}$.
::::

::::::{prf:example}
:label: Ex:Series:TelescopingSeries1

An example of a *telescoping series* is: $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n(n+1)}$.

Then the $n$th partial sum is: $s_n=\displaystyle\sum_{k=1}^n\frac{1}{k(k+1)}=\sum_{k=1}^n\left(\frac{1}{k}-\frac{1}{k+1}\right)$. Hence we have

$$
s_n=\frac{1}{1}-\cancel{\frac{1}{2}}+\cancel{\frac{1}{2}}-\cancel{\frac{1}{3}}+\cancel{\frac{1}{3}}-\cancel{\frac{1}{4}}+\cdots+\cancel{\frac{1}{n}}-\frac{1}{n+1}=1-\frac{1}{n+1}.
$$

Hence we have $\lim\limits_{n\to\infty}s_n=1$. This implies that the series is convergent and that 

$$
\sum_{n=1}^{\infty}\frac{1}{n(n+1)}=1.
$$

::::::

::::::{prf:example}
:label: Ex:Series:TelescopingSeries2

Another example is: $\displaystyle\sum_{n=2}^{\infty}\frac{1}{(n-1)(n+2)}$. Then we have

$$
\begin{align*}
&\sum_{k=2}^n\frac{1}{(k-1)(k+2)}=\frac{1}{3}\sum_{k=2}^n\left(\frac{1}{k-1}-\frac{1}{k+2}\right)\\
&=\frac{1}{3}\left(\frac{1}{1}-\cancel{\frac{1}{4}}+\frac{1}{2}-\cancel{\frac{1}{5}}+\frac{1}{3}-\cancel{\frac{1}{6}}+\cancel{\frac{1}{4}}-\cancel{\frac{1}{7}}+\right.\\
&{}\quad\quad\quad\quad\quad\left.{}\cdots+\cancel{\frac{1}{n-3}}-\frac{1}{n}+\cancel{\frac{1}{n-2}}-\frac{1}{n+1}+\cancel{\frac{1}{n-1}}-\frac{1}{n+2}\right)\\
&=\frac{1}{3}\left(1+\frac{1}{2}+\frac{1}{3}-\frac{1}{n}-\frac{1}{n+1}-\frac{1}{n+2}\right).
\end{align*}
$$

This implies that the series converges and that 

$$
\sum_{n=2}^{\infty}\frac{1}{(n-1)(n+2)}
=\lim\limits_{n\to\infty}\frac{1}{3}\left(\frac{11}{6}-\frac{1}{n}-\frac{1}{n+1}-\frac{1}{n+2}\right)=\frac{11}{18}.
$$

::::::

If we inspect these examples, we see that the sum of a telescoping series is the addition of the first $q$ terms of the sequence $(b_n)$ minus $q$ times the limit of the sequence $(b_n)$. This leads to the following theorem:

::::{prf:theorem} Telescoping series
:label: Thm:Series:SumTelescopingSeries

If $\displaystyle\sum_{n=p}^{\infty}a_n$ is a telescoping series with a sequence $\left(b_n\right)_{n=p}^{\infty}$ such that $a_n=b_{n}-b_{n+q}$ for all $n\in\{p,p+1,p+2,\ldots\}$ and some integer $q\geq1$, then we have

$$
\sum_{n=p}^{\infty}a_n=\sum_{n=p}^{p+q-1}b_n-q\cdot\lim_{n\to\infty}b_n,
$$

provided that the limit $\lim\limits_{n\to\infty}b_n$ exists.

If the limit $\lim\limits_{n\to\infty}b_n$ does not exist, the series $\displaystyle\sum_{n=p}^{\infty}a_n$ is divergent.
::::

::::{admonition} Proof of {prf:ref}`Thm:Series:SumTelescopingSeries`
:class: tudproof, dropdown

The $N$th partial sum of the series $\displaystyle\sum_{n=p}^{\infty}a_n$ is

$$
\begin{align*}
s_N &= \sum_{n=p}^Na_n \\
&= \sum_{n=p}^N(b_n - b_{n+q}) \\
&= \sum_{n=p}^Nb_n- \sum_{n=p}^Nb_{n+q} \\
&= \sum_{n=p}^Nb_n - \sum_{n=p+q}^{N+q}b_n \\
&= \sum_{n=p}^{p+q-1}b_n - \sum_{n=N+1}^{N+q}b_n.
\end{align*}
$$

Now assume that $\lim\limits_{N\to\infty}b_N$ exists. We take the limit as $N$ approaches infinity and we find

$$
\begin{align*}
\lim_{N\to\infty}s_N &= \lim_{N\to\infty}\left(\sum_{n=p}^{p+q-1}b_n - \sum_{n=N+1}^{N+q}b_n\right) \\
&= \sum_{n=p}^{p+q-1}b_n - \lim_{N\to\infty}\sum_{n=N+1}^{N+q}b_n \\
&= \sum_{n=p}^{p+q-1}b_n - \lim_{N\to\infty}\left(b_{N+1}+b_{N+2}+b_{N+3}+\cdots+b_{N+q}\right) \\
&= \sum_{n=p}^{p+q-1}b_n - q\cdot\lim_{N\to\infty}b_N.
\end{align*}
$$

Hence, we have

$$
\sum_{n=p}^{\infty}a_n=\sum_{n=p}^{p+q-1}b_n-q\cdot\lim_{N\to\infty}b_N.
$$

If the limit $\lim\limits_{N\to\infty}b_N$ does not exist, the limit of the sequence of partial sums $(s_N)$ also does not exist, so the series $\displaystyle\sum_{n=p}^{\infty}a_n$ is divergent.

::::

## Alternating series

In {prf:ref}`Def:Sequences:AlternatingSequence` we defined an *alternating sequence* as a sequence $(a_n)$ with $a_na_{n+1}<0$ for all $n$, meaning that every two consecutive terms have opposite signs. Trying to add the terms of such an alternating sequence leads to an *alternating series*.

::::::{prf:definition}
:label: Def:Series:AlternatingSeries

An **alternating series** is a series whose terms are alternately positive and negative, that is, it is a series of the form

$$
\sum_{n=p}^{\infty}a_n
$$

satisfying $a_na_{n+1}<0$ for all $n\in\{p,p+1,p+2,\ldots\}$.

::::::

You already have seen examples of alternating series in {prf:ref}`Ex:Series:AbsoluteConvergence1` and {prf:ref}`Ex:Series:AbsoluteConvergence2` when we studied absolute convergence. We saw that $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n^2}$ is absolutely convergent and that $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n}$ is conditionally convergent. In {prf:ref}`Ex:Series:GeometricSeriesExample1` we even saw a convergent alternating series for which we were able to find its sum. Here is an example of a divergent alternating series: 

::::::{prf:example}
:label: Ex:Series:AlternatingSeries1

We investigate the series

$$
\sum_{n=1}^{\infty}(-1)^n\frac{n}{n+1}=-\frac{1}{2}+\frac{2}{3}-\frac{3}{4}+\frac{4}{5}-\frac{5}{6}+\cdots.
$$

Let $a_n=\displaystyle(-1)^n\frac{n}{n+1}$, then we have $a_n=(-1)^nb_n$ with $b_n=\dfrac{n}{n+1}>0$ for all $n\in\{1,2,3,\ldots\}$. Since $(-1)^n$ is alternating between $-1$ and $1$ and $b_n>0$ it is clear that two consecutive terms have opposite signs: $a_na_{n+1}<0$ for all $n\in\{1,2,3,\ldots\}$.

Note that $\displaystyle\lim\limits_{n\to\infty}b_n=1$, which implies that $\displaystyle\lim\limits_{n\to\infty}a_n$ does not exist.  So, by the {prf:ref}`test for divergence <Thm:Series:GeneralTermCorollary>` the series is divergent.

::::::

Alternating series can be written as $\displaystyle\sum(-1)^{n-1}b_n$ or $\displaystyle\sum(-1)^nb_n$ with $b_n>0$ for all $n$. 

What can be said about the convergence of an alternating series?

An initial step could be to investigate whether the general term tends to zero. If not, it is divergent by the {prf:ref}`test for divergence <Thm:Series:GeneralTermCorollary>` as in {prf:ref}`Ex:Series:AlternatingSeries1`. Then we could investigate whether the series is absolutely convergent. If it is, then we know that the series is convergent, just like in {prf:ref}`Ex:Series:AbsoluteConvergence1`. However, if the series is not absolutely convergent, it could still be (conditionally) convergent. In fact, many alternating series are not absolutely convergent but are still convergent, which is shown by {prf:ref}`Ex:Series:AbsoluteConvergence2`.

At least, the absolute value of the general term $b_n$ should tend to zero. Furthermore, in {prf:ref}`Ex:Series:AbsoluteConvergence1` and {prf:ref}`Ex:Series:AbsoluteConvergence2` the sequence $(b_n)$ is decreasing. It turns out that these two conditions are sufficient for the convergence of an alternating series:

:::::{prf:theorem} Alternating series test
:label: Thm:Series:AlternatingSeriesTest
If the *alternating series* $\displaystyle\sum_{n=p}^{\infty}(-1)^{n-p}b_n$ with $b_n>0$ satisfies

1) $b_{n+1}\leq b_n$ for all $n$,

2) $\lim\limits_{n\to\infty}b_n=0$,

then the series converges.
:::::

::::{prf:remark}
:label: Rmk:Series:AlternatingSeriesTest

If the first term of the alternating series is negative, i.e. the series is of the form $\displaystyle\sum_{n=p}^{\infty}(-1)^{n-p+1}b_n$ with $b_n>0$, then the conditions for convergence are the same.
::::

::::::{note}
Sometimes the alternating series test is called the **Leibniz criterion**, named after the German mathematician [Gottfried Wilhelm Leibniz (1646-1716)](https://en.wikipedia.org/wiki/Gottfried_Wilhelm_Leibniz).
::::::

Before we give the proof of {prf:ref}`Thm:Series:AlternatingSeriesTest`, we remark that we may take $p=1$ without loss of generality. Then, let us have a visualisation of the alternating series test, which is given in {numref}`Fig:Series:AlternatingSeriesTest`. Suppose that the series satisfies the conditions of the alternating series test, so $\left(b_n\right)$ is a positive and decreasing sequence that tends to zero. Now draw the real number line and put a mark at $0$. Next, mark each of the partial sums $s_1, s_2, s_3, s_4, s_5, \ldots$ on the real number line.

:::{applet}
:url: calculus/special_types_of_series/alternating_series_test
:name: Fig:Series:AlternatingSeriesTest
:class: dark-light

Visualisation of the proof of the alternating series test.
:::

The alternating nature of the series implies that $s_1$ is to the right of $0$, $s_2$ is to the left of $s_1$, $s_3$ is to the right of $s_2$, and so on. Because $\left(b_n\right)$ is a decreasing sequence that tends to zero, the distance you jump to the right or to the left becomes smaller and smaller, so the partial sums seem to get closer and closer to each other. This is exactly what it means for the series to be convergent, so it seems that the theorem is plausible. The proof of the theorem will make this intuition rigorous, and makes use of the observation that the sequence of even partial sums $(s_2,s_4,s_6,\ldots)=(s_{2n})$ seems to be located on the left of a certain number $s$, and the sequence of odd partial sums $(s_1,s_3,s_5,\ldots)=(s_{2n+1})$ seems to be located on the right of $s$, but both sequences seem to converge to that same number $s$.

:::{admonition} Proof of {prf:ref}`Thm:Series:AlternatingSeriesTest`
:class: tudproof, dropdown

We first consider the even partial sums $s_2=b_1-b_2\geq0$, $s_4=s_2+(b_3-b_4)\geq s_2$, and so on. In general:

$$
s_{2n+2}=s_{2n}+(b_{2n+1}-b_{2n+2})\geq s_{2n}\quad\text{for}\quad n=1,2,3,\ldots
$$

Hence:

$$
0\leq s_2\leq s_4\leq s_6\leq \cdots.
$$

However, we also have:

$$
s_{2n}=b_1-(b_2-b_3)-(b_4-b_5)-\cdots-(b_{2n-2}-b_{2n-1})-b_{2n}\leq b_1.
$$

Hence the sequence $(s_{2n})$ of even partial sums is strictly increasing and bounded above and therefore convergent. Say: $\lim\limits_{n\to\infty}s_{2n}=s$. Then we have

$$
\lim\limits_{n\to\infty}s_{2n+1}=\lim\limits_{n\to\infty}(s_{2n}+b_{2n+1})=\lim\limits_{n\to\infty}s_{2n}+\lim\limits_{n\to\infty}b_{2n+1}=s+0=s.
$$  
  
Since both the sequence of even and the sequence of odd partial sums converge to $s$, we conclude that $\lim\limits_{n\to\infty}s_n=s$ and this implies that the series converges.
:::

Let us apply the alternating series test to some examples:

::::::{prf:example}
:label: Ex:Series:AlternatingSeries2

We consider the series $\displaystyle\sum_{n=1}^{\infty}(-1)^{n-1}\frac{n^2}{n^3+1}$ and investigate its convergence behaviour.

It is an alternating series, with $b_n=\displaystyle\frac{n^2}{n^3+1}>0$ for all $n$.

If we define $f(x)=\displaystyle\frac{x^2}{x^3+1}$, we obtain

$$
f'(x)=\frac{(x^3+1)\cdot2x-x^2\cdot 3x^2}{(x^3+1)^2}=\frac{x(2-x^3)}{(x^3+1)^2}<0\quad\text{for}\quad x>\sqrt[3]{2}.
$$

This implies that $b_{n+1}\leq b_n$ for $n\geq2$. We also have that $b_1=\frac{1}{2}$ and $b_2=\frac{4}{9}$, so the sequence $(b_n)$ is non-increasing for $n\geq1$.

Finally, we have

$$
\lim\limits_{n\to\infty}b_n=\lim\limits_{n\to\infty}\frac{n^2}{n^3+1}
=\lim\limits_{n\to\infty}\frac{\frac{1}{n}}{1+\frac{1}{n^3}}=0.
$$

This means that the series $\displaystyle\sum_{n=1}^{\infty}(-1)^{n-1}\frac{n^2}{n^3+1}$ satisfies the conditions of the alternating series test and therefore is convergent.

::::::

::::::{prf:example}
:label: Ex:Series:AlternatingSeriesDivergence

Now consider the series $\displaystyle\sum_{n=1}^{\infty}(-1)^{n-1}b_n$ with

$$
b_n=\begin{cases}
\dfrac{2}{n+3} & \text{if $n$ is odd},\\
\left(\dfrac{2}{n-1+3}\right)^2 & \text{if $n$ is even}.
\end{cases}
$$

First we take a look at the "odd sequence" $(b_{2n+1})$:

$$
\lim\limits_{n\to\infty}b_{2n+1}=\lim\limits_{n\to\infty}\frac{2}{2n+4} = 0.
$$

For the "even sequence" $(b_{2n})$ we have

$$
\lim\limits_{n\to\infty}b_{2n}=\lim\limits_{n\to\infty}\frac{4}{(2n+2)^2} = 0.
$$

So all terms of the sequence $(b_n)$ tend to zero, and the first condition of the alternating series test is satisfied. Next we check whether the sequence $(b_n)$ is non-increasing.

The first terms of the sequence $(b_n)$ are

$$
\frac{1}{2},\frac{1}{4},\frac{1}{3},\frac{1}{9},\frac{1}{4},\frac{1}{16},\ldots
$$

or also written as

$$
\frac{1}{2},\frac{1}{2^2},\frac{1}{3},\frac{1}{3^2},\frac{1}{4},\frac{1}{4^2},\ldots
$$

As $\dfrac{1}{k+1}>\dfrac{1}{(k+1)^2}$ for all $k\geq1$, we have $b_{2n+1}>b_{2n}$ for all $n\geq1$. Hence the sequence $(b_n)$ is not _always_ non-increasing, so the second condition of the alternating series test is not satisfied. Therefore, we cannot conclude that the series $\displaystyle\sum_{n=1}^{\infty}(-1)^{n-1}b_n$ is convergent by the alternating series test.

To further investigate the convergence behaviour of this series, we need more tests that we do not have yet.

::::::

In the previous section we mentioned the {prf:ref}`Cauchy product <Thm:Series:CauchyProduct>` of two series, which might be divergent even though both original series are convergent. Here is an example:

:::::{prf:example}
:label: Ex:Series:CauchyProductExample

Let $a_n=b_n=\dfrac{(-1)^n}{\sqrt{n+1}}$, then both $\displaystyle\sum_{n=0}^{\infty}a_n$ and $\displaystyle\sum_{n=0}^{\infty}b_n$ are conditionally convergent, since they are convergent by {prf:ref}`Thm:Series:AlternatingSeriesTest` and $\displaystyle\sum_{n=0}^{\infty}|a_n|$ and $\displaystyle\sum_{n=0}^{\infty}|b_n|$ are divergent (being $p$-series with $p=\frac{1}{2}\leq1$). Now, the *Cauchy product* of the two series equals $\displaystyle\sum_{n=0}^{\infty}c_n$ with

$$
\begin{align*}
c_n&=\sum_{k=0}^na_kb_{n-k}\\
&=\sum_{k=0}^n\frac{(-1)^k}{\sqrt{k+1}}\frac{(-1)^{n-k}}{\sqrt{n-k+1}}\\
&=(-1)^n\sum_{k=0}^n\frac{1}{\sqrt{k+1}}\frac{1}{\sqrt{n-k+1}}.
\end{align*}
$$

Since $\sqrt{k+1}\,\sqrt{n-k+1}\leq\sqrt{n+1}\,\sqrt{n+1}=n+1$ for $0\leq k\leq n$ we conclude that

$$
|c_n|=\sum_{k=0}^n\frac{1}{\sqrt{k+1}}\frac{1}{\sqrt{n-k+1}}\geq\sum_{k=0}^n\frac{1}{n+1}=\frac{n+1}{n+1}=1.
$$

This shows that $\lim\limits_{n\to\infty}c_n\neq0$, which implies that the series $\displaystyle\sum_{n=0}^{\infty}c_n$ diverges.
:::::

If an alternating series satisfies the conditions of the alternating series test, we can also estimate its sum. We can also give an upper bound for the error in that estimation. This is given by the following theorem:

::::::{prf:theorem} Estimating the sum of an alternating series
:label: Thm:Series:EstimatingSumAlternatingSeries

Let $\displaystyle\sum(-1)^{n-1}b_n$ be an alternating series with $b_n>0$ and $b_{n+1}\leq b_n$ for all $n$, and $\displaystyle\lim\limits_{n\to\infty}b_n=0$. If $s_n$ denotes the $n$th partial sum of the series and $s=\lim\limits_{n\to\infty}s_n$, then we have for the remainder $R_n=s-s_n$:

$$
|R_n|=|s-s_n|\leq b_{n+1}.
$$

::::::

:::{admonition} Proof of {prf:ref}`Thm:Series:EstimatingSumAlternatingSeries`
:class: tudproof, dropdown

In the proof of the {prf:ref}`alternating series test <Thm:Series:AlternatingSeriesTest>` we have seen that the sum $s$ lies between any two consecutive partial sums $s_n$ and $s_{n+1}$. This implies that

$$
|s-s_n|\leq|s_{n+1}-s_n|=b_{n+1}.
$$

:::

::::::{prf:example}
If we use the first $10$ terms of the series $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n^2}$ to approximate its sum $s$, what can we say about the error?

The $10$th partial sum is

$$
\begin{align*}
s_{10}&=\sum_{n=1}^{10}\frac{(-1)^{n-1}}{n^2}\\
&=1-\frac{1}{4}+\frac{1}{9}-\frac{1}{16}+\frac{1}{25}-\frac{1}{36}+\frac{1}{49}-\frac{1}{64}+\frac{1}{81}-\frac{1}{100}\\
&=\frac{5194387}{6350400}\\
&\approx0.81796.
\end{align*}
$$

Since $b_n=\displaystyle\frac{1}{n^2}$, {prf:ref}`Thm:Series:EstimatingSumAlternatingSeries` implies that the remainder satisfies:

$$
|R_{10}|=|s-s_{10}|\leq b_{11}=\dfrac{1}{121}\approx0.00826.
$$

::::::

::::::{prf:example}
:label: Ex:Series:ApproximationSum

Consider the series $\displaystyle\sum_{n=2}^{\infty}\frac{(-1)^n}{n!}$ with sum $s$ and let $s_N=\displaystyle\sum_{n=2}^N\frac{(-1)^n}{n!}$.

We want to approximate the sum $s$ with the $N$th partial sum $s_N$ such that the approximation is correct to three decimal places using the smallest possible $N$.

An accuracy of three decimal places means that the error can be at most $0.0005$. Hence, we want to find the smallest $N$ such that $|R_N|=|s-s_N|\leq0.0005$.

The $N$th remainder satisfies

$$
|R_N|\leq\dfrac{1}{(N+1)!}.
$$

If we want an accuracy of $0.0005$, we find that we need to find the smallest $N$ such that

$$
\frac{1}{(N+1)!}<0.0005=\frac{1}{2000}\quad\Longleftrightarrow\quad(N+1)!>2000. 
$$

Note that $6!=720<2000$ and $7!=5040>2000$. This implies that we should take $N+1\geq7$ or $N\geq 6$ to get an approximation which is correct to three decimal places. We have

$$
\sum_{n=2}^6\frac{(-1)^n}{n!}=\frac{1}{2}-\frac{1}{6}+\frac{1}{24}-\frac{1}{120}+\frac{1}{720}=\frac{53}{144}=0.3680\overline{55}\approx0.368.
$$

Note that we round to three decimal places, so the approximation should be correct to three decimal places.

To check that we indeed found an approximation which is correct to three decimal places, we can calculate also the next partial sum:

$$
\begin{align*}
\sum_{n=2}^7\frac{(-1)^n}{n!}&=\frac{1}{2}-\frac{1}{6}+\frac{1}{24}-\frac{1}{120}+\frac{1}{720}-\frac{1}{5040}\\
&=\frac{103}{280}\\
&=0.367\overline{857142}\\
&\approx0.368.
\end{align*}
$$

After rounding to three decimal places, we get the same approximation, so we can be sure that the approximation is correct to three decimal places.

If we would have taken $N=5$, we would have found the approximation

$$
\sum_{n=2}^5\frac{(-1)^n}{n!}=\frac{1}{2}-\frac{1}{6}+\frac{1}{24}-\frac{1}{120}=\frac{11}{30}=0.3\overline{66}\approx0.367,
$$

which is a different approximation as for $N=6$, which indicates that our choice of $N=6$ is best.
::::::

::::::{note}
Later we will be able to show that $\displaystyle\sum_{n=2}^{\infty}\frac{(-1)^n}{n!}=e^{-1}\approx0.36788$. See {prf:ref}`Rem:Series:ExpMinus1`.
::::::

## Positive and negative series

We end this section on both a positive and a negative note:

:::{prf:definition}
:label: Def:Series:PositiveNegativeSeries

A series $\displaystyle\sum_{n=p}^{\infty}a_n$ is called a **positive series** if $a_n>0$ for all $n\in\{p,p+1,p+2,\ldots\}$, and a **negative series** if $a_n<0$ for all $n\in\{p,p+1,p+2,\ldots\}$.
:::

In {numref}`Sec:Series:PositiveSeries` we will study the convergence of positive series.

For negative series, we can use the following result:

:::{prf:theorem}
:label: Thm:Series:NegativeSeries

If $\displaystyle\sum_{n=p}^{\infty}a_n$ is a negative series, then it is convergent if and only if the series $\displaystyle\sum_{n=p}^{\infty}(-1)a_n$ is convergent.
:::

:::{admonition} Proof of {prf:ref}`Thm:Series:NegativeSeries`
:class: tudproof, dropdown

If $\displaystyle\sum_{n=p}^{\infty}a_n$ is a negative series, then $a_n<0$ for all $n\in\{p,p+1,p+2,\ldots\}$. Hence, we have $(-1)a_n>0$ for all $n\in\{p,p+1,p+2,\ldots\}$, so $\displaystyle\sum_{n=p}^{\infty}(-1)a_n$ is a positive series.

If the series $\displaystyle\sum_{n=p}^{\infty}a_n$ is convergent, say with sum $s$, then we have from {prf:ref}`Thm:Series:CalculatingSums` that also $\displaystyle\sum_{n=p}^{\infty}(-1)a_n$ is convergent with sum $(-1)s$.

If the series $\displaystyle\sum_{n=p}^{\infty}(-1)a_n$ is convergent, say with sum $t$, then we have from {prf:ref}`Thm:Series:CalculatingSums` that also $\displaystyle\sum_{n=p}^{\infty}(-1)\cdot(-a_n)$ is convergent with sum $(-1)t$.
::::

::::{question}
:type: short-answer
:variant: gaps
:showanswer:
:admonition:
:class: question

Complete the next _very short_ summary by selecting the correct option in each dropdown.
---
DS[{less than};equal to;greater than]
DS[zero;{one};the first term]
DS[less than;equal to;{greater than}]
DS[zero;{one};the first term]
DS[{cancel out};become equal;alternate in sign]
DS[increasing;constant;{decreasing}]
DS[any number;any positive number;{zero};any negative number]
^^^
?  :::{card}
1. A geometric series converges when the absolute value of the common ratio is {gap} {gap}.

2. A $p$-series converges when $p$ is {gap} {gap}.

3. In a telescoping series, many terms {gap}.

4. An alternating series converges if the absolute values of the terms are {gap} and approach {gap}.
:::
---
::::

## Grasple exercises

### Geometric series

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/eb496435-0754-4f80-ae75-f8f3ac1833c1?id=65071
:label: Grasple:65071
:dropdown:
:description: Find the sum of the series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/ba0b4650-2f7b-4654-8f4c-31990b83f322?id=65098
:label: Grasple:65098
:dropdown:
:description: Find the sum of the series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/f05a6dc7-13fb-4e79-a9cf-ecced2838bbf?id=65099
:label: Grasple:65099
:dropdown:
:description: Find the sum of the series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/8b48183a-38f2-4306-8fec-766191f440cc?id=65176
:label: Grasple:65176
:dropdown:
:description: Find the sum of the series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/35b56033-ca56-46b3-b897-997af5a3363c?id=79277
:label: Grasple:79277
:dropdown:
:description: Does the series converge? If so, find its sum.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/65a60a44-ed1b-4e0e-86f9-567b468d58ba?id=79275
:label: Grasple:79275
:dropdown:
:description: Does the series converge? If so, find its sum.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/fa241831-1e5e-48e7-8872-50030836fec4?id=65074
:label: Grasple:65074
:dropdown:
:description: Does the series converge? If so, find its sum.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/645b9ee5-5084-4936-83d0-d99b7c18a65d?id=65063
:label: Grasple:65063
:dropdown:
:description: Write the decimal number as a rational number.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/f114b3a7-9add-4035-9361-5ab1c1b2cef0?id=135057
:label: Grasple:135057
:dropdown:
:description: Is the number $r=0.\overline{9}=0.99999\ldots$ smaller than $1$?<br />Find an easier expression for $r$.

::::

### Telescoping series

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/5de2f043-af09-4f4b-8834-d4d6e1e2e534?id=65058
:label: Grasple:65058
:dropdown:
:description: Find the sum of a telescoping series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/f9348a8a-7274-4c68-b2a7-541c80afd463?id=65044
:label: Grasple:65044
:dropdown:
:description: Find the sum of a telescoping series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/03d20e9d-a7a1-4431-8a00-dbff06b89764?id=65052
:label: Grasple:65052
:dropdown:
:description: Find the sum of a telescoping series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/dda2e98b-e046-4c57-8da7-5921061cd5ba?id=135064
:label: Grasple:135064
:dropdown:
:description: Telescoping series involving Fibonacci numbers.

::::

### Alternating series 

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/2023643d-1bf7-45c2-84fd-891d7bd78811?id=65253
:label: Grasple:65253
:dropdown:
:description: Is the series convergent or divergent?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/f3aa8cbc-3d70-4c30-970e-b6ca847b4680?id=65255
:label: Grasple:65255
:dropdown:
:description: Is the series convergent or divergent?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/4c8f8a32-6699-46ba-aac9-28d6e32d60be?id=65258
:label: Grasple:65258
:dropdown:
:description: Is the series convergent or divergent?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/a3c701c1-dd4e-4e7a-9fcc-090a0303dfcc?id=65252
:label: Grasple:65252
:dropdown:
:description: Is the series convergent or divergent?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/3d8b8e2b-f683-44a1-b095-a3abad6fda7c?id=65230
:label: Grasple:65230
:dropdown:
:description: Find an upper bound for the error in the estimation.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/f0d84645-4981-466e-89b5-374dded87288?id=65229
:label: Grasple:65229
:dropdown:
:description: Find an upper bound for the error in the estimation.

::::
