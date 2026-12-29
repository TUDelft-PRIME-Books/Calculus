(Sec:ODE2:Nonconst)=

# Problems with nonconstant coefficients

In this section we cover:

- Reduction of order
- Variation of parameters
- Include IVPs and BVPs examples

## Introduction

We consider homogeneous second-order linear differential equations of the form

$$
P(t)y''(t)+Q(t)y'(t)+R(t)y(t)=0,
$$

where $P$, $Q$ and $R$ are continuous functions with $P(t)\neq0$. Since $P(t)\neq0$ we can divide by $P(t)$ and write

:::{math}
:label: Eq:ODE2:Linear

y''+p(t)y'+q(t)y=0,
:::

where $p(t)=\dfrac{Q(t)}{P(t)}$ and $q(t)=\dfrac{R(t)}{P(t)}$ are continuous functions. Then we have the superposition principle:

:::::{prf:theorem} Superposition principle
:label: Thm:ODE2:Superposition

If $y_1$ and $y_2$ are two solutions of the homogeneous second-order linear differential equation {eq}`Eq:ODE2:Linear`, then

$$
y(t)=c_1y_1(t)+c_2y_2(t)
$$

is also a solution for all $c_1,c_2\in\mathbb{R}$.
:::::

:::{admonition} Proof of {prf:ref}`Thm:ODE2:Superposition`
:class: tudproof, dropdown

If $y_1$ and $y_2$ are solutions of Equation {eq}`Eq:ODE2:Linear`, then

$$
y_1''+p(t)y_1'+q(t)y_1=0\;\;\text{and}\;\;y_2''+p(t)y_2'+q(t)y_2=0.
$$

Then we obtain for $y(t)=c_1y_1(t)+c_2y_2(t)$ that

$$
\begin{align*}
y''+p(t)y'+q(t)y&=(c_1y_1+c_2y_2)''+p(t)(y_1+y_2)'+q(t)(c_1y_1+c_2y_2)\\
&=c_1y_1''+c_2y_2''+p(t)(c_1y_1'+c_2y_2')+q(t)(c_1y_1+c_2y_2)\\
&=c_1(y_1''+p(t)y_1'+q(t)y_1)+c_2(y_2''+p(t)y_2'+q(t)y_2)\\
&=c_1\cdot0+c_2\cdot0\\
&=0.
\end{align*}
$$

:::

If the two solutions $y_1$ and $y_2$ are linear independent, then $y=c_1y_1+c_2y_2$ is the general solution of Equation {eq}`Eq:ODE2:Linear`. This becomes clear in the following theorem.

:::::{prf:theorem}
:label: Thm:ODE2:SolIVP

Let $y_1$ and $y_2$ be two linearly independent solutions of the homogeneous second-order linear differential equation {eq}`Eq:ODE2:Linear`. Then the initial-value problem

$$
\begin{cases}y''+p(t)y'+q(t)y=0\\[2.5mm]y(t_0)=y_0,\quad y'(t_0)=y_0',\end{cases}
$$

with $p$ and $q$ continuous functions on an interval $I$ and $t_0\in I$, has a unique solution for every $y_0,y_0'\in\mathbb{R}$.
:::::

:::{admonition} Proof of {prf:ref}`Thm:ODE2:SolIVP`
:class: tudproof, dropdown

Let $y(t)=c_1y_1(t)+c_2y_2(t)$, then $y'(t)=c_1y_1'(t)+c_2y_2'(t)$. Then the initial values lead to

$$
\begin{cases}y(t_0)=y_0\\[2.5mm]y'(t_0)=y_0'\end{cases}\quad\Longleftrightarrow\quad\begin{cases}c_1y_1(t_0)+c_2y_2(t_0)=y_0\\[2.5mm]c_1y'(t_0)+c_2y'(t_0)=y_0'.\end{cases}
$$

Since $y_1$ and $y_2$ are linearly independent, the determinant $\left|\begin{array}{cc}y_1(t_0)&y_2(t_0)\\y_1'(t_0)&y_2'(t_0)\end{array}\right|$ is unequal to zero. Then the system of equations has the unique solution

$$
c_1=\frac{\left|\begin{array}{cc}y_0&y_2(t_0)\\y_0'&y_2'(t_0)\end{array}\right|}{\left|\begin{array}{cc}y_1(t_0)&y_2(t_0)\\y_1'(t_0)&y_2'(t_0)\end{array}\right|}\quad\text{and}\quad c_2=\frac{\left|\begin{array}{cc}y_1(t_0)&y_0\\y_1'(t_0)&y_0'\end{array}\right|}{\left|\begin{array}{cc}y_1(t_0)&y_2(t_0)\\y_1'(t_0)&y_2'(t_0)\end{array}\right|}.
$$

:::

:::::{prf:definition} Wronskian determinant
:label: Def:ODE2:Wronskian

If $y_1$ and $y_2$ are two solutions of the homogeneous second-order linear differential equation {eq}`Eq:ODE2:Linear`, then

$$
W(y_1,y_2)(t)=\left|\begin{array}{cc}y_1(t)&y_2(t)\\y_1'(t)&y_2'(t)\end{array}\right|
$$

is called the **Wronskian determinant** or just the **Wronskian** of the two solutions $y_1$ and $y_2$.
:::::

If $y_1$ and $y_2$ are linearly independent, then the Wronskian $W(y_1,y_2)(t)$ is unequal to zero. Note that

$$
W(y_1,y_2)(t)=y_1(t)y_2'(t)-y_1'(t)y_2(t).
$$

Now we have Abel's identity:

:::{prf:theorem} Abel's identity
:label: Thm:ODE2:Abel

If $y_1$ and $y_2$ are two solutions of the homogeneous second-order linear differential equation {eq}`Eq:ODE2:Linear`, where $p$ and $q$ are continuous functions on an open interval $I$, then the Wronskian $W(y_1,y_2)(t)$ is given by

$$
W(y_1,y_2)(t)=c\exp\left(-\int p(t)\,dt\right),
$$

where $c$ is a certain constant that depends on $y_1$ and $y_2$, but not on $t$. Furthermore, $W(y_1,y_2)(t)$ is either zero for all $t\in I$ (if $c=0$) or else is never zero in $I$ (if $c\neq0$).
:::

:::::{admonition} Proof of {prf:ref}`Thm:ODE2:Abel`
:class: tudproof, dropdown

Since $y_1$ and $y_2$ are solutions of Equation {eq}`Eq:ODE2:Linear`, we have

$$
y_1''+p(t)y_1'+q(t)y_1=0\;\;\text{and}\;\;y_2''+p(t)y_2'+q(t)y_2=0.
$$

Eliminating the constant terms (multiply the second equation by $y_1$ and the first one by $y_2$ and subtract), we obtain

(Eq:ODE2:Abel)=
:::{math}

y_1y_2''-y_1''y_2+p(t)(y_1y_2'-y_1y_2')=0.\tag{A}
:::

Note that the quantity between brackets equals $W(y_1,y_2)$. Now let $W(t)=W(y_1,y_2)(t)$, then we have

$$
W(t)=y_1(t)y_2'(t)-y_1'(t)y_2(t)
$$

and therefore, using the product rule,

$$
\begin{align*}
W'(t)&=y_1'(t)y_2(t)+y_1(t)y_2''(t)-y_1''(t)y_2(t)-y_1'(t)y_2'(t)\\
&=y_1(t)y_2''(t)-y_1''(t)y_2(t).
\end{align*}
$$

Now Equation [(A)](Eq:ODE2:Abel) implies that

$$
W'(t)+p(t)W(t)=0.
$$

This is both a separable differential equation and a first-order linear differential equation with general solution

$$
W(t)=c\exp\left(-\int p(t)\,dt\right),
$$

with $c$ an arbitrary constant. This proves Abel's identity.
:::::

:::{prf:example}
:label: Ex:ODE2:Abel

Note that $y_1(t)=e^t$ satisfies the differential equation $y''-y=0$. 

Now we use Abel's identity to find the general solution. Since $p(t)=0$ in this case, we have

$$
W(y_1,y_2)(t)=c\,e^0=c.
$$

Since we look for a solution $y_2$ such that $y_1$ and $y_2$ are linearly independent, $c$ must be unequal to zero. Using $y_1(t)=e^t$ we conclude that

$$
y_1y_2'-y_1y_2'=c\quad\Longleftrightarrow\quad e^t(y_2'-y_2)=c\quad\Longleftrightarrow\quad y_2'-y_2=ce^{-t}.
$$

This is a first-order linear differential equation, which can be solved using the techniques of {numref}`Sec:ODE1:Linear`. So, if $y_2(t)=k(t)e^t$, we obtain $y_2'(t)=k'(t)e^t+k(t)e^t$ and

$$
k'(t)e^t=ce^{-t}\quad\Longrightarrow\quad k(t)=-2ce^{-2t}+K
$$

with $K\in\mathbb{R}$ arbitrary. We conclude that $y_2(t)=-2ce^{-t}+Ke^t$. Choosing $c=-1\frac12$ and $K=0$ we obtain $y_2(t)=e^{-t}$. Then $y_1$ and $y_2$ are linearly independent. Hence, the general solution of the differential equation is

$$
y(t)=c_1e^t+c_2e^{-t},\quad c_1,c_2\in\mathbb{R}.
$$

:::

## Reduction of order

In {prf:ref}`Ex:ODE2:Abel` we used Abel's identity to find a second solution once we know one solution of a homogeneous second-order linear differential equation.

Now we will discuss the method of *reduction of order*.

The method of **reduction of order** is based on the same principle as the method of *variation of the parameter* that we have seen for first-order linear differential equations. In that case the arbitrary integration constant in the general solution of the homogeneous differential equation is replaced by a function in order to find a particular solution (or the general solution) of the inhomogeneous differential equation.

:::{prf:example}
:label: Ex:ODE2:ReductionExample1

Consider the differential equation $t^2y''(t)-t(t+2)y'(t)+(t+2)y(t)=0$ with $t>0$. 

Note that $y(t)=t$ is a solution. Now set $y(t)=tu(t)$ and therefore

$$
y'(t)=tu'(t)+u(t)\quad\text{and}\quad y''(t)=tu''(t)+2u'(t).
$$

Substitution then gives

$$
t^3u''(t)+2t^2u'(t)-t^2(t+2)u'(t)-t(t+2)u(t)+t(t+2)u(t)=0,
$$

which implies that

$$
t^3(u''(t)+u'(t))=0\quad\Longrightarrow\quad u''(t)-u'(t)=0.
$$

Now set $v(t)=u'(t)$, then we have: $v'(t)-v(t)=0$. Hence: $v(t)=c_2e^t$. This implies that $u(t)=c_1+c_2e^t$. Finally we have: $y(t)=tu(t)=c_1t+c_2te^t$.
:::

In the above example the name *reduction of order* becomes clear. The differential equation for $v(t)$ is of first order instead of the original differential equation, which is of second order.

This principle works generally: if $u(t)$ is a constant, then $u(t)$ times the known solution is a solution of the *homogeneous* differential equation. In that case the derivatives of $u(t)$ would all be zero. This means that in the general case all terms without derivatives of $u(t)$ cancel. Then for a second-order differential equation only the terms with $u'(t)$ and $u''(t)$ remain (the terms with $u(t)$ cancel). For the unknown function $v(t)=u'(t)$ a first-order differential equation arises. The method of reduction of order can generally be used to find the general solution of a homogeneous second-order linear differential equation for which one solution is known.

:::{prf:example}
:label: Ex:ODE2:ReductionExample2

Consider the differential equation $ty''(t)-(1+2t)y'(t)+(1+t)y(t)=0$ with $t>0$. Note that $y(t)=e^t$ is a solution. Now set $y(t)=e^tu(t)$ and therefore

$$
y'(t)=e^tu'(t)+e^tu(t)\quad\text{and}\quad y''(t)=e^tu''(t)+2e^tu'(t)+e^tu(t).
$$

Substitution then gives

$$
\begin{align*}
&te^tu''(t)+2te^tu'(t)+te^tu(t)\\
&{}\hspace{10mm}{}-(1+2t)e^tu'(t)-(1+2t)e^tu(t)\\
&{}\hspace{20mm}{}+(1+t)e^tu(t)=0\quad\Longrightarrow\quad tu''(t)-u'(t)=0.
\end{align*}
$$

Now set $v(t)=u'(t)$, then we have: $tv'(t)-v(t)=0$. Hence: $v(t)=c_2t$. This implies that $u(t)=c_1+\frac{1}{2}c_2t^2$. Finally we have: $y(t)=tu(t)=c_1e^t+\frac{1}{2}c_2t^2e^t$.
:::

## Grasple exercises

::::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/e7c4111f-d161-4f07-ab3c-a6345a462cef?id=37030
:label: Grasple:37030
:dropdown:
:description: Find the general solution.
::::::

::::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/6dbc4086-a8db-4309-9274-3e8aabb367f2?id=37035
:label: Grasple:37035
:dropdown:
:description: Find the general solution.
::::::

::::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/5ba88ecc-1218-4ef6-b6fc-3b05d35d0ebf?id=37051
:label: Grasple:37051
:dropdown:
:description: Find the general solution.
::::::

::::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/c16ed99e-3189-4ffa-9a08-b9f39f03af9a?id=37055
:label: Grasple:37055
:dropdown:
:description: Find the general solution.
::::::

::::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/5a0d10c9-a248-4057-9400-dd552bd2ebce?id=41078
:label: Grasple:41078
:dropdown:
:description: Find the general solution.
::::::
