(Sec:Series:Taylor)=

# Taylor series

## Introduction

In the previous section we have seen some power series representations of certain functions. These were all based on the geometric series $\displaystyle\sum_{n=0}^{\infty}x^n=\frac{1}{1-x}$ for $|x|<1$. We could use substitutions, differentiation and integration to find power series representations of other functions by using this power series representation of the function $\dfrac{1}{1-x}$.

In this section we will investigate a more general method to find power series representations of functions.

## The definition

::::{div} full-width
Let $f$ be an infinitely differentiable function and suppose that $f$ can be represented by a power series for $|x-a|<R$ for some $R>0$, that is, suppose that: 

$$
\begin{align*}
f(x)&=c_0+c_1(x-a)+c_2(x-a)^2+c_3(x-a)^3+c_4(x-a)^4+\cdots\\
&=\sum_{n=0}^{\infty}c_n(x-a)^n,\quad|x-a| < R.
\end{align*}
$$

Again, $R$ is the radius of convergence of this power series. Since $f$ is infinitely differentiable, we can differentiate the power series term by term to obtain that for $|x-a|<R$ we have

$$
\begin{align*}
f'(x) &=c_1+2c_2(x-a)+3c_3(x-a)^2+4c_4(x-a)^3+5c_5(x-a)^4+\cdots\\
 &=\sum_{n=1}^{\infty}n(x-a)^{n-1}, \\
f''(x)&=2c_2+2\cdot3c_3(x-a)+3\cdot4c_4(x-a)^2+4\cdot5c_5(x-a)^3+\cdots\\
&=\sum_{n=2}^{\infty}n(n-1)(x-a)^{n-2}, \\
f^{(3)}(x)&=2\cdot3c_3+2\cdot3\cdot4c_4(x-a)+3\cdot4\cdot5c_5(x-a)^2+4\cdot5\cdot6c_6(x-a)^3+\cdots\\
&=\sum_{n=3}^{\infty}n(n-1)(n-2)(x-a)^{n-3},
\end{align*}
$$

and so on. Since all these power series converge at least at $x=a$, we substitute $x=a$ in the expressions for $f(x)$, $f'(x)$, $f''(x)$ and $f^{(3)}(x)$ to obtain that

$$
f(a)=c_0,\quad f'(a)=c_1,\quad f''(a)=2c_2,\quad f^{(3)}(a)=2\cdot3c_3.
$$

In general, we find

$$
f^{(n)}(a)=1\cdot2\cdot3\cdot4\cdots nc_n=n!c_n,\quad n=1,2,3,\ldots.
$$

This leads to the following theorem. 
::::

::::::{prf:theorem} Taylor series 
:label: Thm:Series:TaylorSeries 

If $f$ has a power series representation (expansion) around $x=a$, 
that is, if for some $R>0$ 

$$ 
f(x)=\sum_{n=0}^{\infty}c_n(x-a)^n,\quad|x-a| < R, 
$$ 

then the coefficients are given by the formula 

$$ 
c_n=\frac{f^{(n)}(a)}{n!},\quad n=0,1,2,\ldots 
$$ 

:::::: 

::::::{prf:definition} Taylor series 
:label: Def:Series:TaylorSeries 

The power series 

$$
\begin{align*}
&\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}(x-a)^n\\
&\quad{}=f(a)+f'(a)(x-a)+\frac{f''(a)}{2!}(x-a)^2+\frac{f^{(3)}(a)}{3!}(x-a)^3+\cdots
\end{align*}
$$

is called the **Taylor series** or the **Taylor expansion** of the function $f$ around $x=a$. 

The special case with $a=0$ 

$$ 
\sum_{n=0}^{\infty}\frac{f^{(n)}(0)}{n!}x^n=f(0)+f'(0)x+\frac{f''(0)}{2!}x^2+\frac{f^{(3)}(0)}{3!}x^3+\cdots
$$ 

is sometimes (also) called the **Maclaurin series** of $f$. 
::::::

This Taylor series is named after the English mathematician [Brook Taylor (1685-1731)](https://en.wikipedia.org/wiki/Brook_Taylor) and the Maclaurin series is named after the Scottish mathematician [Colin Maclaurin (1698-1746)](https://en.wikipedia.org/wiki/Colin_Maclaurin).

::::::{note} 
The $n$th partial sum 

$$ 
T_n(x)=\sum_{k=0}^n\frac{f^{(k)}(a)}{k!}(x-a)^k 
$$ 

is the $n$th-order *Taylor polynomial* of $f$ around $x=a$ and has been studied in {numref}`Sec:TaylorPolynomials`.
:::::: 

Sometimes it is useful for us to refer to functions that have a Taylor series with a positive radius of convergence. This leads to the following definition:

::::::{prf:definition} Analytic functions 
:label: Def:Series:Analytic 

A function $f$ is called **analytic** if it has a Taylor series with a positive radius of convergence, that converges to $f$.
::::::

One of the most simple Taylor series is the one for the exponential function $f(x)=e^x$ at $x=0$, which we consider in the next example.

::::::{prf:example}
:label: Ex:Series:ExpTaylor

For $f(x)=e^x$ we have

$$
f^{(n)}(x)=e^x\quad\text{for }n=0,1,2,\ldots
$$

Hence:

$$
f^{(n)}(0)=1\quad\text{for }n=0,1,2,\ldots
$$

This implies that the Taylor series of $f$ around $x=0$ is given by

$$
\sum_{n=0}^{\infty}\frac{x^n}{n!}=1+x+\frac{1}{2}x^2+\frac{1}{6}x^3+\frac{1}{24}x^4+\frac{1}{120}x^5+\cdots
$$ 

In order to find the radius of convergence, we apply the ratio test: for $x\neq0$ let $a_n=\displaystyle\frac{x^n}{n!}$, then we have

$$ 
\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|=\lim\limits_{n\to\infty}\left|\frac{x^{n+1}}{(n+1)!}\cdot\frac{n!}{x^n}\right|
=\lim\limits_{n\to\infty}\frac{|x|}{n+1}=0.
$$ 
 
This implies that the Taylor series converges for all $x\in\mathbb{R}$, so the radius of convergence is $R=\infty$.

Note that, since $\displaystyle\sum_{n=0}^{\infty}\frac{x^n}{n!}$ converges for all $x\in\mathbb{R}$, {prf:ref}`Thm:Series:GeneralTerm` implies that

:::{math}
:label: Eq:Series:Limit

\lim_{n\to\infty}\frac{x^n}{n!}=0\;\;\text{for all}\;\;x\in\mathbb{R}.

:::

In order to show that the Taylor series converges to $f(x)=e^x$, we need Taylor's theorem, which we will prove in the next subsection. See {prf:ref}`Ex:Series:ExpTaylorConvergence`.

{numref}`Fig:Series:ExpTaylor` showcases the function $f(x)=e^x$ and some of its Taylor polynomials, which are the partial sums of the Taylor series. We can see that these Taylor polynomials are good approximations of the function $f$ around $x=0$ and that they get better and better as we take more and more terms in the Taylor series.

:::{applet}
:url: calculus/approximating_functions/taylor_polynomials_of_the_exponential_function
:name: Fig:Series:ExpTaylor
:class: dark-light

The function $e^x$ and the Taylor polynomials $T_{n-2}(x)$, $T_{n-1}(x)$ and $T_n(x)$, where $n$ is initially $3$.
:::

::::::

:::{note}
Differentiating the Maclaurin series

$$
\sum_{n=0}^{\infty}\frac{x^n}{n!}=1+x+\frac{1}{2}x^2+\frac{1}{6}x^3+\frac{1}{24}x^4+\frac{1}{120}x^5+\cdots,
$$

we obtain

$$
0+1+x+\frac{1}{2}x^2+\frac{1}{6}x^3+\frac{1}{24}x^4+\cdots=\sum_{n=0}^{\infty}\frac{x^n}{n!}.
$$

The function $f(x)=e^x$ has the unique property that it equals its derivative and satisfies $f(0)=1$.
:::

Next we will deduce the Taylor series for both $\sin(x)$ and $\cos(x)$ around $x=0$ in the following examples.

::::::{prf:example}
:label: Ex:Series:SinTaylor

For $f(x)=\sin(x)$ we have: $f'(x)=\cos(x)$, $f''(x)=-\sin(x)$, $f^{(3)}(x)=-\cos(x)$, $f^{(4)}(x)=\sin(x)=f(x)$ and so on. Hence: $f(0)=0$, $f'(0)=1$, $f''(0)=0$, $f^{(3)}(0)=-1$, $f^{(4)}(0)=1=f(0)$ and so on. This implies that the Taylor series for $\sin(x)$ around $x=0$ equals

$$
\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)!}x^{2n+1}=x-\frac{1}{6}x^3+\frac{1}{120}x^5-\frac{1}{5040}x^7+\cdots
$$

In order to find the radius of convergence, we apply the ratio test: for $x\neq0$ let $a_n=\displaystyle\frac{(-1)^n}{(2n+1)!}x^{2n+1}$, then we have

$$
\begin{align*}
\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|&=\lim\limits_{n\to\infty}\left|\frac{(-1)^{n+1}x^{2n+3}}{(2n+3)!}\cdot\frac{(2n+1)!}{(-1)^nx^{2n+1}}\right|\\
&=\lim\limits_{n\to\infty}\frac{x^2}{(2n+2)(2n+3)}=0.
\end{align*}
$$

This implies that the Taylor series for $\sin(x)$ converges absolutely for all $x\in\mathbb{R}$, so the radius of convergence is $R=\infty$.

In {prf:ref}`Ex:Series:SinCosTaylorConvergence` we will show that the Taylor series converges to $f(x)=\sin(x)$ for all $x\in\mathbb{R}$.

In {numref}`Fig:Series:SinTaylor` you can investigate this convergence yourself by increasing the number of terms in the Taylor polynomial that approximate the function.

:::{applet}
:url: calculus/taylor_series/taylor_polynomials_of_the_sine_function
:name: Fig:Series:SinTaylor
:class: dark-light

The function $f(x)=\sin(x)$ and its Taylor polynomial $T_5$. You can investigate the convergence of the Taylor series for $\sin(x)$ by increasing the value of $n$ in the Taylor polynomial $T_n$.
:::

::::::

::::::{prf:example}
:label: Ex:Series:CosTaylor

Similarly we obtain that the Taylor series around $x=0$ for $\cos(x)$ equals

$$
\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n)!}x^{2n}=1-\frac{1}{2}x^2+\frac{1}{24}x^4-\frac{1}{720}x^6+\cdots
$$

In order to find the radius of convergence, we apply the ratio test: for $x\neq0$ let $a_n=\displaystyle\frac{(-1)^n}{(2n)!}x^{2n}$, then we have

$$
\begin{align*}
\lim\limits_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|&=\lim\limits_{n\to\infty}\left|\frac{(-1)^{n+1}x^{2n+2}}{(2n+2)!}\cdot\frac{(2n)!}{(-1)^nx^{2n}}\right|\\
&=\lim\limits_{n\to\infty}\frac{x^2}{(2n+1)(2n+2)}=0.
\end{align*}
$$

This implies that the Taylor series for $\cos(x)$ converges for all $x\in\mathbb{R}$, so the radius of convergence is $R=\infty$.

In {prf:ref}`Ex:Series:SinCosTaylorConvergence` we will show that the Taylor series converges to $f(x)=\cos(x)$ for all $x\in\mathbb{R}$.

In {numref}`Fig:Series:CosTaylor` you can investigate this convergence yourself by increasing the number of terms in the Taylor polynomial that approximate the function.

:::{applet}
:url: calculus/taylor_series/taylor_polynomials_of_the_cosine_function
:name: Fig:Series:CosTaylor
:class: dark-light

The function $f(x)=\cos(x)$ and its Taylor polynomial $T_4$. You can investigate the convergence of the Taylor series for $\cos(x)$ by increasing the value of $n$ in the Taylor polynomial $T_n$.
:::

::::::

:::{note}
Alternatively, once we know that

$$
\sin(x)=x-\frac{1}{6}x^3+\frac{1}{120}x^5-\frac{1}{5040}x^7+\cdots=\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)!}x^{2n+1},
$$

we can apply {prf:ref}`Thm:Series:DifferentiationIntegration` to find that

$$
\cos(x)=1-\frac{1}{2}x^2+\frac{1}{24}x^4-\frac{1}{720}x^6+\cdots=\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n)!}x^{2n}.
$$

:::

:::{prf:remark}
Note that the Maclaurin series for the *odd* function $\sin(x)$ only has *odd* powers of $x$ and that the Maclaurin series for the *even* function $\cos(x)$ only has *even* powers of $x$.
:::

As you can see in {numref}`Fig:Series:ExpTaylor`, {numref}`Fig:Series:SinTaylor` and {numref}`Fig:Series:CosTaylor`, the Taylor polynomials of $e^x$, $\sin(x)$ and $\cos(x)$ are good approximations of these functions around $x=0$ and they get better as we take more terms in the Taylor series. This indicates that the part that is cut off from the Taylor series, gets smaller as we take more terms in the Taylor series. In the next section we will make this precise.

## Taylor's theorem

In general, $f(x)$ is the sum of its Taylor series if

$$
f(x)=\lim_{n\to\infty}T_n(x),
$$

for $x$ within the interval of convergence of the Taylor series.

If we let $R_n(x)=f(x)-T_n(x)$, or equivalently $f(x)=T_n(x)+R_n(x)$, then $R_n(x)$ is called the **remainder** of the Taylor series, see {prf:ref}`Def:TaylorPolynomials:TaylorIneq`. So, if $\lim\limits_{n\to\infty}R_n(x)=0$, then

$$
\lim_{n\to\infty}T_n(x)=\lim_{n\to\infty}\left(f(x)-R_n(x)\right)=f(x)-\lim_{n\to\infty}R_n(x)=f(x)-0=f(x).
$$

This proves the following theorem:

::::::{prf:theorem} Taylor's theorem
:label: Thm:Series:TaylorSum

If $f(x)=T_n(x)+R_n(x)$, where $T_n(x)$ is the $n$th-order Taylor polynomial of $f$ around $x=a$ and

$$
\lim_{n\to\infty}R_n(x)=0
$$

for $|x-a|<R$, then $f$ is equal to the sum of its Taylor series for $|x-a|<R$.
::::::

If we want to show that $\lim\limits_{n\to\infty}R_n(x)=0$ for a specific function $f$, we first need a formula for the remainder term $R_n(x)$, which is provided in the next theorem.

:::{prf:theorem}
:label: Thm:Series:TaylorRemainder

If $f^{(n+1)}$ is continuous on an interval $I$ and $x\in I$, then 

$$
R_n(x)=\frac{1}{n!}\int_a^x(x-t)^nf^{(n+1)}(t)\,dt.
$$

This is called the **integral form of the remainder term**. Furthermore, there exists a number $c$ between $a$ and $x$ such that

$$
R_n(x)=\frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}.
$$

This is called **Lagrange's form of the remainder term**.
::::::

:::{admonition} Proof of {prf:ref}`Thm:Series:TaylorRemainder`
:class: tudproof, dropdown, full-width-dropdown

We use {prf:ref}`induction <Thm:Algebra:Induction>`.

First consider $n=0$:

$$
\begin{align*}
R_0(x) &= f(x) - T_0(x) \\
&= f(x) - f(a) \\
&= \int_a^x f'(t)\,dt \\
&= \frac{1}{0!}\int_a^x(x-t)^0f'(t)\,dt.
\end{align*}
$$

Now assume that the formula holds for a certain value of $n$. Then we have

$$
\begin{align*}
R_{n+1}(x) &= f(x) - T_{n+1}(x) \\
&= f(x) - T_n(x) - \frac{f^{(n+1)}(a)}{(n+1)!}(x-a)^{n+1} \\
&= R_n(x) - \frac{f^{(n+1)}(a)}{(n+1)!}(x-a)^{n+1} \\
&= \frac{1}{n!}\int_a^x(x-t)^nf^{(n+1)}(t)\,dt - \frac{f^{(n+1)}(a)}{(n+1)!}(x-a)^{n+1}.
\end{align*}
$$

In the last step we used the induction hypothesis. Now we apply integration by parts to the integral term, using $u=f^{(n+1)}(t)$ and $dv=(x-t)^n\,dt$, which implies that $du=f^{(n+2)}(t)\,dt$ and $v=-\dfrac{1}{n+1}(x-t)^{n+1}$, to obtain that

$$
\begin{align*}
R_{n+1}(x)&= \frac{1}{n!}\left(\left[-\frac{1}{n+1}(x-t)^{n+1}f^{(n+1)}(t) + \int_a^x \frac{1}{n+1}(x-t)^{n+1}f^{(n+2)}(t)\,dt \right)\right]_{t=a}^{x}\\
&~ \quad\quad- \frac{f^{(n+1)}(a)}{(n+1)!}(x-a)^{n+1} \\
&= \frac{f^{(n+1)}(a)}{(n+1)!}(x-a)^{n+1} + \frac{1}{(n+1)!}\int_a^x(x-t)^{n+1}f^{(n+2)}(t)\,dt \\
&~ \quad\quad- \frac{f^{(n+1)}(a)}{(n+1)!}(x-a)^{n+1} \\
&= \frac{1}{(n+1)!}\int_a^x(x-t)^{n+1}f^{(n+2)}(t)\,dt.
\end{align*}
$$

This proves the first part of the theorem.

For the second part, we also use {prf:ref}`induction <Thm:Algebra:Induction>`.

For $n=0$ we have: $R_0(x)=f(x)-T_0(x)=f(x)-f(a)$. Now we use the {prf:ref}`mean value theorem <Thm:MinMax:MVT>` to conclude that

$$
\frac{f(x)-f(a)}{x-a}=f'(c)\;\text{for some}\;c\;\text{between}\;a\;\text{and}\;x.
$$

Therefore, we have: $R_0(x)=f'(c)(x-a)$ for some number $c$ between $a$ and $x$.

Now assume that the formula holds for a certain value of $n$. Then we have for $x>a$ by the {prf:ref}`Cauchy mean value theorem <Thm:MinMax:MVTCauchy>`

$$
\frac{R_{n+1}(x)}{(x-a)^{n+1}}=\frac{R_{n+1}(x)-R_{n+1}(a)}{(x-a)^{n+1}-(a-a)^{n+1}}=\frac{R_{n+1}'(t)}{(n+1)(t-a)^n}
$$

for some $t\in(a,x)$. Now we have

$$
R_{n+1}'(t)=f'(t)-f'(a)-f''(a)(t-a)-\cdots-\frac{f^{(n+1)}(a)}{n!}(t-a)^n.
$$

This equals $R_n(t)$ with $f$ replaced by $f'$. Using the induction hypothesis this reads

$$
\frac{(f')^{(n+1)}(s)}{(n+1)!}(t-a)^{n+1}=\frac{f^{(n+2)}(s)}{(n+2)!}(t-a)^{n+1}
$$

for some $c$ between $a$ and $t$. Therefore, we have

$$
R_{n+1}(x)=\frac{f^{(n+2)}(s)}{(n+2)!}(x-a)^{n+2}
$$

for some $c$ between $a$ and $x$. The proof for $x<a$ is similar.

This concludes the proof of the theorem.
:::

The last form in the above theorem is named after the Italian-French mathematician [Joseph-Louis Lagrange (1736-1813)](https://en.wikipedia.org/wiki/Joseph-Louis_Lagrange).

Using this theorem, we can find an upper bound for the remainder term, leading to the following theorem[^other]:

[^other]: This theorem is a reformulation of {prf:ref}`Th:TaylorPolynomialsAdd:TaylorIneq`.

::::::{prf:theorem} Taylor's inequality
:label: Thm:Series:TaylorInequality

If $\left|f^{(n+1)}(x)\right|\leq M$ for $0<|x-a|<R$, then the remainder $R_n(x)$ of the Taylor series satisfies the inequality

$$
|R_n(x)|\leq\frac{M}{(n+1)!}|x-a|^{n+1}\quad\text{for}\quad0<|x-a|<R.
$$

::::::

:::{admonition} Proof of {prf:ref}`Thm:Series:TaylorInequality`
:class: tudproof, dropdown

We have seen in {prf:ref}`Thm:Series:TaylorRemainder` that there exists a number $c$ between $a$ and $x$ such that

$$
R_n(x)=\frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}.
$$

Assume $M$ is an upper bound for $|f^{(n+1)}(x)|$ on $|x-a|<R$, then we have

$$
\begin{align*}
|R_n(x)|&=\left|\frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}\right|\\
&=\frac{|f^{(n+1)}(c)|}{(n+1)!}|x-a|^{n+1} \\
&\leq \frac{M}{(n+1)!}|x-a|^{n+1}.
\end{align*}
$$

:::

Now we are able to prove that the Taylor series of $e^x$ converges to $e^x$ for all $x\in\mathbb{R}$.

:::{prf:example}
:label: Ex:Series:ExpTaylorConvergence

We show that $\displaystyle\sum_{n=0}^{\infty}\frac{x^n}{n!}=e^x$ for all $x\in\mathbb{R}$.

Let $m$ be any positive number and $|x|\leq m$, then 

$$
|f^{(n+1)}(x)|=e^x\leq e^m.
$$

So, in Taylor's inequality {prf:ref}`Thm:Series:TaylorInequality` we take $a=0$ and $M=e^m$, to conclude that

$$
|R_n(x)|\leq\frac{e^m}{(n+1)!}|x|^{n+1}\;\;\text{for}\;\;|x|\leq m.
$$

Now we use Equation {eq}`Eq:Series:Limit` to conclude that

$$
\lim_{n\to\infty}\frac{e^m}{(n+1)!}|x|^{n+1}=e^m\lim_{n\to\infty}\frac{|x|^{n+1}}{(n+1)!}=0.
$$

Finally, the {prf:ref}`squeeze theorem <Theorem:LimitAtInfinity:Squeezetheorem>` implies that $\lim\limits_{n\to\infty}|R_n(x)|=0$ and therefore $\lim\limits_{n\to\infty}R_n(x)=0$ for all $x\in\mathbb{R}$. Hence, we have

$$
e^x=\sum_{n=0}^{\infty}\frac{x^n}{n!}\;\;\text{for all}\;\;x\in\mathbb{R}.
$$

:::

:::{prf:remark}
:label: Rem:Series:ExpMinus1

In {prf:ref}`Ex:Series:ApproximationSum` we obtained the approximation $0.368$ of the sum of $\displaystyle\sum_{n=2}^{\infty}\frac{(-1)^n}{n!}$. Now we use the result of {prf:ref}`Ex:Series:ExpTaylor` (note that the terms with $n=0$ and $n=1$ cancel) to conclude that

$$
\sum_{n=2}^{\infty}\frac{(-1)^n}{n!}=\sum_{n=0}^{\infty}\frac{(-1)^n}{n!}=e^{-1}\approx0.36788.
$$

:::

Next we prove that the Taylor series for both $\sin(x)$ and $\cos(x)$ convergence to these functions.

:::{prf:example}
:label: Ex:Series:SinCosTaylorConvergence

We will show that $\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)!}x^{2n+1}=\sin(x)$ and $\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n)!}x^{2n}=\cos(x)$ for all $x\in\mathbb{R}$.

Note that the fact that $|\sin(x)|\leq1$ and $|\cos(x)|\leq1$ for all $x\in\mathbb{R}$ implies that we can take $M=1$ and $a=0$ in {prf:ref}`Thm:Series:TaylorInequality` in both cases.

Hence, we have

$$
|R_n(x)|\leq\frac{|x|^{n+1}}{(n+1)!}\;\;\text{for all}\;\;x\in\mathbb{R}.
$$

Now we use Equation {eq}`Eq:Series:Limit` to conclude that

$$
\lim_{n\to\infty}\frac{|x|^{n+1}}{(n+1)!}=0\;\;\text{for all}\;\;x\in\mathbb{R}.
$$

Finally, the {prf:ref}`squeeze theorem <Theorem:LimitAtInfinity:Squeezetheorem>` implies that $\lim\limits_{n\to\infty}|R_n(x)|=0$ and therefore $\lim\limits_{n\to\infty}R_n(x)=0$ for all $x\in\mathbb{R}$.
:::

:::{prf:example}
:label: Ex:Series:TaylorInequality

We want to find an approximation of $\cosh(1)$ exact to three decimal places using Taylor polynomials.

First, we set $f(x)=\cosh(x)$, then we have by {prf:ref}`Thm:Chain rule:Standard2` that

$$
f^{(n)}(x) = \begin{cases}
\sinh(x) & \text{if } n \text{ is odd}, \\
\cosh(x) & \text{if } n \text{ is even}.
\end{cases}
$$

Next to the derivatives of $f$ we also need a centre for our Taylor series. Since we want to find an approximation of $\cosh(1)$, it is natural to choose $a=0$ as the centre of our Taylor series, as the values of $\cosh(x)$ and $\sinh(x)$ around $x=0$ are easy to compute. This implies that

$$
f^{(n)}(0) = \begin{cases}
0 & \text{if } n \text{ is odd}, \\
1 & \text{if } n \text{ is even}.
\end{cases}
$$

This implies that the $n$th term of the Taylor series of $f$ around $x=0$ is given by

$$
\frac{f^{(n)}(0)}{n!}(x-0)^n = \begin{cases}
0 & \text{if } n \text{ is odd}, \\
\dfrac{1}{n!}x^n & \text{if } n \text{ is even}.
\end{cases}
$$

Therefore, the Taylor series of $f$ around $x=0$ is given by

$$
f(x) = \cosh(x)=\sum_{k=0}^{\infty}\frac{x^{2k}}{(2k)!}.
$$

Let $a_k=\dfrac{x^{2k}}{(2k)!}$, then the ratio test with $x\neq0$ gives us that

$$
\lim\limits_{k\to\infty}\left|\frac{a_{k+1}}{a_k}\right|=\lim\limits_{k\to\infty}\left|\frac{x^{2k+2}}{(2k+2)!}\cdot\frac{(2k)!}{x^{2k}}\right|=\lim\limits_{k\to\infty}\frac{x^2}{(2k+1)(2k+2)}=0,
$$

so the radius of convergence is $R=\infty$.

Because the radius of convergence is infinite, we can use Taylor's inequality to find an approximation of $\cosh(1)$ exact to three decimal places. We do have to pick an interval that contains $0$ and $1$ to find an upper bound for $|f^{(n+1)}(x)|$. Since $1=\ln(e)$ and $e\approx2.71828$, we choose the interval $[0,\ln(3)]$, as $\cosh(x)$ and $\sinh(x)$ are both positive on this interval and therefore also increasing on this interval. This implies that for $x\in[0,\ln(3)]$ we have

$$
\begin{align*}
|f^{(n+1)}(x)| &= \begin{cases}
\sinh(x) & \text{if } n \text{ is even}, \\
\cosh(x) & \text{if } n \text{ is odd},
\end{cases} \\
&\leq \begin{cases}
\sinh(\ln(3)) & \text{if } n \text{ is even}, \\
\cosh(\ln(3)) & \text{if } n \text{ is odd},
\end{cases} \\
&= \begin{cases}
\frac{4}{3} & \text{if } n \text{ is even}, \\
\frac{5}{3} & \text{if } n \text{ is odd},
\end{cases} \\
&\leq \frac{5}{3}.
\end{align*}
$$

This implies that we can take $M=\frac{5}{3}$ in Taylor's inequality. We want to find an approximation of $\cosh(1)$ exact to three decimal places, so we want to find $n$ such that

$$
|R_n(x)|\leq\frac{M}{(n+1)!}|1-0|^{n+1}=\frac{5}{3(n+1)!}<\frac{1}{2}\cdot10^{-3}.
$$

Solving the last inequality gives us $(n+1)!>\dfrac13\cdot10^4 = 3333.\overline{33}$. This implies that we must take $n\geq6$ to find an approximation of $\cosh(1)$ exact to three decimal places. The following table shows the values of $T_n(1)$ for $n=0,2,4,6,8,10$ exact to six decimal places. We skip all odd values of $n$ as the Taylor series of $f$ around $x=0$ only has terms with even powers of $x$.

```{list-table} Approximation of $\cosh(1)$ using Taylor polynomials.
:header-rows: 1
:class: mid-align center-align

* - $n$ 
  - $T_n(1)$
* - $0$
  - $1.000000\ldots$
* - $2$
  - $1.500000\ldots$
* - $4$
  - $1.541666\ldots$
* - $6$
  - $1.543055\ldots$
* - $8$
  - $1.543080\ldots$
* - $10$
  - $1.543080\ldots$
```
:::

## Applications of Taylor series

So far, we have obtained the Taylor series of six standard functions around $x=0$, or in other words, the Maclaurin series. These are:

```{list-table} Maclaurin series of six standard functions.
:header-rows: 1
:align: left
:class: mid-align center-align

* - Function
  - Maclaurin series
  - Interval<br />of<br />convergence
  - Details
* - $e^x$
  - $\displaystyle\sum_{n=0}^{\infty}\frac{x^n}{n!}$
  - $\mathbb{R}$
  - {prf:ref}`Ex:Series:ExpTaylor`
* - $\sin(x)$
  - $\displaystyle\sum_{n=0}^{\infty}(-1)^n\frac{x^{2n+1}}{(2n+1)!}$
  - $\mathbb{R}$
  - {prf:ref}`Ex:Series:SinTaylor`
* - $\cos(x)$
  - $\displaystyle\sum_{n=0}^{\infty}(-1)^n\frac{x^{2n}}{(2n)!}$
  - $\mathbb{R}$
  - {prf:ref}`Ex:Series:CosTaylor`
* - $\displaystyle\frac{1}{1-x}$
  - $\displaystyle\sum_{n=0}^{\infty}x^n$
  - $(-1,1)$
  - {prf:ref}`Ex:Series:GeometricSeries`
* - $\displaystyle\ln(1+x)$
  - $\displaystyle\sum_{n=0}^{\infty}(-1)^n\frac{x^{n+1}}{n+1}$
  - $(-1,1]$
  - {prf:ref}`Ex:Series:PowerSeriesExample2`
* - $\displaystyle\arctan(x)$
  - $\displaystyle\sum_{n=0}^{\infty}(-1)^n\frac{x^{2n+1}}{2n+1}$
  - $[-1,1]$
  - {prf:ref}`Ex:Series:Arctan`
```

The Taylor series of these functions around $x=0$ can be used in many applications, such as finding limits, approximating functions, and evaluating integrals. We will see some of these applications in the next examples.

::::::{prf:example}
:label: Ex:Series:TaylorLimitExp

Using the Taylor series of $e^x$ around $x=0$ we can find for $x\neq 0$ that:

$$
\begin{align*}
\frac{e^x-1-x}{x^2} &= \frac{\displaystyle\sum_{n=0}^{\infty}\frac{x^n}{n!} - 1 - x}{x^2} \\
&= \frac{\left(1+x + \displaystyle\sum_{n=2}^{\infty}\frac{x^n}{n!}\right) - 1 - x}{x^2} \\
&= \frac{\displaystyle\sum_{n=2}^{\infty}\frac{x^n}{n!}}{x^2} \\
&= \displaystyle\sum_{n=2}^{\infty}\frac{x^{n-2}}{n!} \\
&= \frac{1}{2}+\frac{1}{6}x+\frac{1}{24}x^2+\cdots.
\end{align*}
$$

This means that if we take the limit as $x$ approaches $0$, then we have

$$
\begin{align*}
\lim\limits_{x\to 0}\frac{e^x-1-x}{x^2} &= \lim\limits_{x\to 0}\left(\frac{1}{2}+\frac{1}{6}x+\frac{1}{24}x^2+\cdots\right)\\
&=\frac{1}{2}+0+0+\cdots \\
&=\frac{1}{2}.
\end{align*}
$$

::::::

::::::{prf:example}
:label: Ex:Series:TaylorLimitCos

In a similar fashion as in the previous example, we find that

$$
\begin{align*}
&\lim\limits_{x\to 0}\frac{\cos(x)-1+\frac{1}{2}x^2}{x^4}\\
&{}\quad{}= \lim\limits_{x\to 0}\frac{\displaystyle\sum_{n=0}^{\infty}(-1)^n\frac{x^{2n}}{(2n)!}-1+\frac{1}{2}x^2}{x^4} \\
&{}\quad{}= \lim\limits_{x\to 0}\frac{\left(1-\frac{1}{2}x^2+\displaystyle\sum_{n=2}^{\infty}(-1)^n\frac{x^{2n}}{(2n)!}\right)-1+\frac{1}{2}x^2}{x^4} \\
&{}\quad{}= \lim\limits_{x\to 0}\frac{\displaystyle\sum_{n=2}^{\infty}(-1)^n\frac{x^{2n}}{(2n)!}}{x^4} \\
&{}\quad{}= \lim\limits_{x\to 0}\displaystyle\sum_{n=2}^{\infty}(-1)^n\frac{x^{2n-4}}{(2n)!} \\
&{}\quad{}= \lim\limits_{x\to 0}\left(\frac{1}{24}-\frac{1}{720}x^2+\frac{1}{40320}x^4-\cdots\right) \\
&{}\quad{}=\frac{1}{24}-0+0-\cdots \\
&{}\quad{}=\frac{1}{24}.
\end{align*}
$$

::::::

::::::{prf:example}
:label: Ex:Series:TaylorIntegralSin

Using $\sin(x)=\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)!}x^{2n+1}$ for all $x\in\mathbb{R}$ we obtain, using {prf:ref}`Thm:Series:DifferentiationIntegration`, that

$$
\begin{align*}
\int_0^1x\sin(x^3)\,dx
&= \int_0^1x\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)!}(x^3)^{2n+1}\,dx \\
&= \int_0^1x\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)!}x^{6n+3}\,dx \\
&= \int_0^1\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)!}x^{6n+4}\,dx \\
&= \displaystyle\sum_{n=0}^{\infty}\int_0^1\frac{(-1)^n}{(2n+1)!}x^{6n+4}\,dx \\
&= \displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)!}\int_0^1x^{6n+4}\,dx \\
&= \displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)!}\frac{1}{6n+5} \\
&= \frac{1}{5}-\frac{1}{66}+\frac{1}{2040}-\frac{1}{115920}+\cdots
\end{align*}
$$

We can use this series representation of the definite integral to find an approximation of the value of the integral by truncating the series after a finite number of terms. {numref}`Tab:Series:TaylorIntegralSin` shows the approximations of the value of the integral using one, two, three and four term(s).

```{list-table} Approximations of $\displaystyle\int_0^1x\sin(x^3)\,dx$ using the Taylor series of $\sin(x)$ around $x=0$.
:header-rows: 1
:class: mid-align center-align
:name: Tab:Series:TaylorIntegralSin

* - $n$ 
  - $\displaystyle\sum_{k=0}^n\frac{(-1)^k}{(2k+1)!}\frac{1}{6k+5}$
* - $0$
  - $0.200000\ldots$
* - $1$
  - $0.184848\ldots$
* - $2$
  - $0.185338\ldots$
* - $3$
  - $0.185330\ldots$  
```

Note that with $n=1$ we already have an approximation of the value of the integral that is exact to two decimal places, and with $n=2$ we have an approximation of the value of the integral that is exact to three decimal places.

Note that the series $\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)!}\frac{1}{6n+5}$ is alternating. So, using {prf:ref}`Thm:Series:EstimatingSumAlternatingSeries` we have for $n=0,1,2,\ldots$

$$
\left|\int_0^1x\sin(x^3)\,dx-\sum_{k=0}^n\frac{(-1)^k}{(2k+1)!}\frac{1}{6k+5}\right|\leq\frac{1}{(2n+3)!}\frac{1}{6n+11}.
$$

::::::

::::::{prf:example}
:label: Ex:Series:TaylorIntegralExp

Using $e^x=\displaystyle\sum_{n=0}^{\infty}\frac{x^n}{n!}$ for all $x\in\mathbb{R}$ and {prf:ref}`Thm:Series:DifferentiationIntegration`, we obtain that

$$
\begin{align*}
\int_0^{\frac{1}{2}}xe^{-x^4}\,dx
&= \int_0^{\frac{1}{2}}x\displaystyle\sum_{n=0}^{\infty}\frac{(-x^4)^n}{n!}\,dx \\
&= \int_0^{\frac{1}{2}}x\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^nx^{4n}}{n!}\,dx \\
&= \int_0^{\frac{1}{2}}\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^nx^{4n+1}}{n!}\,dx \\
&= \displaystyle\sum_{n=0}^{\infty}\int_0^{\frac{1}{2}}\frac{(-1)^nx^{4n+1}}{n!}\,dx \\
&= \displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{n!}\int_0^{\frac{1}{2}}x^{4n+1}\,dx \\
&= \displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{n!}\frac{1}{4n+2}\left(\frac12\right)^{4n+2}.
\end{align*}
$$

We can use this series representation of the definite integral to find an approximation of the value of the integral by truncating the series after a finite number of terms. {numref}`Tab:Series:TaylorIntegralExp` shows the approximations of the value of the integral using one, two, three and four term(s).

```{list-table} Approximations of $\displaystyle\int_0^{\frac{1}{2}}xe^{-x^4}\,dx$ using the Taylor series of $e^x$ around $x=0$.
:header-rows: 1
:class: mid-align center-align
:name: Tab:Series:TaylorIntegralExp

* - $n$ 
  - $\displaystyle\sum_{k=0}^n\frac{(-1)^k}{k!}\frac{1}{4k+2}\left(\frac12\right)^{4k+2}$
* - $0$
  - $0.125000\ldots$
* - $1$
  - $0.122396\ldots$
* - $2$
  - $0.122445\ldots$
* - $3$
  - $0.122444\ldots$  
```

In this example we have an approximation of the value of the integral that is already exact to three decimal places with $n=1$.

Note that the series $\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{n!}\frac{1}{4n+2}\left(\frac12\right)^{4n+2}$ is alternating. So, using {prf:ref}`Thm:Series:EstimatingSumAlternatingSeries` we have for $n=0,1,2,\ldots$

$$
\begin{align*}
&\left|\int_0^{\frac{1}{2}}xe^{-x^4}\,dx-\sum_{k=0}^n\frac{(-1)^k}{k!}\frac{1}{4k+2}\left(\frac12\right)^{4k+2}\right|\\
&{}\quad\quad{}\leq\frac{1}{(n+1)!}\frac{1}{4n+6}\left(\frac12\right)^{4n+6}.
\end{align*}
$$

::::::

:::{prf:remark}
In {prf:ref}`Ex:Series:TaylorIntegralSin` and {prf:ref}`Ex:Series:TaylorIntegralExp` we used a substitution in the standard Maclaurin series for $\sin(x)$ and $e^x$, respectively.

This is much easier than using the {prf:ref}`Def:Series:TaylorSeries` and taking derivatives of $x\sin(x^3)$ and $xe^{-x^4}$, respectively.
:::

Now we are able to give a proof of the {prf:ref}`Basel problem <Thm:Series:BaselProblem>`.

This proof is based on an *infinite product* for the sine.

:::{admonition} Proof of the {prf:ref}`Basel problem <Thm:Series:BaselProblem>`
:class: tudproof, dropdown

A proof, which might be understandable, is based on the Taylor series of $\displaystyle\frac{\sin(x)}{x}$ and an infinite product. 

The Taylor series of $\displaystyle\frac{\sin(x)}{x}$ is $\displaystyle\sum_{k=0}^{\infty}\frac{(-1)^k}{(2k+1)!}x^{2k}$.

For the infinite product we need to know that the zeros of $\displaystyle\frac{\sin(x)}{x}$ are $x=\pm n\pi$ with $n\in\{1,2,3,\ldots\}$ and that $\displaystyle\lim\limits_{x\to0}\frac{\sin(x)}{x}=1$. Compare with {prf:ref}`Ex:Integration:IntroductionExamplesProductSine`. Then we have:

$$
\frac{\sin(x)}{x}=\prod_{n=1}^{\infty}\left(1-\frac{x}{n\pi}\right)\left(1+\frac{x}{n\pi}\right)
=\prod_{n=1}^{\infty}\left(1-\frac{x^2}{n^2\pi^2}\right).
$$ 

Hence, we have

$$
\sum_{k=0}^{\infty}\frac{(-1)^k}{(2k+1)!}x^{2k}=\prod_{n=1}^{\infty}\left(1-\frac{x^2}{n^2\pi^2}\right).
$$

Comparing the coefficients of $x^2$ we obtain that

$$
-\frac{1}{3!}=-\frac{1}{\pi^2}\sum_{n=1}^{\infty}\frac{1}{n^2}
\quad\Longrightarrow\quad\sum_{n=1}^{\infty}\frac{1}{n^2}=\frac{1}{6}\pi^2.
$$

:::

For other proofs, see {prf:ref}`Ex:Series:FourierExample2` and {prf:ref}`Ex:Series:FourierExample3`. Moreover, in {numref}`Sec:MultivariableIntegration:BaselProblem` we will give two more proofs. 

::::{question}
:columns: 1 1 1 1
:type: multiple-choice
:variant: multiple-select
:admonition:
:class: question
:showanswer:

Which of the following statements are true? Select all that apply.
---
[x] If $f(x)=\displaystyle\sum_{n=0}^{\infty}c_n(x-a)^n$ for $|x-a|<R$ with $R>0$, then necessarily $c_n=\dfrac{f^{(n)}(a)}{n!}$ for $n=0,1,2,\ldots$
> True. By {prf:ref}`Thm:Series:TaylorSeries`, a power series representation of $f$ around $x=a$ must be its Taylor series.

[ ] If $f$ is infinitely differentiable and its Taylor series around $x=a$ converges for all $x\in\mathbb{R}$, then the sum of this series equals $f(x)$ for all $x\in\mathbb{R}$.
> False. Convergence of the series does not guarantee convergence *to $f$*. Consider $f(x)=e^{-1/x^2}$ for $x\neq0$ and $f(0)=0$. All derivatives at $0$ vanish, so its Maclaurin series is identically zero, but $f(x)>0$ for $x\neq0$.

[x] If $\lim\limits_{n\to\infty}R_n(x)=0$ for $|x-a|<R$, then $f$ is equal to the sum of its Taylor series for $|x-a|<R$.
> True. This is {prf:ref}`Thm:Series:TaylorSum`.

[x] For $f(x)=x\sin(x^3)$ we have $f^{(10)}(0)=-\dfrac{10!}{6}$.
> True. Substitution gives $f(x)=x^4-\dfrac{1}{6}x^{10}+\cdots$, so $\dfrac{f^{(10)}(0)}{10!}=-\dfrac{1}{6}$.

[ ] Applying the ratio test to $\displaystyle\sum_{n=0}^{\infty}\frac{x^n}{n!}$ is sufficient to conclude that this series equals $e^x$ for all $x\in\mathbb{R}$.
> False. The ratio test only shows that the series converges for all $x$. To show that its sum is $e^x$, you also need $R_n(x)\to0$, see {prf:ref}`Ex:Series:ExpTaylorConvergence`.
^^^
= Well done! You distinguished between having a Taylor series, convergence of that series, and convergence to the function.
> Not quite: at least one selected statement is false. Does convergence of a series tell you what its sum is?
! You are on the right track, but at least one true statement is missing. Check each remaining option against the theorems in this section.
& Not quite yet: you selected a false statement and missed a true one. Revisit Taylor's theorem and the role of the remainder $R_n(x)$.
---
::::

Before we turn our attention to a special set of functions and their Taylor series in the next section, let's practice with some exercises.

## Grasple exercises

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/6159ed73-04ff-4de5-b358-0438b9d0514f?id=64961
:label: Grasple:64961
:dropdown:
:description: Determine the first coefficients of the Taylor series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/7cbe4e45-d7a2-4227-a12e-f7056ed761be?id=64956
:label: Grasple:64956
:dropdown:
:description: Find the fourth-order Taylor polynomial.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/266fd999-5979-490d-920e-b234cfe782b8?id=64964
:label: Grasple:64964
:dropdown:
:description: Determine the coefficients of the Taylor series.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/de2f3df0-1191-460e-995c-7487d57df5b7?id=64965
:label: Grasple:64965
:dropdown:
:description: Find the expansions of the function around two different points with different intervals of convergence.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/2c7c80ef-695d-481f-8f79-8552d87908fd?id=64639
:label: Grasple:64639
:dropdown:
:description: Find a Taylor polynomial of the third derivative of the function.

::::

### Applications of Taylor series

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/f87b9754-22ab-48b3-b811-9b7badfd1129?id=64959
:label: Grasple:64959
:dropdown:
:description: Use Taylor series to evaluate the limit.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/ef42c8e3-c4c6-46fb-956e-604d2dcb6428?id=64982
:label: Grasple:64982
:dropdown:
:description: Use Taylor series to evaluate the limit.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/a9521dbf-3944-4c26-abb2-44ed927f2d30?id=64944
:label: Grasple:64944
:dropdown:
:description: Use Taylor series to evaluate the limit.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/1cf1ca07-b88c-4d8b-a14a-e379fad7ae67?id=79646
:label: Grasple:79646
:dropdown:
:description: Use Taylor series to evaluate the limit.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/bc8806f3-de1a-4532-b265-502fc7ffd31d?id=79647
:label: Grasple:79647
:dropdown:
:description: Use Taylor series to evaluate the limit.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/14ff2ef0-41aa-464c-a309-c31a3623af2c?id=64960
:label: Grasple:64960
:dropdown:
:description: Use Taylor series to evaluate the limit.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/3fb95caa-77b9-4b2a-b966-118e6a8f7d57?id=64943
:label: Grasple:64943
:dropdown:
:description: Find $a$ and $b$ such that the limit is correct.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/52078a5e-69e7-4dfe-b989-e935bbdf81be?id=64974
:label: Grasple:64974
:dropdown:
:description: Find an approximation of an integral of the form $\displaystyle\int_0^1e^{ax^2}\,dx$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/07cd720b-b88a-440b-8ade-46c6829e2cd9?id=75261
:label: Grasple:75261
:dropdown:
:description: Find an approximation of the integral $\displaystyle\int_0^1\sin(x^3)\,dx$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/2337ddbf-dcd9-4964-b6b6-2af98494d975?id=75257
:label: Grasple:75257
:dropdown:
:description: Find an approximation of the integral $\displaystyle\int_{-1}^1e^{-x^2}\,dx$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/928b48d5-3d97-49e3-b10a-744ca9a8dcba?id=64957
:label: Grasple:64957
:dropdown:
:description: Find an approximation of the integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/faa9f838-2d06-42e0-818b-53a856a7c5b4?id=64976
:label: Grasple:64976
:dropdown:
:description: Find an approximation of the integral.

::::
