(Sec:PropertiesOfSequences)=
# Properties of sequences

## Introduction

In the previous section, we have defined sequences and have seen some examples, like arithmetic, harmonic, geometric and alternating sequences. In this section we will study some of their properties.

## Increasing and decreasing sequences

Consider the following sequences:

:::{math}
:label: Eq:PropertiesOfSequences:Introduction

\begin{array}{rcl}
(a_n)_{n=1}^{\infty} & \text{with} & a_n=\dfrac{n}{2}, \\[2.5mm]
(b_n)_{n=1}^{\infty} & \text{with} & b_n=\dfrac{5}{n^2}, \\[2.5mm]
(c_n)_{n=1}^{\infty} & \text{with} & c_n=\dfrac{5}{2}+\cos(n\pi).
\end{array}
:::

Although these sequences are all infinite, we can graph several of their terms to get a better understanding of their behaviour, see {numref}`Fig:PropertiesOfSequences:Introduction`.

:::{applet}
:url: calculus/properties_of_sequences/three_sequences
:name: Fig:PropertiesOfSequences:Introduction
:class: dark-light

The first $N$ terms of the sequences $(a_n)$, $(b_n)$ and $(c_n)$ from Equation {eq}`Eq:PropertiesOfSequences:Introduction` are plotted in the graph above, with $N=10$ initially.
:::

As you can see, the terms of the sequence $(a_n)$ seem to keep going up, the terms of the sequence $(b_n)$ seem to keep going down, but are staying above zero, and the terms of the sequence $(c_n)$ seem to switch between two values. These observations can also be described using some terminology, which we will define next:

::::{prf:definition}
:label: Def:PropertiesOfSequences:IncreasingDecreasing

A sequence $(a_n)_{n=p}^{\infty}$ is called **strictly increasing** or just **increasing** if $a_{n+1} > a_n$ for all $n\geq p$.

A sequence $(a_n)_{n=p}^{\infty}$ is called **strictly decreasing** or just **decreasing** if $a_{n+1} < a_n$ for all $n\geq p$.

A sequence $(a_n)_{n=p}^{\infty}$ is called **ultimately increasing** if there exists a number $N\geq p$ such that $a_{n+1} > a_n$ for all $n\geq N$.

A sequence $(a_n)_{n=p}^{\infty}$ is called **ultimately decreasing** if there exists a number $N\geq p$ such that $a_{n+1} < a_n$ for all $n\geq N$.

::::

Moreover, we also have the following definitions.

::::{prf:definition}
:label: Def:PropertiesOfSequences:NonIncreasingDecreasing

A sequence $(a_n)_{n=p}^{\infty}$ is called **non-increasing** if $a_{n+1} \leq a_n$ for all $n\geq p$.

A sequence $(a_n)_{n=p}^{\infty}$ is called **non-decreasing** if $a_{n+1} \geq a_n$ for all $n\geq p$.

::::::

Because the behaviour of non-decreasing and non-increasing sequences is quite similar, we will often use the term *monotonic* to refer to both of these types of sequences:

::::{prf:definition}
:label: Def:PropertiesOfSequences:Monotonic

A sequence is called **monotonic** if it is either non-increasing or non-decreasing.

A sequence is called **non-monotonic** if it is not monotonic, which means that it is neither non-increasing nor non-decreasing.
::::

Let us revisit the three sequences we introduced at the beginning of this section:

::::{prf:example}
:label: Ex:PropertiesOfSequences:Example1

We look at the difference between two consecutive terms in the sequence $(a_n)_{n=1}^{\infty}$ with $a_n=\dfrac{n}{2}$:

$$
a_{n+1} - a_n = \dfrac{n+1}{2} - \dfrac{n}{2} = \dfrac{1}{2}>0.
$$

As this difference is positive for all $n\in\{1,2,3,\ldots\}$, we conclude that the sequence $(a_n)_{n=1}^{\infty}$ is _strictly increasing_, hence also _monotonic_.
::::

::::{prf:example}
:label: Ex:PropertiesOfSequences:Example2

We look at the difference between two consecutive terms in the sequence $(b_n)_{n=1}^{\infty}$ with $b_n=\dfrac{5}{n^2}$:

$$
\begin{align*}
b_{n+1} - b_n &= \frac{5}{(n+1)^2} - \frac{5}{n^2} \\
&= \frac{5n^2}{n^2(n+1)^2} - \frac{5(n+1)^2}{n^2(n+1)^2} \\
&= \frac{5n^2 - 5(n^2+2n+1)}{n^2(n+1)^2} \\
&= -\frac{10n+5}{n^2(n+1)^2}<0
\end{align*}
$$

for all $n\in\{1,2,3,\ldots\}$.

We conclude that the sequence $(b_n)_{n=1}^{\infty}$ is _strictly decreasing_, hence also _monotonic_.
::::

::::{prf:example}
:label: Ex:PropertiesOfSequences:Example3

We look at the difference between two consecutive terms in the sequence $(c_n)_{n=1}^{\infty}$ with $c_n=\dfrac{5}{2}+\cos(n\pi)$:

$$
\begin{align*}
c_{n+1} - c_n &= \left(\frac52+\cos((n+1)\pi)\right)-\left(\frac52+\cos(n\pi)\right) \\
&= \cos(n\pi+\pi)-\cos(n\pi) \\
&= -\cos(n\pi)-\cos(n\pi) \\
&= -2\cos(n\pi) \\
&= -2(-1)^n.
\end{align*}
$$

Because $(-1)^n$ is either $1$ or $-1$, the sign of this difference is alternating between positive and negative.

We conclude that the sequence $(c_n)$ is *non-monotonic*, as it is neither non-increasing nor non-decreasing.
::::

For several of the common types of sequences of {numref}`Sec:Sequences:Types`, we can easily determine whether they are strictly increasing, strictly decreasing or non-monotonic:

::::{prf:theorem}
:label: Thm:PropertiesOfSequences:CommonTypesBehaviour

- An *arithmetic* sequence is *(strictly) increasing* if the common difference $d$ is *positive*, and *(strictly) decreasing* if the common difference $d$ is *negative*.

- A *harmonic* sequence is *(strictly) decreasing* if the reciprocals of its terms form a *(strictly) increasing* arithmetic sequence, and *(strictly) increasing* if the reciprocals of its terms form a *(strictly) decreasing* arithmetic sequence.

- A *geometric* sequence is *(strictly) increasing* if its initial term is positive and the common ratio $r>1$, or if its initial term is negative and the common ratio $0<r<1$.

- A *geometric* sequence is *(strictly) decreasing* if its initial term is positive and the common ratio $0<r<1$, or if its initial term is negative and the common ratio $r>1$.

- Every *alternating sequence* is *non-monotonic*.
::::

For sequences that are not of such a common type, it sometimes is harder to show whether they are strictly increasing, strictly decreasing, monotonic or one of the other classifications, as the next examples show.

::::::{prf:example}
:label: Ex:Sequences:IncreasingExample

We show that the sequence $(a_n)_{n=1}^{\infty}$ with $a_n=\dfrac{n}{n+1}$ is strictly increasing.

To do so, we want to show that $\dfrac{n+1}{n+2} > \dfrac{n}{n+1}$ for all $n=1,2,3,\ldots$.

Since $n>0$ this is equivalent to showing that

$$
(n+1)^2 > n(n+2)\;\Longleftrightarrow\;n^2+2n+1 > n^2+2n.
$$

The last inequality reduces to $1 > 0$, which definitely is true. This shows that the sequence is *strictly increasing*.

::::::

::::::{prf:example}
:label: Ex:Sequences:DecreasingExample

Consider the sequence $(b_n)_{n=1}^{\infty}$ with $b_n=\dfrac{2n}{n^2+1}$.

We will show that $\dfrac{2(n+1)}{(n+1)^2+1} < \dfrac{2n}{n^2+1}$ for all $n=1,2,3,\ldots$.

Note that

$$
\begin{align*}
&~ & \frac{2n+2}{n^2+2n+2} & < \frac{2n}{n^2+1} \\
&\Longleftrightarrow & (2n+2)(n^2+1) & < 2n(n^2+2n+2) \\
&\Longleftrightarrow & 2n^3+2n^2+2n+2 & < 2n^3+4n^2+4n \\
&\Longleftrightarrow & 2 & < 2n^2+2n \\
&\Longleftrightarrow & 1 & < n(n+1).
\end{align*}
$$

This is true for $n\geq1$, so the sequence is *strictly decreasing*.

::::::

::::::{prf:example}
:label: Ex:Sequences:UltimateIncreasingExample

Consider the sequence $(c_n)_{n=1}^{\infty}$ with $c_n=\dfrac{n^2}{2^n}$. Then the first terms are

$$
\frac{1}{2},\quad1,\quad\frac{9}{8},\quad1,\quad\frac{25}{32},\quad\frac{9}{16},\quad\frac{49}{128},\quad\ldots
$$

Note that $c_2-c_1=\frac{1}{2}>0$ and $c_3-c_2=\frac{1}{8}>0$. However, $c_4-c_3=-\frac{1}{8}<0$ and $c_5-c_4=-\frac{7}{32}<0$. So this sequence is non-monotonic, but it might be ultimately decreasing.

To investigate this, we consider the ratio of two consecutive terms:

$$
\begin{align*}
\dfrac{c_{n+1}}{c_n} &= \frac{(n+1)^2}{2^{n+1}}\cdot\frac{2^{n}}{n^2} \\
&= \frac{2^n}{2^{n+1}}\cdot\frac{(n+1)^2}{n^2} \\
&= \frac{1}{2}\cdot\frac{(n+1)^2}{n^2}.
\end{align*}
$$

If $(c_n)_{n=1}^{\infty}$ would be ultimately decreasing, then we should be able to find an integer $N\geq 1$ such $\dfrac{1}{2}\cdot\dfrac{(n+1)^2}{n^2}<1$ for all $n\geq N$. We will solve this inequality to find such an integer $N$:

$$
\begin{align*}
&~ & \dfrac{1}{2}\cdot\dfrac{(n+1)^2}{n^2} & < 1  \\
&\Longleftrightarrow & \dfrac{(n+1)^2}{n^2} & < 2 \\
&\Longleftrightarrow & (n+1)^2 & < 2n^2 \\
&\Longleftrightarrow & n^2 + 2n + 1 & < 2n^2 \\
&\Longleftrightarrow & 2n + 1 & < n^2 \\
&\Longleftrightarrow & 0 & < n^2 - 2n - 1.
\end{align*}
$$

Since $n$ is a positive integer, we conclude that $n^2 - 2n - 1>0$ for all $n\geq3$. Hence, we have $\dfrac{1}{2}\cdot\dfrac{(n+1)^2}{n^2}<1$ for all $n\geq3$.

This means that this sequence is indeed *ultimately decreasing*.
::::::

Solving or reducing these inequalities can sometimes be hard, but luckily we can do this also in another way.

In {numref}`Fig:PropertiesOfSequences:Functions` we show the sequences from {numref}`Fig:PropertiesOfSequences:Introduction`, being

$$
\begin{array}{rcl}
(a_n)_{n=1}^{\infty} & \text{with} & a_n=\dfrac{n}{2}, \\[2.5mm]
(b_n)_{n=1}^{\infty} & \text{with} & b_n=\dfrac{5}{n^2}, \\[2.5mm]
(c_n)_{n=1}^{\infty} & \text{with} & c_n=\dfrac{5}{2}+\cos(n\pi),
\end{array}
$$

but also the functions $f$, $g$ and $h$ defined by

$$
\begin{array}{rcl}
f(n) & = & \dfrac{n}{2}, \\[2.5mm]
g(n) & = & \dfrac{5}{n^2}, \\[2.5mm]
h(n) & = & \dfrac{5}{2}+\cos(n\pi).
\end{array}
$$

:::{applet}
:url: calculus/properties_of_sequences/three_sequences_and_their_associated_functions
:name: Fig:PropertiesOfSequences:Functions
:class: dark-light

The first $N$ terms of the sequences $(a_n)$, $(b_n)$ and $(c_n)$ from Equation {eq}`Eq:PropertiesOfSequences:Introduction` are plotted in the graph above, including the three functions $f$, $g$ and $h$ associated with these sequences on $[1,N]$, with $N=10$ initially.
:::

As you can see, the function $f$, just like the sequence $(a_n)$, is strictly increasing. Even better, the function $g$ is strictly decreasing, similar to how the sequence $(b_n)$ is strictly decreasing. Finally, the non-monotonic nature of the sequence $(c_n)$ is also reflected in the function $h$.

This relation between sequences and functions is formalised in the next theorem:

::::{prf:theorem}
:label: Thm:PropertiesOfSequences:Functions

Let $(a_n)_{n=p}^{\infty}$ be a sequence and $f:\mathbb{R}\rightarrow\mathbb{R}$ a function such that $f(n)=a_n$ for $n=p,p+1,p+2,\ldots$

- If $f$ is a strictly increasing function for $x\geq p$, then $(a_n)_{n=p}^{\infty}$ is a strictly increasing sequence.

- If $f$ is a strictly decreasing function for $x\geq p$, then $(a_n)_{n=p}^{\infty}$ is a strictly decreasing sequence.

- If $f$ is a monotonic function for $x\geq p$, then $(a_n)_{n=p}^{\infty}$ is a monotonic sequence.

- If $f$ is a strictly increasing function for $x\geq N>p$ for some integer $N$, then $(a_n)_{n=p}^{\infty}$ is an ultimately increasing sequence (for $n\geq N$).

- If $f$ is a strictly decreasing function for $x\geq N>p$ for some integer $N$, then $(a_n)_{n=p}^{\infty}$ is an ultimately decreasing sequence (for $n\geq N$).

::::

::::{warning}
:name: Warn:PropertiesOfSequences:Functions

For the properties of {prf:ref}`Def:PropertiesOfSequences:NonIncreasingDecreasing` no such theorem exists.

::::

::::::{prf:example}
:label: Ex:Sequences:IncreasingExample1Function

We show that the sequence $(a_n)_{n=1}^{\infty}$ with $a_n=\dfrac{n}{n+1}$ is increasing by looking at an appropriate function:

:::{applet}
:url: calculus/properties_of_sequences/sequence_an_with_f
:name: Fig:Sequences:IncreasingExample1Function
:class: dark-light

The terms of the sequence $(a_n)$ lie on the graph of $f(x)=\dfrac{x}{x+1}$. The sequence is shown up to term $N$ and the function is shown in the interval $[1,N]$, where $N=10$ initially.
:::

Note that $a_n=f(n)$ if we (simply) choose $f(x)=\dfrac{x}{x+1}$. Now we have

$$
f'(x)=\frac{x+1-x}{(x+1)^2}=\frac{1}{(x+1)^2}>0.
$$

This implies that $f$ is strictly increasing and therefore that the sequence strictly increases too.
::::::

::::::{prf:example}
:label: Ex:Sequences:IncreasingExample2Function

We show that the sequence $(b_n)_{n=1}^{\infty}$ with $b_n=\dfrac{2n}{n^2+1}$ is decreasing.

:::{applet}
:url: calculus/properties_of_sequences/sequence_bn_with_g
:name: Fig:Sequences:IncreasingExample2Function
:class: dark-light

The terms of the sequence $(b_n)$ lie on the graph of $g(x)=\dfrac{2x}{x^2+1}$. The sequence is shown up to term $N$ and the function is shown in the interval $[1,N]$, where $N=10$ initially.
:::


Note that $b_n=g(n)$ if $g(x)=\dfrac{2x}{x^2+1}$. Then we have

$$
g'(x)=\frac{2(x^2+1)-2x\cdot2x}{(x^2+1)^2}=\frac{2(1-x^2)}{(x^2+1)^2},
$$

which is negative for $x>1$. This implies that $g$ is strictly decreasing on $(1,\infty)$ and so $g(n+1)<g(n)$. Therefore, $(b_n)_{n=1}^{\infty}$ is strictly decreasing.
::::::

Before we give another important example, we will prove Bernoulli's inequality:

:::::{prf:lemma} Bernoulli's inequality
:label: Lem:Sequences:Bernoulli

For $x > -1$ and for all $n\in\mathbb{N}$ we have: $(1+x)^n\geq 1+nx$.
:::::

:::{admonition} Proof of {prf:ref}`Lem:Sequences:Bernoulli`
:class: tudproof, dropdown, full-width-dropdown

We use {prf:ref}`induction <Thm:Algebra:Induction>`. For $n=0$ and $n=1$ the inequality is trivial and in fact an equality.

Let us assume that $(1+x)^k\geq 1+kx$ holds for $x>-1$ and for some value of $k$. Then we have

$$
(1+x)^{k+1}=(1+x)(1+x)^k\geq(1+x)(1+kx)=1+(k+1)x+kx^2\geq1+(k+1)x,
$$

since $kx^2$ is positive.

This proves that $(1+x)^n\geq 1+nx$ for $x>-1$ and for all $n=0,1,2,\ldots$.
:::

Now we consider the following example.

:::::{prf:example}
:label: Ex:Sequences:SequenceExp

Consider the sequence $(a_n)_{n=1}^{\infty}$ with $a_n=\displaystyle\left(1+\frac{1}{n}\right)^n$.

We will use {prf:ref}`Bernoulli's inequality <Lem:Sequences:Bernoulli>` to show that the sequence increases. Note that all terms are positive and consider the ratio of two consecutive terms

$$
\frac{a_{n+1}}{a_n}=\frac{\left(1+\frac{1}{n+1}\right)^{n+1}}{\left(1+\frac{1}{n}\right)^n}=\left(1+\frac{1}{n+1}\right)\left(\frac{1+\frac{1}{n+1}}{1+\frac{1}{n}}\right)^n.
$$

Now we have

$$
\frac{1+\frac{1}{n+1}}{1+\frac{1}{n}}=\frac{\frac{n+2}{n+1}}{\frac{n+1}{n}}=\frac{n(n+2)}{(n+1)^2}=\frac{(n+1)^2-1}{(n+1)^2}=1-\frac{1}{(n+1)^2}.
$$

Using {prf:ref}`Bernoulli's inequality <Lem:Sequences:Bernoulli>` with $x=-\dfrac{1}{(n+1)^2} > -1$ we obtain for $n\in\{1,2,3,\ldots\}$

$$
\left(1-\frac{1}{(n+1)^2}\right)^n\geq 1-\frac{n}{(n+1)^2}=\frac{(n+1)^2-n}{(n+1)^2}=\frac{n^2+n+1}{(n+1)^2}.
$$

Multiplying by $\displaystyle 1+\frac{1}{n+1}=\frac{n+2}{n+1}$ we find that

$$
\frac{a_{n+1}}{a_n}\geq\frac{n+2}{n+1}\cdot\frac{n^2+n+1}{(n+1)^2}=\frac{n^3+3n^2+3n+2}{(n+1)^3}=\frac{(n+1)^3+1}{(n+1)^3}>1.
$$

Since $\dfrac{a_{n+1}}{a_n}>1$ and $a_n>0$, we conclude that $a_{n+1}>a_n$ for $n=1,2,3,\ldots$.

This proves that the sequence (strictly) increases.
:::::

If a sequence is defined by a recursive formula {prf:ref}`induction <Thm:Algebra:Induction>` might be helpful:

::::::{prf:example}
:label: Ex:Sequences:RecurrenceExample1

Consider the sequence $(a_n)_{n=1}^{\infty}$ given by $a_1=1$ and $a_{n+1}=\frac{1}{2}(a_n+5)$ for $n=1,2,3,\ldots$. 

We will apply {prf:ref}`induction <Thm:Algebra:Induction>` to show that the sequence strictly increases.

To do that, we first need to reformulate what we want to show. Using {prf:ref}`Def:PropertiesOfSequences:IncreasingDecreasing`, we see that we must show that $a_{n+1} > a_n$ for all $n=1,2,3,\ldots$. So our statement $S_n$ is $a_{n+1} > a_n$.

First, consider $n=1$. Then the statement $S_1$ is $a_2>a_1$. Because we have $a_1=1$ and $a_2=3$, so $a_2>a_1$. This means our first statement $S_1$ is true.

Second, assume that the statement $S_k$ given by $a_{k+1} > a_k$ is true for some $k$. Then we must show that the statement $S_{k+1}$ given by $a_{k+2} > a_{k+1}$ is also true, which we will do next:

$$
a_{k+2}=\frac{1}{2}(a_{k+1}+5) > \frac{1}{2}(a_k+5)=a_{k+1}.
$$

As this shows that $S_{k+1}$ is true if $S_{k}$ is true, we conclude that our general statement $S_n$ is true for $n\geq 1$.

This shows that $a_{n+1} > a_n$ for all $n=1,2,3,\ldots$ and so the sequence is *strictly increasing*.
::::::

::::::{prf:example}
:label: Ex:Sequences:RecurrenceExample2

Consider the sequence $(b_n)_{n=1}^{\infty}$ given by $b_1=10$ and $b_{n+1}=\sqrt{b_n+6}$ for $n=1,2,3,\ldots$. 

We want to prove that $b_{n+1} < b_n$ for all $n=1,2,3,\ldots$.

Again we use {prf:ref}`induction <Thm:Algebra:Induction>`.

For $n=1$ we have $b_2=4<10=b_1$. So the first condition of {prf:ref}`Thm:Algebra:Induction` is satisfied.

Now, suppose that $b_{k+1} < b_k$ for a certain value of $k$, then we have

$$
b_{k+2}=\sqrt{b_{k+1}+6} < \sqrt{b_k+6}=b_{k+1}.
$$

This shows that $b_{n+1} < b_n$ for all $n=1,2,3,\ldots$ and so the sequence is *strictly decreasing*.
::::::

Another important property of sequences is whether it is bounded or not. This concept is called the boundedness of sequences, which we will discuss next. 

## Bounded sequences

Again we consider the same sequences as before:

$$
\begin{array}{rcl}
(a_n)_{n=1}^{\infty} & \text{with} & a_n=\dfrac{n}{2}, \\[2.5mm]
(b_n)_{n=1}^{\infty} & \text{with} & b_n=\dfrac{5}{n^2}, \\[2.5mm]
(c_n)_{n=1}^{\infty} & \text{with} & c_n=\dfrac{5}{2}+\cos(n\pi).
\end{array}
$$

{numref}`Fig:PropertiesOfSequences:Bounds` shows these sequences again, but now the first 50 terms:

:::{applet}
:url: calculus/properties_of_sequences/three_sequences_with_many_terms_shown
:name: Fig:PropertiesOfSequences:Bounds
:class: dark-light

The first $N$ terms of the sequences $(a_n)$, $(b_n)$ and $(c_n)$ from Equation {eq}`Eq:PropertiesOfSequences:Introduction` are plotted in the graph above, with $N=50$ initially.
:::

In this figure, you can clearly see that the first sequence keeps on increasing and does not seem to stop. The other two sequences do stay within some bounds. Let us formalise these observations:

:::{prf:definition}
:label: Def:Sequences:Bounded

- A sequence $(a_n)_{n=p}^{\infty}$ is called **bounded above** if there exists a number $M$ such that $a_n\leq M$ for all $n\geq p$.

- A sequence $(a_n)_{n=p}^{\infty}$ is called **bounded below** if there exists a number $m$ such that $m\leq a_n$ for all $n\geq p$.

- A sequence is called **bounded** if it is *both bounded above and bounded below*.

::::::

For several of the common types of sequences of {numref}`Sec:Sequences:Types` we can easily determine whether they are bounded above, bounded below or both.

::::{prf:theorem}
:label: Thm:PropertiesOfSequences:CommonTypesBounds

- An *arithmetic sequence* with a positive common difference is bounded below by the first term, but not bounded above.

- An *arithmetic sequence* with a negative common difference is bounded above by the first term, but not bounded below.

- A *geometric sequence* is bounded if the common ratio $r$ satisfies $|r|\leq 1$.

- A *geometric sequence* is neither bounded above nor bounded below if the common ratio $r$ satisfies $|r|>1$.
::::

We give some quick examples of sequences and their bounds.

::::::{prf:example}
1) The sequence $(1,2,3,4,5,\ldots)$ of positive integers is *bounded below* by $m\leq1$ and *unbounded above*, making it also *unbounded*.

2) The geometric sequence $(1,\frac{1}{2},\frac{1}{4},\frac{1}{8},\frac{1}{16},\ldots)$ is *bounded above* by $M\geq1$ and *bounded below* by $m=0$, making it *bounded*.

3) The arithmetic sequence $(5,3,1,-1,-3,\ldots)$ is *bounded above* by $M\geq5$ and *unbounded below*, making it *unbounded*.

4) The arithmetic sequence $(1,3,5,7,9,\ldots)$ is *bounded below* by $m\leq1$ and *unbounded above*, which makes it *unbounded*.

5) The harmonic sequence $(1,\frac{1}{2},\frac{1}{3},\frac{1}{4},\frac{1}{5},\ldots)$ is *bounded above* by $M\geq1$ and *bounded below* by $m\leq0$, which makes it *bounded*.
::::::

::::::{prf:example}
:label: Ex:Sequences:BoundedExample1

We investigate whether the sequence $(a_n)_{n=1}^{\infty}$ with $a_n=\dfrac{n}{n+1}$ has bounds.

:::{applet}
:url: calculus/properties_of_sequences/sequence_an_with_f_and_bounds
:name: Fig:Sequences:BoundedExample1
:class: dark-light

The terms of the sequence $(a_n)$ lie on the graph of $f(x)=\dfrac{x}{x+1}$. The sequence is shown up to term $N$ and the function is shown in the interval $[1,N]$, where $N=10$ initially. Included are two draggable horizontal lines depicting a lower and an upper bound for the sequence. Do the allowed heights match with the conclusions below?
:::

Note that $a_n=f(n)$ with $f(x)=\dfrac{x}{x+1}$. Now we have

$$
f'(x)=\frac{x+1-x}{(x+1)^2}=\frac{1}{(x+1)^2}>0.
$$

This implies that $f$ is increasing. Further we have $f(1)=\frac{1}{2}$ and $\lim\limits_{x\to\infty}f(x)=1$.

Hence, we have $\frac{1}{2}\leq f(x)<1$ for $x\geq1$.

This implies that the sequence is bounded with $M\geq1$ and $m\leq\frac{1}{2}$.

::::::

::::::{prf:example}
:label: Ex:Sequences:BoundedExample2

Now consider the sequence $(b_n)_{n=1}^{\infty}$ with $b_n=\dfrac{2n}{n^2+1}$ and its bounds.

:::{applet}
:url: calculus/properties_of_sequences/sequence_bn_with_g_and_bounds
:name: Fig:Sequences:BoundedExample2
:class: dark-light

The terms of the sequence $(b_n)$ lie on the graph of $g(x)=\dfrac{2x}{x^2+1}$. The sequence is shown up to term $N$ and the function is shown in the interval $[1,N]$, where $N=10$ initially. Included are two draggable horizontal lines depicting a lower and an upper bound for the sequence. Do the allowed heights match with the conclusions below?
:::

Again we turn to a function. In this case we choose $g(x)=\dfrac{2x}{x^2+1}$ so that $b_n=g(n)$ as required. Then we have

$$
g'(x)=\frac{2(x^2+1)-2x\cdot2x}{(x^2+1)^2}=\frac{2(1-x^2)}{(x^2+1)^2},
$$

which is negative for $x>1$. This implies that $g$ is decreasing on $(1,\infty)$. Further we have $g(1)=1$ and $\lim\limits_{x\to\infty}g(x)=0$.

Hence, we have $0<g(x)\leq1$ for $x\geq1$.

This implies that the sequence is bounded with $M\geq1$ and $m\leq0$.
::::::

::::::{prf:example}
:label: Ex:Sequences:BoundedExample3

Consider the sequence $(a_n)_{n=1}^{\infty}$ given by $a_1=1$ and $a_{n+1}=\frac{1}{2}(a_n+5)$ for $n=1,2,3,\ldots$. 

We show that the sequence is bounded above.

We want to prove that $a_n<M$ for some number $M$ for all $n=1,2,3,\ldots$. Note the value of $M$ does not matter as long as it is large enough. Let's take $M=10$, for instance, and use {prf:ref}`induction <Thm:Algebra:Induction>` to show that $a_n<10$ for $n\geq 1$.

For $n=1$ we have $a_1=1$, which definitely satisfies $a_1<10$.

Now suppose that $a_k<10$ for certain value of $k$, then we have

$$
a_{k+1}=\frac{1}{2}(a_k+5)<\frac{1}{2}(10+5)=\frac{15}{2}<10.
$$

This shows that $a_n<10$ for all $n=1,2,3,\ldots$.

::::::

::::::{prf:example}
:label: Ex:Sequences:BoundedExample4

Consider the sequence $(b_n)_{n=1}^{\infty}$ given by $b_1=2$ and $b_{n+1}=\displaystyle\frac{1}{2}\left(b_n+\frac{2}{b_n}\right)$ for $n=1,2,3,\ldots$. 

We show that the sequence is bounded below by $1$.

Again we use {prf:ref}`induction <Thm:Algebra:Induction>` to show that $b_n>1$ for all $n=1,2,3,\ldots$.

For $n=1$ we have $b_1=2>1$.

Suppose that $b_k>1$ for certain value of $k$, so $b_k-1>0$, then we have

$$
b_{k+1}-1=\frac{1}{2}\left(b_k+\frac{2}{b_k}\right)-1=\frac{b_k^2+1-2b_k}{2b_k}=\frac{(b_k-1)^2}{2b_k}.
$$

Since $b_k>1>0$, we conclude that $(b_k-1)^2>0$ and $2b_k>0$ and therefore $b_{k+1}-1>0$ or $b_{k+1}>1$.

This shows that $b_n>1$ for all $n=1,2,3,\ldots$.
::::::

:::{question}
:type: multiple-choice
:variant: single-select
:admonition:
:class: question
:showanswer:
:columns: 1 1 1 1

A student wants to know whether the sequence $(a_n)_{n=1}^{\infty}$ with $a_n=n+\sin(2\pi n)$ is strictly increasing. They reason as follows:

```{epigraph}
I choose $f(x)=x+\sin(2\pi x)$, so that $a_n=f(n)$. Then $f'(x)=1+2\pi\cos(2\pi x)$, which takes both positive and negative values on every interval of length $1$. So $f$ is not increasing, not even ultimately. Therefore, $(a_n)_{n=1}^{\infty}$ is not strictly increasing, not even ultimately.
```

What is the best feedback to give this student?

---
[ ] The reasoning is correct, because a sequence and an associated function always have the same monotonicity behaviour.
> Look again at the direction of the implications in {prf:ref}`Thm:PropertiesOfSequences:Functions`. And what are the values of $a_1$, $a_2$ and $a_3$?

[x] The reasoning is incorrect: a strictly increasing function gives a strictly increasing sequence, but a function that is not increasing tells us nothing about the sequence.
> Correct! {prf:ref}`Thm:PropertiesOfSequences:Functions` only works in one direction. The sequence only "sees" $f$ at the integers, and since $\sin(2\pi n)=0$ we have $a_n=n$, which is strictly increasing, even though $f$ keeps going up and down between the integers.

[ ] The conclusion is not justified here, but it would have been if $f'$ had been negative only on a single bounded interval.
> It is true that the conclusion is not justified, but the second part fails. A function can decrease somewhere between $n$ and $n+1$ and still satisfy $f(n+1)>f(n)$. Whether this happens once or infinitely often is not the issue.

[ ] The reasoning is incorrect, because derivatives can never be used to study a sequence, as $n$ only takes integer values.
> The reasoning is indeed incorrect, but not for this reason. Look back at {prf:ref}`Ex:Sequences:IncreasingExample1Function`, where a derivative is used successfully to show that a sequence is strictly increasing. What is different here?
---
:::

## Grasple exercises

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/f7d98244-8997-4ec4-b4c4-59bd5e989439?id=134240
:label: Grasple:134240
:dropdown:
:description: Show that the sequence decreases.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/8137e597-59cc-47bb-8b27-a96d3d5ba8b9?id=134242
:label: Grasple:134242
:dropdown:
:description: Show that the sequence increases.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/a5d47013-1575-4d95-a5db-32e74a02a474?id=134245
:label: Grasple:134245
:dropdown:
:description: Show that the sequence is bounded below.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/f13de6d5-c5c9-4dbe-92e4-83426de57067?id=134247
:label: Grasple:134247
:dropdown:
:description: Show that the sequence is bounded above.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/88600522-502e-4aa2-b52a-c1efc1c13fa4?id=141566
:label: Grasple:141566
:dropdown:
:description: Show that the sequence decreases.

::::
