(Sec:MultivariableIntegration:TripeIntegrals)=

# Triple integrals

In this section we cover:

- Triple integrals: Riemann sums, repeated integrals and Fubini's theorem
- Triple integrals: general regions
- Multiple integrals: basic ideas
- Improper triple integrals (discontinuous integrand)
- Applications: total mass/charge, centre of mass, moments of inertia,\ldots
- Applications as motivation and/or illustration of the use of multiple integrals.

## Introduction

Let $\rho(x,y,z)\geq0$ be a *mass density function* defined on a solid $E$ in $\mathbb{R}^3$. Our aim is to define a triple integral

$$
\iiint\limits_E\rho(x,y,z)\,dV,
$$
 
which denotes the *(total) mass* of the solid $E$.

Consider the rectangular box $B$ given by

$$
B=[a,b]\times[c,d]\times[e,f]=\{(x,y,z)\,|\,a\leq x\leq b,\;c\leq y\leq d,\;e\leq z\leq f\}.
$$

The first step is to divide $B$ into sub-boxes. We do this by dividing the interval $[a,b]$ into $\ell$ subintervals $[x_{i-1},x_i]$ of equal width $\Delta x=(b-a)/\ell$, dividing the interval $[c,d]$ into $m$ subintervals $[y_{j-1},y_j]$ of equal width $\Delta y=(d-c)/m$ and dividing the interval $[e,f]$ into $n$ subintervals $[z_{k-1},z_k]$ of equal width $\Delta z=(f-e)/n$.

This divides the rectangular box $B$ into sub-boxes

$$
B_{ijk}=[x_{i-1},x_i]\times[y_{j-1},y_j]\times[z_{k-1},z_k].
$$

Each sub-box $B_{ijk}$ has volume $\Delta V=\Delta x\,\Delta y\,\Delta z$.

Now we form the **triple Riemann sum**

$$
\sum_{i=1}^{\ell}\sum_{j=1}^m\sum_{k=1}^n\rho(x_{ijk}^*,y_{ijk}^*z_{ijk}^*)\,\Delta V,
$$

where the *sample point* $(x_{ijk}^*,y_{ijk}^*,z_{ijk}^*)$ is in $B_{ijk}$. This leads to

:::::{prf:definition}
:label: Def:MultivariableIntegration:TripleIntegral

The **triple integral** of $\rho$ over the rectangular box $B$ is

$$
\iiint\limits_B\rho(x,y,z)\,dV=\lim\limits_{\ell\to\infty}\lim\limits_{m\to\infty}\lim\limits_{n\to\infty}\sum_{i=1}^{\ell}\sum_{j=1}^m\sum_{k=1}^n\rho(x_{ijk}^*,y_{ijk}^*z_{ijk}^*)\,\Delta V.
$$  
  
The triple integral exists if $\rho$ is continuous. We can choose the sample point to be any point in the sub-box, however if we choose it to be the point $(x_i,y_j,z_k)$ we get a simpler looking expression for the triple integral:

$$
\iiint\limits_B\rho(x,y,z)\,dV=\lim\limits_{\ell\to\infty}\lim\limits_{m\to\infty}\lim\limits_{n\to\infty}\sum_{i=1}^{\ell}\sum_{j=1}^m\sum_{k=1}^n\rho(x_i,y_j,z_k)\,\Delta V.
$$

:::::

## Fubini's theorem

:::::{prf:theorem} Fubini
:label: Thm:MultivariableIntegration:Fubini:R3

If $\rho$ is continuous on the rectangular box $B=[a,b]\times[c,d]\times[e,f]$, then

$$
\iiint\limits_B\rho(x,y,z)\,dV=\int_e^f\int_c^d\int_a^b\rho(x,y,z)\,dx\,dy\,dz.
$$
 
The iterated integral on the right can be written in six different orders, all with the same value.

:::::

:::{prf:example}
:label: Ex:MultivariableIntegration:TripleIntegralsExample1

We evaluate the triple integral $\displaystyle\iiint\limits_Bx^2yz\,dV$, where $B$ is the rectangular box given by

$$
\begin{align*}
B&=[0,1]\times[-1,2]\times[0,3]\\
&=\{(x,y,z)\,|\,0\leq x\leq1,\;-1\leq y\leq2,\;0\leq z\leq3\}.
\end{align*}
$$

Note that

$$
\begin{align*}
\iiint\limits_Bx^2yz\,dV&=\int_0^3\int_{-1}^2\int_0^1x^2yz\,dx\,dy\,dz\\
&=\left(\int_0^1x^2\,dx\right)\left(\int_{-1}^2y\,dy\right)\left(\int_0^3z\,dz\right)\\
&=\evalLR{\frac{1}{3}x^3}{x=0}{1}\evalLR{\frac{1}{2}y^2}{y=-1}{2}\evalLR{\frac{1}{2}z^2}{z=0}{3}\\
&=\frac{1}{3}\cdot\frac{3}{2}\cdot\frac{9}{2}\\
&=\frac{9}{4}.
\end{align*}
$$ 	

:::

## Average value

The average value of a function $f$ of three variables defined on a rectangular box $B$ is 

$$
\frac{1}{\operatorname{vol}(B)}\iiint\limits_Bf(x,y,z)\,dA.
$$

:::{prf:example}
:label: Ex:MultipleIntegration:TripleIntegralsAverageValue

Consider a metal box $B=[-5,5]\times[-3,3]\times[-1,1]$, where the temperature $T$ (in ${}^{\circ}\text{C}$) in each point $(x,y,z)\in B$ is given by $T(x,y,z)=50-3x^2-3y^2-3z^2$. Then we have: $\operatorname{vol}(B)=10\cdot6\cdot1=60$ and

$$
\begin{align*}
&\iiint_B\left(50-3x^2-3y^2-3z^2\right)\,dV\\
&{}\quad{}=\int_{-5}^5\int_{-3}^3\int_{-1}^1\left(50-3x^2-3y^2-3z^2\right)\,dz\,dy\,dx\\
&{}\quad{}=\int_{-5}^5\int_{-3}^3\evalLR{50z-3x^2z-3y^2z-z^3}{z=-1}{1}\\
&{}\quad{}=\int_{-5}^5\int_{-3}^3 2\cdot\left(50-3x^2-3y^2-1\right)\,dx\\
&{}\quad{}=\int_{-5}^5\evalLR{98y-6x^2y-2y^3}{y=-3}{3}\\
&{}\quad{}=\int_{-5}^5 2\cdot\left(294-18x^2-54\right)\,dx\\
&{}\quad{}=\evalLR{480x-12x^3}{x=-5}{5}\\
&{}\quad{}=2\cdot\left(2400-1500\right)\\
&{}\quad{}=1800.
\end{align*}
$$

Hence, the average temperature in $B$ equals $\dfrac{1800}{60}=30^{\circ}\text{C}$.

:::

(Sec:MultivariableIntegration:RiemannZetaFunction2)=

## The Riemann zeta function

In {numref}`Sec:MultivariableIntegration:RiemannZetaFunction1` we obtained that

$$
\int_0^1\int_0^1\frac{dx\,dy}{1-xy}=\zeta(2)=\frac{1}{6}\pi^2.
$$

Similarly, using the series representation $\displaystyle\frac{1}{1-xyz}=\sum_{n=0}^{\infty}(xyz)^n$ for $|xyz|<1$ we obtain

$$
\begin{align*}
\int_0^1\int_0^1\int_0^1\frac{dx\,dy\,dz}{1-xyz}&=\int_0^1\int_0^1\int_0^1\sum_{n=0}^{\infty}(xyz)^n\,dx\,dy\,dz\\
&=\sum_{n=0}^{\infty}\left(\int_0^1x^n\,dx\right)\left(\int_0^1y^n\,dy\right)\left(\int_0^1z^n\,dz\right)\\
&=\sum_{n=0}^{\infty}\frac{1}{(n+1)^3}\\
&=\sum_{n=1}^{\infty}\frac{1}{n^3}\\
&=\zeta(3).
\end{align*}
$$

Moreover, we obtained that

$$
\int_0^1\int_0^1\frac{dx\,dy}{1-x^2y^2}=\frac{3}{4}\zeta(2)=\frac{1}{8}\pi^2.
$$

Similarly, using the series representation $\displaystyle\frac{1}{1-x^2y^2z^2}=\sum_{n=0}^{\infty}(xyz)^{2n}$ for $|xyz|<1$ and Equation {eq}`Eq:Series:RiemannZetaFunction1` we obtain

$$
\begin{align*}
\int_0^1\int_0^1\int_0^1\frac{dx\,dy\,dz}{1-x^2y^2z^2}&=\int_0^1\int_0^1\int_0^1\sum_{n=0}^{\infty}(xyz)^{2n}\,dx\,dy\,dz\\
&=\sum_{n=0}^{\infty}\left(\int_0^1x^{2n}\,dx\right)\left(\int_0^1y^{2n}\,dy\right)\left(\int_0^1z^{2n}\,dz\right)\\
&=\sum_{n=0}^{\infty}\frac{1}{(2n+1)^3}\\
&=\left(1-\frac{1}{8}\right)\zeta(3)\\
&=\frac{7}{8}\zeta(3).
\end{align*}
$$

## General regions

A tripe integral over a general bounded region (a solid) $E$ in $\mathbb{R}^3$ is defined by much the same procedure that we used for double integrals. We enclose $E$ in a rectangular box $B$ and we define a function $\Omega$ so that it agrees with $\rho$ on $E$ and is $0$ for points in $B$ that are outside $E$. Then:

$$
\iiint\limits_E\rho(x,y,z)\,dV=\iiint\limits_B\Omega(x,y,z)\,dV.
$$  
 
This integral exists if $\rho$ is continuous and the boundary of $E$ is "reasonably smooth".

### $xy$-simple regions

```{figure} Images/xy-simple.png
---
width: 50%
name: xy-simple
align: center
---

A $xy$-simple region.

```

A solid region $E$ in $\mathbb{R}^3$ is said to be $xy$-simple if it lies between the graphs of two continuous functions of $x$ and $y$:

$$
E=\{(x,y,z)\,|\,(x,y)\in D,\;u_1(x,y)\leq z\leq u_2(x,y)\},
$$

where $D$ is the projection of $E$ onto the $xy$-plane. Then:

$$
\iiint\limits_E\rho(x,y,z)\,dV=\iint\limits_D\left(\int_{u_1(x,y)}^{u_2(x,y)}\rho(x,y,z)\,dz\right)\,dA.
$$

### $yz$-simple regions

```{figure} Images/yz-simple.png
---
width: 50%
name: yz-simple
align: center
---

An $yz$-simple region.

```

A solid region $E$ in $\mathbb{R}^3$ is said to be $yz$-simple if it lies between the graphs of two continuous functions of $y$ and $z$:

$$
E=\{(x,y,z)\,|\,(y,z)\in D,\;u_1(y,z)\leq x\leq u_2(y,z)\},
$$

where $D$ is the projection of $E$ onto the $yz$-plane. Then:

$$
\iiint\limits_E\rho(x,y,z)\,dV=\iint\limits_D\left(\int_{u_1(y,z)}^{u_2(y,z)}\rho(x,y,z)\,dx\right)\,dA.
$$

### $xz$-simple regions

```{figure} Images/xz-simple.png
---
width: 50%
name: xz-simple
align: center
---

An $xz$-simple region.
```

A solid region $E$ in $\mathbb{R}^3$ is said to be $xz$-simple if it lies between the graphs of two continuous functions of $x$ and $z$:

$$
E=\{(x,y,z)\,|\,(x,z)\in D,\;u_1(x,z)\leq y\leq u_2(x,z)\},
$$

where $D$ is the projection of $E$ onto the $xz$-plane. Then:

$$
\iiint\limits_E\rho(x,y,z)\,dV=\iint\limits_D\left(\int_{u_1(x,z)}^{u_2(x,z)}\rho(x,y,z)\,dy\right)\,dA.
$$

## Examples

:::{prf:example}
:label: Ex:MultivariableIntegration:TripleIntegralsExample2

We evaluate $\displaystyle\iiint\limits_Ex\,dV$, where $E$ is the solid tetrahedron bounded by the four planes $x=0$, $y=0$, $z=0$ and $x+y+z=1$.

```{figure} Images/triple1a.png
---
width: 50%
name: triple1a
align: left
---

$E$ is the solid tetrahedron bounded by the four planes $x=0$, $y=0$, $z=0$ and $x+y+z=1$.
```

```{figure} Images/triple1b.png
---
width: 50%
name: triple1b
align: right
---

The projection of $E$ from {numref}`triple1a` on the $xy$-plane.
```

Note that the projection of $E$ on the $xy$-plane is

$$
D=\{(x,y)\,|\,0\leq x\leq 1,\;0\leq y\leq 1-x\}.
$$

Using the description of $E$ as a $xy$-simple region, the tetrahedron is between the planes $z=0$ and $z=1-x-y$, we have:

$$
\begin{align*}
\iiint\limits_Ex\,dV&=\iint\limits_D\left(\int_0^{1-x-y}x\,dz\right)\,dA\\
&=\iint\limits_Dx(1-x-y)\,dA\\
&=\int_0^1\int_0^{1-x}x(1-x-y)\,dy\,dx\\
&=\int_0^1\evalLR{x(1-x)y-\frac{1}{2}xy^2}{0}{1-x}\,dx\\
&=\int_0^1\left(x(1-x)^2-\frac{1}{2}x(1-x)^2\right)\,dx\\
&=\frac{1}{2}\int_0^1x(1-x)^2\,dx\\
&=\frac{1}{2}\int_0^1\left(1-(1-x)\right)(1-x)^2\,dx\\
&=\frac{1}{2}\int_0^1(1-x)^2\,dx-\frac{1}{2}\int_0^1(1-x)^3\,dx\\
&=-\frac{1}{6}\eval{0}{1}+\frac{1}{8}(1-x)^4\eval{0}{1}\\
&=\frac{1}{6}-\frac{1}{8}\\
&=\frac{1}{24}.
\end{align*}
$$

Note that the projection of $E$ on the $yz$-plane is

$$
D=\{(y,z)\,|\,0\leq y\leq 1,\;0\leq z\leq 1-y\}.
$$

Using the description of $E$ as a $yz$-simple region, the tetrahedron is between the planes $x=0$ and $x=1-y-z$, we have:

$$
\begin{align*}
\iiint\limits_Ex\,dV&=\iint\limits_D\left(\int_0^{1-y-z}x\,dx\right)\,dA\\
&=\frac{1}{2}\iint\limits_D(1-y-z)^2\,dA\\
&=\frac{1}{2}\int_0^1\int_0^{1-y}(1-y-z)^2\,dz\,dy\\
&=\frac{1}{2}\int_0^1\evalLR{-\frac{1}{3}(1-y-z)^3}{z=0}{1-y}\,dy\\
&=\frac{1}{6}\int_0^1(1-y)^3\,dy\\
&=-\frac{1}{24}(1-y)^4\eval{0}{1}\\
&=\frac{1}{24}.
\end{align*}
$$

:::

:::{prf:example}
:label: Ex:MultivariableIntegration:TripleIntegralsExample3

We want to evaluate $\displaystyle\iiint\limits_E\sqrt{x^2+z^2}\,dV$, where $E$ is the region bounded by the paraboloid $y=x^2+z^2$ and the plane $y=4$.

```{figure} Images/triple2a.png
---
width: 50%
name: triple2a
align: left
---

$E$ is the region bounded by the paraboloid $y=x^2+z^2$ and the plane $y=4$.
```

```{figure} Images/triple2b.png
---
width: 50%
name: triple2b
align: right
---

Tthe projection of $E$ from {numref}`triple2a` on the $xy$-plane.
```

Note that the projection of $E$ on the $xy$-plane is

$$
D=\{(x,y)\,|\,-2\leq x\leq 2,\;x^2\leq y\leq 4\}.
$$

Therefore, if we consider $E$ as a $xy$-simple region, we obtain

$$
\iiint\limits_E\sqrt{x^2+z^2}\,dV=\iint\limits_D\left(\int_{-\sqrt{y-x^2}}^{\sqrt{y-x^2}}\sqrt{x^2+z^2}\,dz\right)\,dA
=\int_{-2}^2\int_{x^2}^4\int_{-\sqrt{y-x^2}}^{\sqrt{y-x^2}}\sqrt{x^2+z^2}\,dz\,dy\,dx,
$$  
 
which is extremely difficult to evaluate.

```{figure} Images/triple2c.png
---
width: 50%
name: triple2c
align: right
---

The projection of $E$ from {numref}`triple2a` onto the $xz$-plane.
```

However, if we consider $E$ as a $xz$-simple region, the projection of $E$ onto the $xz$-plane is the disk

$$
D=\{(x,z)\,|\,x^2+z^2\leq 4\}.
$$

Then we have:

$$
\begin{align*}
\iiint\limits_E\sqrt{x^2+z^2}\,dV&=\iint\limits_D\left(\int_{x^2+z^2}^4\sqrt{x^2+z^2}\,dy\right)\,dA\\
&=\iint\limits_{D_3}(4-x^2-z^2)\sqrt{x^2+z^2}\,dA.
\end{align*}
$$
 
Using polar coordinates we now obtain

$$
\begin{align*}
\iiint\limits_E\sqrt{x^2+z^2}\,dV&=\iint\limits_{D_3}(4-x^2-z^2)\sqrt{x^2+z^2}\,dA\\
&=\int_0^{2\pi}\int_0^2(4-r^2)\,r\,r\,dr\,d\theta\\
&=\int_0^{2\pi}d\theta\int_0^2(4r^2-r^4)\,dr\\
&=2\pi\evalLR{\frac{4}{3}r^3-\frac{1}{5}r^5}{r=0}{2}\\
&=2\pi\left(\frac{32}{3}-\frac{32}{5}\right)\\
&=2\pi\cdot32\cdot\frac{2}{15}\\
&=\frac{128}{15}\pi.
\end{align*}
$$

:::

## Applications

If $\rho(x,y,z)=1$ for all points $(x,y,z)$ in $E$, then the (total) mass of $E$ equals the **volume** of $E$:

$$
\operatorname{vol}(E)=\iiint\limits_E1\,dV.
$$
 
If $\rho(x,y,z)\geq0$ is a mass density function defined on a solid $E$ in $\mathbb{R}^3$, then

$$
m=\iiint\limits_E\rho(x,y,z)\,dV
$$
 
denotes the (total) **mass** of $E$. Then the integrals

$$  
\iiint\limits_Ex\,\rho(x,y,z)\,dV,\quad\iiint\limits_Ey\,\rho(x,y,z)\,dV\quad\text{and}\quad\iiint\limits_Ez\,\rho(x,y,z)\,dV
$$  
 
are the **moments** of $E$ about the three coordinate planes $x=0$, $y=0$ and $z=0$, respectively.

The **centre of mass** of $E$ is located at the point $(\overline{x},\overline{y},\overline{z})$ with
 
$$
\begin{align*}
&\overline{x}=\frac{1}{m}\iiint\limits_Ex\,\rho(x,y,z)\,dV,\quad\overline{y}=\frac{1}{m}\iiint\limits_Ey\,\rho(x,y,z)\,dV\\
&{}\quad\text{and}\quad\overline{z}=\frac{1}{m}\iiint\limits_Ez\,\rho(x,y,z)\,dV,
\end{align*}
$$

where $m=\displaystyle\iiint\limits_E\rho(x,y,z)\,dV$ denotes the (total) mass of $E$.

If the mass density function $\rho(x,y,z)$ is constant, then the centre of mass is called the **centroid** of the solid $E$.

If $\rho(x,y,z)\geq0$ is a mass density function defined on a solid $E$ in $\mathbb{R}^3$, then the integrals

$$
\begin{align*}
&I_x=\iiint\limits_E(y^2+z^2)\rho(x,y,z)\,dV,\quad I_y=\iiint\limits_E(x^2+z^2)\rho(x,y,z)\,dV\\
&{}\quad\text{and}\quad I_z=\iiint\limits_E(x^2+y^2)\rho(x,y,z)\,dV  
\end{align*}
$$

are the **moments of inertia** of the solid $E$ about the $x$-axis, the $y$-axis and the $z$-axis, respectively.

In {prf:ref}`Ex:MultivariableIntegration:DirichletIntegral`, {prf:ref}`Ex:MultivariableIntegration:DoubleIntegralsExample1`, {prf:ref}`Ex:MultivariableIntegration:DoubleIntegralsExample2` and {prf:ref}`Ex:MultivariableIntegration:DoubleIntegralsExample3` we used double integrals to evaluate a single integral. In the next example we use a triple integral.

:::::{prf:example}
:label: Ex:MultivariableIntegration:TripleIntegralsExample

For $\alpha>0$ and $\beta>0$ we have

$$
\begin{align*}
\int_0^{\infty}\frac{(1-e^{-\alpha x})(1-e^{-\beta x})}{x^2}\,dx&=\int_0^{\infty}\left(\int_0^{\alpha}e^{-xy}\,dy\right)\left(\int_0^{\beta}e^{-xz}\,dz\right)\,dx\\
&=\int_0^{\alpha}\int_0^{\beta}\left(\int_0^{\infty}e^{-x(y+z)}\,dx\right)\,dz\,dy\\
&=\int_0^{\alpha}\int_0^{\beta}\frac{1}{y+z}\,dz\,dy\\
&=\int_0^{\alpha}\left(\ln(y+\beta)-\ln(y)\right)\,dy\\
&=\evalLR{(y+\beta)\ln(y+\beta)-y\ln(y)}{0}{\alpha}\\
&=(\alpha+\beta)\ln(\alpha+\beta)-\alpha\ln(\alpha)-\beta\ln(\beta).
\end{align*}
$$

:::::

## Grasple exercises

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/221c9d4d-7d38-4ab8-acf2-314c5b49739e?id=125512
:label: Grasple:125512
:dropdown:
:description: What is the geometric shape of the region?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/72373ec8-87d3-43d1-9550-41caa3147258?id=125513
:label: Grasple:125513
:dropdown:
:description: What is the geometric shape of the region?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/04a04bae-68b7-4f64-a700-fa2aff66203b?id=103847
:label: Grasple:103847
:dropdown:
:description: Which orders of integration are possible?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/003d0b30-8a35-4e1a-bc13-4cd2eedeac71?id=103853
:label: Grasple:103853
:dropdown:
:description: Which order of integration do you choose?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/88604a02-fa0f-481c-930b-8995802c776f?id=60311
:label: Grasple:60311
:dropdown:
:description: Find the volume of the solid.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/95bb90e1-678f-489b-9700-69c5cf8183da?id=60487
:label: Grasple:60487
:dropdown:
:description: Evaluate the triple integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/dfefa5e9-a4b3-4b98-88dd-6a82fecd4afb?id=60256
:label: Grasple:60256
:dropdown:
:description: Evaluate the triple integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/16920579-5dfa-419e-b755-cc4fb424f53c?id=60254
:label: Grasple:60254
:dropdown:
:description: Evaluate the triple integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/258cf2d3-9e35-4864-b13f-1bf30ca30d24?id=66798
:label: Grasple:66798
:dropdown:
:description: Evaluate the triple integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/414984f2-71b4-4a0d-b8c9-4ae8f3ae4e31?id=103845
:label: Grasple:103845
:dropdown:
:description: Evaluate the iterated integral.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/8121ed45-a58a-4419-b04e-e779e45499c0?id=78060
:label: Grasple:78060
:dropdown:
:description: Find the total mass and the $x$-coordinate of the centre of mass.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/cb95d2e3-5581-4c8f-bf66-6d7d75f90aef?id=121901
:label: Grasple:121901
:dropdown:
:description: Find the total mass and the $x$-coordinate of the centre of mass.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/cca5dd1f-b169-4280-946b-2b8622782ad9?id=78059
:label: Grasple:78059
:dropdown:
:description: Find the total charge within the solid.

::::
