(Sec:Series:RiemannZetaFunction)=

# The Riemann zeta function

## Introduction

For many series it is quite difficult to find their sum even though we know that they are (absolutely) convergent. When these series often appear in applications it might useful to give these series a name and work with that.

In this and the next section we cover two examples. In this section we deal with the *Riemann zeta function*, which can be defined for complex values of its variable. However, we will only deal with real values of this variable.

This *Riemann zeta function* appears in various branches of mathematics and its applications. Therefore, it is useful to study some of its properties.

## Definition and properties

The **Riemann zeta function** $\zeta(s)$ is defined as $\displaystyle\zeta(s)=\sum_{n=1}^{\infty}\frac{1}{n^s}$ for $\operatorname{Re}(s)>1$.

This function is named after the German mathematician [Georg Friedrich Bernhard Riemann (1826-1866)](https://en.wikipedia.org/wiki/Bernhard_Riemann). 

We will only consider real values of $s$; in that case we know that the series is absolutely convergent if $s>1$ by {prf:ref}`Thm:Series:pSeries`. However, in general it is not very easy to find its sum.

In {prf:ref}`Ex:Series:FourierExample3` we have already seen that[^Basel-problem]

[^Basel-problem]: The problem of finding the sum of $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^2}$ is known as the *Basel problem*, named after the home town of Leonhard Euler. See {numref}`Sec:MultivariableIntegration:BaselProblem` for more proofs of the Basel problem.

$$
\zeta(2)=\sum_{n=1}^{\infty}\frac{1}{n^2}=\frac{1}{6}\pi^2\quad\text{and}\quad\zeta(4)=\sum_{n=1}^{\infty}\frac{1}{n^4}=\frac{1}{90}\pi^4.
$$

The value of $\zeta(3)\approx1.20206$ is also known as **Apéry's constant**, named after the Greek-French mathematician [Roger Apéry (1916-1994)](https://en.wikipedia.org/wiki/Roger_Ap%C3%A9ry).

:::{note}
The Swiss mathematician [Leonhard Euler (1707-1783)](https://en.wikipedia.org/wiki/Leonhard_Euler) showed that

$$
\zeta(s)=\sum_{n=1}^{\infty}\frac{1}{n^s}=\prod_{\text{$p$ prime}}\frac{1}{1-p^{-s}}.
$$

Here the *infinite product* on the right extends over all *prime numbers* $p$, which shows a connection between calculus and number theory.
:::

Note that

:::{math}
:label: Eq:Series:RiemannZetaFunction1

\sum_{n=0}^{\infty}\frac{1}{(2n+1)^s}=\sum_{n=1}^{\infty}\frac{1}{n^s}-\sum_{n=1}^{\infty}\frac{1}{(2n)^s}=\left(1-\frac{1}{2^s}\right)\zeta(s)
:::

and

:::{math}
:label: Eq:Series:RiemannZetaFunction2

\begin{align*}
\sum_{n=0}^{\infty}\frac{(-1)^n}{(n+1)^s}&=\sum_{n=0}^{\infty}\frac{1}{(2n+1)^s}-\sum_{n=1}^{\infty}\frac{1}{(2n)^s}\\
&=\sum_{n=1}^{\infty}\frac{1}{n^s}-2\sum_{n=1}^{\infty}\frac{1}{(2n)^s}\\
&=\left(1-\frac{1}{2^{s-1}}\right)\zeta(s).
\end{align*}

:::

:::::{prf:example}
:label: Ex:Series:RiemannZetaFunctionExample

1) 

$$\sum_{n=0}^{\infty}\frac{1}{(2n+1)^2}=\left(1-\frac{1}{4}\right)\zeta(2)=\frac{3}{4}\zeta(2)=\frac{3}{4}\cdot\frac{1}{6}\pi^2=\frac{1}{8}\pi^2.
$$

2)

$$
\sum_{n=0}^{\infty}\frac{(-1)^n}{(n+1)^2}=\left(1-\frac{1}{2}\right)\zeta(2)=\frac{1}{2}\zeta(2)=\frac{1}{2}\cdot\frac{1}{6}\pi^2=\frac{1}{12}\pi^2.
$$

:::::

Both results were also obtained in the previous section on Fourier series. Compare with {prf:ref}`Ex:Series:FourierExample1` and {prf:ref}`Ex:Series:FourierExample3`, respectively.

(Sec:Series:RiemannZetFunctionApplications)=
## Application to certain integrals

In {numref}`Sec:Series:PowerSeries` we have seen that a convergent power series can be differentiated and integrated term by term. In {numref}`Sec:Series:Fourier` we have mentioned that the same holds for a convergent Fourier series. It is not within the scope of this book to give proofs of these statements.

In this and the next section we will consider even more general situations. We will not give the most general conditions under which interchanging (the order) of summation and integration is aloud. However, the following theorem will suffice.

:::{prf:theorem} Fubini-Tonelli
:label: Thm:Series:SummationIntegration

Tonelli: If $f_n(x)\geq0$ for all $x$ and $n=1,2,3,\ldots$, then we have

$$
\int\sum_{n=1}^{\infty}f_n(x)\,dx=\sum_{n=1}^{\infty}\int f_n(x)\,dx.
$$

Fubini: Otherwise, it also holds if either

$$
\sum_{n=1}^{\infty}\int|f_n(x)|\,dx<\infty\quad\text{or}\quad\int\sum_{n=1}^{\infty}|f_n(x)|\,dx<\infty.
$$

:::

This theorem is named after the Italian mathematician [Guido Fubini (1879-1943)](https://en.wikipedia.org/wiki/Guido_Fubini) and the Italian mathematician [Leonida Tonelli (1885-1946)](https://en.wikipedia.org/wiki/Leonida_Tonelli).

:::{note}
We will not give a proof of {prf:ref}`Thm:Series:SummationIntegration`. However, it is good to realise that interchanging (the order of) summation and integration is not obvious.

For instance, consider the functions $f_n(x)=nx^n-(n+1)x^{n+1}$ for $n=1,2,3,\ldots$. Then we have

$$
\int_0^1f_n(x)\,dx=\int_0^1\left(nx^n-(n+1)x^{n+1}\right)\,dx=\Big[x^n-x^{n+1}\Big]_0^1=0.
$$

Hence, we have $\displaystyle\sum_{n=1}^{\infty}\int_0^1f_n(x)\,dx=0$. However, for each $x\in[0,1)$ we have

$$
\sum_{n=1}^{\infty}f_n(x)=\sum_{n=1}^{\infty}\left(nx^n-(n+1)x^{n+1}\right)=x,
$$

by its telescoping property. Then we have $\displaystyle\int_0^1\sum_{n=1}^{\infty}f_n(x)\,dx=\int_0^1x\,dx=\frac{1}{2}$.

So, $\displaystyle\int_0^1\sum_{n=1}^{\infty}f_n(x)\,dx\neq\sum_{n=1}^{\infty}\int_0^1f_n(x)\,dx$.

What went wrong?

On $[0,1]$ the functions $f_n(x)$ are positive for $0\leq x<\frac{n}{n+1}$ and negative for $\frac{n}{n+1}<x\leq1$. Hence, we have

$$
\begin{align*}
\int_0^1|f_n(x)|\,dx&=\int_0^{\frac{n}{n+1}}\left(nx^n-(n+1)x^{n+1}\right)\,dx\\
&{}\hspace{25mm}{}-\int_{\frac{n}{n+1}}^1\left(nx^n-(n+1)x^{n+1}\right)\,dx\\
&=\Big[x^n-x^{n+1}\Big]_0^{\frac{n}{n+1}}-\Big[x^n-x^{n+1}\Big]_{\frac{n}{n+1}}^1\\
&=\left(\frac{n}{n+1}\right)^n-\left(\frac{n}{n+1}\right)^{n+1}-0\\
&{}\hspace{25mm}{}-\left(0-\left(\frac{n}{n+1}\right)^n+\left(\frac{n}{n+1}\right)^{n+1}\right)\\
&=2\left(\left(\frac{n}{n+1}\right)^n-\left(\frac{n}{n+1}\right)^{n+1}\right)\\
&=2\left(\frac{n}{n+1}\right)^n\left(1-\frac{n}{n+1}\right)\\
&=2\left(\frac{n}{n+1}\right)^n\cdot\frac{1}{n+1}.
\end{align*}
$$

This implies that

$$
\sum_{n=1}^{\infty}\int_0^1|f_n(x)|\,dx=\sum_{n=1}^{\infty}\frac{2}{n+1}\left(\frac{n}{n+1}\right)^n.
$$

If we set $a_n=\dfrac{2}{n+1}\left(\dfrac{n}{n+1}\right)^n$ and compare with $b_n=\dfrac{1}{n}$, we find that

$$
\lim_{n\to\infty}\frac{a_n}{b_n}=\lim_{n\to\infty}\frac{2n}{n+1}\left(\frac{n}{n+1}\right)^n=\lim_{n\to\infty}2\left(\frac{n}{n+1}\right)^{n+1}=\frac{2}{e}.
$$

Since the harmonic series $\displaystyle\sum_{n=1}^{\infty}a_n$ diverges, the limit comparison test implies that the series $\displaystyle\sum_{n=1}^{\infty}a_n$ diverges too.
:::

In the integrals below, the {prf:ref}`Thm:Series:SummationIntegration` is satisfied.

Using integration by parts we find that

$$
\begin{align*}
\int_0^1x^n\ln(x)\,dx&=\frac{1}{n+1}x^{n+1}\ln(x)\eval{0}{1}-\frac{1}{n+1}\int_0^1x^{n+1}\cdot\frac{1}{x}\,dx\\
&=0-\frac{1}{n+1}\int_0^1x^n\,dx\\
&=-\frac{1}{(n+1)^2}x^{n+1}\eval{0}{1}\\
&=-\frac{1}{(n+1)^2},\quad n=0,1,2,\ldots
\end{align*}
$$

Now we use the series representation $\displaystyle\frac{1}{1-x}=\sum_{n=0}^{\infty}x^n$ for $|x|<1$ to find that

$$
\begin{align*}
\int_0^1\frac{\ln(x)}{1-x}\,dx&=\sum_{n=0}^{\infty}\int_0^1x^n\ln(x)\,dx\\
&=-\sum_{n=0}^{\infty}\frac{1}{(n+1)^2}\\
&=-\sum_{n=1}^{\infty}\frac{1}{n^2}\\
&=-\zeta(2)\\
&=-\frac{1}{6}\pi^2.
\end{align*}
$$

Furthermore, using integration by parts we find that

$$
\begin{align*}
\int_0^1x^n\left(\ln(x)\right)^2\,dx&=\frac{1}{n+1}x^{n+1}\left(\ln(x)\right)^2\eval{0}{1}-\frac{2}{n+1}\int_0^1x^{n+1}\ln(x)\cdot\frac{1}{x}\,dx\\
&=0-\frac{2}{n+1}\int_0^1x^n\ln(x)\,dx\\
&=\frac{2}{(n+1)^3},\quad n=0,1,2,\ldots
\end{align*}
$$

Again we use the series representation $\displaystyle\frac{1}{1-x}=\sum_{n=0}^{\infty}x^n$ for $|x|<1$ to find that

$$
\begin{align*}
\int_0^1\frac{\left(\ln(x)\right)^2}{1-x}\,dx&=\sum_{n=0}^{\infty}\int_0^1x^n\left(\ln(x)\right)^2\,dx\\
&=2\sum_{n=0}^{\infty}\frac{1}{(n+1)^3}\\
&=2\sum_{n=1}^{\infty}\frac{1}{n^3}\\
&=2\zeta(3).
\end{align*}
$$

Similarly, we have

$$
\begin{align*}
\int_0^1\frac{\ln(x)}{1+x}\,dx&=\sum_{n=0}^{\infty}(-1)^n\int_0^1x^n\ln(x)\,dx\\
&=-\sum_{n=0}^{\infty}\frac{(-1)^n}{(n+1)^2}\\
&=-\left(1-\frac{1}{2}\right)\zeta(2)\\
&=-\frac{1}{12}\pi^2
\end{align*}
$$

and

$$
\begin{align*}
\int_0^1\frac{\left(\ln(x)\right)^2}{1+x}\,dx&=\sum_{n=0}^{\infty}(-1)^n\int_0^1x^n\left(\ln(x)\right)^2\,dx\\
&=2\sum_{n=0}^{\infty}\frac{(-1)^n}{(n+1)^3}\\
&=2\left(1-\frac{1}{4}\right)\zeta(3)\\
&=\frac{3}{2}\zeta(3).
\end{align*}
$$

Using the Taylor series $\displaystyle\ln(1-x)=-\sum_{n=1}^{\infty}\frac{x^n}{n}$ for $|x|<1$ we find that

$$
\begin{align*}
\int_0^1\frac{\ln(1-x)}{x}\,dx&=-\sum_{n=1}^{\infty}\frac{1}{n}\int_0^1x^{n-1}\,dx\\
&=-\sum_{n=1}^{\infty}\frac{1}{n}\cdot\frac{1}{n}x^n\eval{0}{1}\\
&=-\sum_{n=1}^{\infty}\frac{1}{n^2}\\
&=-\zeta(2)\\
&=-\frac{1}{6}\pi^2
\end{align*}
$$

and

$$
\begin{align*}
\int_0^1\frac{\ln(x)\ln(1-x)}{x}\,dx&=-\sum_{n=1}^{\infty}\frac{1}{n}\int_0^1x^{n-1}\ln(x)\,dx\\
&=\sum_{n=1}^{\infty}\frac{1}{n}\cdot\frac{1}{n^2}\\
&=\sum_{n=1}^{\infty}\frac{1}{n^3}\\
&=\zeta(3).
\end{align*}
$$

Furthermore, we have

$$
\int_0^1\ln(x)\ln(1-x)\,dx=-\sum_{n=1}^{\infty}\frac{1}{n}\int_0^1x^n\ln(x)\,dx=\sum_{n=1}^{\infty}\frac{1}{n}\cdot\frac{1}{(n+1)^2}.
$$

Now we use the partial fraction decomposition

$$
\frac{1}{n}\cdot\frac{1}{(n+1)^2}=\frac{1}{n}-\frac{1}{n+1}-\frac{1}{(n+1)^2}
$$

to find that

$$
\int_0^1\ln(x)\ln(1-x)\,dx=\sum_{n=1}^{\infty}\left(\frac{1}{n}-\frac{1}{n+1}-\frac{1}{(n+1)^2}\right).
$$

Then we use the telescoping property of $\displaystyle\sum_{n=1}^{\infty}\left(\frac{1}{n}-\frac{1}{n+1}\right)$ to find that

$$
\begin{align*}
\int_0^1\ln(x)\ln(1-x)\,dx&=1-\sum_{n=1}^{\infty}\frac{1}{(n+1)^2}\\
&=2-\sum_{n=1}^{\infty}\frac{1}{n^2}\\
&=2-\zeta(2)\\
&=2-\frac{1}{6}\pi^2.
\end{align*}
$$

By symmetry (or a substitution) we also have $\displaystyle\int_0^1\frac{\ln(x)\ln(1-x)}{1-x}\,dx=\zeta(3)$ and therefore

$$
\begin{align*}
\int_0^1\frac{\ln(x)\ln(1-x)}{x(1-x)}\,dx&=\int_0^1\frac{\ln(x)\ln(1-x)}{x}\,dx+\int_0^1\frac{\ln(x)\ln(1-x)}{1-x}\,dx\\
&=2\zeta(3).
\end{align*}
$$

Similarly, using $\displaystyle\ln(1+x)=\sum_{n=0}^{\infty}\frac{(-1)^n}{n+1}x^{n+1}$ for $|x|<1$ we have

$$
\begin{align*}
\int_0^1\frac{\ln(1+x)}{x}\,dx&=\sum_{n=0}^{\infty}\int_0^1\frac{(-1)^n}{n+1}x^n\,dx\\
&=\sum_{n=0}^{\infty}\frac{(-1)^n}{(n+1)^2}\\
&=\left(1-\frac{1}{2}\right)\zeta(2)\\
&=\frac{1}{12}\pi^2
\end{align*}
$$

and

$$
\begin{align*}
\int_0^1\frac{\ln(x)\ln(1+x)}{x}\,dx&=\sum_{n=0}^{\infty}\frac{(-1)^n}{n+1}\int_0^1x^n\ln(x)\,dx\\
&=-\sum_{n=1}^{\infty}\frac{(-1)^n}{n+1}\cdot\frac{1}{(n+1)^2}\\
&=-\sum_{n=0}^{\infty}\frac{(-1)^n}{(n+1)^3}\\
&=-\left(1-\frac{1}{4}\right)\zeta(3)\\
&=-\frac{3}{4}\zeta(3).
\end{align*}
$$

Furthermore, we have

$$
\begin{align*}
\int_0^1\ln(x)\ln(1+x)\,dx&=\sum_{n=0}^{\infty}\frac{(-1)^n}{n+1}\int_0^1x^{n+1}\ln(x)\,dx\\
&=-\sum_{n=0}^{\infty}\frac{(-1)^n}{n+1}\cdot\frac{1}{(n+2)^2}.
\end{align*}
$$

Now we use the partial fraction decomposition

$$
\frac{1}{n+1}\cdot\frac{1}{(n+2)^2}=\frac{1}{n+2}-\frac{1}{n+1}+\frac{1}{(n+2)^2}
$$

to find that 

$$
\begin{align*}
\int_0^1\ln(x)\ln(1+x)\,dx&=\sum_{n=0}^{\infty}\left(\frac{(-1)^n}{n+2}-\frac{(-1)^n}{n+1}+\frac{(-1)^n}{(n+2)^2}\right)\\
&=1-2\sum_{n=0}^{\infty}\frac{(-1)^n}{n+1}+\sum_{n=0}^{\infty}\frac{(-1)^n}{(n+2)^2}\\
&=1-2\ln(2)+1-\sum_{n=0}^{\infty}\frac{(-1)^n}{(n+1)^2}\\
&=2-2\ln(2)-\left(1-\frac{1}{2}\right)\zeta(2)\\
&=2-2\ln(2)-\frac{1}{12}\pi^2.
\end{align*}
$$

## Grasple exercises

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/71c83987-a2c5-443b-b363-c6e8af5ab2f4?id=133886
:label: Grasple:133886
:dropdown:
:description: Evaluate $\displaystyle\int_0^1\frac{\ln(x)}{1-x}\,dx$, $\displaystyle\int_0^1\frac{\ln(x)}{1-x^2}\,dx$, $\displaystyle\int_1^{\infty}\frac{\ln(x)}{1-x^2}\,dx$ and $\displaystyle\int_0^{\infty}\frac{\ln(x)}{1-x^2}\,dx$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/62077fb3-5943-4524-b0e6-4df331031d5d?id=133897
:label: Grasple:133897
:dropdown:
:description: Evaluate the integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/577110e2-1406-4333-9e1d-9ae9bd0840ab?id=134331
:label: Grasple:134331
:dropdown:
:description: Evaluate $\displaystyle\sum_{n=0}^{\infty}\left(\frac{1}{\left(3n+1\right)^2}+\frac{1}{\left(3n+2\right)^2}\right)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/82d17a01-e7c9-40fa-b365-e5683da56add?id=134334
:label: Grasple:134334
:dropdown:
:description: Evaluate $\displaystyle\sum_{n=0}^{\infty}\left(\frac{1}{\left(3n+1\right)^4}+\frac{1}{\left(3n+2\right)^4}\right)$.

::::
