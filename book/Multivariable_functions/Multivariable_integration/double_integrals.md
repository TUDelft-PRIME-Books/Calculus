(Sec:MultivariableIntegration:DoubleIntegrals)=

# Double integrals

In this section we cover:

- Double integrals
- Riemann sums
- Repeated integral and Fubini's theorem
- Rules of calculation
- Improper double integrals (discontinuous integrand)
- General regions
- Changing order of integration

## Introduction

In {numref}`Chapter:Integration` we introduced single integrals by considering the *area* between the $x$-axis and the graph of a positive function. See {prf:ref}`Def:Integration:DefiniteIntegral`.

In this chapter we start by considering the *volume* between a rectangular domain in the $xy$-plane and the graph of a positive function of the two variables $x$ and $y$.

## Volumes

Consider a function $f$ of two variables defined on a closed rectangle

$$
R=[a,b]\times[c,d]=\{(x,y)\,|\,a\leq x\leq b,\;c\leq y\leq d\}
$$

and first suppose that $f(x,y)\geq0$. The graph of $f$ is a surface with equation $z=f(x,y)$.

Let $S$ be the solid that lies above $R$ and under the graph of $f$, that is

$$
S=\{(x,y,z)\in\mathbb{R}^3\,|\,0\leq z\leq f(x,y),\;(x,y)\in R\}.
$$

Now we want to find the volume of $S$.

The first step is to divide the rectangle $R$ into subrectangles. This is accomplished by dividing the interval $[a,b]$ into $m$ subintervals $[x_{i-1},x_i]$ of equal width $\Delta x=(b-a)/m$ and dividing the interval $[c,d]$ into $n$ subintervals $[y_{j-1},y_j]$ of equal width $\Delta y=(d-c)/n$.

```{figure} Images/rectangle.png
---
width: 75%
name: rectangle
align: center
---
The division of the rectangle $[a,b]\times[c,d]$ into subrectangles.
```

Consider the subrectangles

$$
R_{ij}=[x_{i-1},x_i]\times[y_{j-1},y_j]=\{(x,y)\,|\,x_{i-1}\leq x\leq x_i,\;y_{j-1}\leq y\leq y_j\},
$$

```{figure} Images/riemann1.png
---
width: 50%
name: riemann1
align: right
---
A double Riemann sum.
```

each with area $\Delta A=\Delta x\,\Delta y$. If we choose a **sample point** $(x_{ij}^*,y_{ij}^*)$ in each subrectangle $R_{ij}$, then the volume of $S$ can be approximated by the sum of the volumes of rectangular boxes with height $f(x_{ij}^*,y_{ij}^*)$:

$$
\sum_{i=1}^m\sum_{j=1}^nf(x_{ij}^*,y_{ij}^*)\Delta A.
$$ 
 
This is called a **double Riemann sum**.

:::::{prf:definition}
:label: Def:MultivariableIntegration:DoubleIntegral
The **double integral** of $f$ over the rectangle $R$ is

$$
\iint\limits_Rf(x,y)\,dA=\lim\limits_{m\to\infty}\lim\limits_{n\to\infty}\sum_{i=1}^m\sum_{j=1}^nf(x_{ij}^*,y_{ij}^*)\Delta A.
$$

:::::

```{figure} Images/riemann2.png
---
width: 75%
name: riemann2
align: center
---
The limit of a double Riemann sum.
```

In order to be able to evaluate double integrals, we consider *Fubini's theorem*, which interprets a double integrals in terms of two *iterated integrals*.

## Fubini's theorem

:::::{prf:theorem}
:label: Thm:MultivariableIntegration:Fubini

If $f$ is continuous on the rectangle

$$
R=[a,b]\times[c,d]=\{(x,y)\,|\,a\leq x\leq b,\;c\leq y\leq d\},
$$

then we have:

$$
\iint\limits_Rf(x,y)\,dA=\int_a^b\int_c^df(x,y)\,dy\,dx=\int_c^d\int_a^bf(x,y)\,dx\,dy.
$$
 
More generally, this is true if we assume that $f$ is bounded on $R$, $f$ is discontinuous only on a finite number of smooth curves, and the iterated integrals exist.
:::::

:::{note}
We will not prove this theorem. However, compare with {prf:ref}`Thm:Series:SummationIntegration`.

The integrals $\displaystyle\int_a^b\int_c^df(x,y)\,dy\,dx$ and $\displaystyle\int_c^d\int_a^bf(x,y)\,dx\,dy$ are called **iterated integrals**.
:::

Let us consider an example.

:::::{prf:example}
:label: Ex:MultivariableIntegration:FubiniExample1

We evaluate $\displaystyle\iint\limits_R(x-3y^2)\,dA$, where $R=[0,2]\times[1,2]$.

We have

$$
\begin{align*}
\iint\limits_R(x-3y^2)\,dA&=\int_0^2\int_1^2(x-3y^2)\,dy\,dx\\
&=\int_0^2\evalLR{xy-y^3}{y=1}{2}\,dx\\
&=\int_0^2(x-7)\,dx\\
&=\evalLR{\frac{1}{2}x^2-7x}{x=0}{2}\\
&=-12
\end{align*}
$$

and

$$
\begin{align*}
\iint\limits_R(x-3y^2)\,dA&=\int_1^2\int_0^2(x-3y^2)\,dx\,dy\\
&=\int_1^2\evalLR{\frac{1}{2}x^2-3xy^2}{x=0}{2}\,dy\\
&=\int_1^2\left(2-6y^2\right)\,dy\\
&=\evalLR{2y-2y^3}{y=1}{2}\\
&=-12.
\end{align*}
$$

:::::

In the above example the order of integration is quite similar. This is not always true. Sometimes one order is much easier to apply than the other as we will see in the following example.

:::::{prf:example}
:label: Ex:MultivariableIntegration:FubiniExample2

Consider $\displaystyle\iint\limits_Ry\sin(xy)\,dA$, where $R=[1,2]\times[0,\pi]$.

We have

$$
\begin{align*}
\iint\limits_Ry\sin(xy)\,dA&=\int_0^{\pi}\int_1^2y\sin(xy)\,dx\,dy\\
&=\int_0^{\pi}\evalLR{-\cos(xy)}{x=1}{2}\,dy\\
&=\int_0^{\pi}\left(\cos(x)-\cos(2x)\right)\,dx\\
&=\evalLR{\sin(x)-\frac{1}{2}\sin(2x)}{x=0}{\pi}\\
&=0.
\end{align*}
$$

Here the other order is much more difficult. Using integration by parts we have

$$
\begin{align*}
\int y\sin(xy)\,dy&=-\frac{y}{x}\cos(xy)+\frac{1}{x}\int\cos(xy)\,dy\\
&=-\frac{y}{x}\cos(xy)+\frac{1}{x^2}\sin(xy)+C.
\end{align*}
$$
 
Hence, we have:

$$
\begin{align*}
\iint\limits_Ry\sin(xy)\,dA&=\int_1^2\int_0^{\pi}y\sin(xy)\,dy\,dx\\
&=\int_1^2\evalLR{-\frac{y}{x}\cos(xy)+\frac{1}{x^2}\sin(xy)}{y=0}{\pi}\\
&=\int_1^2\left(-\frac{\pi}{x}\cos(\pi x)+\frac{1}{x^2}\sin(\pi x)\right)\,dx.
\end{align*}
$$
 
Note that $-\displaystyle\frac{1}{x}\sin(\pi x)$ is an antiderivative, since using the chain rule we have: 
 
$$
\displaystyle\frac{d}{dx}\left(-\frac{1}{x}\sin(\pi x)\right)=-\frac{\pi}{x}\cos(\pi x)+\frac{1}{x^2}\sin(\pi x).
$$ 
 
Hence:

$$
\begin{align*}
\iint\limits_Ry\sin(xy)\,dA&=\int_1^2\int_0^{\pi}y\sin(xy)\,dy\,dx\\
&=\int_1^2\left(-\frac{\pi}{x}\cos(\pi x)+\frac{1}{x^2}\sin(\pi x)\right)\,dx\\
&=\evalLR{-\frac{1}{x}\sin(\pi x)}{x=1}{2}\\
&=\sin(\pi)-\frac{1}{2}\sin(2\pi)\\
&=0.
\end{align*}
$$

:::::

## Average value

In {prf:ref}`Thm:Integration:MeanValueTheorem` we have seen that the average value of a function $f$ of one variable defined on an interval $[a,b]$ is

$$
\frac{1}{b-a}\int_a^bf(x)\,dx.
$$

Similarly, we have: the average value of a function $f$ of two variables defined on a rectangle $R$ is 

$$
\frac{1}{\text{area}(R)}\iint\limits_Rf(x,y)\,dA.
$$

:::{prf:example}
:label: Ex:MultivariableIntegration:DoubleIntegralsAverageValue

Consider a metal plate $D=[0,2]\times[0,1]$, where the temperature $T$ (in ${}^{\circ}\text{C}$) in each point $(x,y)\in D$ is given by $T(x,y)=10+3x+2y$. Then we have: $\text{area}(D)=2\cdot1=2$ and

$$
\begin{align*}
\iint_D\left(10+3x+2y\right)\,dA&=\int_0^2\int_0^1\left(10+3x+2y\right)\,dy\,dx\\
&=\int_0^2\evalLR{10y+3xy+y^2}{y=0}{1}\,dx\\
&=\int_0^2\left(10+3x+1\right)\,dx\\
&=\evalLR{11x+\frac{3}{2}x^2}{x=0}{2}\\
&=22+6\\
&=28.
\end{align*}
$$

Hence, the average temperature in $D$ equals $\dfrac{28}{2}=14^{\circ}\text{C}$.

:::

(Sec:MultivariableIntegration:RiemannZetaFunction1)=

## The Riemann zeta function

In {numref}`Sec:Series:RiemannZetaFunction` we studied the Riemann zeta function $\zeta(s)$ defined by $\zeta(s)=\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^s}$. We have seen that

$$
\zeta(2)=\sum_{n=1}^{\infty}\frac{1}{n^2}=\frac{1}{6}\pi^2\quad\text{and}\quad\zeta(4)=\sum_{n=1}^{\infty}\frac{1}{n^4}=\frac{1}{90}\pi^4.
$$

Furthermore, $\zeta(3)\approx1.20206$ denotes Apéry's constant.

These values have nice representations as a "double integral". For instance, we have

$$
\int_0^1\int_0^1\frac{dx\,dy}{1-xy}=\zeta(2)=\frac{1}{6}\pi^2.
$$

Using the series representation $\displaystyle\frac{1}{1-xy}=\sum_{n=0}^{\infty}(xy)^n$ for $|xy|<1$ we obtain

$$
\begin{align*}
\int_0^1\int_0^1\frac{dx\,dy}{1-xy}&=\int_0^1\int_0^1\sum_{n=0}^{\infty}(xy)^n\,dx\,dy\\
&=\sum_{n=0}^{\infty}\left(\int_0^1x^n\,dx\right)\left(\int_0^1y^n\,dy\right)\\
&=\sum_{n=0}^{\infty}\frac{1}{(n+1)^2}\\
&=\sum_{n=1}^{\infty}\frac{1}{n^2}\\
&=\zeta(2)\\
&=\frac{1}{6}\pi^2.
\end{align*}
$$

In {numref}`Sec:Series:RiemannZetFunctionApplications` we have seen that

$$
\int_0^1x^n\ln(x)\,dx=-\frac{1}{(n+1)^2},\quad n=0,1,2,\ldots
$$

Now we have

$$
\int_0^1\int_0^1\frac{\ln(xy)}{1-xy}\,dx\,dy=\int_0^1\int_0^1\frac{\ln(x)+\ln(y)}{1-xy}\,dx\,dy.
$$

By symmetry, this implies that 

$$
\int_0^1\int_0^1\frac{\ln(x)}{1-xy}\,dx\,dy=\frac{1}{2}\int_0^1\int_0^1\frac{\ln(xy)}{1-xy}\,dx\,dy=\int_0^1\int_0^1\frac{\ln(y)}{1-xy}\,dx\,dy.
$$

Now we have

$$
\begin{align*}
\int_0^1\int_0^1\frac{\ln(x)}{1-xy}\,dx\,dy&=\int_0^1\int_0^1\ln(x)\sum_{n=0}^{\infty}(xy)^n\,dx\,dy\\
&=\sum_{n=0}^{\infty}\left(\int_0^1x^n\ln(x)\,dx\right)\left(\int_0^1y^n\,dy\right)\\
&=-\sum_{n=0}^{\infty}\frac{1}{(n+1)^2}\cdot\frac{1}{n+1}\\
&=-\sum_{n=0}^{\infty}\frac{1}{(n+1)^3}\\
&=-\sum_{n=1}^{\infty}\frac{1}{n^3}\\
&=-\zeta(3).
\end{align*}
$$

This implies that $\displaystyle\int_0^1\int_0^1\frac{\ln(xy)}{1-xy}\,dx\,dy=-2\zeta(3)$. 

Similarly, we have

$$
\begin{align*}
\int_0^1\int_0^1\frac{\ln(x)\ln(y)}{1-xy}\,dx\,dy&=\int_0^1\int_0^1\ln(x)\ln(y)\sum_{n=1}^{\infty}(xy)^n\\
&=\sum_{n=0}^{\infty}\left(\int_0^1x^n\ln(x)\,dx\right)\left(\int_0^1y^n\ln(y)\,dy\right)\\
&=\sum_{n=0}^{\infty}\frac{1}{(n+1)^2}\cdot\frac{1}{(n+1)^2}\\
&=\sum_{n=0}^{\infty}\frac{1}{(n+1)^4}\\
&=\sum_{n=1}^{\infty}\frac{1}{n^4}\\
&=\zeta(4)\\
&=\frac{1}{90}\pi^4.
\end{align*}
$$

Similarly, using the series representation $\displaystyle\frac{1}{1-x^2y^2}=\sum_{n=0}^{\infty}(xy)^{2n}$ for $|xy|<1$ and {prf:ref}`Ex:Series:RiemannZetaFunctionExample` we obtain

$$
\begin{align*}
\int_0^1\int_0^1\frac{dx\,dy}{1-x^2y^2}&=\int_0^1\int_0^1\sum_{n=0}^{\infty}(xy)^{2n}\,dx\,dy\\
&=\sum_{n=0}^{\infty}\left(\int_0^1x^{2n}\,dx\right)\left(\int_0^1y^{2n}\,dy\right)\\
&=\sum_{n=0}^{\infty}\frac{1}{(2n+1)^2}\\
&=\frac{1}{8}\pi^2.
\end{align*}
$$

## Catalan's constant

In {numref}`Sec:CatalansConstant` we considered Catalan's constant $G$ which is defined as the sum of the series 

$$
\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)^2}.
$$

We obtained several (integral) representations for $G$, such as: $\displaystyle\int_0^1\frac{\arctan(x)}{x}\,dx=G$.

Now this can be used to prove a nice representation as a "double integral": 

$$
\int_0^1\int_0^1\frac{dx\,dy}{1+x^2y^2}=G.
$$ 

The proof is straightforward:

$$
\begin{align*}
\int_0^1\int_0^1\frac{dx\,dy}{1+x^2y^2}&=\int_0^1\int_0^1\frac{dy\,dx}{1+x^2y^2}\\
&=\int_0^1\evalLR{\frac{\arctan(xy)}{x}}{y=0}{1}\,dx\\
&=\int_0^1\frac{\arctan(x)}{x}\,dx\\
&=G.
\end{align*}
$$
 
Alternatively, we might use $\displaystyle\frac{1}{1-t}=\sum_{n=0}^{\infty}t^n$ for $|t|<1$ to find that

$$
\begin{align*}
\int_0^1\int_0^1\frac{dx\,dy}{1+x^2y^2}&=\sum_{n=0}^{\infty}(-1)^n\int_0^1\int_0^1(xy)^{2n}\,dx\,dy\\
&=\sum_{n=0}^{\infty}(-1)^n\left(\int_0^1x^{2n}\,dx\right)\left(\int_0^1y^{2n}\,dy\right)\\
&=\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)^2}\\
&=G.
\end{align*}
$$

## General regions

Suppose that $D$ is a bounded region, which can be enclosed in a rectangular region $R$:

```{figure} Images/region.png
---
width: 75%
name: region
align: center
---
A general region in $\mathbb{R}^2$.
```

Now we define a new function $F$ with domain $R$ by:

$$
F(x,y)=\begin{cases}f(x,y),&(x,y)\in D\\0,&(x,y)\notin D.\end{cases}
$$
 
If $f$ is integrable over $R$, then we define the integral of $f$ over $D$ by:

$$
\iint\limits_Df(x,y)\,dA=\iint\limits_RF(x,y)\,dA.
$$  
 
```{figure} Images/graph1.png
---
width: 25%
name: graph
align: left
---
The graph of $f$.
```

```{figure} Images/graph2.png
---
width: 25%
name: graph2
align: right
---
The graph of $F$.
```

### $x$-simple regions

A region $D$ in $\mathbb{R}^2$ is called **$x$-simple** if it lies between the graphs of two continuous functions of $x$, that is:

$$
D=\{(x,y)\,|\,a\leq x\leq b,\;g_1(x)\leq y\leq g_2(x)\},
$$

where $g_1$ and $g_2$ are continuous functions on the interval $[a,b]$.

```{figure} Images/region1a.png
---
width: 25%
name: region1a
align: left
---

An $x$-simple region.

```

```{figure} Images/region1b.png
---
width: 25%
name: region1b
align: center
---

Another $x$-simple region. Note that the top and bottom functions can meet at the left of the region.

```

```{figure} Images/region1c.png
---
width: 25%
name: region1c
align: right
---

Another $x$-simple region. Note that the top and bottom functions can also meet at the right of the region.


```

```{figure} Images/region1d.png
---
width: 25%
name: region1d
align: right
---

An $x$-simple region with an enclosing rectangle.


```

If $f$ is continuous on a *$x$-simple* region $D$, that is

$$
D=\{(x,y)\,|\,a\leq x\leq b,\;g_1(x)\leq y\leq g_2(x)\},
$$

then

$$
\iint\limits_Df(x,y)\,dA=\int_a^b\int_{g_1(x)}^{g_2(x)}f(x,y)\,dy\,dx.
$$ 

### $y$-simple regions

```{figure} Images/region2a.png
---
width: 25%
name: region2a
align: left
---

An $y$-simple region.

```

```{figure} Images/region2b.png
---
width: 25%
name: region2b
align: left
---

Another $y$-simple region. Note that the left and right functions can meet at the bottom of the region.


```

A region $D$ in $\mathbb{R}^2$ is called **$y$-simple** if it lies between the graphs of two continuous functions of $y$, that is:

$$
D=\{(x,y)\,|\,c\leq y\leq d,\;h_1(y)\leq x\leq h_2(y)\},
$$

where $h_1$ and $h_2$ are continuous functions on the interval $[c,d]$.

If $f$ is continuous on a *$y$-simple* region $D$, that is

$$
D=\{(x,y)\,|\,c\leq y\leq d,\;h_1(y)\leq x\leq h_2(y)\},
$$

then

$$
\iint\limits_Df(x,y)\,dA=\int_c^d\int_{h_1(y)}^{h_2(y)}f(x,y)\,dx\,dy.
$$

### More general regions

```{figure} Images/region3a.png
---
width: 50%
name: region3a
align: left
---

A more general region $D$.

```

If $D=D_1\cup D_2$, then

$$
\iint\limits_Df(x,y)\,dA=\iint\limits_{D_1}f(x,y)\,dA+\iint\limits_{D_2}f(x,y)\,dA.
$$

If $D$ is neither $x$-simple nor $y$-simple:

```{figure} Images/region3b.png
---
width: 50%
name: region3b
align: center
---

A region $D$ that is neither $x$-simple nor $y$-simple.

```

$D=D_1\cup D_2$, where $D_1$ is $x$-simple and $D_2$ is $y$-simple.

## Examples

:::{prf:example}
:label: Ex:MultivariableIntegration:Example1

Let us evaluate $\displaystyle\iint_D(x+2y)\,dA$, where $D$ is the region bounded by the parabolas $y=3x^2$ and $y=1+2x^2$.

```{figure} Images/example1.png
---
width: 50%
name: example1
align: center
---

The region $D$ that is bounded by the parabolas $y=3x^2$ and $y=1+2x^2$.

```

The parabolas intersect when $3x^2=1+2x^2$ or equivalently $x^2=1$, so when $x=\pm1$. Note that the region $D$ is $x$-simple and not $y$-simple:

$$
D=\{(x,y)\,|\,-1\leq x\leq 1,\;3x^2\leq y\leq 1+2x^2\}.
$$

Hence we have

$$
\begin{align*}
\iint\limits_D(x+2y)\,dA&=\int_{-1}^1\int_{3x^2}^{1+2x^2}(x+2y)\,dy\,dx\\
&=\int_{-1}^1\evalLR{xy+y^2}{y=3x^2}{1+2x^2}\,dx\\
&=\int_{-1}^1\left(x(1+2x^2)+(1+2x^2)^2-x\cdot3x^2-(3x^2)^2\right)\,dx\\
&=\int_{-1}^1\left(1+x+4x^2-x^3-5x^4\right)\,dx\\
&=\evalLR{x+\frac{1}{2}x^2+\frac{4}{3}x^3-\frac{1}{4}x^4-x^5}{-1}{1}\\
&=2\cdot\left(1+\frac{4}{3}-0\right)\\
&=\frac{8}{3}.
\end{align*}
$$

:::

:::{prf:example}
:label: Ex:MultivariableIntegration:Example2

Let us find the volume of the solid that lies under the paraboloid $z=x^2+y^2$ and above the region $D$ in the $xy$-plane bounded by the line $y=x$ and the parabola $y=x^2$.

```{figure} Images/example2.png
---
width: 50%
name: example2
align: center
---

The region $D$ in the $xy$-plane bounded by the line $y=x$ and the parabola $y=x^2$.

```

Note that the region $D$ is both $x$-simple and $y$-simple. As an $x$-simple region we have:

$$
D=\{(x,y)\,|\,0\leq x\leq 1,\;x^2\leq y\leq x\}.
$$

Therefore the volume under $z=x^2+y^2$ and above $D$ is

$$
\begin{align*}
V&=\iint\limits_D(x^2+y^2)\,dA\\
&=\int_0^1\int_{x^2}^x(x^2+y^2)\,dy\,dx\\
&=\int_0^1\evalLR{x^2y+\frac{1}{3}y^3}{y=x^2}{x}\,dx\\
&=\int_0^1\left(x^2\cdot x+\frac{1}{3}x^3-x^2\cdot x^2-\frac{1}{3}(x^2)^3\right)\,dx\\
&=\int_0^1\left(\frac{4}{3}x^3-x^4-\frac{1}{3}x^6\right)\,dx\\
&=\evalLR{\frac{1}{3}x^4-\frac{1}{5}x^5-\frac{1}{21}x^7}{x=0}{1}\\
&=\frac{1}{3}-\frac{1}{5}-\frac{1}{21}\\
&=\frac{35-21-5}{105}\\
&=\frac{9}{105}\\
&=\frac{3}{35}.
\end{align*}
$$
 
As a $y$-simple region we have:

$$
D=\{(x,y)\,|\,0\leq y\leq 1,\;y\leq x\leq\sqrt{y}\}.
$$
 
Therefore the volume can also be obtained as

$$
\begin{align*}
V&=\iint\limits_D(x^2+y^2)\,dA\\
&=\int_0^1\int_{y}^{\sqrt{y}}(x^2+y^2)\,dx\,dy\\
&=\int_0^1\evalLR{\frac{1}{3}x^3+xy^2}{x=y}{\sqrt{y}}\,dy\\
&=\int_0^1\left(\frac{1}{3}(\sqrt{y})^3+y^2\sqrt{y}-\frac{1}{3}y^3-y^3\right)\,dy\\
&=\int_0^1\left(\frac{1}{3}y\sqrt{y}+y^2\sqrt{y}-\frac{4}{3}y^3\right)\,dy\\
&=\evalLR{\frac{2}{15}y^2\sqrt{y}+\frac{2}{7}y^3\sqrt{y}-\frac{1}{3}y^4}{y=0}{1}\\
&=\frac{2}{15}+\frac{2}{7}-\frac{1}{3}\\
&=\frac{14+30-35}{105}\\
&=\frac{9}{105}\\
&=\frac{3}{35}.
\end{align*}
$$

:::

:::{prf:example}
:label: Ex:MultivariableIntegration:Example3

We evaluate $\displaystyle\iint\limits_Dxy\,dA$, where $D$ is the region bounded by the line $y=x-1$ and the parabola $y^2=x+5$.

```{figure} Images/example3.png
---
width: 50%
name: example3
align: center
---

$D$ is the region bounded by the line $y=x-1$ and the parabola $y^2=x+5$.
```

Again the region $D$ is both $x$-simple and $y$-simple. As an $x$-simple region we have to split the integral into two parts:

$$
\iint\limits_Dxy\,dA=\int_{-5}^{-1}\int_{-\sqrt{x+5}}^{\sqrt{x+5}}xy\,dy\,dx+\int_{-1}^4\int_{x-1}^{\sqrt{x+5}}xy\,dy\,dx.
$$
 
As a $y$-simple region it is much easier:

$$
D=\{(x,y)\,|\,-2\leq y\leq 3,\;y^2-5\leq x\leq y+1\}.
$$
 
Therefore we obtain

$$
\begin{align*}
\iint\limits_Dxy\,dA&=\int_{-2}^3\int_{y^2-5}^{y+1}xy\,dx\,dy\\
&=\int_{-2}^3\evalLR{\frac{1}{2}x^2y}{x=y^2-5}{y+1}\,dy\\
&=\frac{1}{2}\int_{-2}^3y\left((y+1)^2-\left(y^2-5\right)^2\right)\,dy\\
&=\frac{1}{2}\int_{-2}^3\left(-24y+2y^2+11y^3-y^5\right)\,dy\\
&=\frac{1}{2}\evalLR{-12y^2+\frac{2}{3}y^3+\frac{11}{4}y^4-\frac{1}{6}y^6}{y=-2}{3}\\
&=\frac{1}{2}\left(-108+18+\frac{891}{4}-\frac{243}{2}+48+\frac{16}{3}-44+\frac{32}{3}\right)\\
&=\frac{1}{2}\left(-70+\frac{891}{4}-\frac{243}{2}\right)\\
&=\frac{-280+891-486}{8}\\
&=\frac{125}{8}.
\end{align*}
$$

:::

:::{prf:example}
:label: Ex:MultivariableIntegration:Example4

Let us find the volume of the tetrahedron bounded by the planes $2x+y+z=2$, $y=2x$, $y=0$ and $z=0$.

```{figure} Images/example4.png
---
width: 50%
name: example4
align: center
---

$\displaystyle D=\{(x,y)\,|\,0\leq x\leq \tfrac{1}{2},\;2x\leq y\leq2-2x\}$.

```

Note that, since the plane $2x+y+z=2$ intersects the $xy$-plane ($z=0$) in the line $2x+y=2$, the volume of the tetrahedron $T$ is the volume under the graph of the function $z=2-2x-y$ above the triangular region $D$ given by

$$
D=\{(x,y)\,|\,0\leq x\leq \tfrac{1}{2},\;2x\leq y\leq2-2x\}.
$$ 
 
Therefore the volume equals

$$
\begin{align*}
V&=\iint\limits_D(2-2x-y)\,dA\\
&=\int_0^{\frac{1}{2}}\int_{2x}^{2-2x}(2-2x-y)\,dy\,dx\\
&=\int_0^{\frac{1}{2}}\evalLR{2y-2xy-\frac{1}{2}y^2}{y=2x}{2-2x}\,dx\\
&=\int_0^{\frac{1}{2}}\evalLR{(2-2x)y-\frac{1}{2}y^2}{y=2x}{2-2x}\,dx\\
&=\int_0^{\frac{1}{2}}\left(\frac{1}{2}(2-2x)^2-(2-2x)\cdot2x+\frac{1}{2}(2x)^2\right)\,dx\\
&=\int_0^{\frac{1}{2}}(2-8x+8x^2)\,dx\\
&=\evalLR{2x-4x^2+\frac{8}{3}x^3}{0}{\frac{1}{2}}\\
&=\frac{1}{3}.
\end{align*}
$$

:::

:::{prf:example}
:label: Ex:MultivariableIntegration:Example5

Consider the iterated integral $\displaystyle\int_0^1\int_x^1\cos(y^2)\,dy\,dx$.

```{figure} Images/example5.png
---
width: 50%
name: example5
align: center
---

The region $D$ defined by the iterated integral $\displaystyle\int_0^1\int_x^1\cos(y^2)\,dy\,dx$.

```

The inner integral $\displaystyle\int\cos(y^2)\,dy$ cannot be evaluated in terms of elementary functions. However, note that

$$
\int_0^1\int_x^1\sin(y^2)\,dy\,dx=\iint\limits_D\sin(y^2)\,dA,
$$
 
where

$$
D=\{(x,y)\,|\,0\leq x\leq 1,\;x\leq y\leq 1\}.
$$

This region $D$ is both $x$-simple and $y$-simple. As a $y$-simple region it is given by

$$
D=\{(x,y)\,|\,0\leq y\leq 1,\;0\leq x\leq y\}.
$$

Hence we have

$$
\begin{align*}
\int_0^1\int_x^1\cos(y^2)\,dy\,dx&=\iint\limits_D\cos(y^2)\,dA\\
&=\int_0^1\int_0^y\cos(y^2)\,dx\,dy\\
&=\int_0^1y\cos(y^2)\,dy\\
&=\evalLR{\frac{1}{2}\sin(y^2)}{y=0}{1}\\
&=\frac{1}{2}\sin(1).
\end{align*}
$$

:::

## Applications

If we integrate the constant function $f(x,y)=1$ over a region $D$, we get the **area** of $D$:

:::{math}
:label: Eq:MultivariableIntegration:Area

\text{area}(D)=\iint\limits_D1\,dA.
:::

:::::{prf:corollary}
:label: Cor:MultivariableIntegration:Area

If $m\leq f(x,y)\leq M$ for all $(x,y)\in D$, then:

$$
m\cdot\text{area}(D)\leq\iint\limits_Df(x,y)\,dA\leq M\cdot\text{area}(D).
$$

:::::

:::{prf:example}
:label: Ex:MultivariableIntegration:ExampleArea

```{figure} Images/area.png
---
width: 50%
name: area
align: right
---

The region $D$ in $\mathbb{R}^2$ bounded by the graphs of $y=x^2$ and $y=\sqrt{x}$.

```

Consider the region $D$ in $\mathbb{R}^2$ bounded by the graphs of $y=x^2$ and $y=\sqrt{x}$.

Then we have:

$$
\begin{align*}
\operatorname{area}(D)&=\iint\limits_D1\,dA\\
&=\int_0^1\int_{x^2}^{\sqrt{x}}1\,dy\,dx\\
&=\int_0^1\left(\sqrt{x}-x^2\right)\,dx\\
&=\evalLR{\frac{2}{3}x\sqrt{x}-\frac{1}{3}x^3}{x=0}{1}\\
&=\frac{1}{3}.
\end{align*}
$$

:::

Consider an **electric charge** that is distributed over a region $D$ (a metal plate) and a **charge density** function $\sigma(x,y)$ with domain $D$. Then

$$
Q=\iint\limits_D\sigma(x,y)\,dA
$$

denotes the **total charge** over the region $D$.

Sometimes single integrals are easier to evaluate by first converting them into multiple integrals. Here we give a few examples.

:::::{prf:example} The Dirichlet integral
:label: Ex:MultivariableIntegration:DirichletIntegral

Using the Feynman technique (see: {numref}`Sec:Integration:Feynman`) we have already shown that $\displaystyle\int_0^{\infty}\frac{\sin(x)}{x}\,dx=\frac{1}{2}\pi$. This can also be done through double integrals as follows: note that $\displaystyle\frac{\sin(x)}{x}=\int_0^1\cos(xy)\,dy$ for $x>0$. Then we have using (see: {numref}`Sec:Integration:Parts`)

$$
\int_0^{\infty}e^{-\alpha x}\cos(xy)\,dx=\frac{\alpha}{\alpha^2+y^2}
$$

that

$$
\begin{align*}
\int_0^{\infty}e^{-\alpha x}\frac{\sin(x)}{x}\,dx&=\int_0^{\infty}e^{-\alpha x}\int_0^1\cos(xy)\,dy\,dx\\
&=\int_0^1\int_0^{\infty}e^{-\alpha x}\cos(xy)\,dx\,dy\\
&=\int_0^1\frac{\alpha}{\alpha^2+y^2}\,dy\\
&=\arctan\left(\frac{y}{\alpha}\right)\bigg|_0^1\\
&=\arctan\left(\frac{1}{\alpha}\right),\quad\alpha>0.
\end{align*}
$$ 
 
Finally we have: 

$$
\int_0^{\infty}\frac{\sin(x)}{x}\,dx=\lim\limits_{\alpha\to 0^+}\int_0^{\infty}e^{-\alpha x}\frac{\sin(x)}{x}\,dx
=\lim\limits_{\alpha\to 0^+}\arctan\left(\frac{1}{\alpha}\right)=\frac{1}{2}\pi.
$$

Note that for $\alpha=1$ we obtain: $\displaystyle\int_0^{\infty}\frac{e^{-x}\sin(x)}{x}\,dx=\frac{1}{4}\pi$.

:::::

:::::{prf:example}
:label: Ex:MultivariableIntegration:DoubleIntegralsExample1

Note that $\displaystyle\frac{\partial}{\partial y}\left(\frac{\arctan(xy)}{x}\right)=\frac{1}{1+x^2y^2}$. Then we have for $0<\alpha<\beta$:

$$
\begin{align*}
\int_0^{\infty}\frac{\arctan(\beta x)-\arctan(\alpha x)}{x}\,dx&=\int_0^{\infty}\int_{\alpha}^{\beta}\frac{1}{1+x^2y^2}\,dy\,dx\\
&=\int_{\alpha}^{\beta}\int_0^{\infty}\frac{1}{1+x^2y^2}\,dx\,dy\\
&=\int_{\alpha}^{\beta}\evalLR{\frac{\arctan(xy)}{y}}{x=0}{\infty}\,dy\\
&=\frac{1}{2}\pi\int_{\alpha}^{\beta}\frac{1}{y}\,dy\\
&=\frac{1}{2}\pi\left(\ln(\beta)-\ln(\alpha)\right).
\end{align*}
$$ 

:::::

:::::{prf:example}
:label: Ex:MultivariableIntegration:DoubleIntegralsExample2

Using $\displaystyle\frac{\partial}{\partial y}\left(\frac{e^{-xy}}{x}\right)=-e^{-xy}$ and integration by parts we obtain for $0<\alpha<\beta$:

$$
\begin{align*}
\int_0^{\infty}\frac{(e^{-\alpha x}-e^{-\beta x})\sin(x)}{x}\,dx&=\int_0^{\infty}\sin(x)\int_{\alpha}^{\beta}e^{-xy}\,dy\,dx\\
&=\int_{\alpha}^{\beta}\int_0^{\infty}e^{-xy}\sin(x)\,dx\,dy\\
&=\int_{\alpha}^{\beta}\frac{1}{1+y^2}\,dy\\
&=\arctan(\beta)-\arctan(\alpha)
\end{align*}
$$ 
 
and

$$
\begin{align*}
\int_0^{\infty}\frac{(e^{-\alpha x}-e^{-\beta x})\cos(x)}{x}\,dx&=\int_0^{\infty}\cos(x)\int_{\alpha}^{\beta}e^{-xy}\,dy\,dx\\
&=\int_{\alpha}^{\beta}\int_0^{\infty}e^{-xy}\cos(x)\,dx\,dy\\
&=\int_{\alpha}^{\beta}\frac{y}{1+y^2}\,dy\\
&=\frac{1}{2}\ln(1+\beta^2)-\frac{1}{2}\ln(1+\alpha^2).
\end{align*}
$$

:::::

:::::{prf:example}
:label: Ex:MultivariableIntegration:DoubleIntegralsExample3

Finally, we consider the integral $\displaystyle\int_0^{\frac{1}{2}\pi}\ln\left(1+\alpha\cos^2(x)\right)\,dx$ for $\alpha>0$. Since $\displaystyle\frac{\partial}{\partial y}\ln\left(1+y\cos^2(x)\right)=\frac{\cos^2(x)}{1+y\cos^2(x)}$ we find for $\alpha>0$ 

$$
\begin{align*}
\int_0^{\frac{1}{2}\pi}\ln\left(1+\alpha\cos^2(x)\right)\,dx&=\int_0^{\frac{1}{2}\pi}\int_0^{\alpha}\frac{\cos^2(x)}{1+y\cos^2(x)}\,dy\,dx\\
&=\int_0^{\alpha}\int_0^{\frac{1}{2}\pi}\frac{\cos^2(x)}{1+y\cos^2(x)}\,dx\,dy. 
\end{align*}
$$ 
 
Now we use that $\displaystyle\frac{1}{\cos^2(x)}=\frac{\sin^2(x)+\cos^2(x)}{\cos^2(x)}=1+\tan^2(x)$ and find that

$$
\int_0^{\frac{1}{2}\pi}\frac{\cos^2(x)}{1+y\cos^2(x)}\,dx=\int_0^{\frac{1}{2}\pi}\frac{1}{1+y+\tan^2(x)}\,dx.
$$

Now we use the substitution $x=\arctan(t)$ and therefore $dx=\dfrac{1}{1+t^2}\,dt$ to obtain

$$
\int_0^{\frac{1}{2}\pi}\frac{1}{1+y+\tan^2(x)}\,dx=\int_0^{\infty}\frac{dt}{(1+y+t^2)(1+t^2)}. 
$$
 
Using partial fractions we now obtain for $y>0$

$$
\begin{align*}
&\int_0^{\infty}\frac{dt}{(1+y+t^2)(1+t^2)}\\
&{}\quad{}=\frac{1}{y}\int_0^{\infty}\left(\frac{1}{1+t^2}-\frac{1}{1+y+t^2}\right)\,dt\\
&{}\quad{}=\frac{1}{y}\evalLR{\arctan(t)-\frac{1}{\sqrt{1+y}}\arctan\left(\frac{t}{\sqrt{1+y}}\right)}{t=0}{\infty}\\
&{}\quad{}=\frac{1}{2}\pi\cdot\frac{1}{y}\left(1-\frac{1}{\sqrt{1+y}}\right).
\end{align*}
$$ 
 
Now we use the substitution $\sqrt{1+y}=t$ or $y=t^2-1$ and obtain that

$$
\begin{align*}
\int_0^{\alpha}\frac{1}{y}\left(1-\frac{1}{\sqrt{1+y}}\right)\,dy&=\int_1^{\sqrt{1+\alpha}}\frac{1}{t^2-1}\left(1-\frac{1}{t}\right)2t\,dt\\
&=2\int_0^{\sqrt{1+\alpha}}\frac{dt}{1+t}\\
&=2\ln\left(\frac{1+\sqrt{1+\alpha}}{2}\right).
\end{align*}
$$ 
 
Hence: $\displaystyle\int_0^{\frac{1}{2}\pi}\ln\left(1+\alpha\cos^2(x)\right)\,dx=\pi\ln\left(\frac{1+\sqrt{1+\alpha}}{2}\right)$ for $\alpha>0$.

:::::

## Graspe exercises

### Iterated integrals

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/9dc993c7-c225-4855-a833-677cb64c07a0?id=58401
:label: Grasple:58401
:dropdown:
:description: Evaluate the iterated integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/14c2e067-2c80-4483-9d23-c129bd8a7c1f?id=58400
:label: Grasple:58400
:dropdown:
:description: Evaluate the iterated integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/1eea5174-0380-4824-a7aa-d79a91c087b1?id=58399
:label: Grasple:58399
:dropdown:
:description: Evaluate the iterated integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/2b4f09de-d54b-4dc9-86d5-c8e59cdbdf00?id=58389
:label: Grasple:58389
:dropdown:
:description: Evaluate the iterated integral.

::::

### Fubini's theorem

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/62a6c353-37d1-4275-9f9c-0fcc18025aae?id=78056
:label: Grasple:78056
:dropdown:
:description: Evaluate the double integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/62a6c353-37d1-4275-9f9c-0fcc18025aae?id=78056
:label: Grasple:78056
:dropdown:
:description: Evaluate the double integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/bcb6f9f9-3c7b-4b0e-9907-0aad76cefae4?id=78050
:label: Grasple:78050
:dropdown:
:description: Evaluate the double integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/302aea4d-de1b-44d8-8967-b2ccb3aaa5b5?id=78051
:label: Grasple:78051
:dropdown:
:description: Evaluate the double integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/18fd8d4d-6cc3-4a56-ab38-3741cd125799?id=78053
:label: Grasple:78053
:dropdown:
:description: Evaluate the double integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/7c39e964-afb4-46f2-80b2-8b54d13e364e?id=58382
:label: Grasple:58382
:dropdown:
:description: Evaluate the iterated integral.

::::

### Average value

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/8c7dd3c9-a02c-4522-8390-78ed0240deae?id=66821
:label: Grasple:66821
:dropdown:
:description: Find the average of $f$ over the region $D$.

::::

### The Riemann zeta function

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/4ef6a7ba-83ba-412f-a17a-8e46a5a4cdf2?id=141830
:label: Grasple:141830
:dropdown:
:description: Evaluate $\displaystyle\int_0^1\int_0^1\frac{dx\,dy}{1+xy}$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/a26b925e-d46c-4a20-8156-ead868962165?id=141831
:label: Grasple:141831
:dropdown:
:description: Evaluate $\displaystyle\int_0^1\int_0^1\frac{\ln(x)}{1+xy}\,dy\,dy$, $\displaystyle\int_0^1\int_0^1\frac{\ln(xy)}{1+xy}\,dy\,dy$ and $\displaystyle\int_0^1\int_0^1\frac{\ln(x)\ln(y)}{1+xy}\,dy\,dy$.

::::

### General regions

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/25c1de3a-1956-4d49-8997-2239aa4513f2?id=78054
:label: Grasple:78054
:dropdown:
:description: Determine whether the region is $x$-simple, $y$-simple, both or neither.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/e5925f18-d8b6-404b-a3ff-6fcd9e7be880?id=116633
:label: Grasple:116633
:dropdown:
:description: Describe the region as an $x$-simple region.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/bfd913a3-0e3d-44e4-acd5-213089d42867?id=60072
:label: Grasple:60072
:dropdown:
:description: Evaluate the double integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/109c5b7b-2f27-4935-8b64-1a8991ee8125?id=60073
:label: Grasple:60073
:dropdown:
:description: Evaluate the double integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/3841de0c-8310-42b2-9781-897b6fce7e9f?id=60117
:label: Grasple:60117
:dropdown:
:description: Evaluate the double integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/14e208a9-d1a1-43a9-969a-33afcfbb8748?id=108995
:label: Grasple:108995
:dropdown:
:description: Evaluate the double integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/7dc0ccd5-6658-4a2a-894f-204cf9e89ba5?id=108998
:label: Grasple:108998
:dropdown:
:description: Evaluate the double integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/d8ea86b2-4fea-41f1-9b63-1db1e33fffc2?id=103802
:label: Grasple:103802
:dropdown:
:description: Evaluate the double integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/cb5c8660-910a-4c38-8b5d-3ddc2ce87d69?id=58614
:label: Grasple:58614
:dropdown:
:description: Evaluate the iterated integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/e88a6d61-ae18-4488-8096-93b92fa28960?id=60071
:label: Grasple:60071
:dropdown:
:description: Evaluate the iterated integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/bdf6cf95-987e-49b8-b1fc-5d97866d5ae4?id=60074
:label: Grasple:60074
:dropdown:
:description: Evaluate the iterated integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/f46ab300-a919-4224-bc85-f23d277992d3?id=60114
:label: Grasple:60114
:dropdown:
:description: Evaluate the iterated integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/dbcb2334-b54b-4022-9d2d-7f839396921c?id=103804
:label: Grasple:103804
:dropdown:
:description: Change the order of integration.

::::

### Applications

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/3bd499db-3354-48d5-a13c-2222e3fb0ca9?id=66835
:label: Grasple:66835
:dropdown:
:description: Find the area of the region $D$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/98e7283a-b4cb-43d2-a7dd-4e5327666633?id=66836
:label: Grasple:66836
:dropdown:
:description: Find the area of the region $D$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/06637912-e1fa-4acc-b491-cab1703e0e11?id=134434
:label: Grasple:134434
:dropdown:
:description: Evaluate $\displaystyle\int_0^{\infty}\frac{e^{-\alpha x}(1-\cos(x))}{x}\,dx$ for $\alpha>0$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/c914ee2e-9711-45f3-90e5-71279fa8a406?id=134437
:label: Grasple:134437
:dropdown:
:description: Evaluate $\displaystyle\int_0^{\infty}\frac{e^{-\alpha x}-e^{-\beta x}}{x}\,dx$ for $0<\alpha<\beta$.

::::
