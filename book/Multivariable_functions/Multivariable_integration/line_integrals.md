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

Let us consider an example.

:::::{prf:example}
:label: Ex:MultiplevariableIntegration:LineIntegralR2Example1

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

As a physical interpretation of the above example the function $\rho(x,y)=1+xy^2$ could be seen as a mass density function for the metal wire $\mathcal{C}$. Then the integral $\displaystyle\int_{\mathcal{C}}\rho(x,y)\,ds$ denotes the (total) mass of the wire $\mathcal{C}$.

Then the **center of mass** is located at the point $(\overline{x},\overline{y})$ with

$$
\overline{x}=\frac{1}{m}\int_{\mathcal{C}}x\,\rho(x,y)\,ds\quad\text{and}\quad\overline{y}=\frac{1}{m}\int_{\mathcal{C}}y\,\rho(x,y)\,ds,
$$

where $m=\displaystyle\int_{\mathcal{C}}\rho(x,y)\,ds$ denotes the (total) mass of $\mathcal{C}$.

In the following example we consider a geometric application.

:::::{prf:example}
:label: Ex:MultiplevariableIntegration:LineIntegralR2Example2

A landscape architect has designed a wall in the shape of a catenary (curve), with the height varying from 1 metre at the endpoints to 3 metres in the middle. The shape of the wall is given by $y=\cosh(x)$ between $x=-2$ and $x=2$. The height of the wall changes linearly, which implies that $f(x,y)=3-|x|$ denotes the height. See Figure...

:::{todo}
Een plaatje van de muur.
:::

In order to paint the wall one needs to know how many paint is needed. So, one needs to find the area of the wall. This area is given by the integral $\displaystyle\int_{\mathcal{C}}f(x,y)\,ds$ with $\mathcal{C}$ the catenary curve $y=\cosh(x)$ with $-2\leq x\leq2$. 

A parametrisation of $\mathcal{C}$ is $\mathbf{r}(t)=\begin{pmatrix}t\\\cosh(t)\end{pmatrix}$ with $-2\leq t\leq2$. Then we have $\mathbf{r}'(t)=\begin{pmatrix}1\\\sinh(t)\end{pmatrix}$ and therefore $\|\mathbf{r}'(t)\|=\sqrt{1^2+\sinh^2(t)}=\sqrt{\cosh^2(t)}=\cosh(t)$.

Then the area of the wall is given by

$$
\begin{align*}
\int_{\mathcal{C}}f(x,y)\,ds&=\int_{\mathcal{C}}(3-|x|)\,ds\\
&=\int_{-2}^2(3-|t|)\cosh(t)\,dt\\
&=2\int_0^2(3-t)\cosh(t)\,dt.
\end{align*}
$$

Now we use integration by parts to find that

$$
\int t\cosh(t)\,dt=t\sinh(t)-\int\sinh(t)\,dt=t\sinh(t)-\cosh(t)+C.
$$
 
We conclude that

$$
\begin{align*}
\int_0^2(3-t)\cosh(t)\,dt&=3\sinh(t)\eval{0}{2}-\evalLR{t\sinh(t)-\cosh(t)}{0}{2}\\
&=3\sinh(2)-2\sinh(2)+\cosh(2)-1\\
&=\sinh(2)+\cosh(2)-1\\
&=e^2-1,
\end{align*}
$$

since

$$
\sinh(2)=\frac{e^2-e^{-2}}{2}+\frac{e^2+e^{-2}}{2}=e^2.
$$

Finally, we have

$$
\int_{\mathcal{C}}f(x,y)\,ds=2(e^2-1)\approx12.78.
$$

This implies that the area of (one side of) the wall is approximately $12.78\,\text{m}^2$.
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
:label: Ex:MultiplevariableIntegration:LineIntegralR3Example1

Consider the **twisted cubic** $\mathcal{C}$ given by $\mathbf{r}(t)=\begin{pmatrix}t\\t^2\\t^3\end{pmatrix}$ with $0\leq t\leq1$. Then we have

Note that $\mathbf{r}'(t)=\begin{pmatrix}1\\2t\\3t^2\end{pmatrix}$ and therefore $\|\mathbf{r}'(t)\|=\sqrt{1+4t^2+9t^4}$.

Then $\displaystyle\int_{\mathcal{C}}(2x+9z)\,ds$ is given by

$$
\begin{align*}
\int_{\mathcal{C}}(2x+9z)\,ds&=\int_0^1(2t+9t^3)\sqrt{1+4t^2+9t^4}\,dt\\
&=\frac{1}{6}(1+4t^2+9t^4)^{\frac{3}{2}}\eval{0}{1}\\
&=\frac{1}{16}(14\sqrt{14}-1).
\end{align*}
$$

:::::

:::::{prf:example}
:label: Ex:MultiplevariableIntegration:LineIntegralR3Example2

Consider the helix $\mathcal{C}$ given by $\mathbf{r}(t)=\begin{pmatrix}\cos(t)\\\sin(t)\\t\end{pmatrix}$ with $0\leq t\leq10\pi$.

Note that $\mathbf{r}'(t)=\begin{pmatrix}-\sin(t)\\\cos(t)\\1\end{pmatrix}$ and therefore $\|\mathbf{r}'(t)\|=\sqrt{(-\sin(t))^2+(\cos(t))^2+1^2}=\sqrt{2}$.

Then $\displaystyle\int_{\mathcal{C}}(12\pi-z)\,ds$ is given by

$$
\begin{align*}
\int_{\mathcal{C}}(12\pi-z)\,ds&=\int_0^{10\pi}(12\pi-t)\sqrt{2}\,dt\\
&=\evalLR{12\pi t-\frac{1}{2}t^2}{0}{10\pi}\\
&=\sqrt{2}(120\pi^2-50\pi^2)\\
&=70\pi^2\sqrt{2}.
\end{align*}
$$

:::::

For a line integral in $\mathbb{R}^3$ a geometric interpretation as in {prf:ref}`Ex:MultiplevariableIntegration:LineIntegralR2Example2` is not possible. However, just as in {numref}`Sec:MultivariableIntegration:TripeIntegrals`, if $\rho(x,y,z)\geq0$ denotes a mass density function, then $\displaystyle\int_{\mathcal{C}}\rho(x,y,z)\,ds$ is the (total) mass of the curve $\mathcal{C}$.

In {prf:ref}`Ex:MultiplevariableIntegration:LineIntegralR3Example1` and {prf:ref}`Ex:MultiplevariableIntegration:LineIntegralR3Example2` the functions $2x+9z$ and $12\pi-z$ can be seen as such a mass density function. Then the line integrals denote the (total) mass of the twisted cubic and the helix, respectively.

If $\rho(x,y,z)=1$ the (total) mass of the curve $\mathcal{C}$ equals its arc length as we have seen.

Otherwise, similar to what we have seen in {numref}`Sec:MultivariableIntegration:TripeIntegrals` the **centre of mass** of $\mathcal{C}$ is located at the point $(\overline{x},\overline{y},\overline{z})$ with
 
$$
\begin{align*}
&\overline{x}=\frac{1}{m}\int_{\mathcal{C}}x\,\rho(x,y,z)\,ds,\quad\overline{y}=\frac{1}{m}\int_{\mathcal{C}}y\,\rho(x,y,z)\,ds\\
&{}\quad\text{and}\quad\overline{z}=\frac{1}{m}\int_{\mathcal{C}}z\,\rho(x,y,z)\,ds,
\end{align*}
$$

where $m=\displaystyle\int_{\mathcal{C}}\rho(x,y,z)\,ds$ denotes the (total) mass of $\mathcal{C}$.

## Grasple exercises

### Line integrals in $\mathbb{R}^2$

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/c941b261-fef7-47df-8f75-80223a0cde73?id=60739
:label: Grasple:60739
:dropdown:
:description: Use different parametrisations to evaluate the line integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/9aafe31c-9348-4e4e-80fb-00dc6bc6abbc?id=60714
:label: Grasple:60714
:dropdown:
:description: Find the moment of inertia of the curve.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/1a9983d5-4559-4aac-8216-0a078441cffa?id=60738
:label: Grasple:60738
:dropdown:
:description: Evaluate the line integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/5b98f7e2-216c-4fd5-9ff3-f789efb0f504?id=118518
:label: Grasple:118518
:dropdown:
:description: Evaluate the line integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/197cac69-fd6a-4337-abae-d15a2f42d031?id=60710
:label: Grasple:60710
:dropdown:
:description: Evaluate the line integral.

::::

### Line integrals in $\mathbb{R}^3$

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/907f215e-8e73-4f28-b7b2-ea34d184b093?id=60715
:label: Grasple:60715
:dropdown:
:description: Find the (total) mass of the wire.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/4996f72d-32af-4fa9-bd1d-492716a5b9bf?id=60705
:label: Grasple:60705
:dropdown:
:description: Find the moment of inertia of the curve.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/c1b65b63-5274-4c11-9353-ace1b792e56b?id=60712
:label: Grasple:60712
:dropdown:
:description: Evaluate the line integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/a11a52fa-b262-4da5-bb71-428e228c8c93?id=60744
:label: Grasple:60744
:dropdown:
:description: Evaluate the line integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/e3fe55dd-5a31-4452-93ea-3d485cf736c3?id=60708
:label: Grasple:60708
:dropdown:
:description: Find the (total) mass of the curve.

::::
