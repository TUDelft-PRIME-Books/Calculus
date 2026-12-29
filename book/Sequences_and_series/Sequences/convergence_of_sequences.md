(Section:SequenceConvergence)=

# Convergence of sequences

## Introduction

In the previous section we have seen that it is sometimes useful to think of a sequence $(a_n)_{n=p}^{\infty}$ as a function $f:\mathbb{N}\to\mathbb{R}$ with $f(n)=a_n$ for every $n=p,p+1,p+2,\ldots$. This allowed us to use the tools of calculus to study the properties of sequences, such as whether a sequence is strictly increasing, strictly decreasing, non-increasing or non-decreasing and whether it is bounded above or below. Furthermore, we use the concept of a limit at infinity to find out what the terms will look like in the long run.

During our study, we already took a quick look at how the values evolve as $n$ increases, when we were considering the bounds. For instance, in {prf:ref}`Ex:Sequences:BoundedExample1` we saw that the sequence $(a_n)$ with $a_n=\dfrac{n}{n+1}$ is strictly increasing and bounded above by $1$. This suggests that the terms of the sequence get closer and closer to $1$ as $n$ increases. If we would reuse the terms from {numref}`Section:Limitinf`,we would say that the sequence $(a_n)$ converges to $1$. In this section we will define what we mean by convergence of a sequence and we will see how to determine whether a sequence converges or diverges and how to find the limit of a convergent sequence.

## Limits and convergence

In the study of sequences the notion of **convergence** is important. The concept of a limit of a sequence is a special case of the concept of a limit of a function (see {numref}`Section:Limitinf`):

::::::{prf:definition} Limit of a sequence
:label: Def:Sequences:LimitSequence

We say that the **limit** of a sequence $(a_n)_{n=p}^{\infty}$ is equal to $L$, and we write $\lim\limits_{n\rightarrow \infty}a_n=L$, whenever for each $\varepsilon>0$ there exists an $N\geq p$, such that for all $n$ with $n> N$, we have $|a_n-L|<\varepsilon$. If no such value $L$ exists we say that the limit does not exist.

We say that $(a_n)_{n=p}^{\infty}$ has an **infinite limit**, and we write $\lim\limits_{n\rightarrow \infty}a_n=\infty$, whenever for each $M$ there exists an $N\geq p$, such that for all $n$ with $n> N$, we have $a_n\geq M$.

Similarly, we say that $(a_n)_{n=p}^{\infty}$ has a **negative infinite limit**, and we write $\lim\limits_{n\rightarrow \infty}a_n=-\infty$, whenever for each $M$ there exists an $N\geq p$, such that for all $n$ with $n> N$, we have $a_n\leq M$.
::::::

In a more intuitive way, we can say that a sequence $(a_n)$ *converges* to $L$ if the terms of the sequence get closer and closer to $L$ as $n$ increases, or the distance from $a_n$ to $L$ approaches $0$ as $n$ increases. Now we give a precise definition of what we mean by *convergence* of a sequence.

::::::{prf:definition} Convergence and divergence of a sequence
:label: Def:Sequences:ConvergenceSequence

A sequence $(a_n)$ is called **convergent** if $\lim\limits_{n\to\infty}a_n$ exists. Otherwise, the sequence is called **divergent**. 
::::::

::::::{note}
:name: Note:SeqAndTypes:ConvergenceDivergence

A sequence $(a_n)$ either converges or diverges. That is, either $\lim\limits_{n\to\infty}a_n=L$ exists (as a real number) or $\lim\limits_{n\to\infty}a_n$ does not exist.

If $\lim\limits_{n\to\infty}a_n=\infty$ we say that the sequence *diverges* to $\infty$, but the limit $\lim\limits_{n\to\infty}a_n$ does not exist, since $\infty$ is not a real number.

If $\lim\limits_{n\to\infty}a_n=-\infty$ we say that the sequence *diverges* to $-\infty$, but the limit $\lim\limits_{n\to\infty}a_n$ does not exist, since $-\infty$ is not a real number.

If $\lim\limits_{n\to\infty}a_n$ does not exist, but is not $\infty$ or $-\infty$, we can only say that the sequence *diverges*.
:::::: 

Before we dive into depth of the convergence of sequences, we will state the most important theorem of this section. It is a powerful tool to determine whether a sequence converges or diverges and to find the limit of a convergent sequence:

::::::{prf:theorem}
:label: Thm:Sequences:LimitFunctionSequence

If $f$ is a function defined at $[p,\infty)$, and for the sequence $(a_n)_{n=p}^{\infty}$ we have $f(n)=a_n$ for all $n=p,p+1,p+2,\ldots$, then we have: if $\lim\limits_{x\to\infty}f(x)=L$, then $\lim\limits_{n\to\infty}a_n=L$.
::::::

::::{admonition} Proof of {prf:ref}`Thm:Sequences:LimitFunctionSequence`
:class: tudproof

Let us first recall the definition of $\lim\limits_{x\to\infty}f(x)=L$ from {prf:ref}`Def:LimitAtInfinity:Precisedefplusminus`: for every $\varepsilon>0$ there exists a number $M>0$ such that if $x>M$, then $|f(x)-L|<\varepsilon$.

By {prf:ref}`Def:Sequences:LimitSequence`, we need to show that for every $\varepsilon>0$ there exists an $N\geq p$ such that if $n\geq N$, then $|a_n-L|<\varepsilon$.

If $n\geq M$, we have

$$
|f(n)-L|<\varepsilon.
$$

Then also $n\geq M\geq p$ and therefore $n$ is in the domain of $f$ and $a_n=f(n)$. So, we also have

$$
|a_n-L|<\varepsilon.
$$

This shows that, under the assumptions of the theorem, we have $\lim\limits_{n\to\infty}a_n=L$.

::::

A huge advantage of {prf:ref}`Thm:Sequences:LimitFunctionSequence` is that it allows us to use all the tools that we have developed in {numref}`Section:Limitinf` to determine whether a sequence converges or diverges and to find the limit of a convergent sequence. For instance, we can use the rules of calculation for limits of functions and the squeeze theorem. We can even use l'Hospital's rule from {numref}`Section:lHospital` to find limits of sequences. However, in that case we have to be careful with the notation, since l'Hospital's rule uses derivatives.

::::::{prf:example}
:label: Ex:Sequences:ConvergenceExample1

Consider the sequence $(a_n)_{n=1}^{\infty}$ with $a_n=\dfrac{2n^2-3n+4}{3n^2+4n+5}$. Then

$$
\begin{align*}
\lim_{n\to\infty}\frac{2n^2-3n+4}{3n^2+4n+5} &= \lim_{n\to\infty}\frac{2-\dfrac{3}{n}+\dfrac{4}{n^2}}{3+\dfrac{4}{n}+\dfrac{5}{n^2}} \\
&= \frac{2-0+0}{3+0+0} \\
&= \frac{2}{3}.
\end{align*}
$$

This means that as $n$ increases, the terms of the sequence $(a_n)$ get closer and closer to $\dfrac{2}{3}$, and therefore $(a_n)$ is convergent and $\lim\limits_{n\to\infty}a_n=\dfrac{2}{3}$.

::::::

:::::{prf:example}
:label: Ex:Sequences:ConvergenceExample2

For the sequence $(b_n)_{n=1}^{\infty}$ with $b_n=\dfrac{2n-1}{\sqrt{n^2+1}}$ we have

$$
\begin{align*}
\lim_{n\to\infty}\frac{2n-1}{\sqrt{n^2+1}} &= \lim_{n\to\infty}\frac{2-\dfrac{1}{n}}{\sqrt{1+\dfrac{1}{n^2}}} \\
&=\frac{2-0}{\sqrt{1+0}} \\
&=2.
\end{align*}
$$

:::::

:::::{prf:example}
:label: Ex:Sequences:ConvergenceExample3

Negative limits also can occur. For instance, for the sequence $(c_n)_{n=1}^{\infty}$ with $c_n=n-\sqrt{n(n+2)}$ we have       

$$
\begin{align*}
\lim_{n\to\infty}\left(n-\sqrt{n(n+2)}\right) &= \lim_{n\to\infty}\left(n-\sqrt{n(n+2)}\right)\cdot\frac{n+\sqrt{n(n+2)}}{n+\sqrt{n(n+2)}} \\
&= \lim_{n\to\infty}\frac{n^2-n(n+2)}{n+\sqrt{n(n+2)}} \\
&= \lim_{n\to\infty}\frac{-2n}{n+\sqrt{n(n+2)}} \\
&= \lim_{n\to\infty}\frac{-2}{1+\sqrt{1+\dfrac{2}{n}}} \\
&= \frac{-2}{1+\sqrt{1+0}} \\
&= -1.
\end{align*}
$$

:::::

We state, without proof, the rules of calculation for limits of sequences, which are direct consequences of the rules of calculation for limits of functions, {prf:ref}`Theorem:LimitAtInfinity:Basiccomputationrules` and {prf:ref}`Thm:Sequences:LimitFunctionSequence`:

::::{prf:theorem}
:label: Thm:Sequences:LimitCalculationRules

Suppose that $(a_n)$ and $(b_n)$ are two sequences such that $\lim\limits_{n\to\infty}a_n=L$ and $\lim\limits_{n\to\infty}b_n=M$. Let $c$ be a real number. Then:

- $\lim\limits_{n\to\infty}ca_n=cL$.

- $\lim\limits_{n\to\infty}(a_n+b_n)=L+M$.

- $\lim\limits_{n\to\infty}(a_nb_n)=LM$.

- If $M\neq0$, then $\lim\limits_{n\to\infty}\dfrac{a_n}{b_n}=\dfrac{L}{M}$.
::::

For geometric sequences, we can determine for which values of $r\in\mathbb{R}$ the geometric sequence $(a_n)$ with $a_n=br^n$, $b\neq0$ and $r\neq0$, is convergent or divergent and what the limit is in case it is convergent.

::::::{prf:theorem}
:label: Thm:Sequences:ConvergenceGeometric

The geometric sequence $(a_n)_{n=0}^{\infty}$ with $a_n=br^n$, $b\neq0$ and $r\neq0$, is convergent for $-1<r\leq1$ and divergent for all other values of $r\in\mathbb{R}\setminus\{0\}$.

Moreover, if $-1<r<1$, then $\lim\limits_{n\to\infty}r^n=0$, and if $r=1$, then $\lim\limits_{n\to\infty}r^n=b$.
::::::

::::::{admonition} Proof of {prf:ref}`Thm:Sequences:ConvergenceGeometric`
:class: tudproof

We distinguish four cases: $-1<r<1$, $r=1$, $r>1$ and $r\leq-1$.

If $-1<r<1$, then $|r|<1$ and $\lim\limits_{n\to\infty}|r^n|=\lim\limits_{n\to\infty}|r|^n=0$, so also $\lim\limits_{n\to\infty}br^n=0$.

If $r=1$, then $\lim\limits_{n\to\infty}r^n=\lim\limits_{n\to\infty}1^n=1$ and so $\lim\limits_{n\to\infty}br^n=b$.

If $r>1$, then $\lim\limits_{n\to\infty}r^n=\infty$, so also $\lim\limits_{n\to\infty}br^n=\infty$ or $\lim\limits_{n\to\infty}br^n=-\infty$, depending on the sign of $b$.

Finally, if $r\leq-1$, then $\lim\limits_{n\to\infty}r^n$ does not exist, since the terms oscillate between positive and negative values. So, also $\lim\limits_{n\to\infty}br^n$ does not exist.
::::::

::::::{prf:example}
:label: Ex:Sequences:ConvergenceExample5

The sequence $(a_n)$ with $a_n=\left(-\dfrac{4}{5}\right)^n$ is a geometric sequence with $r=-\dfrac{4}{5}$, so $-1<r<1$, and is thus convergent and $\lim\limits_{n\to\infty}a_n=0$.

::::::

::::::{prf:example}
:label: Ex:Sequences:ConvergenceExample6

The sequence $(b_n)$ with $b_n=2^n$ diverges to $\infty$, because $2>1$ and it is a geometric sequence.

::::::

::::::{prf:example}
:label: Ex:Sequences:ConvergenceExample7

The sequence $(c_n)$ with $c_n=(-1)^n$ is divergent. It does not diverge to $\infty$ or $-\infty$.
::::::

## Monotonicity, boundedness and convergence

Let us revisit {prf:ref}`Ex:Sequences:IncreasingExample1Function` and {prf:ref}`Ex:Sequences:IncreasingExample2Function` to determine whether the sequences $(a_n)$ with $a_n=\dfrac{n}{n+1}$ and $(b_n)$ with $b_n=\dfrac{2n}{n^2+1}$ are convergent or divergent and to find the limit in case they are convergent.

::::::{prf:example}
:label: Ex:Sequences:ConvergenceExampleIncreasing
We show that the sequence $(a_n)_{n=1}^{\infty}$ with $a_n=\dfrac{n}{n+1}$ is convergent.

:::{applet}
:url: calculus/convergence_of_sequences/rational_sequence
:name: Fig:Sequences:ConvergenceExampleIncreasing
:class: dark-light

The terms of the sequence $(a_n)$ lie on the graph of $f(x)=\dfrac{x}{x+1}$.
:::

Note that $a_n=f(n)$ with $f(x)=\dfrac{x}{x+1}$. Now we have

$$
\lim_{x\to\infty}f(x)=\lim_{x\to\infty}\frac{x}{x+1}=1.
$$

This implies that the sequence $(a_n)_{n=1}^{\infty}$ is convergent and $\lim\limits_{n\to\infty}a_n=1$.
::::::

::::::{prf:example}
:label: Ex:Sequences:ConvergenceExampleDecreasing
We show that the sequence $(b_n)_{n=1}^{\infty}$ with $b_n=\dfrac{2n}{n^2+1}$ is convergent.

:::{applet}
:url: calculus/convergence_of_sequences/rational_sequence_2
:name: Fig:Sequences:ConvergenceExampleDecreasing
:class: dark-light

The terms of the sequence $(b_n)$ lie on the graph of $g(x)=\dfrac{2x}{x^2+1}$.
:::

Note that $b_n=g(n)$ with $g(x)=\dfrac{2x}{x^2+1}$. Then we have

$$
\lim_{x\to\infty}g(x)=\lim_{x\to\infty}\frac{2x}{x^2+1}=0.
$$

This implies that the sequence $(b_n)_{n=1}^{\infty}$ is convergent and $\lim\limits_{n\to\infty}b_n=0$.
::::::

From {prf:ref}`Ex:Sequences:IncreasingExample1Function`, {prf:ref}`Ex:Sequences:BoundedExample1` and {prf:ref}`Ex:Sequences:ConvergenceExampleIncreasing` we can conclude that the sequence $(a_n)$ with $a_n=\dfrac{n}{n+1}$ is non-decreasing, bounded above (by $1$) and convergent. From {prf:ref}`Ex:Sequences:IncreasingExample2Function`, {prf:ref}`Ex:Sequences:BoundedExample2` and {prf:ref}`Ex:Sequences:ConvergenceExampleDecreasing` we can conclude that the sequence $(b_n)$ with $b_n=\dfrac{2n}{n^2+1}$ is non-increasing, bounded below (by $0$) and convergent.

As you may expect this is not a coincidence, and in fact we have the following important theorem:

::::::{prf:theorem} Monotone convergence theorem
:label: Thm:Sequences:MonotonicBounded

Every *non-decreasing* sequence that is *bounded above* is convergent and every *non-increasing* sequence that is *bounded below* is convergent.
::::::

::::::{admonition} Proof of {prf:ref}`Thm:Sequences:MonotonicBounded`
:class: tudproof, dropdown

:::{applet}
:url: calculus/convergence_of_sequences/non-decreasing-bounded-above
:name: Fig:Sequences:MonotonicBounded
:class: dark-light
:nonumber:

A non-decreasing sequence that is bounded above. You can select a value of $L-\epsilon$ by dragging the point on the $y$-axis. You can check the allowed values for $N$ by dragging the point on the $n$-axis.
:::

Suppose that $(a_n)$ is a non-decreasing sequence that is bounded above. Then it has a *least upper bound* $L$. Let $\epsilon>0$, then $L-\epsilon$ is *not* an upper bound, since $L$ is the least upper bound. Therefore

$$
a_N>L-\epsilon
$$

for some integer $N$.

However, since the sequence is non-decreasing, we have $a_n\geq a_N$ for every $n>N$. Thus, if $n>N$, we have

$$
L-\epsilon<a_n\quad\Longrightarrow\quad0\leq L-a_n<\epsilon,
$$

since $a_n\leq L$. Thus whenever $n>N$ we have

$$
|L-a_n|<\epsilon.
$$

So, $\lim\limits_{n\to\infty}a_n=L$.

A similar proof, using the greatest lower bound, works for a non-increasing sequence that is bounded below.
::::::

If a sequence $\left(a_n\right)$ is given by a recursive relation $a_{n+1}=f(a_n)$ with $f$ a continuous function, then we have: if $\lim\limits_{n\to\infty}a_n=L$ exists, then $L$ is a solution of $L=f(L)$.

::::::{prf:example}
:label: Ex:Sequences:MonotonicBoundedExample1

Consider the sequence $(a_n)_{n=1}^{\infty}$ given by $a_1=1$ and $a_{n+1}=\frac{1}{2}(a_n+5)$ for $n=1,2,3,\ldots$. 

In {prf:ref}`Ex:Sequences:RecurrenceExample1` and {prf:ref}`Ex:Sequences:BoundedExample3` we have seen that the sequence strictly increases and is bounded above. This implies that the sequence converges. So, the limit $\lim\limits_{n\to\infty}a_n$ exists.

Let $L=\lim\limits_{n\to\infty}a_n$, then we have $\lim\limits_{n\to\infty}a_{n+1}=L$ and

$$
L=\frac{1}{2}(L+5)\quad\Longleftrightarrow\quad2L=L+5\quad\Longleftrightarrow\quad L=5.
$$

::::::

::::::{prf:example}
:label: Ex:Sequences:MonotonicBoundedExample2

Consider the sequence $(b_n)_{n=1}^{\infty}$ given by $b_1=10$ and $b_{n+1}=\sqrt{b_n+6}$ for $n=1,2,3,\ldots$. 

We will show that the sequence converges and find its limit.

In {prf:ref}`Ex:Sequences:RecurrenceExample2` we have seen that the sequence strictly decreases. Moreover, it is trivially bounded below by $0$. This implies that the sequence converges. So, the limit $\lim\limits_{n\to\infty}b_n$ exists.

Let $L=\lim\limits_{n\to\infty}b_n$, then we also have $\lim\limits_{n\to\infty}b_{n+1}=L$ and

$$
\begin{align*}
L=\sqrt{L+6}\quad\Longrightarrow\quad L^2=L+6&\quad\Longleftrightarrow\quad L^2-L-6=0\\
&\quad\Longleftrightarrow\quad(L-3)(L+2)=0.
\end{align*}
$$
Hence: $L=3$ or $L=-2$. Since the sequence is bounded below by $0$, we conclude that $L=3$.
::::::

::::::{warning}
:name: Warning:Sequences:ConvergenceAssumption

It is important that we first showed that the limit exists before setting $L=\lim\limits_{n\to\infty}a_n$. Otherwise, you might draw wrong conclusions.

For instance, it is clear that the Fibonacci sequence, which is defined by 

$$
F_{n+2}=F_n+F_{n+1}\quad\text{for}\quad n=1,2,3,\ldots
$$ 

with $F_1=F_2=1$ is divergent. So, the limit $\lim\limits_{n\to\infty}F_n=\infty$ does not exist.

If we would assume that $L=\lim\limits_{n\to\infty}F_n=\lim\limits_{n\to\infty}F_{n+1}=\lim\limits_{n\to\infty}F_{n+2}$, then we would have that

$$
L=L+L\quad\Longleftrightarrow\quad L=0.
$$

::::::

::::{question}
:columns: 1 1 1 1
:type: multiple-choice
:variant: multiple-select
:admonition:
:class: question
:showanswer:

A sequence $(a_n)$ is known to be _convergent_. Which of the following statements must be true?
---
[x] If $f$ is continuous and $L=\lim\limits_{n\rightarrow\infty}a_n$, then $\lim\limits_{n\rightarrow\infty}f(a_n)=f(L)$.
> This is a direct application of {prf:ref}`Theorem:Continuity:SubstitutionInf`.
[ ] If $(a_n)$ is bounded, it must be convergent.
> Remember: boundedness alone is not enough to guarantee convergence.
[x] $(a_n)$ is bounded.
> Convergence guarantees that the terms eventually stay near the limit and remain bounded.
[x] If $\lim\limits_{n\rightarrow\infty}|a_n|=0$, then $\lim\limits_{n\rightarrow\infty}a_n=0$.
> A sequence can only have absolute value tending to 0 if its terms tend to 0.
---
::::

## The usage of continuity

Because of the close relation between limits of functions and the continuity of functions, we can also reuse the tools that we have developed in {numref}`Section:Continuity` to determine whether a sequence converges or diverges and to find the limit of a convergent sequence. Especially, the sequence version of {prf:ref}`Theorem:Continuity:SubstitutionInf` is worth stating explicitly:

::::::{prf:theorem}
:label: Thm:Sequences:Continuity

If $\lim\limits_{n\to\infty}a_n=L$ and the function $f$ is continuous at $L$, then $\lim\limits_{n\to\infty}f(a_n)=f(L)$.
::::::

::::::{admonition} Proof of {prf:ref}`Thm:Sequences:Continuity`
:class: tudproof, dropdown

This is an immediate consequence of {prf:ref}`Theorem:Continuity:SubstitutionInf` and {prf:ref}`Thm:Sequences:LimitFunctionSequence`.
::::::

::::::{prf:example}
1) The sequence $(a_n)$ with $a_n=\sin\left(\dfrac{1}{n}\right)$ is convergent and $\lim\limits_{n\to\infty}a_n=\sin(0)=0$.

2) The sequence $(b_n)$ with $b_n=\cos\left(\dfrac{n\pi}{n+1}\right)$ is convergent and $\lim\limits_{n\to\infty}b_n=\cos(\pi)=-1$.

3) The sequence $(c_n)$ with $c_n=\arctan\left(\dfrac{n+1}{n+2}\right)$ is convergent and $\lim\limits_{n\to\infty}c_n=\arctan(1)=\frac{1}{4}\pi$.
::::::

In {prf:ref}`Ex:Sequences:SequenceExp` we have seen that the sequence $(a_n)_{n=1}^{\infty}$ with $a_n=\displaystyle\left(1+\frac{1}{n}\right)^n$ (strictly) increases. Furthermore, in {numref}`Grasple:141566` we have seen that the sequence $(b_n)_{n=1}^{\infty}$ with $b_n=\displaystyle\left(1+\frac{1}{n}\right)^{n+1}$ (strictly) decreases.

Now we have for $n=1,2,3,\ldots$

$$
2=a_1\leq a_n<b_n\leq b_1=4.
$$

This implies that the sequence $(a_n)_{n=1}^{\infty}$ is bounded above by $4$ and that the sequence $(b_n)_{n=1}^{\infty}$ is bounded below by $2$.

Hence, by {prf:ref}`Thm:Sequences:MonotonicBounded` both sequences converge.

In order to find the limits, we apply {prf:ref}`l'Hospital's rule <Thm:lHospital:lHospitalinf>`.

Note that $a_n=f(n)$ with $f(x)=\displaystyle\left(1+\frac{1}{x}\right)^x$ and that $b_n=g(n)$ with $g(x)=\displaystyle\left(1+\frac{1}{x}\right)^{x+1}$. Now we have by continuity of the exponential function

$$
\lim_{n\to\infty}a_n=\lim_{x\to\infty}f(x)=\lim_{x\to\infty}\left(1+\frac{1}{x}\right)^x=\lim_{x\to\infty}e^{x\ln\left(1+\frac{1}{x}\right)}=e^{\lim\limits_{x\to\infty}x\ln\left(1+\frac{1}{x}\right)}.
$$

Now we use {prf:ref}`l'Hospital's rule <Thm:lHospital:lHospitalinf>` to find that

$$
\lim_{x\to\infty}x\ln\left(1+\tfrac{1}{x}\right)=\lim_{x\to\infty}\frac{\ln\left(1+\frac{1}{x}\right)}{\frac{1}{x}}=\lim_{x\to\infty}\frac{\frac{1}{1+\frac{1}{x}}\cdot\left(-\frac{1}{x^2}\right)}{-\frac{1}{x^2}}=\lim_{x\to\infty}\frac{x}{x+1}=1.
$$

Similarly, we have

$$
\lim_{n\to\infty}b_n=\lim_{x\to\infty}g(x)=\lim_{x\to\infty}\left(1+\frac{1}{x}\right)^{x+1}=e^{\lim\limits_{x\to\infty}(x+1)\ln\left(1+\frac{1}{x}\right)}
$$

and

$$
\lim_{x\to\infty}(x+1)\ln\left(1+\tfrac{1}{x}\right)=\lim_{x\to\infty}\frac{\ln\left(\frac{x+1}{x}\right)}{\frac{1}{x+1}}=\lim_{x\to\infty}\frac{\frac{x}{x+1}\cdot\left(-\frac{1}{(x+1)^2}\right)}{-\frac{1}{(x+1)^2}}=1.
$$

We conclude that both sequences have the same limit:

$$
\lim_{n\to\infty}a_n=\lim_{n\to\infty}b_n=e^1=e.
$$

This result can be generalised:

:::::{prf:theorem}
:label: Thm:Sequences:LimitExp

For every $\alpha\in\mathbb{R}$ we have

$$
\lim_{x\to\infty}\left(1+\frac{\alpha}{x}\right)^x=e^{\alpha}.
$$

:::::

::::::{admonition} Proof of {prf:ref}`Thm:Sequences:LimitExp`
:class: tudproof, dropdown

Note that, by continuity of the exponential function, we have

$$
\lim_{x\to\infty}\left(1+\frac{\alpha}{x}\right)^x=\lim_{x\to\infty}e^{x\ln\left(1+\frac{\alpha}{x}\right)}=e^{\lim\limits_{x\to\infty}x\ln\left(1+\frac{\alpha}{x}\right)}.
$$

Now we use {prf:ref}`l'Hospital's rule <Thm:lHospital:lHospitalinf>` to find that

$$
\begin{align*}
\lim_{x\to\infty}x\ln\left(1+\frac{\alpha}{x}\right)&=\lim_{x\to\infty}\frac{\ln\left(1+\frac{\alpha}{x}\right)}{\frac{1}{x}}\\
&=\lim_{x\to\infty}\frac{\frac{1}{1+\frac{\alpha}{x}}\cdot\left(-\frac{\alpha}{x^2}\right)}{-\frac{1}{x^2}}\\
&=\lim_{x\to\infty}\frac{x}{x+\alpha}\cdot\alpha\\
&=\alpha.
\end{align*}
$$

We conclude that

$$
\lim_{x\to\infty}\left(1+\frac{\alpha}{x}\right)^x=e^{\alpha}.
$$

::::::

## A final squeeze

Another important tool that we can reuse from {numref}`Section:Limitinf` is the squeeze theorem, which also has a sequence version:

::::::{prf:theorem}
:label: Thm:Sequences:SqueezeTheorem

If $\lim\limits_{n\to\infty}|a_n|=0$, then $\lim\limits_{n\to\infty}a_n=0$.
::::::

::::::{admonition} Proof of {prf:ref}`Thm:Sequences:SqueezeTheorem`
:class: tudproof, dropdown

You can prove this using {prf:ref}`Theorem:LimitAtInfinity:Squeezetheorem` and {prf:ref}`Thm:Sequences:LimitFunctionSequence`.
::::::

::::::{prf:example}
:label: Ex:Sequences:SqueezeTheoremExample1
The sequence $(a_n)$ with $a_n=\dfrac{(-1)^n}{n}$ is convergent and $\lim\limits_{n\to\infty}a_n=0$ because $|a_n|=\dfrac{1}{n}\to 0$ as $n\to\infty$.
::::::

::::::{prf:example}
:label: Ex:Sequences:SqueezeTheoremExample2
The sequence $(b_n)$ with $b_n=\dfrac{\cos(n)}{\sqrt{n}}$ is convergent and $\lim\limits_{n\to\infty}b_n=0$ because $|b_n|\leq\dfrac{1}{\sqrt{n}}\to 0$ as $n\to\infty$.
::::::

## Grasple exercises

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/69ebe4b2-b742-4d10-bd9b-9920bc312010?id=138371
:label: Grasple:138371
:dropdown:
:description: Is the sequence convergent or divergent?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/22fc28f9-f409-4ead-927a-fa4f5f17f817?id=138372
:label: Grasple:138372
:dropdown:
:description: Is the sequence convergent or divergent?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/4ca7ce87-f70f-49a2-ad8b-7ad4fa6072ce?id=138373
:label: Grasple:138373
:dropdown:
:description: Is the sequence convergent or divergent?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/bc8510f7-1a8e-4ab2-8380-885ae4372925?id=64566
:label: Grasple:64566
:dropdown:
:description: Find the limit of a sequence.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/e274674a-6aae-437f-98e2-aed350129a58?id=64567
:label: Grasple:64567
:dropdown:
:description: Find the limit of a sequence.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/b66daf68-aa96-4075-8f9e-7a03c2ba84af?id=64564
:label: Grasple:64564
:dropdown:
:description: Find all $p\in\mathbb{R}$ such that the limit equals zero.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/fcebbe98-d663-499c-ac0a-9dabc48db360?id=134250
:label: Grasple:134250
:dropdown:
:description: Is the sequence convergent? If so, find its limit.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/ed01cf72-af9f-48cf-ace2-2d0722ef0327?id=134252
:label: Grasple:134252
:dropdown:
:description: Is the sequence convergent? If so, find its limit.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/41607b58-1787-4c69-8a61-0548a6d724e0?id=134261
:label: Grasple:134261
:dropdown:
:description: Show that the sequence converges and find its limit.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/ab1810e0-5734-41d3-ab19-09af73561307?id=134264
:label: Grasple:134264
:dropdown:
:description: Show that the sequence converges and find its limit.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/4170dfc4-e826-4abe-bae9-025c234b9b30?id=134270
:label: Grasple:134270
:dropdown:
:description: Show that the sequence converges and find its limit.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/952c46ea-1520-4636-958b-c07a48b88a56?id=134276
:label: Grasple:134276
:dropdown:
:description: Show that the sequence converges and find its limit.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/0c3b5f48-fcfd-4041-a8c9-dcd052ef7a58?id=134282
:label: Grasple:134282
:dropdown:
:description: Show that the sequence converges and find its limit.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/3231c72e-0c2c-400f-af80-d90366532f9d?id=141572
:label: Grasple:141572
:dropdown:
:description: Show that the sequence converges and find its limit.

::::
