```{admonition} Attribution
:class: attribution
This page is based on {cite:t}`Vuik_2023`.
```

(Sec:ApproximatingIntegrals)=
# Approximating integrals

## Introduction

Determining the physical quantities of a system (for example volume, mass, or length) often involves evaluating an integral. In many cases, an analytic evaluation of the integral is not possible. Even when the evaluation of an integral could be done, numerical approximating the integral may still be useful or necessary in practice. In such cases numerical integration rules are used.

As an example, we investigate the production of a spoiler that is mounted onto the cabin of a truck ({numref}`Fig:ApproximatingIntegrals:truck`). The shape of the spoiler is described by a third degree polynomial. The aluminium spoiler is manufactured by extruding a flat plate. The manufacturer wants to know the width of the plate such that the horizontal dimension of the spoiler will be 80 cm. The spoiler is, after manufacturing, described by

$$
y(x) = x-\frac{1}{6}x^3\quad\text{for}\quad x\in[0,0.8].
$$

:::{figure} Images/Fig-NumericalIntegration-truck.svg
:name: Fig:ApproximatingIntegrals:truck
:figwidth: 90%
:placement: caption
:source: [Adapted from Vecteezy](https://www.vecteezy.com/vector-art/329203-truck-illustration-isolated-on-a-white-background)
:license: Vecteezy Free License
:date: 2019-03-01
:author: Takeshi Ishikawa

Truck with a spoiler on the cabin.

:::

Because the original flat plate must follow the round surface of the spoiler, the required width of the flat plate is given by the arc length of this curve, see {numref}`Section:ArcLength`, which is given by

$$
\ell = \int\limits_{0}^{0.8}\sqrt{1 + \left(1-\frac{1}{2}x^2\right)^2}\,dx.
$$

However, this integral cannot be evaluated using only elementary functions. In this chapter, numerical integration methods will be investigated in order to approximate integrals such as the one describing the arc length of the spoiler.

## Riemann sums and integrals

In {numref}`Subsec:RiemannSums` Riemann sums were introduced to define definite integrals. A Riemann sum and a corresponding set of sample points $x_k^*$ are shown in {numref}`Fig:ApproximatingIntegrals:riemann` for an integral $\displaystyle\int_{a}^{b}f(x)\,dx$.

::::{applet}
:url: calculus/definite_integrals/building_a_Riemann_sum
:name: Fig:ApproximatingIntegrals:riemann
:class: dark-light

A Riemann sum and a corresponding set of sample points $x_k^*$ for an integral $\displaystyle\int_{a}^{b}f(x)\,dx$.
::::

Riemann sums and their limits are usually used to study integrability theoretically, and can also be used to approximate integrals. However, usually Riemann sums are not the most efficient tools for practical numerical integration. _Numerical integration rules_ constitute different ways to approximate definite integrals.

Usually, a numerical integration rule, denoted by $I$, has a similar structure to a Riemann sum:

$$
 I = \sum_{k=0}^n w_k f(x_k).
$$

Here, $x_k$ are called the _integration points_, and $w_k$ are the corresponding _weights_. These weights generally satisfy

$$
\sum_{k=0}^{n}w_k=b-a
$$

when approximating an integral $\displaystyle\int_{a}^{b}f(x)\,dx$.

Numerical integration rules are also commonly called _quadrature rules_.

We start with simple integration rules that only use one or two integration points.

## Simple integration rules

**Rectangle rule**

The simplest integration rule is called the _Rectangle rule_. There are two versions if this rule:

$$
  \int_{a}^{b} f(x)\,dx \approx (b - a) f(x_L),
$$

and

$$
\int_{a}^{b} f(x) \,dx \approx (b-a) f(x_R),
$$

which use the left and the right end point of the interval, respectively.

The left Rectangle rule is depicted in {numref}`Fig:ApproximatingIntegrals:leftRectangle`.

::::{applet}
:url: calculus/approximating_integrals/simple_methods
:name: Fig:ApproximatingIntegrals:leftRectangle
:class: dark-light

An illustration of the left Rectangle rule.
::::

If the function $f$ is decreasing on $[a,b]$, the left Rectangle rule tends to overestimate the integral, whereas the right Rectangle rule tends to underestimate it.

**Trapezium rule**

In the _Trapezium rule_, the line piece between $(a,f(a))$ and $(b,f(b))$ is used to approximate the integral of $f$ on $[a,b]$. This line piece is given by the polynomial

$$
L_1(x) = \frac{b - x}{b - a} f(a) + \frac{x - a}{b - a} f(b).
$$

Note that the linear function $L_1$ passes through the points $(a,f(a))$ and $(b,f(b))$ and has slope $\dfrac{f(b)-f(a)}{b-a}$:

$$
\begin{align*}
L_1(a) &= \frac{b - a}{b - a} f(a) + \frac{a - a}{b - a} f(b) \\
&= f(a),\\
L_1(b) &= \frac{b - b}{b - a} f(a) + \frac{b - a}{b - a} f(b) \\
&= f(b),\\
L_1'(x) &=  \frac{ - 1}{b - a} f(a) + \frac{1 }{b - a} f(b) \\
&= \frac{f(b)-f(a)}{b-a}.
\end{align*}
$$

The integral of $L_1$ can be calculated as follows:

$$
\begin{align*}
\int_{a}^{b} f(x)\,dx &\approx \int^{a}_{b} L_1(x) \,dx \\
&= \int^{a}_{b} \frac{b - x}{b - a} f(a) + \frac{x - a}{b - a} f(b) \,dx  \\
&= \int^{a}_{b} \frac{b - x}{b - a} f(a)\,dx + \int^{a}_{b}\frac{x - a}{b - a} f(b) \,dx \\
&= \evalLR{-\frac12\frac{(b - x)^2}{b - a} f(a)}{x=a}{b} + \evalLR{\frac12\frac{(x - a)^2}{b - a} f(b)}{x=a}{b} \\
&= \frac12\frac{(b - a)^2}{b - a} f(a) + \frac12\frac{(b - a)^2}{b - a} f(b) \\
&= \frac{b - a}{2} f(a) + \frac{b - a}{2} f(b) \\
&=  \frac{b - a}{2}(f(a) + f(b)).
\end{align*}
$$

This result in the approximation

:::{math}
:label: Eq:ApproximatingIntegrals:single_trap

\int_{a}^{b} f(x)\,dx \approx \frac{b - a}{2}(f(a) + f(b)).
:::

This approximation is called the _Trapezium rule_, since Equation {eq}`Eq:ApproximatingIntegrals:single_trap` equals the area of the trapezium with vertices $(a, 0)$, $(b, 0)$, $(b, f(b))$ and $(a, f(a))$. The Trapezium rule is depicted in {numref}`Fig:ApproximatingIntegrals:Trapezium`.

::::{applet}
:url: calculus/approximating_integrals/simple_methods?rule=trapezium
:name: Fig:ApproximatingIntegrals:Trapezium
:class: dark-light

An illustration of the Trapezium rule.
::::

Because the Trapezium rule uses a linear approximation of the function $f$ rather than a constant approximation, it often produces a more accurate result.

To summarise:

::::{prf:definition}
:label: Def:ApproximatingIntegrals:simple_rules

Assume $f$ is continuous on $[a,b]$.

We define the following **integration rules**:

```{list-table} Overview of simple integration rules.
:header-rows: 0
:align: center
:class: mid-align
:name: Tab:ApproximatingIntegrals:simple_rules

* - **left Rectangle rule**
  - $\displaystyle\int_{a}^{b}f(x)\,dx\approx (b-a)f(a)$
* - **right Rectangle rule**
  - $\displaystyle\int_{a}^{b}f(x)\,dx\approx (b-a)f(b)$
* - **Trapezium rule**
  - $\displaystyle\int_{a}^{b}f(x)\,dx\approx \frac{b-a}{2}\left(f(a)+f(b)\right)$
```

::::

Let us apply these rules to the example of the spoiler:

::::{prf:example}
:label: Ex:ApproximatingIntegrals:spoiler_simple
:class: full-width 

We will approximate the integral

$$
\int\limits_{0}^{0.8}\sqrt{1 + \left(1-\frac12x^2\right)^2}\,dx.
$$

Each of the three rules use the function values in the left point $a=0$ and/or the right point $b=0.8$, so let us calculate these to start:

$$
\begin{align*}
\sqrt{1 + \left(1-\frac12\cdot0^2\right)^2} &= 1.414213\ldots \\
\sqrt{1 + \left(1-\frac12\cdot0.8^2\right)^2} &= 1.209297\ldots
\end{align*}
$$

Now we can apply each of the three rules (scroll to the right to see the numerical values if they are not shown (completely)):

```{list-table} Approximations of the integral using simple integration rules.
:header-rows: 0
:align: center
:class: mid-align
:name: Tab:ApproximatingIntegrals:simple_rules_approximations

* - left Rectangle rule
  - $\displaystyle\int\limits_{0}^{0.8}\sqrt{1 + \left(1-\frac12x^2\right)^2}\,dx$
  - $\approx$
  - $\displaystyle\left(0.8-0\right)\cdot\sqrt{1 + \left(1-\frac12\cdot0^2\right)^2}$
  - $=$
  - $1.131370\ldots$
* - right Rectangle rule
  - $\displaystyle\int\limits_{0}^{0.8}\sqrt{1 + \left(1-\frac12x^2\right)^2}\,dx$
  - $\approx$
  - $\displaystyle\left(0.8-0\right)\cdot\sqrt{1 + \left(1-\frac12\cdot0.8^2\right)^2}$
  - $=$
  - $0.967437\ldots$
* - Trapezium rule
  - $\displaystyle\int\limits_{0}^{0.8}\sqrt{1 + \left(1-\frac12x^2\right)^2}\,dx$
  - $\approx$
  - $\displaystyle\frac{0.8-0}{2}\cdot\left(\sqrt{1 + \left(1-\frac12\cdot0^2\right)^2}+\sqrt{1 + \left(1-\frac12\cdot0.8^2\right)^2}\right)$
  - $=$
  - $1.049404\ldots$
```

If we tell you that the numerical value of the integral is

$$
\int\limits_{0}^{0.8}\sqrt{1 + \left(1-\frac12x^2\right)^2}\,dx = 1.074290\ldots
$$

what rule performs best?

You can also investigate these rules using the applet in {numref}`Fig:ApproximatingIntegrals:spoiler_simple`.

:::{applet}
:url: calculus/approximating_integrals/simple_methods_custom?xR=0.8&xL=0&function=\sqrt{1+\left(1-\frac{1}{2}x^2\right)^2}
:name: Fig:ApproximatingIntegrals:spoiler_simple
:class: dark-light

Do the simple integration rules give a good visual approximation of the integral for the spoiler?
:::

::::


The simple integration rules that we presented in usually generate errors that are larger than we would like. This is because we have limited ourselves to use at most two points. In the next part of this section, more accurate approximations will be obtained by applying a _composite integration rule_.

## Composite rules

Instead of approximating the entire area beneath the function $f$ on the interval $[a,b]$ by a single rectangle or trapezium, we choose to divide, similarly to a Riemann sum, the interval $[a,b]$ into smaller subintervals of equal width and on each subinterval we approximate the integral separately.

This gives that the integral of a function $f$ that is continuous on $[a,b]$ will be approximated using a subdivision $a = x_0 < x_1 < \ldots < x_n = b$, with $x_k = a + kh$, $k = 0,\ldots, n$, and $h = \frac{b-a}{n}$. The points marking the start end the end of each of these subintervals are called _nodes_.

This means that between each two consecutive nodes $x_k$ and $x_{k+1}$ a step of size $h$ is made, or in other words, the points are equidistant.

Using that

$$
 \int_a^b f(x)\,dx = \int_{x_0}^{x_1} f(x)\,dx + \int_{x_1}^{x_2} f(x)\,dx  + \cdots + \int_{x_{n-1}}^{x_n} f(x)\,dx,
$$

the integration rules of the previous section can be applied on each subinterval $[x_{k-1}, x_k]$.

If $I_k$ is an approximation of the integral $\displaystyle\int_{x_{k-1}}^{x_k} f(x)\,dx$, for $k=1,\ldots,n$, then the integral over $[a,b]$ can be approximated by

$$
 \int_a^b f(x)\,dx = \sum_{k=1}^n \int_{x_{k-1}}^{x_k} f(x)\,dx \approx \sum_{k=1}^n I_k = I.
$$

This is called a _composite integration rule_ and the idea is illustrated in {numref}`Fig:ApproximatingIntegrals:composite`.

::::{applet}
:url: calculus/approximating_integrals/composite_rules
:name: Fig:ApproximatingIntegrals:composite
:class: dark-light

An illustration of the composite left Rectangle rule.
::::

To summarise:

::::{prf:definition}
:label: Def:ApproximatingIntegrals:composite_rules

Assume $f$ is continuous on $[a,b]$, $h=\dfrac{b-a}{n}$ and $x_k=a+kh$ for $k=0,1,\ldots,n$ are given nodes.

If $I_k$ is an integration rule that approximates $\displaystyle\int_{x_{k-1}}^{x_k}f(x)\,dx$, we can approximate $\displaystyle\int_{a}^{b}f(x)\,dx$ with the **composite integration rule**

$$
I = \sum_{k=1}^{n}I_k.
$$

::::

**Rectangle rule**

The composite left and right Rectangle rules are given by

$$
\begin{align*}
 I_{L} &=  \sum_{k=0}^{n-1}h f(x_k) = h\left(f(a) + f(a + h) + \ldots + f(b - h)\right), \\
 I_{R} &= \sum_{k=1}^nh f(x_k)= h\left(f(a+h) + f(a + 2h) + \ldots + f(b)\right).
\end{align*}
$$

**Trapezium rule**

For the Trapezium rule, the composite version is  

$$
 I_T = \frac{h}{2} \sum_{k=1}^n (f(x_{k-1}) + f(x_k)) = h \left( \frac{1}{2} f(a) + f(a+h) + \ldots + f(b-h) + \frac{1}{2} f(b) \right).
$$

Let us apply one of these composite rules to the example of the spoiler:

::::{prf:example}
:label: Ex:ApproximatingIntegrals:spoiler_composite

We will approximate the integral

$$
\mathcal{I}=\int\limits_{0}^{0.8}\sqrt{1 + \left(1-\frac12x^2\right)^2}\,dx,
$$

using the composite right Rectangle rule with $h=0.4$:

$$
\begin{align*}
\mathcal{I} &\approx I_R \\
&= 0.4\cdot\left(\sqrt{1 + \left(1-\frac12\cdot0.4^2\right)^2}+\sqrt{1 + \left(1-\frac12\cdot0.8^2\right)^2}\right) \\
&= 1.027248\ldots
\end{align*}
$$

You can see the approximation also in {numref}`Fig:ApproximatingIntegrals:spoiler_composite`.

:::{applet}
:url: calculus/approximating_integrals/composite_rules_custom?xR=0.8&xL=0&function=\sqrt{1+\left(1-\frac{1}{2}x^2\right)^2}&n=2&rule=right
:name: Fig:ApproximatingIntegrals:spoiler_composite
:class: dark-light

Application of the composite right Rectangle rule with $h=0.4$ to approximate the integral for the spoiler. You can change the value of $n$ to see how the approximation changes. You can also change the integration rule to see how the approximation changes.
:::

As this is still very far from the numerical value of the integral (see {prf:ref}`Ex:ApproximatingIntegrals:spoiler_simple`), we also computed the approximation with some smaller values of $h$, which are shown in the next table:

```{table} Approximations of the integral using the composite right Rectangle rule for various values of $h$.
:widths: auto
:align: center
:name: Tab:ApproximatingIntegrals:composite_right_rectangle_approximations

|$h$|$I_R$|
|-|-|
|$0.8$|$0.967437\ldots$|
|$0.4$|$1.027248\ldots$|
|$0.2$|$1.052295\ldots$|
|$0.1$|$1.063669\ldots$|
|$0.05$|$1.069073\ldots$|
|$0.025$|$1.071705\ldots$|
```

Do we get closer to the numerical value $1.074290\ldots$ of the integral?

::::

To answer the last question, we should consider the approximation error of numerical integration rules.

## Approximation error

We start with the definition:

:::{prf:definition}
:label: Def:ApproximatingIntegrals:Error

Assume $f$ is continuous on $[a,b]$, $h=\dfrac{b-a}{n}$, $x_k=a+kh$ for $k=0,1,\ldots,n$ are given nodes and that $\mathcal{I}=\displaystyle\int_{a}^{b}f(x)\,dx$ is approximated with a composite integration rule $I$.

Then

$$
|\mathcal{I}-I|
$$

is called the **absolute approximation error**.
:::

Let us investigate this error in more detail.

:::::{prf:example}
:label: Ex:ApproximatingIntegrals:spoiler_composite_error

We continue {prf:ref}`Ex:ApproximatingIntegrals:spoiler_composite`, and append the absolute approximation errors to {numref}`Tab:ApproximatingIntegrals:composite_right_rectangle_approximations`: 

```{table} Absolute approximation errors of the integral using the composite right Rectangle rule for various values of $h$.
:widths: auto
:align: center
:name: Tab:ApproximatingIntegrals:composite_right_rectangle_approximations_error

|$h$|$I_R$|$\left\vert\mathcal{I}-I_R\right\vert$|
|-|-|-|
|$0.8$|$0.967437\ldots$|$0.1068523\ldots$|
|$0.4$|$1.027248\ldots$|$0.0470421\ldots$|
|$0.2$|$1.052295\ldots$|$0.0219950\ldots$|
|$0.1$|$1.063669\ldots$|$0.0106209\ldots$|
|$0.05$|$1.069073\ldots$|$0.0052166\ldots$|
|$0.025$|$1.071705\ldots$|$0.0025848\ldots$|
```

Do you notice a pattern in the last column?

You can see that the error in the approximation _halves_ each time the value of $h$ _halves_.

Something similar is true for each of our composite integration rules, which you can see in {numref}`Fig:ApproximatingIntegrals:errors`.

:::{applet}
:url: calculus/approximating_integrals/method_errors
:name: Fig:ApproximatingIntegrals:errors
:class: dark-light

An illustration of the errors of three composite integration rules on a $\log\!\text{-}\!\log$ scale. Here $n$ is the number of subintervals and $h=\frac{0.8}{n}$. Shown are the errors where $n$ is a power of $2$. The slider can be used to see the error for other values of $n$.
:::

:::::

If we take a closer look at {numref}`Fig:ApproximatingIntegrals:errors`, we see that for each of the three rules the absolute approximation error seems to be a linear function in the $\log\!\text{-}\!\log$ scale. This indicates a relation of the form

$$
\log_{10}\left(|\mathcal{I}-I|\right) \approx p\log_{10}\left(h\right)+\beta,
$$

for some real numbers $p$ and $\beta$. Exponentiating both sides with base $10$, we find

$$
|\mathcal{I}-I| \approx 10^{\beta}h^{p}.
$$

It turns out that this relation is in general always true, and the number $p$ is even always an integer:

::::{prf:theorem} Order of a numerical integration rule
:label: Thm:ApproximatingIntegrals:thm

Assume $f$ is continuous on $[a,b]$, $h=\dfrac{b-a}{n}$, $x_k=a+kh$ for $k=0,1,\ldots,n$ are given nodes and that $\mathcal{I}=\displaystyle\int_{a}^{b}f(x)\,dx$ is approximated with a composite integration rule $I$.

Then there exist a number $C>0$ and an integer $p$ such that

$$
\left|\mathcal{I}-I\right| \approx C(b-a)h^p,
$$

where $p$ is independent of the function $f$ and is called the **order**.

::::

A proof of this theorem is too much for this book, but you can find it in {cite:t}`Vuik_2023`.

The interpretation of this theorem is that the larger the order $p$, the faster the absolute error decreases when the step size $h$ is reduced.

::::{caution}

{prf:ref}`Thm:ApproximatingIntegrals:thm` does not give a way to calculate the real error, only gives an indication how to the error is related to the step size $h$. 

::::

From {prf:ref}`Ex:ApproximatingIntegrals:spoiler_composite` we can deduce the next table:

```{table} Orders of some composite integration rules.
:widths: auto
:align: center
:name: Tab:ApproximatingIntegrals:composite_rules_orders

|Composite rule|Order $p$|
|-|-|
|left Rectangle|$1$|
|right Rectangle|$1$|
|Trapezium|$2$|
```

::::{question}
:type: multiple-choice
:variant: single-select
:admonition:
:class: question
:showanswer:
:columns: 1

A composite integration rule of order $p$ has an error $\left|\mathcal{I}-I\right| \approx C(b-a)h^p$. Which conclusion can you draw from this?
---
[x] For small $h$, halving $h$ divides the error of a rule of order $p$ by about $2^p$.
> Correct! Replacing $h$ by $\frac{h}{2}$ multiplies $h^p$ by $\frac{1}{2^p}$.

[ ] For every step size $h$, a rule of order $2$ gives a smaller error than a rule of order $1$.
> Not quite. The order describes how fast the error decreases as $h$ gets smaller. The size of the error also depends on $C$.

[ ] If you know $h$ and $p$, you can calculate the exact error without knowing the value of $\mathcal{I}$.
> Not quite. The constant $C$ is unknown, and the relation is only an approximation.

[ ] For the same function and step size $h$, all rules of order $p$ give errors of the same size.
> Not quite. In the spoiler example with $h=0.8$, the left and right Rectangle rules both have order $1$, but their errors are about $0.057$ and $0.107$.
---
::::

## Grasple exercises

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/f16e1e16-64b8-43b3-92f4-a63e5b87162b?id=141799
:label: Grasple:141799
:dropdown:
:description: Approximate an integral using the left and right Rectangle rules.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/66a24143-ac21-4ed5-afdc-3dc7eb9e10f3?id=141801
:label: Grasple:141801
:dropdown:
:description: Approximate an integral using the Trapezium rule.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/e94492bc-8f74-4df8-92d0-f854ad33e352?id=141802
:label: Grasple:141802
:dropdown:
:description: When do two rules give the same result?

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/ae5736d7-56f5-4a58-94c1-0766a6e870a0?id=141803
:label: Grasple:141803
:dropdown:
:description: Approximate an integral with the composite left Rectangle rule.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/b827b4cc-7c18-4446-ba5e-f17d0476857d?id=141805
:label: Grasple:141805
:dropdown:
:description: Approximate an integral with the composite right Rectangle rule and the Trapezium rule.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/791e2d6e-6373-4187-849d-41909f563d37?id=141807
:label: Grasple:141807
:dropdown:
:description: Determine the used composite integration rule and predict the error.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/67415a37-0e05-4a58-b034-666e7b653912?id=141809
:label: Grasple:141809
:dropdown:
:description: Determine the order of a composite integration rule and predict the error.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/3e020fc2-2f4c-420a-b8aa-b43c06530b59?id=141811
:label: Grasple:141811
:dropdown:
:description: Determine the number of intervals needed to obtain a required accuracy.

::::