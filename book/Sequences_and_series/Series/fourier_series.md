(Sec:Series:Fourier)=

# Fourier series

## Introduction

We have seen that Taylor polynomials, the partial sums of Taylor series, can be used to approximate a function $f(x)$ near a point $x=a$ as closely as is needed by taking the order large enough, provided we stay within the interval of convergence.

If the function $f$ is however periodic, then approximating $f$ by (Taylor) polynomials might not be the best approach, since the Taylor polynomials are not periodic. Examples where periodic functions appear are abundant in physics and engineering, for instance in the description of waves, signal processes or heat flows. In these cases it is useful to express such functions in standard periodic functions.

We first focus on an important property of trigonometric functions, the orthogonality, and then we use this property to express periodic functions in so-called *Fourier series*.

## Orthogonality of trigonometric functions

We repeat the definition of periodic functions from {numref}`Subsec:PropertiesFunctionsPeriodic`: 

:::{fetch} {prf:ref}`Def:PropertiesFunctions:Periodic`
:::

Now consider the functions $\displaystyle\cos\left(\frac{n\pi x}{L}\right)$ and $\displaystyle\sin\left(\frac{n\pi x}{L}\right)$ with $n$ a positive integer. These functions are all periodic with period $2L$. Their fundamental period is $\dfrac{2L}{n}$. Moreover, they satisfy a remarkable property (compare with {numref}`Grasple:134494`):

::::::{prf:theorem} Orthogonality of trigonometric functions
:label: Thm:Series:Orthogonality

For $m,n\in\{1,2,3,\ldots\}$ we have

$$
\int_{-L}^L\cos\left(\frac{m\pi x}{L}\right)\cos\left(\frac{n\pi x}{L}\right)\,dx=\left\{\begin{array}{ll}0,&m\neq n\\L,&m=n,\end{array}\right.
$$

$$
\int_{-L}^L\sin\left(\frac{m\pi x}{L}\right)\sin\left(\frac{n\pi x}{L}\right)\,dx=\left\{\begin{array}{ll}0,&m\neq n\\L,&m=n\end{array}\right.
$$

and

$$
\int_{-L}^L\cos\left(\frac{m\pi x}{L}\right)\sin\left(\frac{n\pi x}{L}\right)\,dx=0.
$$

::::::

:::{admonition} Proof of {prf:ref}`Thm:Series:Orthogonality`
:class: tudproof, dropdown, full-width-dropdown

Using the product formula $\cos(a)\cos(b)=\frac{1}{2}\left(\cos(a-b)+\cos(a+b)\right)$ (see {prf:ref}`Thm:Trigonometry:ProductFormulas`) we obtain for $m\neq n$

$$
\begin{align*}
&\int_{-L}^L\cos\left(\frac{m\pi x}{L}\right)\cos\left(\frac{n\pi x}{L}\right)\,dx\\
&=\frac{1}{2}\int_{-L}^L\cos\left(\frac{(m-n)\pi x}{L}\right)\,dx+\frac{1}{2}\int_{-L}^L\cos\left(\frac{(m+n)\pi x}{L}\right)\,dx\\
&=\frac{1}{2}\left[\frac{L}{(m-n)\pi}\sin\left(\frac{(m-n)\pi x}{L}\right)+\frac{L}{(m+n)\pi}\sin\left(\frac{(m+n)\pi x}{L}\right)\right]_{-L}^L\\
&=0,
\end{align*}
$$

and for $m=n$ we use $\cos(2a)=2\cos^2(a)-1$ to find that

$$
\begin{align*}
\int_{-L}^L\left\{\cos\left(\frac{n\pi x}{L}\right)\right\}^2\,dx&=\frac{1}{2}\int_{-L}^L\left\{1+\cos\left(\frac{2n\pi x}{L}\right)\right\}\,dx\\
&=\frac{1}{2}\left[x+\frac{L}{2n\pi}\sin\left(\frac{2n\pi x}{L}\right)\right]_{-L}^L \\
&=L.
\end{align*}
$$

Using the product formula $\sin(a)\sin(b)=\frac{1}{2}\left(\cos(a-b)-\cos(a+b)\right)$ (see  {prf:ref}`Thm:Trigonometry:ProductFormulas`) we obtain for $m\neq n$

$$
\begin{align*}
&\int_{-L}^L\sin\left(\frac{m\pi x}{L}\right)\sin\left(\frac{n\pi x}{L}\right)\,dx\\
&=\frac{1}{2}\int_{-L}^L\cos\left(\frac{(m-n)\pi x}{L}\right)\,dx-\frac{1}{2}\int_{-L}^L\cos\left(\frac{(m+n)\pi x}{L}\right)\,dx\\
&=\frac{1}{2}\left[\frac{L}{(m-n)\pi}\sin\left(\frac{(m-n)\pi x}{L}\right)-\frac{L}{(m+n)\pi}\sin\left(\frac{(m+n)\pi x}{L}\right)\right]_{-L}^L\\
&=0,
\end{align*}
$$

and for $m=n$ we use $\cos(2a)=1-2\sin^2(a)$ to find that

$$
\begin{align*}
\int_{-L}^L\left\{\sin\left(\frac{n\pi x}{L}\right)\right\}^2\,dx&=\frac{1}{2}\int_{-L}^L\left\{1-\cos\left(\frac{2n\pi x}{L}\right)\right\}\,dx\\
&=\frac{1}{2}\left[x-\frac{L}{2n\pi}\sin\left(\frac{2n\pi x}{L}\right)\right]_{-L}^L \\
&=L.
\end{align*}
$$

Finally, we use the product formula $\cos(a)\sin(b)=\frac{1}{2}\left(\sin(a+b)-\sin(a-b)\right)$ (see  {prf:ref}`Thm:Trigonometry:ProductFormulas`) to obtain for $m\neq n$

$$
\begin{align*}
&\int_{-L}^L\cos\left(\frac{m\pi x}{L}\right)\sin\left(\frac{n\pi x}{L}\right)\,dx\\
&=\frac{1}{2}\int_{-L}^L\sin\left(\frac{(m+n)\pi x}{L}\right)\,dx-\frac{1}{2}\int_{-L}^L\sin\left(\frac{(m-n)\pi x}{L}\right)\,dx\\
&=\frac{1}{2}\left[-\frac{L}{(m+n)\pi}\cos\left(\frac{(m+n)\pi x}{L}\right)+\frac{L}{(m-n)\pi}\cos\left(\frac{(m-n)\pi x}{L}\right)\right]_{-L}^L\\
&=0,
\end{align*}
$$

and for $m=n$ we use $\sin(2a)=2\sin(a)\cos(a)$ to find that

$$
\int_{-L}^L\cos\left(\frac{n\pi x}{L}\right)\sin\left(\frac{n\pi x}{L}\right)\,dx=\frac{1}{2}\int_{-L}^L\sin\left(\frac{2n\pi x}{L}\right)\,dx=0.
$$

:::

The property that the integrals of the products of these trigonometric functions are zero when $m\neq n$ and are positive when $m=n$ is called the **orthogonality** of these trigonometric functions. This is a very important property, which allows us to express periodic functions in terms of these trigonometric functions.

So, how can we use this orthogonality of the sine and cosine functions of {prf:ref}`Thm:Series:Orthogonality` to express periodic functions in terms of these trigonometric functions? And which of these sine and cosine functions functions do we need?

The answers to these questions will be given in the next subsection.

## Definition of Fourier series

We start by giving a formal definition of Fourier series:

::::::{prf:definition} Fourier series
:label: Def:Series:FourierSeries

A series of the form

:::{math}
:label: Eq:Series:Fourier

\frac{a_0}{2}+\sum_{n=1}^{\infty}\left(a_n\cos\left(\frac{n\pi x}{L}\right)+b_n\sin\left(\frac{n\pi x}{L}\right)\right)

:::

with $L>0$ is called a **Fourier series**.

The partial sum of a Fourier series, given by

$$
\frac{a_0}{2}+\sum_{n=1}^{N}\left(a_n\cos\left(\frac{n\pi x}{L}\right)+b_n\sin\left(\frac{n\pi x}{L}\right)\right),
$$

is called a **truncated Fourier series**.
::::::

Fourier series are named after the French mathematician [Jean-Baptiste Joseph Fourier (1768-1830)](https://en.wikipedia.org/wiki/Joseph_Fourier), who introduced this type of series in his work on the theory of heat flow.

Let us assume that a series of the form Equation {eq}`Eq:Series:Fourier` converges for all $x\in[-L,L]$ and that its sum is $f(x)$. Then we may write

$$
f(x)=\frac{a_0}{2}+\sum_{n=1}^{\infty}\left(a_n\cos\left(\frac{n\pi x}{L}\right)+b_n\sin\left(\frac{n\pi x}{L}\right)\right).
$$

:::{note}
We also assume that the series can be integrated term by term. This is not a trivial assumption. However, just as for power series (see {prf:ref}`Thm:Series:DifferentiationIntegration`) a Fourier series can be integrated term by term. We will not prove this.
:::

Then integration gives

$$
\begin{align*}
\int_{-L}^Lf(x)\,dx&=\frac{a_0}{2}\int_{-L}^L\,dx\\
&{}\quad\quad{}+\sum_{n=1}^{\infty}\left(a_n\int_{-L}^L\cos\left(\frac{n\pi x}{L}\right)\,dx+b_n\int_{-L}^L\sin\left(\frac{n\pi x}{L}\right)\,dx\right).
\end{align*}
$$

Note that $\displaystyle\int_{-L}^L\,dx=2L$, $\displaystyle\int_{-L}^L\cos\left(\frac{n\pi x}{L}\right)\,dx=0$ and $\displaystyle\int_{-L}^L\sin\left(\frac{n\pi x}{L}\right)\,dx=0$. Hence we have

$$
\int_{-L}^Lf(x)\,dx=a_0L\quad\Longleftrightarrow\quad a_0=\frac{1}{L}\int_{-L}^Lf(x)\,dx.
$$

If we multiply by $\displaystyle\cos\left(\frac{m\pi x}{L}\right)$ and then integrate, we obtain

$$
\begin{align*}
\int_{-L}^Lf(x)\cos\left(\frac{m\pi x}{L}\right)\,dx&=\frac{a_0}{2}\int_{-L}^L\cos\left(\frac{m\pi x}{L}\right)\,dx\\
&{}\quad\quad{}+\sum_{n=1}^{\infty}a_n\int_{-L}^L\cos\left(\frac{m\pi x}{L}\right)\cos\left(\frac{n\pi x}{L}\right)\,dx\\
&{}\quad\quad{}+\sum_{n=1}^{\infty}b_n\int_{-L}^L\cos\left(\frac{m\pi x}{L}\right)\sin\left(\frac{n\pi x}{L}\right)\,dx.
\end{align*}
$$

Then {prf:ref}`Thm:Series:Orthogonality` implies that for $m=1,2,3,\ldots$

$$
\int_{-L}^Lf(x)\cos\left(\frac{m\pi x}{L}\right)\,dx=a_mL\quad\Longleftrightarrow\quad a_m=\frac{1}{L}\int_{-L}^Lf(x)\cos\left(\frac{m\pi x}{L}\right)\,dx.
$$

If we multiply by $\displaystyle\sin\left(\frac{m\pi x}{L}\right)$ and then integrate, we obtain

$$
\begin{align*}
\int_{-L}^Lf(x)\sin\left(\frac{m\pi x}{L}\right)\,dx&=\frac{a_0}{2}\int_{-L}^L\sin\left(\frac{m\pi x}{L}\right)\,dx\\
&{}\quad\quad{}+\sum_{n=1}^{\infty}a_n\int_{-L}^L\sin\left(\frac{m\pi x}{L}\right)\cos\left(\frac{n\pi x}{L}\right)\,dx\\
&{}\quad\quad{}+\sum_{n=1}^{\infty}b_n\int_{-L}^L\sin\left(\frac{m\pi x}{L}\right)\sin\left(\frac{n\pi x}{L}\right)\,dx.
\end{align*}
$$

Then {prf:ref}`Thm:Series:Orthogonality` implies that for $m=1,2,3,\ldots$

$$
\int_{-L}^Lf(x)\sin\left(\frac{m\pi x}{L}\right)\,dx=b_mL\quad\Longleftrightarrow\quad b_m=\frac{1}{L}\int_{-L}^Lf(x)\sin\left(\frac{m\pi x}{L}\right)\,dx.
$$

These results are summarised in the following theorem.

::::::{prf:definition}
:label: Def:Series:FourierFormula

If $f$ is a piecewise-continuous function on an interval $[-L,L)$ and $f$ is defined outside that interval so that it is periodic with period $2L$, then the **Fourier series** of $f$ is defined by

$$
\frac{a_0}{2}+\sum_{n=1}^{\infty}\left(a_n\cos\left(\frac{n\pi x}{L}\right)+b_n\sin\left(\frac{n\pi x}{L}\right)\right),
$$

where 

$$
a_0=\frac{1}{L}\int_{-L}^Lf(x)\,dx,
$$

and for $n=1,2,3,\ldots$ 

$$
\begin{align*}
a_n &= \frac{1}{L}\int_{-L}^Lf(x)\cos\left(\frac{n\pi x}{L}\right)\,dx, \\
b_n &= \frac{1}{L}\int_{-L}^Lf(x)\sin\left(\frac{n\pi x}{L}\right)\,dx.
\end{align*}
$$

The formulas for $a_n$, $n=0,1,2,3,\ldots$ and $b_n$, $n=1,2,3,\ldots$ are called the **Euler-Fourier formulas**, named after the Swiss mathematician [Leonhard Euler (1707-1783)](https://en.wikipedia.org/wiki/Leonhard_Euler) and the French mathematician [Jean-Baptiste Joseph Fourier (1768-1830)](https://en.wikipedia.org/wiki/Joseph_Fourier).
::::::

Let us consider an example.

::::{prf:example}
:label: Ex:Series:FourierExample1

Consider the function $f$ defined by

:::{math}
:label: Eq:Series:FourierExample1

f(x) = \begin{cases}
0, & -2 \leq x < 0, \\
x, & 0 \leq x < 2,
\end{cases}\quad\text{and}\quad f(x+4)=f(x).

:::

You can see the graph of this function in {numref}`Fig:Series:FourierExample1`. We have also shown the graph of the derivative of this function.

:::{applet}
:url: calculus/fourier_series/ramp_wave
:name: Fig:Series:FourierExample1
:class: dark-light

The graph of the function $f$ and it's derivative $f'$ from Equation {eq}`Eq:Series:FourierExample1`.
:::

The function $f$ is piecewise continuous on $[-2,2]$ and periodic with period $4$. The derivative of $f$ is piecewise continuous on $(-2,2)$, has only one discontinuity at $x=0$ and is periodic with period $4$. 
::::

The following theorem states that both $f$ and $f'$ being piecewise continuous is sufficient for the convergence of the Fourier series to $f$. 

::::::{prf:theorem} Convergence
:label: Thm:Series:FourierConvergence

If $f$ and $f'$ are piecewise-continuous functions on an interval $[-L,L)$ and $f$ is defined outside that interval so that it is periodic with period $2L$, then the Fourier series given in {prf:ref}`Def:Series:FourierFormula` converges at all points $x$ to

$$
\frac{f(x^-)+f(x^+)}{2},
$$ 

where $f(x^-)=\lim\limits_{t\to x^{-}}f(t)$ and $f(x^+)=\lim\limits_{t\to x^{+}}f(t)$, provided that both limits exist.

At points $x$ where $f$ is continuous, we have $\lim\limits_{t\to x^{-}}f(t)=f(x)=\lim\limits_{t\to x^{+}}f(t)$, and therefore $\displaystyle\frac{f(x^-)+f(x^+)}{2}=f(x)$.
::::::

We omit a proof of this theorem, as this is beyond the scope of this book. 

:::{prf:remark}
We emphasise that the conditions in this theorem are only *sufficient* for the convergence of a Fourier series. They are by no means *necessary*. There are even more general conditions that guarantee convergence of a Fourier series. However, for this book the conditions of {prf:ref}`Thm:Series:FourierConvergence` work fine.
:::

Let us consider some examples

::::{prf:example}
:label: Ex:Series:FourierExample2

We revisit the function $f$ from {prf:ref}`Ex:Series:FourierExample1`, which was defined by

$$
f(x) = \begin{cases}
0, & -2 \leq x < 0, \\
x, & 0 \leq x < 2, \\
\end{cases}\quad\text{and}\quad f(x+4)=f(x).
$$

We start by calculating the Fourier coefficients of $f$. Using $L=2$, we have

$$
\begin{align*}
a_0 &= \frac{1}{2}\int_{-2}^2f(x)\,dx \\
&= \frac{1}{2}\int_{-2}^0 0 \, dx + \frac{1}{2}\int_0^2 x \, dx \\
&= \frac{1}{2}\cdot2 \\
&= 1, \\[2.5mm]
a_n &= \frac{1}{2}\int_{-2}^2f(x)\cos\left(\frac{n\pi x}{2}\right)\,dx \\
&= \frac{1}{2}\int_0^2 x\cos\left(\frac{n\pi x}{2}\right)\,dx \\
&= \frac{2}{n^2\pi^2}\left(n\pi\sin(n\pi)+\cos(n\pi)-1\right) \\
&= \frac{2}{n^2\pi^2}\left(0+(-1)^n-1\right) \\
&= \begin{cases}
0, & \text{if } n \text{ is even}, \\
\frac{-4}{n^2\pi^2}, & \text{if } n \text{ is odd},
\end{cases} \\[2.5mm]
b_n &= \frac{1}{2}\int_{-2}^2f(x)\sin\left(\frac{n\pi x}{2}\right)\,dx \\
&= \frac{1}{2}\int_0^2 x\sin\left(\frac{n\pi x}{2}\right)\,dx \\
&= \frac{2}{n^2\pi^2}\left(\sin(n\pi)-n\pi\cos(n\pi)\right) \\
&= \frac{2}{n^2\pi^2}\left(0-n\pi(-1)^n\right) \\
&= \frac{2(-1)^{n+1}}{n\pi}.
\end{align*}
$$

The entire Fourier series of $f$ is therefore given by

$$
\begin{align*}
&\frac{1}{2} + \sum_{k=1}^{\infty}\frac{-4}{(2k-1)^2\pi^2}\cos\left(\frac{(2k-1)\pi x}{2}\right)\\
&{}\quad{}+\sum_{n=1}^{\infty}\frac{2(-1)^{n+1}}{n\pi}\sin\left(\frac{n\pi x}{2}\right).
\end{align*}
$$

Because $f$ is continuous at all points $x$ except for points of the form $x=2+4k$ for any integer $k$, {prf:ref}`Thm:Series:FourierConvergence` gives that the Fourier series equals $f(x)$ for all points $x$ except for points of the form $x=2+4k$ for any integer $k$. At these points we have

$$
\frac{f(x^-)+f(x^+)}{2} = \frac{0+2}{2} = 1.
$$

This means that the Fourier series of $f$ converges to $f$ at all points except for points of the form $x=2+4k$ for any integer $k$, where it converges to $1$, the average of $0$ and $2$.

Similar to how we plotted Taylor polynomials to approximate a Taylor series, this result can also be visualised by plotting the truncated Fourier series of $f$ together with the function $f$ itself, which gives us an approximation, which we used in {numref}`Fig:Series:FourierExample2`. You can decrease or increase the number of terms in the truncated Fourier series to see how the approximation changes by changing the value of $N$.

:::{applet}
:url: calculus/fourier_series/ramp_wave_and_truncated_Fourier_series
:name: Fig:Series:FourierExample2
:class: dark-light

The graph of the function $f$ from {prf:ref}`Ex:Series:FourierExample1` together with the truncated Fourier series of $f$ with $N=5$ (initially).
:::

Note that for larger $N$ the truncated Fourier series of $f$ converges to $f$ at all points except for points of the form $x=2+4k$ for any integer $k$, where it converges to $1$, the average of $0$ and $2$. In particular, near these points you can see that the truncated Fourier series of $f$ oscillates around the value of $f$ with increasing amplitude.

::::

::::::{prf:remark} Gibbs phenomenon
:label: Rmk:Series:Gibbs

The phenomenon that the truncated Fourier series of a function with a jump discontinuity oscillates around the value of the function near the point of discontinuity producing an overshoot and undershoot of the jump height is called the **Gibbs phenomenon**.

It turns out that this overshoot and undershoot of roughly $9\%$ never disappears as more terms are added.

This _Gibbs phenomenon_ is named after the American scientist [Josiah Willard Gibbs (1839-1903)](https://en.wikipedia.org/wiki/Josiah_Willard_Gibbs).

::::::

If a Fourier series converges to a function for all $x$, then we have the following important identity, which is a consequence of the orthogonality of the sine and cosine functions.

::::::{prf:theorem} Parseval's identity
:label: Thm:Series:Parseval

For a Fourier series of a *square-integrable*[^square-integrable] function $f$ as in {prf:ref}`Def:Series:FourierFormula` we also have

[^square-integrable]: This means that the integral $\displaystyle\int_{-L}^L\left\{f(x)\right\}^2\,dx$ exists.

$$
\frac{1}{L}\int_{-L}^L\left\{f(x)\right\}^2\,dx=\frac{a_0^2}{2}+\sum_{n=1}^{\infty}\left(a_n^2+b_n^2\right).
$$

This is called **Parseval's identity**, named after the French mathematician [Marc-Antoine Parseval (1755-1836)](https://en.wikipedia.org/wiki/Marc-Antoine_Parseval).
::::::

:::{admonition} Proof of {prf:ref}`Thm:Series:Parseval`
:class: tudproof, dropdown

We write

$$
f(x)=\displaystyle\frac{a_0}{2}+\sum_{n=1}^{\infty}\left(a_n\cos\left(\frac{n\pi x}{L}\right)+b_n\sin\left(\frac{n\pi x}{L}\right)\right),
$$

which is true for all $x$ in $(-L,L)$ where $f$ is continuous. At points where $f$ is discontinuous the left-hand side should be replaced by $\dfrac{f(x^-)+f(x^+)}{2}$. However, this does not effect the integrals below.

Multiplication of this expression by $\dfrac{f(x)}{L}$ and integration over $(-L,L)$ then gives

$$
\begin{align*}
\frac{1}{L}\int_{-L}^L\left\{f(x)\right\}^2\,dx&=\frac{a_0}{2}\cdot\frac{1}{L}\int_{-L}^Lf(x)\,dx\\
&{}\quad\quad{}+\sum_{n=1}^{\infty}a_n\cdot\frac{1}{L}\int_{-L}^Lf(x)\cos\left(\frac{n\pi x}{L}\right)\,dx\\
&{}\quad\quad{}+\sum_{n=1}^{\infty}b_n\cdot\frac{1}{L}\int_{-L}^Lf(x)\sin\left(\frac{n\pi x}{L}\right)\,dx\\
&=\frac{a_0^2}{2}+\sum_{n=1}^{\infty}\left(a_n^2+b_n^2\right).
\end{align*}
$$

:::

Let us do one more example that touches all subjects we explored in this section, including the Fourier series, the convergence of Fourier series, the Gibbs phenomenon and Parseval's identity.

::::::{prf:example}
:label: Ex:Series:FourierExample3

Consider the function $f$ defined as

$$
f(x)=\begin{cases}
0, & -\pi \leq x < 0, \\
1, & 0 \leq x < \pi, \\
\end{cases}\quad\text{and}\quad f(x+2\pi)=f(x).
$$

This function is an example of a *square wave*, which is a function that jumps between two values, in this case $0$ and $1$.

Then $L=\pi$ and

$$
a_0=\displaystyle\frac{1}{\pi}\int_{-\pi}^{\pi}f(x)\,dx=\frac{1}{\pi}\int_0^{\pi}dx=1.
$$

Furthermore, we have for $n=1,2,3,\ldots$

$$
\begin{align*}
a_n&=\frac{1}{\pi}\int_{-\pi}^{\pi}f(x)\cos(nx)\,dx\\
&=\frac{1}{\pi}\int_0^{\pi}\cos(nx)\,dx\\
&=\frac{1}{n\pi}\sin(nx)\Big|_0^{\pi}\\
&=0
\end{align*}
$$

and

$$
\begin{align*}
b_n&=\frac{1}{\pi}\int_{-\pi}^{\pi}f(x)\sin(nx)\,dx\\
&=\frac{1}{\pi}\int_0^{\pi}\sin(nx)\,dx\\
&=-\frac{1}{n\pi}\cos(nx)\Big|_0^{\pi}\\
&=\frac{1-\cos(n\pi)}{n\pi}\\
&=\frac{1-(-1)^n}{n\pi}.
\end{align*}
$$

Note that $b_{2k}=0$ and $b_{2k-1}=\displaystyle\frac{2}{(2k-1)\pi}$ for $k=1,2,3,\ldots$. Then we have that the Fourier series of $f$ is given by

$$
\frac{1}{2}+\sum_{n=1}^{\infty}\frac{1-(-1)^n}{n\pi}\sin(nx)=\frac{1}{2}+\frac{2}{\pi}\sum_{k=1}^{\infty}\frac{\sin\left((2k-1)x\right)}{2k-1}.
$$

A plot of the truncated Fourier series with $N=5$ can be found in {numref}`Fig:Series:SquareWaveFourier`. Change the value of $N$ by dragging the slider. 

:::{applet}
:url: calculus/fourier_series/square_wave_and_truncated_Fourier_series
:name: Fig:Series:SquareWaveFourier
:class: dark-light

A square wave together with the corresponding truncated Fourier series with $N=5$ (initially).
:::

Notice that around the jump points the _Gibbs phenomenon_ is visible.

At $x=\frac{1}{2}\pi$ the function $f$ is continuous, so the Fourier series converges to $f(x)$, which implies:

$$
\begin{align*}
1=\frac{1}{2}+\frac{2}{\pi}\sum_{k=1}^{\infty}\frac{\sin(k-\frac{1}{2})\pi}{2k-1}&\quad\Longleftrightarrow\quad
\frac{1}{2}=\frac{2}{\pi}\sum_{k=1}^{\infty}\frac{(-1)^{k-1}}{2k-1}\\
&\quad\Longleftrightarrow\quad
\sum_{k=1}^{\infty}\frac{(-1)^{k-1}}{2k-1}=\frac{1}{4}\pi,
\end{align*}
$$

a result previously obtained using the Taylor series for $\arctan(x)$.

Using {prf:ref}`Parseval's identity <Thm:Series:Parseval>` we also find that

$$
\begin{align*}
&\frac{1}{2}+\frac{4}{\pi^2}\sum_{k=1}^{\infty}\frac{1}{(2k-1)^2}=\frac{1}{\pi}\int_{-\pi}^{\pi}\{f(x)\}^2\,dx=\frac{1}{\pi}\int_0^{\pi}dx=1\\
&{}\quad\Longrightarrow\quad\sum_{k=1}^{\infty}\frac{1}{(2k-1)^2}=\frac{1}{8}\pi^2,
\end{align*}
$$
 
a result that we will revisit in the next section, when the *Riemann zeta function* is considered. 
::::::

## Fourier cosine and sine series

In the last example we have seen that the cosine part of the Fourier series of the square wave disappeared. This can be explained by the behaviour of odd and even functions.

The definition of _odd_ and _even_ was given as:

:::{fetch} {prf:ref}`Def:PropertiesFunctions:EvenOdd`
:::

Moreover, we have the following rules of calculation:

* If $g$ is even and $h$ is even, then $g\cdot h$ is even;

* If $g$ is even and $h$ is odd, then $g\cdot h$ is odd;

* If $g$ is odd and $h$ is odd, then $g\cdot h$ is even.

In {numref}`Sec:Integration:Substitution` we have seen:

:::{fetch} {prf:ref}`Thm:Integration:OddEven`
:::

Note that this also holds when $f$ is piecewise continuous.

Hence, we have, if $f$ is *even* on $(-L,L)$, that

$$
\frac{1}{L}\int_{-L}^Lf(x)\sin\left(\frac{n\pi x}{L}\right)\,dx=0
$$

and

$$
\frac{1}{L}\int_{-L}^Lf(x)\cos\left(\frac{n\pi x}{L}\right)\,dx=\frac{2}{L}\int_0^Lf(x)\cos\left(\frac{n\pi x}{L}\right)\,dx.
$$

And, if $f$ is *odd* on $(-L,L)$, then we have

$$
\frac{1}{L}\int_{-L}^Lf(x)\cos\left(\frac{n\pi x}{L}\right)\,dx=0
$$

and

$$
\frac{1}{L}\int_{-L}^Lf(x)\sin\left(\frac{n\pi x}{L}\right)\,dx=\frac{2}{L}\int_0^Lf(x)\sin\left(\frac{n\pi x}{L}\right)\,dx.
$$


This shows that if $f$ is periodic with period $2L$ and even on $(-L,L)$, in the Fourier series of $f$ the sine part disappears, and if $f$ is periodic with period $2L$ and odd on $(-L,L)$, in the Fourier series of $f$ the cosine part, including the constant, disappears. This gives us the following two special cases of Fourier series, which are called **Fourier cosine series** and **Fourier sine series**.

::::::{prf:theorem} Fourier cosine series
:label: Thm:Series:FourierCosineSeries

If $f$ is an *even* function on $(-L,L)$ and periodic with period $2L$, then the Fourier series of $f$ is given by

$$
\frac{a_0}{2}+\sum_{n=1}^{\infty}a_n\cos\left(\frac{n\pi x}{L}\right)
$$

with $a_0=\displaystyle\frac{2}{L}\int_0^Lf(x)\,dx$ and $a_n=\displaystyle\frac{2}{L}\int_0^Lf(x)\cos\left(\frac{n\pi x}{L}\right)\,dx$ for $n=1,2,3,\ldots$.
::::::

::::::{prf:theorem} Fourier sine series
:label: Thm:Series:FourierSineSeries

If $f$ is an *odd* function on $(-L,L)$ and periodic with period $2L$, then the Fourier series of $f$ is given by

$$
\sum_{n=1}^{\infty}b_n\sin\left(\frac{n\pi x}{L}\right)
$$

with $b_n=\displaystyle\frac{2}{L}\int_0^Lf(x)\sin\left(\frac{n\pi x}{L}\right)\,dx$ for $n=1,2,3,\ldots$.
::::::

Let us investigate some other functions and their Fourier series.

::::::{prf:example}
:label: Ex:Series:FourierExample4

Consider the function $f$ defined by $f(x)=2x$ for $-1\leq x<1$ and $f(x+2)=f(x)$.

Then $L=1$ and $f$ is odd on $(-1,1)$. This means that the Fourier series of $f$ is a Fourier sine series, and we only have to calculate the Fourier sine coefficients $b_n$ for $n=1,2,3,\ldots$:

$$
\begin{align*}
b_n&=\frac{2}{1}\int_0^1f(x)\sin(n\pi x)\,dx\\
&=\int_0^14x\sin(n\pi x)\,dx\\
&=-\frac{4x\cos(n\pi x)}{n\pi}\Big|_0^1+\frac{4}{n\pi}\int_0^1\cos(n\pi x)\,dx\\
&=-\frac{4\cos(n\pi)}{n\pi}\\
&=\frac{4(-1)^{n+1}}{n\pi}.
\end{align*}
$$

Hence the Fourier series of $f$ is given by

:::{math}
:label: Eq:Series:SawToothFourier

\frac{4}{\pi}\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n}\sin(n\pi x).
:::

In {numref}`Fig:Series:SawToothFourier` you can see a plot of the truncated Fourier series together with the function $f$ itself. You can change the value of $N$ to see how the approximation changes.

The function $f$ is an example of a *sawtooth wave*, which is a function that changes linearly and then jumps down or up.

:::{applet}
:url: calculus/fourier_series/sawtooth_wave_and_truncated_Fourier_series
:name: Fig:Series:SawToothFourier
:class: dark-light

A sawtooth wave together with the corresponding truncated Fourier series with $N=5$ (initially).
:::

Around the jump points the Gibbs phenomenon is visible.

For $x=\frac{1}{2}$ the {prf:ref}`Fourier's convergence theorem <Thm:Series:FourierConvergence>` implies:

$$
\begin{align*}
&1=\frac{4}{\pi}\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n}\sin\left(\frac{n\pi}{2}\right)=\frac{4}{\pi}\sum_{k=1}^{\infty}\frac{(-1)^{k-1}}{2k-1}\\
&{}\quad\Longrightarrow\quad\sum_{k=1}^{\infty}\frac{(-1)^{k-1}}{2k-1}=\frac{1}{4}\pi.
\end{align*}
$$

Using {prf:ref}`Parseval's identity <Thm:Series:Parseval>` we have:

$$
\begin{align*}
&\frac{16}{\pi^2}\sum_{n=1}^{\infty}\frac{1}{n^2}=\frac{1}{1}\int_{-1}^1\{f(x)\}^2\,dx=\int_{-1}^14x^2\,dx=\frac{4}{3}x^3\Big|_{-1}^1=\frac{8}{3}\\
&{}\quad\Longrightarrow\quad\sum_{n=1}^{\infty}\frac{1}{n^2}=\frac{1}{6}\pi^2.
\end{align*}
$$
::::::

::::::{prf:example}
:label: Ex:Series:FourierExample5

Consider the function $f$ defined by $f(x)=1-x^2$ for $-1\leq x<1$ and $f(x+2)=f(x)$.

Then $f$ is even on $(-1,1)$ and periodic with period $2$, so $L=1$. Using {prf:ref}`Thm:Series:FourierCosineSeries` we have that the Fourier series of $f$ is a Fourier cosine series, so we only calculate the Fourier cosine coefficients $a_n$ for $n=0,1,2,3,\ldots$ and find

$$
a_0=\frac{2}{1}\int_0^1f(x)\,dx
=2\int_0^1(1-x^2)\,dx=\left[2x-\frac{2}{3}x^3\right]_0^1=\frac{4}{3}
$$

and

$$
\begin{align*}
a_n&=\frac{2}{1}\int_0^1f(x)\cos(n\pi x)\,dx\\
&=2\int_0^1(1-x^2)\cos(n\pi x)\,dx\\
&=\frac{2(1-x^2)\sin(n\pi x)}{n\pi}\Big|_0^1+\frac{2}{n\pi}\int_0^12x\sin(n\pi x)\,dx\\
&=-\frac{4}{n^2\pi^2}\int_0^1x\sin(n\pi x)\,dx\\
&=-\frac{4x\cos(n\pi x)}{n^2\pi^2}\Big|_0^1+\frac{4}{n^2\pi^2}\int_0^1\cos(n\pi x)\,dx\\
&=-\frac{4\cos(n\pi)}{n^2\pi^2}+0\\
&=\frac{4(-1)^{n-1}}{n^2\pi^2},\quad n=1,2,3,\ldots
\end{align*}
$$

This means that the Fourier series of $f$ is given by

$$
\frac{2}{3}+\frac{4}{\pi^2}\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n^2}\cos(n\pi x).
$$

The function $f$ is an example of a *full-wave rectified wave*, which is a function that looks like the absolute value of a wave. Even better, because the function $f$ is continuous on $\mathbb{R}$, the Gibbs phenomenon should not occur here and we can state that 

$$
f(x)=\frac{2}{3}+\frac{4}{\pi^2}\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n^2}\cos(n\pi x)\;\text{for all}\;x\in\mathbb{R}.
$$

As you can see in {numref}`Fig:Series:RectifiedCosineFourier`, where we have plotted the truncated Fourier series of $f$ together with the function $f$ itself, the function $f$ is continuous and the Gibbs phenomenon does not occur when increasing $N$ in the figure.

:::{applet}
:url: calculus/fourier_series/full-wave_rectified_wave_and_truncated_Fourier_series
:name: Fig:Series:RectifiedCosineFourier
:class: dark-light

A full-wave rectified wave together with the truncated Fourier series with $N=1$ (initially).
:::

For $x=0$ {prf:ref}`Fourier's convergence theorem <Thm:Series:FourierConvergence>` implies:

$$
1=\frac{2}{3}+\frac{4}{\pi^2}\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n^2}\quad\Longrightarrow\quad\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n^2}=\frac{1}{12}\pi^2.
$$

For $x=1$ {prf:ref}`Fourier's convergence theorem <Thm:Series:FourierConvergence>` implies:

$$
0=\frac{2}{3}+\frac{4}{\pi^2}\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n^2}(-1)^n\quad\Longrightarrow\quad\sum_{n=1}^{\infty}\frac{1}{n^2}=\frac{1}{6}\pi^2.
$$

Using {prf:ref}`Parseval's identity <Thm:Series:Parseval>` we have:

$$
\begin{align*}
\frac{8}{9}+\frac{16}{\pi^4}\sum_{n=1}^{\infty}\frac{1}{n^4}&=\frac{1}{1}\int_{-1}^1\{f(x)\}^2\,dx=\int_{-1}^1(1-x^2)^2\,dx\\
&=\int_{-1}^1(1-2x^2+x^4)\,dx=\left[x-\frac{2}{3}x^3+\frac{1}{5}x^5\right]_{-1}^1=\frac{16}{15}
\end{align*}
$$
or equivalently

$$
\frac{16}{\pi^4}\sum_{n=1}^{\infty}\frac{1}{n^4}=\frac{16}{15}-\frac{8}{9}=\frac{8}{45}\quad\Longrightarrow\quad
\sum_{n=1}^{\infty}\frac{1}{n^4}=\frac{1}{90}\pi^4.
$$

::::::

## Fourier series of arbitrary functions

On inspection of {prf:ref}`Def:Series:FourierFormula`, we see that to construct a Fourier series of a function $f$, it must have at least the following properties:

* $f$ must be defined on an interval $[-L,L)$ for some $L>0$;
* $f$ must be periodic with period $2L$;
* $f$ must be piecewise continuous on $[-L,L)$.

However, in many applications the function $f$ might only be defined on an interval $[0,L]$ with $L>0$. An example is when $f$ describes the motion of a vibrating string with length $L$. In most of those cases the function $f$ is also piecewise continuous on $[0,L]$, but it might not be periodic with period $2L$. This means that we cannot directly apply {prf:ref}`Def:Series:FourierFormula` to find the Fourier series of $f$.

If we do want to do this, we must perform two steps. First, we must extend the function $f$ to a function defined on $[-L,L)$. Second, we must extend this function to a function defined on $\mathbb{R}$ that is periodic with period $2L$.

Let us focus on the first step, for which we can use the next theorem from {numref}`Section:PropertiesFunctions`:

:::{fetch} {prf:ref}`Thm:PropertiesFunctions:EvenOddExtension`
:::

Note that the extension of $f$ to a function defined on $[-L,L]$ is not unique, and the choice of the extension will determine the Fourier series of $f$. Note that if we choose to extend $f$ to an _odd_ function on $(-L,L)$, the value of the extension at $0$ becomes $0$, irrespective of the value of $f$ at $0$.

Next up, making the function periodic with period $2L$. Here {numref}`Section:PropertiesFunctions` comes to the rescue again with the next theorem:

:::{fetch} {prf:ref}`Thm:PropertiesFunctions:PeriodicExtension`
:::

Now that we have discussed the two steps to extend a function $f$ defined on $[0,L]$ to a function defined on $\mathbb{R}$ that is periodic with period $2L$ and is either odd or even, we can apply {prf:ref}`Def:Series:FourierFormula` to find the Fourier series of $f$. If we choose to extend $f$ to an odd function on $(-L,L)$, then the Fourier series of $f$ will be a Fourier sine series, and if we choose to extend $f$ to an even function on $(-L,L)$, then the Fourier series of $f$ will be a Fourier cosine series.

Let us do an example to see how this works in practice.

::::::{prf:example}
:label: Ex:Series:FourierExample6

Consider $f(x)=2x$ for $0\leq x\leq 1$, so $L=1$ in this case. We want to find a Fourier series of $f$.

If we define $f_{\text{odd}}$ as the odd periodic extension of $f$ to $\mathbb{R}$ with period $2L=2$, we find that $f_{\text{odd}}$ is given by

$$
\begin{align*}
f_{\text{odd}}(x) &= \begin{cases}
-f(-x), & -1 \leq x < 0, \\
0, & x=0, \\
f(x), & 0 < x \leq 1, \\
\end{cases}\quad\text{and}\quad f_{\text{odd}}(x+2)=f_{\text{odd}}(x)\\[2.5mm] 
&= \begin{cases}
-2(-x), & -1 \leq x < 0, \\
0, & x=0, \\
2x, & 0 < x \leq 1, \\
\end{cases}\quad\text{and}\quad f_{\text{odd}}(x+2)=f_{\text{odd}}(x)\\[2.5mm]
&= 2x\quad\text{for}\quad -1 \leq x \leq 1\quad\text{and}\quad f_{\text{odd}}(x+2)=f_{\text{odd}}(x).
\end{align*}
$$

The function $f_{\text{odd}}$ turns out to be exactly the function $f$ defined in {prf:ref}`Ex:Series:FourierExample4`, which was a *sawtooth wave*. The Fourier sine series of $f_{\text{odd}}$ is given by Equation {eq}`Eq:Series:SawToothFourier` and a visualisation of the Fourier sine series of $f_{\text{odd}}$ can be found in {numref}`Fig:Series:SawToothFourier`.

If we define $f_{\text{even}}$ as the even periodic extension of $f$ to $\mathbb{R}$ with period $2L=2$, we find that $f_{\text{even}}$ is given by

$$
\begin{align*}
f_{\text{even}}(x) &= \begin{cases}
f(-x), & -1 \leq x < 0, \\
f(x), & 0 \leq x < 1, \\
\end{cases}\quad\text{and}\quad f_{\text{even}}(x+2)=f_{\text{even}}(x)\\[2.5mm]
&= \begin{cases}
-2x, & -1 \leq x < 0, \\
2x, & 0 \leq x < 1, \\
\end{cases}\quad\text{and}\quad f_{\text{even}}(x+2)=f_{\text{even}}(x).
\end{align*}
$$

Now we have an even periodic extension $f_{\text{even}}$ of $f$ to $\mathbb{R}$ with period $2L=2$, so we can apply {prf:ref}`Thm:Series:FourierCosineSeries` to find the Fourier cosine series of $f_{\text{even}}$. We have that

$$
a_0=\frac{2}{1}\int_0^1f(x)\,dx=2\int_0^12x\,dx=2x^2\Big|_0^1=2,
$$

and for $n=1,2,3,\ldots$

$$
\begin{align*}
a_n&=\frac{2}{1}\int_0^1f(x)\cos(n\pi x)\,dx \\
&=2\int_0^12x\cos(n\pi x)\,dx\\
&=\frac{4x\sin(n\pi x)}{n\pi}\Big|_0^1-\frac{4}{n\pi}\int_0^1\sin(n\pi x)\,dx\\
&=\frac{4}{n^2\pi^2}\cos(n\pi x)\Big|_0^1 \\
&=\frac{4\left((-1)^{n}-1\right)}{n^2\pi^2},
\end{align*}
$$

and therefore, the Fourier cosine series of $f_{\text{even}}$ is given by

$$
1+\frac{4}{\pi^2}\sum_{n=1}^{\infty}\frac{(-1)^n-1}{n^2}\cos(n\pi x).
$$

Because the function $f_{\text{even}}$ is continuous on $\mathbb{R}$, the Gibbs phenomenon does not occur and we have that 

$$
f_{\text{even}}(x)=1+\frac{4}{\pi^2}\sum_{n=1}^{\infty}\frac{(-1)^n-1}{n^2}\cos(n\pi x)\;\text{for all}\;x\in\mathbb{R}.
$$

{numref}`Fig:Series:TriangularWave` shows a plot of the truncated Fourier cosine series of $f_{\text{even}}$ together with the function $f_{\text{even}}$ itself. We also included the truncated Fourier sine series of $f_{\text{odd}}$ in the plot to show the difference between the two extensions.
You can change the value of $N$ to see how the approximations change.

The even periodic extension $f_{\text{even}}$ is an example of a *triangular wave*.

:::{applet}
:url: calculus/fourier_series/triangular_wave_and_truncated_Fourier_series
:name: Fig:Series:TriangularWave
:class: dark-light

The even extension $f_{\text{even}}$ of $f(x)=2x$ on $[0,1]$ together with the truncated Fourier series with $N=1$ (initially). Additionally, the truncated Fourier series of the odd extension $f_{\text{odd}}$ is shown.
:::

::::::

::::{question}
:type: multiple-choice
:variant: single-select
:admonition:
:class: question
:showanswer:
:columns: 1 1 1 1

{numref}`Fig:Series:PollingQuestion` shows two periodic extensions, $A$ and $B$, of the same function $f$ defined on $[0,2]$. Both have period $4$. Which statement is correct?
---
[x] A is even, so its Fourier series is a cosine series. B is odd, so its Fourier series is a sine series, and the Gibbs phenomenon occurs near its jumps.
> Correct! A is continuous, so its partial sums converge nicely. B has jump discontinuities, so its partial sums overshoot near them. At a jump, the series of B converges to the average of the values on both sides.

[ ] A is odd, so its Fourier series is a sine series. B is even, so its Fourier series is a cosine series.
> Not quite. You have swapped them. Check which graph is symmetric about the $y$-axis and which graph is symmetric about the origin.

[ ] A and B are both periodic with period $4$, so both Fourier series contain sine and cosine terms.
> Not quite. An even function has only cosine terms and an odd function has only sine terms.

[ ] A is even, so its Fourier series is a cosine series. The Gibbs phenomenon occurs for both A and B, because both graphs have sharp points at $x=0$.
> Not quite. The Gibbs phenomenon only occurs at jump discontinuities. A sharp corner in a continuous function does not cause it.
---
Look at where each graph is continuous and what it does at $x=0$.
:::
::::

:::{applet}
:url: calculus/fourier_series/parabolic_wave
:name: Fig:Series:PollingQuestion
:class: dark-light

Two periodic extensions $A$ and $B$ (_use the switch_) of the same function $f$ defined on $[0,2]$. Both have period $4$.
:::

## Grasple exercises

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/354cb574-2518-42f7-86cc-883f01567e39?id=133624
:label: Grasple:133624
:dropdown:
:description: Find the Fourier sine series of the function $x(\pi-x)$ for $0\leq x\leq\pi$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/2691baf2-53d7-4de8-9cd7-d9e2ca1ad1b1?id=133879
:label: Grasple:133879
:dropdown:
:description: Find the Fourier cosine series of the function $x(\pi-x)$ for $0\leq x\leq\pi$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/c9eded9b-0a4e-41e1-ade0-e258e400f129?id=134939
:label: Grasple:133939
:dropdown:
:description: Find the Fourier cosine series of the function $x^4$ for $0\leq x\leq\pi$.

::::
