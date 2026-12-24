(Sec:MultivariableIntegration:LineIntegrals)=

# Line integrals

In this section we cover:

- Line integral of scalar functions
- Rules of calculation
- Arc length as an example/application

## Introduction

A **line integral of a scalar function** generalises a single integral as follows. Instead of integrating the function values on an interval, we integrate those on a curve. These integrals are called *line integrals*, although *curve integrals* would be better terminology.

We start with line integrals in $\mathbb{R}^2$ and later generalise to line integrals in $\mathbb{R}^3$.

## Line integrals in $\mathbb{R}^2$

In {numref}`Section:ArcLength` we obtained the arc length of a curve $\mathcal{C}$ with regular parametrisation $\mathbf{r}(t)$ for $a\leq t\leq b$. Similarly, we divide the interval $[a,b]$ into $N$ subintervals of equal width $\Delta t=\dfrac{b-a}{N}$ and let $\Delta s_n$ denote the arc length of $\mathcal{C}$ between $\mathbf{r}(t_{n-1})$ and $\mathbf{r}(t_n)$. Then we choose any point $t_n^*$ in $[t_{n-1},t_n]$ that corresponds to a *sample point* $(x_n^*,y_n^*)$ in $\mathbb{R}^2$. Now if $f$ is any function of two variables whose domain includes the curve $\mathcal{C}$, we evaluate $f$ at the point $(x_n^*,y_n^*)$, multiply by the length $\Delta s_n$ of the subarc, and form the sum

$$
\sum_{n=1}^Nf(x_n^*,y_n^*)\Delta s_n.
$$

This is similar to a Riemann sum. See {numref}`Subsec:RiemannSums`. Then we take the limit $N\to\infty$ which leads to the following definition.

::::::{prf:definition} 
:label: Def:MultivariableIntegration:LineIntegralR2

Let $\mathcal{C}$ be a curve in $\mathbb{R}^2$ with a continuous parametrisation $\mathbf{r}(t)$ for $t\in [a,b]$ that covers all except possibly finitely many points on the curve exactly once. Then the **line integral** of $f$ along the curve $\mathcal{C}$ is equal to the limit

$$
\int_{\mathcal{C}}f(x,y)\,ds=\lim_{N\rightarrow\infty}\sum_{n=1}^Nf(x_n^*,y_n^*)\Delta s_n,
$$

with $\Delta t=\dfrac{b-a}{N}$ and $t_n=a+n\Delta t$, provided that this limit exists.

::::::

Note that if $f(x,y)=1$ for all $(x,y)$ on the curve $\mathcal{C}$ this definition coincides with that of the arc length $L$ of the curve $\mathcal{C}$. In fact, we have

$$
L=\int_{\mathcal{C}}ds=\int_a^b\|\mathbf{r}'(t)\|\,dt.
$$

Similarly as for the arc length, the computation of a line integral is given by the following theorem.

::::::{prf:theorem} 
:label: Thm:MultivariableIntegration:LineIntegralR2Compute

Let $\mathcal{C}$ be a curve in $\mathbb{R}^2$ with a regular parametrisation $\mathbf{r}(t)$ for $t\in [a,b]$ that covers all except possibly finitely many points on the curve exactly once. Then the line integral of $f$ along the curve $\mathcal{C}$ can be evaluated as

$$
\int_{\mathcal{C}}f(x,y)\,ds=\int_a^b f(\mathbf{r}(t))\|\mathbf{r}'(t)\|\,dt.
$$

::::::

For piecewise regular curves, we can break the curve into regular pieces, evaluate the line itegral of each piece and add them back together.

::::::{prf:theorem} 
:label: Thm:ArcLength:RegularPiecewiseR2

Let $\mathcal{C}$ be a curve in $\mathbb{R}^2$. Suppose that $\mathcal{C}$ can be written as $\mathcal{C}=\mathcal{C}_1\cup\mathcal{C}_2\cup\ldots\cup\mathcal{C}_n$, where each $\mathcal{C}_i$ is a curve with a regular parametrisation $\mathbf{r}_i(t)$ for $a_i\leq t\leq b_i$ in such a way that $\mathbf{r}_i(b_i)=\mathbf{r}_{i+1}(a_i)$ for $1\leq i\leq n-1$, i.e. the end point of $\mathcal{C}_i$ is the start point of $\mathcal{C}_{i+1}$. Then the line integral of $f$ along the curve $\mathcal{C}$ is given by

$$
\int_{\mathcal{C}}f(x,y)\,ds=\sum_{i=1}^n \int_{\mathcal{C_i}}f(x,y)\,ds.
$$

::::::

:::::{prf:example}
:label: Ex:MultiplevariableIntegration:LineIntegralR2Example

Consider the semicircle $\mathcal{C}$ given by $\mathbf{r}(t)=\begin{pmatrix}\cos(t)\\\sin(t)\end{pmatrix}$ with $-\frac{1}{2}\pi\leq t\leq\frac{1}{2}\pi$. See Figure...

:::{todo}
Plaatje van de halve cirkel.
:::

Note that $\mathbf{r}'(t)=\begin{pmatrix}-\sin(t)\\\cos(t)\end{pmatrix}$ and therefore $\|\mathbf{r}'(t)\|=\sqrt{(-\sin(t))^2+(\cos(t))^2}=1$.

Then $\displaystyle\int_{\mathcal{C}}(1+xy^2)\,ds$ is given by

$$
\begin{align*}
\int_{\mathcal{C}}(1+xy^2)\,ds&=\int_{-\frac{1}{2}\pi}^{\frac{1}{2}\pi}(2+\cos(t)\sin^2(t))\,dt\\
&=\evalLR{2t+\frac{1}{3}\sin^3(t)}{-\frac{1}{2}\pi}{\frac{1}{2}\pi}\\
&=2\pi+\frac{2}{3}.
\end{align*}
$$

:::::

## Line integrals in $\mathbb{R}^3$

Line integrals in $\mathbb{R}^3$ are similar to those in $\mathbb{R}^2$. Now every point $t_n^*$ in $[t_{n-1},t_n]$ corresponds to a *sample point* $(x_n^*,y_n^*,z_n^*)$ in $\mathbb{R}^3$. Then, if $f$ is any function of three variables whose domain includes the curve $\mathcal{C}$, we evaluate $f$ at the point $(x_n^*,y_n^*,z_n^*)$, multiply by the length $\Delta s_n$ of the subarc, and form the sum

$$
\sum_{n=1}^Nf(x_n^*,y_n^*,z_n^*)\Delta s_n.
$$

This is similar to a Riemann sum. See {numref}`Subsec:RiemannSums`. Then we take the limit $N\to\infty$ which leads to the following definition.

::::::{prf:definition} 
:label: Def:MultivariableIntegration:LineIntegralR3

Let $\mathcal{C}$ be a curve in $\mathbb{R}^3$ with a continuous parametrisation $\mathbf{r}(t)$ for $t\in [a,b]$ that covers all except possibly finitely many points on the curve exactly once. Then the **line integral** of $f$ along the curve $\mathcal{C}$ is equal to the limit

$$
\int_{\mathcal{C}}f(x,y,z)\,ds=\lim_{N\rightarrow\infty}\sum_{n=1}^Nf(x_n^*,y_n^*,z_n^*)\Delta s_n,
$$

with $\Delta t=\dfrac{b-a}{N}$ and $t_n=a+n\Delta t$, provided that this limit exists.

::::::

Note that if $f(x,y,z)=1$ for all $(x,y,z)$ on the curve $\mathcal{C}$ this definition coincides with that of the arc length $L$ of the curve $\mathcal{C}$. In fact, we have

$$
L=\int_{\mathcal{C}}ds=\int_a^b\|\mathbf{r}'(t)\|\,dt.
$$

Similarly as for the arc length, the computation of a line integral is given by the following theorem.

::::::{prf:theorem} 
:label: Thm:MultivariableIntegration:LineIntegralR3Compute

Let $\mathcal{C}$ be a curve in $\mathbb{R}^3$ with a regular parametrisation $\mathbf{r}(t)$ for $t\in [a,b]$ that covers all except possibly finitely many points on the curve exactly once. Then the line integral of $f$ along the curve $\mathcal{C}$ can be evaluated as

$$
\int_{\mathcal{C}}f(x,y,z)\,ds=\int_a^b f(\mathbf{r}(t))\|\mathbf{r}'(t)\|\,dt.
$$

::::::

For piecewise regular curves, we can break the curve into regular pieces, evaluate the line itegral of each piece and add them back together.

::::::{prf:theorem} 
:label: Thm:ArcLength:RegularPiecewiseR3

Let $\mathcal{C}$ be a curve in $\mathbb{R}^3$. Suppose that $\mathcal{C}$ can be written as $\mathcal{C}=\mathcal{C}_1\cup\mathcal{C}_2\cup\ldots\cup\mathcal{C}_n$, where each $\mathcal{C}_i$ is a curve with a regular parametrisation $\mathbf{r}_i(t)$ for $a_i\leq t\leq b_i$ in such a way that $\mathbf{r}_i(b_i)=\mathbf{r}_{i+1}(a_i)$ for $1\leq i\leq n-1$, i.e. the end point of $\mathcal{C}_i$ is the start point of $\mathcal{C}_{i+1}$. Then the line integral of $f$ along the curve $\mathcal{C}$ is given by

$$
\int_{\mathcal{C}}f(x,y,z)\,ds=\sum_{i=1}^n \int_{\mathcal{C_i}}f(x,y,z)\,ds.
$$

::::::

:::::{prf:example}
:label: Ex:MultiplevariableIntegration:LineIntegralR3Example

Consider the helix $\mathcal{C}$ given by $\mathbf{r}(t)=\begin{pmatrix}\cos(t)\\\sin(t)\\t\end{pmatrix}$ with $0\leq t\leq2\pi$.

Note that $\mathbf{r}'(t)=\begin{pmatrix}-\sin(t)\\\cos(t)\\1\end{pmatrix}$ and therefore $\|\mathbf{r}'(t)\|=\sqrt{(-\sin(t))^2+(\cos(t))^2+1^2}=\sqrt{2}$.

Then $\displaystyle\int_{\mathcal{C}}x\cos(z)\,ds$ is given by

$$
\begin{align*}
\int_{\mathcal{C}}x\cos(z)\,ds&=\int_0^{2\pi}\cos(t)\cos(t)\sqrt{2}\,dt\\
&=\sqrt{2}\int_0^{2\pi}\cos^2(t)\,dt\\
&=\frac{1}{2}\sqrt{2}\int_0^{2\pi}(1+\cos(2t))\,dt\\
&=\frac{1}{2}\sqrt{2}\evalLR{t+\frac{1}{2}\sin(2t)}{0}{2\pi}\\
&=\pi\sqrt{2}.
\end{align*}
$$

:::::
