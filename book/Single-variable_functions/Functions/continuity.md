(Section:Continuity)=

# Continuity

## Introduction

Almost all functions we have encountered so far have the useful property that it is possible to sketch their graph without lifting your pen, except possibly for skipping over a point that is not in the domain of the function. Indeed, polynomials, powers of $x$, rational functions, (inverse) trigonometric functions, exponential functions and logarithms all have this property. A function with this property is called **continuous**. Stated differently, a function is continuous whenever small changes in the input give rise to small changes in the output values. 

In science and engineering, most variables depend on each other in a continuous way. However, that does not always need to be the case. Consider, for instance, an electrical circuit, shown in {numref}`Fig:Continuity-Circuit` where a DC voltage source is connected to a resistor and a capacitor. Initially, the voltage source is turned off, but at $t=0$, we turn on the voltage source. The current through the capacitor will jump instantly from $0$ to a non-zero value, so a small change in time will give rise to a large change in current. This means that the current as a function of time is not continuous at the moment in time the voltage source is turned on (it is continuous at other points in time).

:::{applet}
:url: calculus/continuity/electrical_circuit
:name: Fig:Continuity-Circuit
:class: dark-light

The circuit described above with a resistor with resistance $R$ and a capacitor with capacitance $C$, where a voltage source of size $V_s$ is turned on at $t=0$. The resulting current $i(t)$ across the capacitor is not continuous at $t=0$. Electrical graphical symbols are based on [IEC 60617](https://webstore.iec.ch/en/publication/2723).
:::

(Subsec:ContProp)=

## Definition and properties



::::::{prf:definition} 
:label: Def:Continuity:ContinuityLimit

Let $f$ be a function and $a$ a point in the domain of $f$. Then we say that $f$ is **continuous** at $a$ whenever for every $\varepsilon>0$ there exists a $\delta>0$ such that for every $x$ in the domain of $f$ with $|x-a|<\delta$ we have $|f(x)-f(a)|<\varepsilon$. If $f$ is not continuous at $a$, we say that it is **discontinuous** at $a$.

If a function $f$ is continuous at each point in its domain, we say that $f$ is **continuous**. 
::::::

:::{prf:remark}
:label: Rem:Continuity:Continuity

If we state that a function $f$ is _discontinuous_ at a point $a$, we indirectly imply that $a$ is in the domain of $a$, as stated by {prf:ref}`Def:Continuity:ContinuityLimit`.

If we state that a function $f$ is _not continuous_ at a point $b$, either $b$ is not in the domain of $f$, or $b$ is in the domain of $f$ and $f$ is discontinuous at $b$.
:::

In most situations, continuity of a function can conveniently be expressed in terms of limits.

::::::{prf:theorem} 
:label: Theorem:Continuity:EpsilonDelta
Suppose that the domain of $f$ contains an interval of the form $(c_1,a]$ or $[a,c_2)$. Then $f$ is continuous at $a$ precisely when $\lim\limits_{x\rightarrow a}f(x)=f(a)$. 
::::::

:::{admonition} Proof of {prf:ref}`Theorem:Continuity:Composition`
:class: tudproof, dropdown
This follows directly from the precise definition of a limit ({prf:ref}`Def:LimitAtPoint:Precisedef`).
:::

:::{note}
[^FootnoteSingleton]: There is also no way to properly define this limit. Indeed, the value $f(2)$ is (and should be) irrelevant for the existence and value of the limit. If we were to ignore the condition on the domain in {prf:ref}`Def:LimitAtPoint:Precisedef`, we could, for any $\varepsilon>0$, take $\delta =\dfrac{1}{2}$. Then for any $x$ in the domain of $f$ with $0<|x-2|<\delta$ we would have $|f(x)-L|<\varepsilon$ for any $L$, since there are no such $x$. So then **all** values of $L$ would be the limit of $f$ at $2$, which is not desirable.

It is clearly the easiest way to think about continuity in terms of limits (epsilons and deltas are never easy to think about). However, if we were to only use the definition in terms of the limit, we would run into a few technical issues. For instance, suppose $f$ is a function of which the domain is the interval $[0,1]$ together with the single point $\{2\}$ (such a point is sometimes referred to as an **isolated point**). Then the limit $\displaystyle \lim_{x\rightarrow 2}f(x)$ does not exist, since we only defined limits at $2$ for functions of which the domain contains an interval of the form $(c_1,2)$ or $(2,c_2)$[^FootnoteSingleton]. Using {prf:ref}`Def:Continuity:ContinuityLimit` we do find that the function $f$ is continuous at $2$, since for any $\varepsilon>0$ choosing $\delta=\dfrac{1}{2}$ will do the trick. As such, we have to define continuity in terms of epsilons and deltas, but it is advisable to use limits whenever applicable.
::::::


You might be tempted to think that this definition means that a function $f$ is continuous at a point $a$ whenever $\lim\limits_{x\rightarrow a}f(x)$ exists, but this is not the case. In the definition, it is stated explicitly that this limit should not only exist, but it should also be equal to the function value $f(a)$. For instance, for the function $f$ defined in {prf:ref}`Ex:LimitAtPoint:LimitLeftRightPiecewise`, the limit $\lim\limits_{x\rightarrow 2}f(x)$ exists, but it is not equal to $f(2)$. Hence, this function $f$ is not continuous at the point $2$.


{prf:ref}`Theorem:LimitAtPoint:Directsub` essentially states that most functions that we know (polynomials, rational functions, powers of $x$, (inverse) trigonometric functions, exponential functions and logarithms) are continuous on their domains. However, we never proved this theorem (we will do so in this section), so we cannot make use of this yet. Still, it does give us an idea which functions are going to be continuous. 

We can also consider functions that are continuous except at a handful of points. Such functions are known as piecewise-continuous functions.

::::::{prf:definition}
:label: Def:Continuity:Piecewise
Let $f$ be a function and let $S$ be the set of all points where $f$ is discontinuous. Then $f$ is called **piecewise-continuous** if for all $s\in S$ there exists an open interval $I$ such that $I$ contains no other points of $S$, i.e. $I\cap S=\left\{s\right\}$.

::::::

::::::{prf:theorem}
:label: Thm:Continuity:Piecewisefinite
Let $f$ be a function which is discontinuous at finitely many points $x_1<x_2<\cdots <x_n$. Then $f$ is piecewise-continuous.

In particular, any continuous function is piecewise-continuous.
::::::

:::{admonition} Proof of {prf:ref}`Thm:Continuity:Piecewisefinite`
:class: tudproof, dropdown
Let $S$ be the set of all points where $f$ is discontinuous. Let $I_1=(x_0-1,x_1)$. Then $I_1\cap S=\{x_1\}$. Similarly, for $2\leq k\leq n-1$ and $I_k=(x_{k-1},x_{k+1})$ we find that $I_k\cap S=\{x_k\}$. Finally, for $I_n=(x_{n-1},x_n+1)$ we find that $I_n\cap S=\{x_n\}$. So $f$ is piecewise-continuous.
:::



::::::{prf:example}
:label: Ex:Continuity:Visual
Consider the function $f$ of which the graph is shown below.

::::{applet}
:url: calculus/continuity/some_function
:name: Fig:Continuity:Visual
:class: dark-light

Some function $f$.

::::

Can we read off from the graph at which points the function is continuous? Well, for almost all points $a$ there is no problem: the limit $\lim\limits_{x\rightarrow a}f(x)$ always exists and is equal to $f(a)$. Only the points $a=-2$, $a=-1$, $a=1$ and $a=2$ are potentially problematic. 

At $x=-2$ the left and right limits exist, but are unequal, so the limit $\lim\limits_{x\rightarrow -2}f(x)$ does not exist, which means that it can never be equal to $f(-2)$. As such, $f$ is discontinuous at $x=-2$.

At $x=-1$, the limit exists, as the left and right limits exist and are equal. However, we read off that $\lim\limits_{x\rightarrow -1}f(x)=1$, while $f(1)=-3$. So at this point, the limit exists, but is unequal to the function value. This means that $f$ is discontinuous at $-1$.

At $x=1$ the left and right limit are both equal to $3$ and we see that $f(1)=3$ as well. So the limit exists, and is equal to the function value. Hence, $f$ is continuous at $x=1$. You might notice that the function has a sharp edge, but this does not influence the continuity (it does, on the other hand, influence the differentiability of the function, see {numref}`Section:Differentiability`).

Finally, at $x=2$ the left and right limit exist and are equal, so the limit $\lim\limits_{x\rightarrow 2}f(x)$ exists. However, the point $x=2$ is not in the domain of $f$, so $f$ is neither continuous nor discontinuous at that point. It is simply undefined there.

We conclude that $f$ is continuous at all points of its domain except $-2$ and $-1$. In particular, the function $f$ is piecewise-continuous according to {prf:ref}`Thm:Continuity:Piecewisefinite`.

::::::



::::{question}
:type: multiple-choice
:variant: multiple-select
:admonition:
:class: question
:showanswer:
:columns: 1
Consider the function $g$ of which the graph is shown below.


Select all values of $a$ for which $g$ is discontinuous at $a$.
---
[x] $a=-2$
> Here the left limit $\displaystyle\lim_{x\rightarrow -2^-}g(x)$ does not exist. As such, $g $ is discontinuous at this point.

[ ] $a=-1$
> Here the graph of $g$ makes a sharp turn, but the left limit, right limit and function value at $-1$ still coincide. This means that $g$ is continuous at $-1$.

[ ] $a=0$
> The function is undefined at $0$. Discontinuity is only defined for points in the domain of $g$.

[x] $a=1$.
> Here the left limit $\displaystyle\lim_{x\rightarrow 1^-}g(x)$ and the right limit $\displaystyle\lim_{x\rightarrow 1^+}g(x)$ exist and are equal, so the limit $\displaystyle\lim_{x\rightarrow 1}g(x)$ exists. However, this limit is unequal to $g(1)$, so $g$ is discontinuous at $1$.

[x] $a=2$
> Here the left limit $\displaystyle\lim_{x\rightarrow 2^-}g(x)$ and the right limit $\displaystyle\lim_{x\rightarrow 2^+}g(x)$ exist, but are unequal, so the limit $\displaystyle\lim_{x\rightarrow 2}f(x)$ does not exist. Hence, $g$ is discontinuous at $2$.
---
:::{applet}
:url: calculus/continuity/some_other_function
:name: Fig:Continuity:Graphpoll
:class: dark-light

Some function $g$.

:::


::::


::::::{prf:example} 
:label: Ex:Continuity:Firstexample

Consider the function $f(x)=x^2$. In {prf:ref}`Ex:LimitAtPoint:Formaldefexists` we showed that $\lim\limits_{x\rightarrow 2}x^2=4$. Since $f(2)=2^2=4$, this means that $\lim\limits_{x\rightarrow 2}x^2=f(2)$. So this function is continuous at $2$. In fact, it is continuous everywhere, as we will show later.
::::::

Before showing that many standard functions are continuous, it pays off to first show that we can combine continuous functions in several ways to obtain new continuous functions. Since we already know several computation rules for limits, and since continuity is defined in terms of limits, we can directly lift these results to obtain computation rules for continuity.

::::::{prf:theorem} Basic rules of calculation for continuity
:label: Theorem:Continuity:Basiccomputationrules
Consider two functions $f$ and $g$ and let $a$ be a point that is both in the domain of $f$ and in the domain of $g$. Also let $c$ be a real number. Suppose that both $f$ and $g$ are continuous at $a$. Then the following functions are also continuous at $a$.

- $cf$
- $f+g$
- $fg$
- $\frac{f}{g}$, provided $g(a)\neq 0$.

::::::

:::{admonition} Proof of {prf:ref}`Theorem:Continuity:Basiccomputationrules`
:class: tudproof, dropdown

These statements follow directly from {prf:ref}`Theorem:LimitAtPoint:Basiccomputationrules` in case the domain of the function under consideration contains an open intervals $(b,c)$ with $a\in(b,c)$. Otherwise the proof of {prf:ref}`Theorem:LimitAtPoint:Basiccomputationrules` can be repeated where each of occurrence of "for each $x$ with" should be replaced by "for each $x$ in the domain of the function under consideration with".
:::

In addition to the rules above, the composition of two continuous functions is again continuous, as can be seen from the following results.

::::::{prf:theorem} Composition of continuous functions
:label: Theorem:Continuity:Composition
Consider two functions $f$ and $g$. Suppose that $g$ is continuous at $a$ and $f$ is continuous at $g(a)$. Then the composite function $f\circ g$ is continuous at $a$.

::::::

::::{admonition} Proof of {prf:ref}`Theorem:Continuity:Composition`
:class: tudproof, dropdown

:::{local-fn-def} FootnoteEpsDelta
So $\delta_1$ takes the role here that $\varepsilon$ usually takes.
:::

Let $\varepsilon>0$ be given. Since $f$ is continuous at $g(a)$, we can pick $\delta_1>0$ in such a way that for each $x$ in the domain of $f$ with $0<|x-g(a)|<\delta_1$ we have $|f(x)-f(g(a))|<\varepsilon$. Since $g$ is continuous at $a$ and $\delta_1>0$, we can find $\delta_2>0$ in such a way that for each $x$ in the domain of $g$ with $0<|x-a|<\delta_2$ we have $|g(x)-g(a)|<\delta_1${local-fn}`FootnoteEpsDelta`. Consider any $x$ in the domain of $f\circ g$ with $0<|x-a|<\delta_2$. Then $x$ is also in the domain of $g$ and it satisfies $0<|x-a|<\delta_2$, so we must have $|g(x)-g(a)|<\delta_1$. As such, $g(x)$ is an element of the domain of $f$ with either $0<|g(x)-g(a)|<\delta_1$, which means that we must have $|f(g(x))-f(g(a))|<\varepsilon$, or with $g(x)=g(a)$, in which case we must have $|f(g(x))-f(g(a))|=0<\varepsilon$. This precisely means that $f\circ g$ is continuous at $a$.
::::

::::::{warning} 
:name: Warning:Continuity:Oppositecomposition

The reverse of the statement in {prf:ref}`Theorem:Continuity:Composition` is not true. That is, there are functions $f$ and $g$ for which there is a point $a$, such that either $f$ is discontinuous at $g(a)$ or $g$ is discontinuous at $a$ (or both), but $f\circ g$ is continuous at $a$. For instance, if $f=0$, then $f\circ g=0$ as well (independently of what $g$ is), which is a continuous function even if $g$ is not continuous everywhere. Similarly, if $g=0$ then $f\circ g=f(0)$, which is a continuous function even if $f$ is not continuous at $0$.
::::::

To show the continuity of several standard functions we need the upcoming intermediate value theorem. For the purpose of having at least some examples, we will show here that polynomial functions are continuous.

::::::{prf:theorem} Continuity of polynomial functions
:label: Theorem:Continuity:ContPoly
Let $f(x)=a_nx^n+\cdots+a_1x+a_0$ be a polynomial function. Then $f$ is continuous on its maximal domain $\mathbb{R}$.

::::::

:::{admonition} Proof of {prf:ref}`Theorem:Continuity:ContPoly`
:class: tudproof, dropdown
We will first show that the functions $g(x)=1$ and $h(x)=x$ are continuous. Then we will use the previous results to establish the continuity of the polynomial function $f(x)=a_nx^n+\cdots +a_1x+a_0$.

Let $a$ be in $\mathbb{R}$ and let $\varepsilon>0$ be given. We want to choose $\delta>0$ in such a way that for each $x$ with $0<|x-a|<\delta$ we have $|g(x)-g(a)|<\varepsilon$. Fortunately, for any $x$ we have $|g(x)-g(a)|=|1-1|=0<\varepsilon$. So we are free to choose $\delta$, independently of $\varepsilon$. So we choose $\delta=1$ and then we find that for each $x$ with $0<|x-a|<\delta$ we have $|g(x)-g(a)|<\varepsilon$. This means that $g$ is continuous at $a$. Since this holds for all $a$, $g$ is continuous on $\mathbb{R}$.

Now we want to choose $\delta>0$ in such a way that for each $x$ with $0<|x-a|<\delta$ we have $|h(x)-h(a)|<\varepsilon$. For any $x$ we have $|h(x)-h(a)|=|x-a|$. So we choose $\delta=\varepsilon$. Then we find that for each $x$ with $0<|x-a|<\delta$ we have 

$$
 |h(x)-h(a)|=|x-a|<\delta=\varepsilon.
$$

This means that $g$ is continuous at $a$. Since this holds for all $a$, $g$ is continuous on $\mathbb{R}$.

Now in order to establish the continuity of $f$, we note that for each $1\leq k\leq n$ the function $x\mapsto x^k=\underbrace{x\cdot x\cdot\cdots \cdot x}_{k\,\text{ times}}$ is the product of $k$ times the continuous function $h$. On account of {prf:ref}`Theorem:Continuity:Basiccomputationrules`, the function $x\mapsto x^k$ is continuous on $\mathbb{R}$ for any $1\leq k\leq n$. From the same theorem we find that the function $x\mapsto a_kx^k$ is continuous on $\mathbb{R}$. In addition, the function $x\mapsto a_0$ is a scalar multiple of the continuous function $g$, so this function is continuous on $\mathbb{R}$ too. This means that $f$ is the sum of continuous functions, so by {prf:ref}`Theorem:Continuity:Basiccomputationrules` it must be continuous.
:::

::::::{prf:example} 
:label: Ex:Continuity:ContPoly
Consider the rational function $f(x)=\dfrac{x^2+1}{x^2-1}$. Then we have $f=\dfrac{g}{h}$ with $g(x)=x^2+1$ and $h(x)=x^2-1$. The functions $g$ and $h$ are polynomial functions, so they are continuous on $\mathbb{R}$ by {prf:ref}`Theorem:Continuity:ContPoly`. So by {prf:ref}`Theorem:Continuity:Basiccomputationrules` the function $f$ is continuous at each point $a$ with $h(a)\neq 0$. We see that $h(a)=0$ precisely when $a=1$ or $a=-1$. So $f$ is continuous on its maximal domain, which is the set of all $a$ in $\mathbb{R}$ except $a=1$ and $a=-1$. At these two points, $f$ is undefined, so it is neither continuous nor discontinuous.

:::{applet}
:url: calculus/continuity/rational_function
:name: Fig:Continuity:ContPoly
:class: dark-light

The graph of the rational function $f(x)=\dfrac{x^2+1}{x^2-1}$, which is continuous on its maximal domain $\mathbb{R}\setminus\{-1,1\}$.
:::

::::::

(Subsec:ContIVT)=

## Intermediate value theorem

Recall that we, informally, called a function continuous if its graph can be drawn without lifting your pen. This means that when a continuous function changes from one function value to another, it does not skip over any intermediate values. We make this idea more precise in the following theorem.

::::::{prf:theorem} Intermediate Value Theorem
:label: Theorem:Continuity:IVT

Suppose that $f$ is continuous on the closed interval $[a,b]$. Then for any $d$ between $f(a)$ and $f(b)$ there exists a number $c$ in $[a,b]$ with $f(c)=d$, i.e. $f$ takes on all values between $f(a)$ and $f(b)$.
::::::

:::{admonition} Proof of {prf:ref}`Theorem:Continuity:IVT`
:class: tudproof, dropdown

The proof is a bit beyond the scope of this book as it uses the completeness of the real numbers, but we include it for completeness's sake (of the book, that is). Feel free to skip this proof.

The completeness of the real numbers is the property that every non-empty subset $S$ of $\mathbb{R}$ that has an upper bound has a smallest upper bound, called the *supremum*. That is, $c\in\mathbb{R}$ is an upper bound for $S$ if $x\leq c$ for all $x\in S$ and $s$ is the supremum of $S$ if it is an upper bound of $S$ and we have $s\leq c$ for all upper bounds $c$ of $S$.

We assume that $f(a)<f(b)$ (the case where $f(b)<f(a)$ is very similar, so we will omit it). Consider any $d$ with $f(a)<d<f(b)$. Let $S$ be the set of all $x$ in $[a,b]$ that have $f(x)<d$. Then the set $S$ is non-empty, since $a$ is in this set (as $f(a)<d$). Moreover, the set $S$ is bounded, as it is contained in the interval $[a,b]$. As such, the set $S$ has a *supremum*, i.e. the smallest number $c$ that satisfies $c\geq x$ for all $x$ in $S$. The fact that this supremum exists follows from the completeness of the real numbers. 

We claim that $f(c)=d$. For this, we first prove that $c$ cannot be equal to either $a$ or $b$. Write $\varepsilon_1=d-f(a)>0$. Since $f$ is continuous at $a$, we can find $\delta_1>0$ such that for all $x$ in $[a,b]$ with $|x-a|<\delta_1$ we have $|f(x)-f(a)|<\epsilon_1$. Then we can take any $a<x<b$ with $|x-a|<\delta_1$ and for such $x$ we have $|f(x)-f(a)|<\epsilon_1=d-f(a)$, which means $f(x)<d$ and therefore this $x$ must be in $S$. As such, there are numbers in $S$ larger than $a$, so $a$ cannot be the smallest upper bound of $S$. Hence, we must have $c>a$. 

Similarly, we can write $\varepsilon_2=f(b)-d>0$. Since $f$ is continuous at $b$, we can find $\delta_2>0$ such that for all $x$ with $|x-b|<\delta_2$ we have $|f(x)-f(b)|<\epsilon_2$. Then we can take any $x$ in $[a,b]$ with $|x-b|<\delta_2$ and for such $x$ we have $|f(b)-f(x)|<\epsilon_2=f(b)-d$, which means $f(x)>d$ and therefore this $x$ cannot be in $S$. Hence, there are numbers below $b$ that are not in $S$, so $b$ cannot be the smallest upper bound of $S$. As such, we must have $c<b$.

Combining the two inequalities, we must have $a<c<b$. As such, we can find $\delta_3>0$ in such a way that $a+\delta_3<c<b-\delta_3$. Now let $\varepsilon>0$ be given. $f$ is continuous at $c$, so we can find $\delta_4>0$ such that for all $x$ with $0<|x-c|<\delta_4$ we have $|f(x)-f(c)|<\varepsilon$, i.e. $f(x)-\varepsilon<f(c)<f(x)+\varepsilon$. We take $\delta=\min\left(\delta_3,\delta_4\right)$, so $\delta$ is the smallest of the values $\delta_3$ and $\delta_4$. Because of how we chose $\delta_3$, each $x$ with $c-\delta<x<c+\delta$ is in the interval $[a,b]$. Since $c$ is the smallest upper bound of the set $S$, there must be a number $p$ with $c-\delta<p<c$ which is in $S$, since otherwise $c-\delta$ would be an even smaller upper bound for $S$. For this number $p$, we have $|p-c|<\delta$ and $p$ is in $S$, i.e. $f(p)<d$, so we find

$$
 f(c)<f(p)+\varepsilon<d+\varepsilon.
$$

Since $c$ is an upper bound of $S$, any number $q$ with $c<q<c+\delta$ cannot be in $S$, which means that $f(q)\geq d$. So for any such number $q$ we have $|q-c|<\delta$ and $q$ is not in $S$, so we find

$$
 f(c)>f(q)-\varepsilon\geq d-\varepsilon.
$$

We conclude that $d-\varepsilon<f(c)<d+\varepsilon$. Since these inequalities hold for all $\varepsilon>0$, we must have that $f(c)=d$, as desired.

:::

::::{prf:example}
:label: Ex:Continuity:IVTillustration

To illustrate {prf:ref}`Theorem:Continuity:IVT`, consider the function $f$ shown in {numref}`Fig:Continuity:IVT`. For the two selected points $(a,f(a))$ and $(b,f(b))$, the parts of the function $f$ that lie on the graph between $(a,f(a))$ and $(b,f(b))$ and have a value between $f(a)$ and $f(b)$ are shown in a different color and with a thicker line.

Try to drag the points $(a,f(a))$ and $(b,f(b))$ along the curve to see how the function $f$ takes on all values between $f(a)$ and $f(b)$.

:::{applet}
:url: calculus/continuity/illustration_of_IVT
:name: Fig:Continuity:IVT
:class: dark-light

A function $f$ to illustrate {prf:ref}`Theorem:Continuity:IVT`.
:::

Note that there are choices of $(a,f(a))$ and $(b,f(b))$ for which the function $f$ can take on a value $d$ between $f(a)$ and $f(b)$ at more than one point between $(a,f(a))$ and $(b,f(b))$.
::::

The Intermediate Value Theorem can be used to show that certain equations have a solution, even if finding this solution is very hard, or even impossible.

::::::{prf:example} 
:label: Ex:Continuity:IVT

Suppose we want to show that the equation $x^5-8x^3+2x^2+1=0$ has at least $1$ solution between $0$ and $1$. Unless you are very lucky, it is impossible to find an explicit expression for a root of a polynomial of degree $5$. Here, we can use the Intermediate Value Theorem. Indeed, note that the function $f(x)=x^5-8x^3+2x^2+1$ is continuous on the interval $[0,1]$ as it is a polynomial. Moreover, we can compute that $f(0)=1$ and $f(1)=-4$. By the Intermediate Value Theorem, $f$ must take on any value between $1$ and $-4$ on the interval $[0,1]$. Since $0$ is between these values, there must be some $c$ in $[0,1]$ with $f(c)=c^5-8c^3+2c^2+1=0$. As such, the equation $x^5-8x^3+2x^2+1=0$ has at least one solution between $0$ and $1$.

::::{applet}
:url: calculus/continuity/finding_roots_with_IVT
:name: Fig:Continuity:IVTex
:class: dark-light

The function $f$ with supporting horizontal and vertical lines that we can use with {prf:ref}`Theorem:Continuity:IVT`.
::::


We could even try to find a better approximation for what the value of $c$ is by dividing the interval $[0,1]$ into two pieces $\left[0,\frac{1}{2}\right]$ and $\left[\frac{1}{2},1\right]$. Note that $f\left(\frac{1}{2}\right)=\frac{17}{32}>0$. So on the interval $\left[\frac{1}{2},1\right]$, $f$ changes from positive to negative, which means that on this interval it must be equal to $0$ somewhere. As such, there is a solution to $x^5-8x^3+2x^2+1=0$ between $\frac{1}{2}$ and $1$. We can continue this process of dividing the interval in two pieces and looking on which of these intervals we can still apply the Intermediate Value Theorem. The longer we continue this process, the closer we will get to the actual value of the solution. However, we cannot use this method to find the exact value of the solution, as we can only perform finitely many computations.


This idea can be used to find roots of general continuous functions, which is the basis of the bisection method, which will be treated in more detail in {numref}`Sec:IterativeMethodsForVariousProblems`.

Note also that $f(a)$ and $f(b)$ do need to be of opposite sign to be sure that the function has a root in between.
::::::


The reasoning in {prf:ref}`Ex:Continuity:IVT` can be generalised to obtain the following result and is known as the **Intermediate Zero Theorem** or **Bolzano's Theorem**, named after the Bohemian mathematician [Bernardus Placidus Johann Nepomuk Bolzano (1781-1848)](https://en.wikipedia.org/wiki/Bernard_Bolzano). Long before the formal formulation of this theorem, the result was known and used already by the Flemish mathematician [Simon Stevin (1548-1620)](https://en.wikipedia.org/wiki/Simon_Stevin).

::::::{prf:corollary} Bolzano's Theorem
:label: Cor:Continuity:IVT

Suppose that $f$ is continuous on the closed interval $[a,b]$. If $f(a)$ and $f(b)$ have opposite signs (so one of them is positive while the other is negative), then there is a point $c$ in the open interval $(a,b)$ with $f(c)=0$.
::::::

:::{admonition} Proof of {prf:ref}`Cor:Continuity:IVT`
:class: tudproof
Since $f(a)$ and $f(b)$ have opposite signs, the number $0$ must be between these values. Hence, the result follows directly from {prf:ref}`Theorem:Continuity:IVT`.
:::

:::{prf:remark}
:label: Remark:Continuity:Weierstrass

The name Weierstrass Nullstellensatz, named after the German mathematician [Karl Theodor Wilhelm Weierstrass (1815-1897)](https://en.wikipedia.org/wiki/Karl_Weierstrass) is sometimes used for either {prf:ref}`Theorem:Continuity:IVT` or {prf:ref}`Cor:Continuity:IVT`. Usually, the Weierstrass Nullstellensatz refers to a version of Bolzano's Theorem specifically for polynomials with coefficients in a [real closed field](https://en.wikipedia.org/wiki/Real_closed_field)
:::


::::::{prf:example} 
:label: Ex:Continuity:IVTnoncont

The assumption that the function $f$ in the Intermediate Value Theorem is continuous is essential. Indeed, consider the function 

$$
 f(x)=\left\{\begin{array}{ll}x+3,&\text{if }\,x\leq 1,\\ 2x+4,&\text{if }\,x>1.\end{array}\right.
$$

Then $f$ is not continuous at the point $1$, since the function values jump from $4$ to $6$ there. In addition, even though $f(0)=3$ and $f(2)=8$, there is no value of $x$ with $f(x)=5$.

It is also important that the function is defined at each point of the closed interval $[a,b]$. Indeed, consider the function $g(x)=\frac{1}{x}$. Then $g$ is continuous on its maximal domain (as it is the quotient of two polynomials), which does not include $x=0$. Note that $f(-1)=-1$ and $f(1)=1$. However, there is no $x$ between $-1$ and $1$ with $f(x)=0$.

:::{applet}
:url: calculus/continuity/continuity_for_IVT
:class: dark-light
:name: Fig:Continuity:IVTnoncont

The function $f$ on the left, the function $g$ on the right.
:::

::::::





## Continuity of standard functions

With the intermediate value theorem in hand, we are almost ready to show the continuity of standard functions. As a final preparation, we show that inverse functions (if they exist) of continuous functions are continuous. Intuitively, this result makes sense: the graph of the inverse function is obtained by reflecting the graph of the original function in the line $y=x$, so if the first one does not contain any jumps, the second one will not contain any jumps either. In order to establish this result, we first need the following theorem.


::::::{prf:theorem} 
:label: Thm:Continuity:InverseMonotonic
Let $f$ be an invertible function, defined on an interval $I$, that is continuous. Then $f$ is strictly monotonic on the interval $I$.
::::::

:::{admonition} Proof of {prf:ref}`Thm:Continuity:InverseMonotonic`
:class: tudproof, dropdown
Suppose that is $f$ is neither strictly increasing nor strictly decreasing on $I$. Then there are three points $x_1<x_2<x_3$ in $I$ such that $f(x_2)$ does not lie between $f(x_1)$ and $f(x_3)$.

If two of the values $f(x_1)$, $f(x_2)$ and $f(x_3)$ are equal, $f$ cannot be invertible. If all values are different, then $f(x_2)$ needs to be either the lowest of the highest of these three values, as we assumed it is not between $f(x_1)$ and $f(x_3)$.

Let us consider the case $f(x_1)<f(x_3)<f(x_2)$; all other cases are analogous. Then we let $d=\dfrac{f(x_2)+f(x_3)}{2}$. Since we have $f(x_1)<f(x_3)<f(x_2)$, we find that $f(x_1)<d<f(x_2)$ and $f(x_3)<d<f(x_2)$. Since we have $f(x_1)<d<f(x_2)$, we can use {prf:ref}`Theorem:Continuity:IVT` to find $c_1\in(x_1,x_2)$ for which $f(c_1)=d$. Similarly, since we have $f(x_3)<d<f(x_2)$, we can use {prf:ref}`Theorem:Continuity:IVT` to find $c_2\in(x_2,x_3)$ for which $f(c_2)=d$. Then we see that $c_1\neq c_2$, but we still have $f(c_1)=d=f(c_2)$. This contradicts the invertibility of $f$.

Hence, $f$ must be strictly monotonic.
:::




::::::{prf:theorem} Continuity of inverse functions
:label: Theorem:Continuity:Inverse
Let $f$ be a one-to-one function, defined on an interval $I$, that is continuous. Then the inverse function $f^{-1}$ is continuous as well.

::::::

::::{admonition} Proof of {prf:ref}`Theorem:Continuity:Inverse`
:class: tudproof, dropdown

:::{local-fn-def} FootnoteSmalleps
As we saw earlier, small values of $\varepsilon$ are the most interesting cases anyway. And since $c$ is not a boundary point of the interval, we know for certain that for sufficiently small $\varepsilon$ the numbers $c-\varepsilon$ and $c+\varepsilon$ will be in $I$.
:::

By {prf:ref}`Thm:Continuity:InverseMonotonic` $f$ must be either strictly increasing or strictly decreasing on $I$. We assume that $f$ is strictly increasing (the case where $f$ is strictly decreasing is similar). According to {prf:ref}`Thm:Inverse:MonotonicOnetoone`, $f^{-1}$ is strictly increasing as well. Let $d$ be any point in the domain of $f^{-1}$ and write $c=f^{-1}(d)$. Let $\varepsilon>0$ be given. We want to choose $\delta>0$ in such a way that for each $y$ with $|y-d|<\delta$ we have $|f^{-1}(y)-f^{-1}(d)|<\varepsilon$, i.e. $c-\varepsilon=f^{-1}(d)-\varepsilon<f^{-1}(y)<f^{-1}(d)+\varepsilon=c+\varepsilon$. 

Suppose first that $c$ is not a boundary point of the interval $I$. If $\varepsilon$ is too large $c-\varepsilon$ and/or $c+\varepsilon$ might be outside of the interval of $I$, so we assume that $\varepsilon$ is sufficiently small{local-fn}`FootnoteSmalleps`. Define $y_1=f(c-\varepsilon)$ and $y_2=f(c+\varepsilon)$. We know that $f$ is strictly increasing, so we must have $y_1<d<y_2$. Now we choose $\delta>0$ in such a way that $y_1\leq d-\delta$ and $d+\delta\leq y_2$.   We know that for any $y$ with $|y-d|<\delta$ we have $y_1\leq d-\delta<y<d+\delta\leq y_2$. Since $f^{-1}$ is strictly increasing, we have for such a value of $y$ that

$$
 c-\varepsilon=f^{-1}(y_1)<f^{-1}(y)<f^{-1}(y_2)=c+\varepsilon.
$$

This means that $|f^{-1}(y)-c|<\varepsilon$, as desired. Hence, $f^{-1}$ is continuous at $c$.

Now suppose that $c$ is the left boundary point of the interval $I$. We now assume that $\varepsilon$ is small enough that $c+\varepsilon\in I$. Define $y_2=f(c+\varepsilon)$. We know that $f$ is strictly increasing, so we must have $d<y_2$. Now we choose $\delta>0$ in such a way that $d+\delta\leq y_2$. We know that for any $y\geq  d$ with $|y-d|<\delta$ we have $y<d+\delta\leq y_2$. Since $f^{-1}$ is strictly increasing, we have for such a value of $y$ that

$$
 c=f^{-1}(d)\leq f^{-1}(y)<f^{-1}(y_2)=c+\varepsilon.
$$

This means that $|f^{-1}(y)-c|<\varepsilon$, as desired. Hence, $f^{-1}$ is continuous at $c$. A similar argument hold for the case that $c$ is the right boundary point of $I$.


Since $c$ was chosen arbitrary, $f^{-1}$ is continuous on its domain.
::::


::::::{warning} 
:name: Warning:Continuity:Inverse
If $f$ is a one-to-one function, defined on an interval $(a,b)$, that is continuous at a point $c$ in the interval $(a,b)$, you might expect that the inverse function $f^{-1}$ is continuous at $f(c)$ as well, but this is not necessarily the case. An example where this fails, is provided below. It is rather technical, so read it at your own risk.

::::::

::::{admonition} Example of one-to-one function where continuity at a point does not carry over to the inverse function
:class: dropdown, bonus

Consider the function $f(x)$, defined for $x$ in the interval $(-1,1)$, which has $f\left(\frac{1}{n}\right)=\frac{1}{2n}$ for all integers $n\geq 3$, $f\left(1-\frac{1}{n}\right)=\frac{1}{2n+1}$ for all integers $n\geq 3$ and $f(x)=x$ for all other values of $x$. First, we show that $f$ is one-to-one. Note that the points of the form $\frac{1}{n}$ are mapped to points of the form $\frac{1}{m}$ with $m$ even, while points of the form $1-\frac{1}{n}$ are mapped to points of the form $\frac{1}{m}$ with $m$ odd, so these points are not mapped to the same function values. Moreover, if $x$ is not of one of these forms, then $x$ is mapped to itself, which is not of the form $\frac{1}{m}$ for $m$ either even or odd. So indeed, different points are mapped to different function values, so the function is one-to-one.

Now we claim that $f$ is continuous at $0$. We know $f(0)=0$, so we must show that $\lim\limits_{x\rightarrow 0}f(x)=0$. Let $\varepsilon>0$ be given. We choose $\delta=\min\left\{\varepsilon,\dfrac{1}{2}\right\}$, i.e. $\delta$ is the smallest of the two values $\varepsilon$ and $\dfrac{1}{2}$. Then for $x$ with $|x|<\delta$ we either have $x=\frac{1}{n}$, which means that $|f(x)|=\frac{1}{2n}\leq \frac{1}{n}<\delta=\varepsilon$, or $x$ is not of this form, in which case $|f(x)|=|x|<\delta=\varepsilon$ ($x=1-\frac{1}{n}$ for $n\geq 3$ is not possible since we assumed that $\delta\leq \frac{1}{2}$). Hence, we must have $\lim\limits_{x\rightarrow 0}f(x)=0$, so $f$ is continuous at $0$.

:::{local-fn-def} Footnoteproperty
In this case, the property is that for all $x$ in the domain of $f^{-1}$ with $0<|x-0|<\delta$ we have $|f^{-1}(x)-f^{-1}(0)|<\varepsilon$.
:::

Finally, we claim that $f^{-1}$ is not continuous at $0$. Note that $f^{-1}(0)=0$, as $f(0)=0$. Since continuity means that for each $\varepsilon>0$ there is a $\delta>0$ with a certain property{local-fn}`Footnoteproperty`, and we want to show that the function is discontinuous, we want to choose $\varepsilon>0$ such that there is no $\delta>0$ with the desired property. Here, we choose $\varepsilon=\frac{1}{4}$. We want to show that no choice of $\delta$ has the property that for all $x$ in the domain of $f^{-1}$ with $0<|x-0|<\delta$ we have $|f^{-1}(x)-f^{-1}(0)|<\varepsilon$, so we let $\delta>0$ be given arbitrarily. Then we can choose an integer $n\geq 3$ such that $0<\frac{1}{2n+1}<\delta$. For this $n$, we find that $f^{-1}\left(\frac{1}{2n+1}\right)=1-\frac{1}{n}$, since we know that $f\left(1-\frac{1}{n}\right)=\frac{1}{2n+1}$. Since $n\geq 2$, we have $f^{-1}\left(\frac{1}{2n+1}\right)=1-\frac{1}{n}>\frac{1}{4}=\varepsilon$. So we found a point $x$ with $0<|x|<\delta$ and $|f^{-1}(x)|\geq \varepsilon$. Since $\delta$ was chosen arbitrarily, no $\delta$ is going to work. This means that the function $f^{-1}$ is not continuous at $f^{-1}(0)=0$, even though $f$ was continuous at $0$.

So if a one-to-one function is continuous on an interval, then its inverse is continuous on the corresponding interval as well {prf:ref}`Theorem:Continuity:Inverse`, but this is no longer true when we only look at continuity in a single point.

:::{applet}
:url: calculus/continuity/continuity_and_inverse
:name: Fig:Continuity:InverseDiscontinuity
:class: dark-light
:nonumber: 

A graph of the function $f$ described above, which is continuous at $0$, but whose inverse is not continuous at $0$.
:::


::::

With all these preparations in hand, we are ready to show that most standard functions are continuous.

::::::{prf:theorem} Continuity of standard functions
:label: Theorem:Continuity:Standardfunctions
The following functions are continuous on their maximal domain.

- $f(x)=x^r$ for any real number $r$
- $f(x)=|x|$
- $f(x)=b^x$ for $b>0$
- $f(x)=\log_b(x)$ for $b>0$ and $b\neq 1$
- $f(x)=\sin(x)$
- $f(x)=\cos(x)$
- $f(x)=\tan(x)$
- $f(x)=\arcsin(x)$
- $f(x)=\arccos(x)$
- $f(x)=\arctan(x)$


::::::

::::::{admonition} Proof of {prf:ref}`Theorem:Continuity:Standardfunctions`
:class: tudproof, dropdown, full-width-dropdown

:::{local-fn-def} Footnoterange
This would not be possible if $a=0$ and $r$ is not of the form $r=\dfrac{p}{q}$ with $p$ and $q>0$ integers with both $p$ and $q$ odd, since then we would have $a-\varepsilon<0$ no matter how small $\varepsilon$ is, and for these values of $r$ it is not possible to take the $\dfrac{1}{r}$th power of a negative number.
:::

**Continuity of $x^r$:** Let $r>0$ and consider the function $f(x)=x^r$. Let $a\geq 0$ and let $\varepsilon>0$ be given. We want to choose $\delta>0$ in such a way that for each $x$ in the domain of $f$ with $0<|x-a|<\delta$ we have $|x^r-a^r|<\varepsilon$, i.e. $a^r-\varepsilon<x^r<a^r+\varepsilon$. We first assume that we are not in the situation that $a=0$ and that $r$ is not of the form $\dfrac{p}{q}$ with $p$ and $q>0$ integers with $p$ and $q$ odd. Then we can assume that $\varepsilon>0$ is small enough that $a^r-\varepsilon$ is in the range of $f${local-fn}`Footnoterange`. Define $x_1=\left(a^r-\varepsilon\right)^{\frac{1}{r}}$ and $x_2=\left(a^r+\varepsilon\right)^{\frac{1}{r}}$. From {prf:ref}`Thm:PropertiesFunctions:Powernon-decreasenon-increase` we know that the function $x^{\frac{1}{r}}$ is strictly increasing on $[x_1,\infty)$, so we must have $x_1<a<x_2$. Now we choose $\delta>0$ in such a way that $x_1\leq a-\delta$ and $a+\delta\leq x_2$. We know that for any $x$ with $|x-a|<\delta$ we have $x_1\leq a-\delta<x<a+\delta\leq x_2$, so since $f$ is strictly increasing on $[x_1,x_2]$ by {prf:ref}`Thm:PropertiesFunctions:Powernon-decreasenon-increase`, we obtain $f(x_1)<f(x)<f(x_2)$, i.e. 

$$
 a^r-\varepsilon=\left(\left(a^r-\varepsilon\right)^{\frac{1}{r}}\right)^r=f(x_1)<x^r<f(x_2)=\left(\left(a^r+\varepsilon\right)^{\frac{1}{r}}\right)^r=a^r+\varepsilon
$$

This means that $|x^r-a^r|<\varepsilon$, as desired. Hence, $f$ is continuous at $a$. Now suppose that $a=0$ and $r$ is not of the form $r=\dfrac{p}{q}$ with $p$ and $q>0$ integers with both $p$ and $q$ odd. We define $x_2=\varepsilon^{\frac{1}{r}}$. Then we see that $x_2>0$. Now we choose $\delta>0$ in such a way that $a+\delta\leq x_2$. We know that for any $x\geq 0$ with $|x|<\delta$ we have $0\leq x<a+\delta\leq x_2$, so since $f$ is strictly increasing on $[0,x_2]$ by {prf:ref}`Thm:PropertiesFunctions:Powernon-decreasenon-increase`, we obtain $f(0)\leq f(x)<f(x_2)$, i.e. 

$$
 0^r-\varepsilon<0=f(0) \leq x^r<f(x_2)=\left(\varepsilon^{\frac{1}{r}}\right)^r=0^r+\varepsilon.
$$

This means that $\displaystyle\lim_{x\rightarrow 0^+}f(x)=f(0)$. If $r$ is not of the form $r=\dfrac{p}{q}$ with $p$ and $q>0$ integers with $p$ even and $q$ odd, then the domain of $f$ is $[0,\infty)$, so then we would immediately find $\displaystyle\lim_{x\rightarrow 0}f(x)=f(0)$, which means that $f$ is continuous in $0$. If $r$ is of the form $r=\dfrac{p}{q}$ with $p$ and $q>0$ integers with $p$ even and $q$ odd, then we have for any $x$ that 

$$
 f(x)=x^r=\sqrt[q]{x^p}=\sqrt[q]{\left(-x\right)^p}=\left(-x\right)^r=f(-x).
$$

In that case, we obtain

$$
 \lim_{x\rightarrow 0^-}f(x)=\lim_{x\rightarrow 0^-}f(-x)=\lim_{x\rightarrow 0^+}f(x)=f(0),
$$

so we find that $\lim_{x\rightarrow 0}f(x)=f(0)$, which means that $f$ is continuous in $0$.

Now suppose that $r=\dfrac{p}{q}$ with $p$ and $q>0$ integers with $q$ odd. Then (and only then) the domain of $f$ also contains the interval $(-\infty,0)$ so we let $a$ be in $(-\infty,0)$. Note that for $x<0$ we have, if $p$ is odd

$$
 f(x)=x^r=\sqrt[q]{x^p}=-\sqrt[q]{\left(-x\right)^p}=-\left(-x\right)^r=-f(-x),
$$

while if $p$ is even we have

$$
 f(x)=x^r=\sqrt[q]{x^p}=\sqrt[q]{\left(-x\right)^p}=\left(-x\right)^r=f(-x).
$$

Since $f$ is continuous at $-a$, we obtain from {prf:ref}`Theorem:Continuity:Composition` that $f$ is also continuous at $a$. 

Since $a$ was chosen arbitrarily, $f$ is continuous on its maximal domain.

For $r=0$, we have the function $f(x)=x^r=1$. We already saw that this function is continuous in {prf:ref}`Theorem:Continuity:ContPoly`.

Now, finally, we let $r<0$ and consider the function $f(x)=x^r$. Then $f(x)=\frac{1}{x^{-r}}$ and since $-r>0$ the function $x\mapsto x^{-r}$ is continuous on its maximal domain. Then $f$ is continuous on its maximal domain as it is the quotient of two continuous functions.

**Continuity of $|x|$:** Let $f(x)=|x|$. For $a>0$, we have $\lim\limits_{x\rightarrow a}|x|=\lim\limits_{x\rightarrow a}x=a=|a|$, since the function $x$ is continuous at $a$. Similarly, for $a<0$, we have $\lim\limits_{x\rightarrow a}|x|=\lim\limits_{x\rightarrow a}-x=-a=|a|$, since the function $-x$ is continuous at $a$. Finally, we consider $a=0$. Then we have $\lim\limits_{x\rightarrow 0^+}|x|=\lim\limits_{x\rightarrow 0^+}x=0=|0|$, since the function $x$ is continuous at $0$. Similarly, we have $\lim\limits_{x\rightarrow 0^-}|x|=\lim\limits_{x\rightarrow 0^-}-x=-0=|0|$, since the function $-x$ is continuous at $0$. We conclude that $\lim\limits_{x\rightarrow 0}|x|=0=|0|$, so $f$ is continuous at $0$. Hence, $f$ is continuous on its maximal domain.

**Continuity of $b^x$:** Let $b>0$ be given and consider the function $f(x)=b^x$. Recall from {numref}`Subsec:RealnumbersExp` how this function was defined: for a rational number $a=\frac{p}{q}$ (with $p$ and $q$ integers), we defined $b^a=b^{\frac{p}{q}}=\sqrt[q]{b^p}$. Then for an irrational number $a$ we 'filled in the gap' by approximating $b^a$ from below by a sequence of numbers $b^{x_1},b^{x_2},b^{x_3},\ldots$ and from above by $b^{y_1},b^{y_2},b^{y_3},\ldots$ where $x_1,x_2,x_3,\ldots$ and $y_1,y_2,y_3,\ldots$ are rational and approach the value $a$ (more mathematically: the sequences $\left\{x_n\right\}_{n=1}^\infty$ and $\left\{y_n\right\}_{n=1}^\infty$ converge to $a$, see {numref}`Section:SequenceConvergence`). Doing a lot of heavy lifting, we constructed $b^a$ in such a way that the function $f$ is continuous at $a$. As such, this function is continuous everywhere.

**Continuity of $\log_b(x)$:** Let $b>0$ with $b\neq 1$ and consider $f(x)=\log_b(x)$. Then $f$ is the inverse function of the continuous function $b^x$. So by {prf:ref}`Theorem:Continuity:Inverse` $f$ is continuous.

**Continuity of $\sin(x)$ and $\cos(x)$:** Now consider the function $f(x)=\sin(x)$. We will first show that $f$ is continuous at $0$ by showing that $\lim\limits_{x\rightarrow 0}\sin(x)=\sin(0)=0$. For this, we will show that $|\sin(x)|\leq |x|$ for all $-\frac{\pi}{2}<x<\frac{\pi}{x}$, which will allow us to use the squeeze theorem. First consider $x$ with $0<x<\frac{\pi}{2}$. We consider a circle with radius $1$, centered around the origin $O$. Then we consider two points $A$ and $B$ on the circle such that the angle between the line pieces $OA$ and $OB$ is exactly $x$, as shown in the figure below.

::::{applet}
:url: calculus/continuity/continuity_of_sine_and_cosine
:name: Fig:Continuity:Standardfunctions
:class: dark-light
:nonumber:

Circle with centre $O$ and points $A$ and $B$ on its circumference, where $A$ lies on the positive horizontal axis. Triangle $AOB$ is shown with angle $x$ between $OA$ and $OB$. Point $C$ lies on line $OA$, directly below $B$.
::::

Consider the point $C$ that lies on the line piece $OA$ in such a way that the triangle $OCB$ is a right triangle. By the geometric definition of the sine, we have $\sin(x)=\frac{|BC|}{|OB|}=|BC|$, since $B$ lies on the circle with radius $1$ and centre $O$. Note that $C$ is the closest point to $B$ on the line through $O$ and $A$, since the line piece $BC$ is orthogonal to the line piece $OA$. As such, we must have $|BC|\leq |BA|$. The length of the part of the circle from $A$ to $B$ is exactly $\frac{x}{2\pi}$ times the total circumference of the circle. Since the circle has radius $1$, this length is $\frac{x}{2\pi}2\pi=x$. Since $|AB|$ is the distance between $A$ and $B$, and $x$ is the length of a different path from $A$ to $B$ (namely the one following the circle), we must have $|AB|\leq x$. Combining the inequalities gives 

$$
 \sin(x)=|BC|\leq |AB|\leq x.
$$ 

Since $\sin(x)$ and $x$ are both positive, we find $|\sin(x)|\leq |x|$. For $-\frac{\pi}{2}<x<0$ we have $0<-x<\frac{\pi}{2}$ and we find

$$
 |\sin(x)|=|-\sin(-x)|=|\sin(-x)|\leq|-x|=|x|,
$$

as desired. So for all $-\frac{\pi}{2}<x<\frac{\pi}{x}$ we have $|\sin(x)|\leq |x|$, i.e. we have $-|x|\leq \sin(x)\leq |x|$. Since $|x|$ and $-|x|$ are continuous, we find $\lim\limits_{x\rightarrow 0}-|x|=-|0|=0$ and $\lim\limits_{x\rightarrow 0}|x|=|0|=0$. By {prf:ref}`Theorem:LimitAtPoint:Squeezetheorem` we find that $\lim\limits_{x\rightarrow 0}\sin(x)=0=\sin(0)$ as well. Hence, the sine is continuous at $0$. 

Before establishing that the sine is continuous at any other point, we will first establish that that $g(x)=\cos(x)$ is continuous at $0$ as well. For this we evaluate

$$
 \lim\limits_{x\rightarrow 0}\left(\cos(x)-1\right)=\lim\limits_{x\rightarrow 0}\left(\cos(x)-1\right)\frac{\cos(x)+1}{\cos(x)+1}=\lim\limits_{x\rightarrow 0}\frac{\cos(x)^2-1}{\cos(x)+1}=\lim\limits_{x\rightarrow 0}\frac{-\sin(x)^2}{\cos(x)+1}.
$$

By the geometrical definition of the cosine, we know that the cosine is strictly decreasing on the interval $\left[0,\frac{\pi}{2}\right]$, so we find $0=\cos\left(\frac{\pi}{2}\right)\leq \cos(x)\leq  \cos(0)=1$ for all $0\leq x\leq\frac{\pi}{2}$. Since $\cos(-x)=\cos(x)$, we find that $0\leq \cos(x)\leq1$ and, therefore, $1\leq \cos(x)+1\leq2$ holds for all $-\frac{\pi}{2}\leq x\leq \frac{\pi}{2}$. As such, we find that 

$$
 \frac{-\sin(x)^2}{1}\leq \frac{-\sin(x)^2}{\cos(x)+1}\leq \frac{-\sin(x)^2}{2}
$$

for all $-\frac{\pi}{2}\leq x\leq \frac{\pi}{2}$. Since the sine is continuous at $0$, we find that 

$$
 \lim\limits_{x\rightarrow 0}-\sin(x)^2=-\sin(0)^2=0.
$$

By {prf:ref}`Theorem:LimitAtPoint:Squeezetheorem` we find that 

$$
 \lim\limits_{x\rightarrow 0}\left(\cos(x)-1\right)=\lim\limits_{x\rightarrow 0}\frac{-\sin(x)^2}{\cos(x)+1}=0,
$$

so

$$
 \lim\limits_{x\rightarrow 0}\cos(x)=1=\cos(0).
$$

Hence, the cosine is continuous at $0$.


Now we consider any point $a$ and we will show that the sine is continuous at $a$. For any $x$ we write $\sin(x)=\sin(a+(x-a))=\sin(a)\cos(x-a)+\cos(a)\sin(x-a)$. Let $\varepsilon>0$ be given. Since the cosine is continuous at $0$, we can take $\delta_1>0$ such that for all $x$ with $0<|x|<\delta_1$ we have $|\cos(x)-1|<\frac{\varepsilon}{2}$. Also, since the sine is continuous at $0$, we can take $\delta_2>0$ such that for all $x$ with $0<|x|<\delta_2$ we have $|\sin(x)|<\frac{\varepsilon}{2}$. We let $\delta=\min(\delta_1,\delta_2)$, i.e. $\delta$ is the smallest of $\delta_1$ and $\delta_2$. Then for $x$ with $0<|x-a|<\delta$ we can estimate

$$
 \begin{array}{lcll}|\sin(x)-\sin(a)|&=&|\sin(a)\cos(x-a)+\cos(a)\sin(x-a)-\sin(a)|&\\
 &\leq &|\sin(a)\cos(x-a)-\sin(a)|+|\cos(a)\sin(x-a)|\qquad &\text{using the triangle inequality}\\
 &=&|\sin(a)||\cos(x-a)-1|+|\cos(a)||\sin(x-a)|&\\
 &\leq &|\cos(x-a)-1|+|\sin(x-a)|&\text{since }|\sin(a)|\leq 1\,\text{ and }\,|\cos(a)|\leq 1\\
 &\leq &\frac{\varepsilon}{2}+\frac{\varepsilon}{2}&\text{since }\,0<|x-a|<\delta\leq \delta_2\\
 &=&\varepsilon&\end{array}
$$

Here we used the triangle inequality {prf:ref}`thm:triangle_inequality_real_numbers`. Hence, we have shown that $\lim\limits_{x\rightarrow a}\sin(x)=\sin(a)$. So the sine is continuous everywhere. Note that $\cos(x)=\sin\left(\frac{\pi}{2}-x\right)$, so the cosine is the composition of the continuous functions $\sin(x)$ and $\frac{\pi}{2}-x$, which by {prf:ref}`Theorem:Continuity:Composition` means that the cosine is continuous as well.

**Continuity of $\tan(x)$:** The function $\tan(x)=\frac{\sin(x)}{\cos(x)}$ is the quotient of two continuous functions and is, therefore, itself continuous on its maximal domain. 

**Continuity of $\arcsin(x)$, $\arccos(x)$ and $\arctan(x)$:** Finally, the inverse trigonometric functions $\arcsin(x)$, $\arccos(x)$ and $\arctan(x)$ are inverse functions of continuous functions, so by {prf:ref}`Theorem:Continuity:Inverse` they are continuous as well.
::::::

With these results at hand, we can finally prove the fundamental results from {numref}`Section:LimitPoint` which we used in most computations in that section.

:::{admonition} Proof of {prf:ref}`Theorem:LimitAtPoint:Directsub`
:class: tudproof, dropdown
If $f$ is a polynomial, rational function, power of $x$, (inverse) trigonometric function, exponential function or logarithmic function and $a$ is in the domain of $f$, then $f$ is continuous at $a$ by {prf:ref}`Theorem:Continuity:Standardfunctions`, possibly combined with {prf:ref}`Theorem:Continuity:Basiccomputationrules`. As such, we must have $\lim\limits_{x\rightarrow a}f(x)=f(a)$, as desired.
:::

We can also establish a more general version of {prf:ref}`Theorem:LimitAtPoint:Substitution` and {prf:ref}`Theorem:LimitAtInfinity:Substitution`, which, in turn, we can use to prove these results.

::::::{prf:theorem} Substitution for limit at a point
:label: Theorem:Continuity:Substitution
Let $f$ be a function and suppose that the domain of $f$ contains an open interval of the form $(c_1,c_2)$ and let $b$ be in $(c_1,c_2)$. Suppose that $f$ is continuous at $b$. In addition, let $g$ be a function of which the domain contains an open interval of the form $(d_1,a)$ or $(a,d_2)$ and suppose that $\lim\limits_{x\rightarrow a}g(x)=b$. Then $\lim\limits_{x\rightarrow a}f(g(x))=f\left(\lim\limits_{x\rightarrow a}g(x)\right)=f(b)$.
::::::

:::{admonition} Proof of {prf:ref}`Theorem:Continuity:Substitution`
:class: tudproof, dropdown
Consider the function 

$$
 h(x)=\left\{\begin{array}{ll}g(x)&\text{if }\,x\neq a\\ b&\text{if }\,x=a.\end{array}\right.
$$

Since $\lim\limits_{x\rightarrow a}h(x)=\lim\limits_{x\rightarrow a}g(x)=b=h(a)$, $h$ is continuous at $a$. As such, the function $f\circ h$ is continuous by {prf:ref}`Theorem:Continuity:Composition` at $a$. Note that for $x\neq a$ we have $f(h(x))=f(g(x))$. Then we find

$$
 \lim\limits_{x\rightarrow a}f(g(x))=\lim\limits_{x\rightarrow a}f(h(x))=f(h(a))=f(b)=f\left(\lim\limits_{x\rightarrow a}g(x)\right).
$$
:::

:::{admonition} Proof of {prf:ref}`Theorem:LimitAtPoint:Substitution`
:class: tudproof, dropdown
:name: prf:Continuity:Prooflimitpointsub
If $f$ is a polynomial, rational function, power of $x$, (inverse) trigonometric function, exponential function or logarithmic function and $b$ is in the domain of $f$, then $f$ is continuous at $b$ by {prf:ref}`Theorem:Continuity:Standardfunctions`, possibly combined with {prf:ref}`Theorem:Continuity:Basiccomputationrules`. The result then follows from {prf:ref}`Theorem:Continuity:Substitution`.


:::

::::::{prf:theorem} Substitution for limit at plus or minus infinity
:label: Theorem:Continuity:SubstitutionInf
Let $f$ be a function and suppose that the domain of $f$ contains an open interval of the form $(c_1,c_2)$ and let $b$ in $(c_1,c_2)$. Suppose that $f$ is continuous at $b$. In addition, let $g$ be a function of which the domain contains an interval of the form $[d,\infty)$ and suppose that $\lim\limits_{x\rightarrow \infty}g(x)=b$. Then $\lim\limits_{x\rightarrow \infty}f(g(x))=f\left(\lim\limits_{x\rightarrow \infty}g(x)\right)=f(b)$.

A similar result holds for limits at minus infinity.
::::::

::::{admonition} Proof of {prf:ref}`Theorem:Continuity:SubstitutionInf`
:class: tudproof, dropdown

:::{local-fn-def} Footnoteroleepsdelt
Hence, $\delta$ takes the role here that $\varepsilon$ usually takes.
:::

Unfortunately, since we are dealing with a limit at infinity, we cannot refer to {prf:ref}`Theorem:Continuity:Composition`. Instead, we will use the precise definition of a limit at infinity. Let $\varepsilon>0$ be given. Since $f$ is continuous at $b$, we can find $\delta>0$ such that for all $x$ in the domain of $f$ with $0<|x-b|<\delta$ we have $|f(x)-f(b)|<\varepsilon.$ Then, since $\lim\limits_{x\rightarrow \infty}g(x)=b$ we can take $N$ such that for all $x$ with $x>N$ we have $|g(x)-b|<\delta${local-fn}`Footnoteroleepsdelt`. Then for $x>N$ we have that $g(x)$ is a number with $|g(x)-b|<\delta$, which means that $|f(g(x))-f(b)|<\varepsilon$. This precisely means that $\lim\limits_{x\rightarrow \infty}f(g(x))=f(b)$, as desired.
::::

:::{admonition} Proof of {prf:ref}`Theorem:LimitAtInfinity:Substitution`
:class: tudproof, dropdown
If $f$ is a polynomial, rational function, power of $x$, (inverse) trigonometric function, exponential function or logarithmic function and $b$ is in the domain of $f$, then $f$ is continuous at $b$ by {prf:ref}`Theorem:Continuity:Standardfunctions`, possibly combined with {prf:ref}`Theorem:Continuity:Basiccomputationrules`. As such, the result follows from {prf:ref}`Theorem:Continuity:SubstitutionInf`.

:::

In case the outer function is not continuous, we need additional assumptions on the inner function to use the substitution rule for limits.

::::::{prf:theorem} 
:label: Theorem:Continuity:SubstitutionAlt
Let $f$ and $g$ be functions such that $g$ is one-to-one and continuous on an open interval $I$ containing a number $a$. Then $\displaystyle\lim_{x\rightarrow a}f(g(x))$ exists precisely when $\displaystyle \lim_{y\rightarrow g(a)}f(y)$ exists. In case these limits exist, they are equal.
::::::

:::{admonition} Proof of {prf:ref}`Theorem:Continuity:SubstitutionAlt`
:class: tudproof, dropdown

Suppose first that $\displaystyle\lim_{x\rightarrow a}f(g(x))=L$. Let $\varepsilon>0$ be given. Then we can find $\delta>0$ such that for all $x$ with $0<|x-a|<\delta$ we have 

$$
 |f(g(x))-L|<\varepsilon.
$$  

We write $g(I)$ for the set of all values of the form $g(x)$ for $x$ in $I$ and we note that $g(a)$ is in $g(I)$. Since $g$ is one-to-one, the restriction of $g$ from $I$ to $g(I)$ is bijective. Then by {prf:ref}`Theorem:Continuity:Inverse`, the inverse function $g^{-1}$ is continuous on $g(I)$. So we can find $\tilde{\delta}>0$ such that for all $y$ with $0<|y-g(a)|<\tilde{\delta}$ we have 

$$
 |g^{-1}(y)-a|=|g^{-1}(y)-g^{-1}(g(a))|<\delta.
$$

Note that for any $y$ with $0<|y-g(a)|<\tilde{\delta}$ we have $g^{-1}(y)\neq g{^{-1}}(g(a))=a$, so $|g^{-1}(y)-a|\neq 0$, since $g^{-1}$ is one-to-one. This means that for any $y$ with $0<|y-g(a)|<\tilde{\delta}$ we have $0<|g^{-1}(y)-a|<\delta$, from which it follows that

$$
 |f(g(g^{-1}(y)))-L|<\varepsilon.
$$

As such, we find that $\displaystyle \lim_{y\rightarrow g(a)}f(y)=L$.

Now suppose that $\displaystyle \lim_{y\rightarrow g(a)}f(y)=L$. We write $h=f\circ g$. Then we find that $f=f\circ g\circ g^{-1}=h\circ g^{-1}$, so we have

$$
 \lim_{y\rightarrow g(a)}f(y)=\lim_{y\rightarrow g(a)}h(g^{-1}(y)).
$$

In addition, we find that

$$
 \lim_{x\rightarrow a}f(g(x))=\lim_{x\rightarrow a}h(x)=\lim_{x\rightarrow g^{-1}(g(a))}h(x).
$$

Note that $g^{-1}$ is one-to-one and continuous on an interval that contains $g(a)$. So now we can apply the first half of this proof to the function $h$ instead of $f$ and $g^{-1}$ instead of $g$ to conclude that 

$$
 \lim_{x\rightarrow a}f(g(x))=\lim_{x\rightarrow g^{-1}(g(a))}h(x)=\lim_{y\rightarrow g(a)}h(g^{-1}(y))=\lim_{y\rightarrow g(a)}f(y)=L.
$$

:::


::::::{prf:example} 
:label: Ex:Continuity:Secondexample

Consider the function 

$$
 f(x)=\left\{\begin{array}{ll}2^x+b&\text{if }\,x< 2,\\ 2b+10&\text{ if }\,x=2,\\ x^2-3x&\text{if }\,x>2.\end{array}\right.
$$

We want to find out for which value of $b$, if any, the function is continuous. By {prf:ref}`Theorem:Continuity:Standardfunctions` and {prf:ref}`Theorem:Continuity:Basiccomputationrules` the function $f$ is continuous at each point $a$ except possibly at $a=2$. In order to establish when (if ever) $f$ is continuous at $a=2$, we evaluate

$$
\begin{align*}
 \lim\limits_{x\rightarrow2^-}f(x) &= \lim\limits_{x\rightarrow2^-}2^x+b \\
 &=2^2+b \\
 &=4+b,\\
 \lim\limits_{x\rightarrow2^+}f(x) &= \lim\limits_{x\rightarrow2^+}x^2-3x\\
 &=2^2-3\cdot 2\\
 &=-2,\\
 f(2)&=2b+10.
\end{align*}
$$

So in order for $f$ to be continuous at $2$, we need to have $4+b=-2=2b+10$, i.e. $b=-6$. So $f$ is continuous everywhere if $b=-6$ and otherwise, it is continuous everywhere except at $2$.



:::{applet}
:url: calculus/continuity/investigating_continuity
:name: Fig:Continuity:Secondexample
:class: dark-light

The function $f(x)$ and a slider for the parameter $b$. Can you recreate the result of the example using the slider?

:::
::::::

::::{question}
:type: multiple-choice
:variant: multiple-select
:admonition:
:class: question
:showanswer:

Consider the next function $g$, of which the graph is shown in {numref}`Fig:Continuity:PollQuestionSlider`:

$$
g(x)=\left\{\begin{array}{ll}-bx^4,&\text{if }\,x< 1,\\ b^2,&\text{if }\,x=1,\\ (b+1)x+1,&\text{if }\,x> 1. \end{array}\right.
$$

The value of the parameter $b$ can be changed using the slider, which in turn affects function $g$ and its graph.

_Select all values of $b$ for which $g$ is continuous at $x=1$._
---
[ ] $b=-3$.
> If $b=-3$, then $\lim\limits_{x\rightarrow 1^-}g(x)=\lim\limits_{x\rightarrow 1^-}3x^4=3$, $\lim\limits_{x\rightarrow 1^+}g(x)=\lim\limits_{x\rightarrow 1^+}-2x+1=-1$ and $g(1)=9$. Since the two limits are unequal, the function is not continuous at $1$.
[ ] $b=-2$.
> If $b=-2$, then $\lim\limits_{x\rightarrow 1^-}g(x)=\lim\limits_{x\rightarrow 1^-}2x^4=2$, $\lim\limits_{x\rightarrow 1^+}g(x)=\lim\limits_{x\rightarrow 1^+}-x+1=0$ and $g(1)=4$. Since the two limits are unequal, the function is not continuous at $1$.
[x] $b=-1$.
> Indeed, if $b=-1$, then $\lim\limits_{x\rightarrow 1^-}g(x)=\lim\limits_{x\rightarrow 1^-}x^4=1$, $\lim\limits_{x\rightarrow 1^+}g(x)=\lim\limits_{x\rightarrow 1^+}1=1$ and $g(1)=1$. Since the two limits are equal to each other and equal to $g(1)$, the function is continuous at $1$.
[ ] $b=0$.
> If $b=0$, then $\lim\limits_{x\rightarrow 1^-}g(x)=\lim\limits_{x\rightarrow 1^-}0=0$, $\lim\limits_{x\rightarrow 1^+}g(x)=\lim\limits_{x\rightarrow 1^+}x+1=2$ and $g(1)=0$. Since the two limits are unequal, the function is not continuous at $1$.
[ ] $b=1$.
> If $b=1$, then $\lim\limits_{x\rightarrow 1^-}g(x)=\lim\limits_{x\rightarrow 1^-}-x^4=-1$, $\lim\limits_{x\rightarrow 1^+}g(x)=\lim\limits_{x\rightarrow 1^+}2x+1=3$ and $g(1)=1$. Since the two limits are unequal, the function is not continuous at $1$.
[ ] $b=2$.
> If $b=2$, then $\lim\limits_{x\rightarrow 1^-}g(x)=\lim\limits_{x\rightarrow 1^-}-2x^4=-2$, $\lim\limits_{x\rightarrow 1^+}g(x)=\lim\limits_{x\rightarrow 1^+}3x+1=4$ and $g(1)=4$. Since the two limits are unequal, the function is not continuous at $1$.
[ ] $b=3$.
> If $b=3$, then $\lim\limits_{x\rightarrow 1^-}g(x)=\lim\limits_{x\rightarrow 1^-}-3x^4=-3$, $\lim\limits_{x\rightarrow 1^+}g(x)=\lim\limits_{x\rightarrow 1^+}4x+1=5$ and $g(1)=9$. Since the two limits are unequal, the function is not continuous at $1$.
---

:::{applet}
:url: calculus/continuity/investigating_continuity_2
:name: Fig:Continuity:PollQuestionSlider
:class: dark-light

A function $g(x)$ and a slider for the parameter $b$.

:::
::::


(Subsec:ContLeftRight)=

## Left and right continuity

Consider the function from {prf:ref}`Ex:Continuity:Visual`. We saw that this function was not continuous at $-2$, since the left and right limit were unequal. However, we can read off from the graph that $\lim\limits_{x\rightarrow -2^-}f(x)=f(-2)$. So if we ignore the part of the function to the right of $-2$, the function is continuous. We say that the function is **left-continuous** at $-2$. Although left continuity (and the corresponding **right continuity**) is a bit weaker than regular continuity, it is still a useful concept to consider.

::::::{prf:definition} 
:label: Def:Continuity:Continuityleftright

Let $f$ be a function and $a$ a point in the domain of $f$. Then we say that $f$ is **left-continuous** at $a$ if $\lim\limits_{x\rightarrow a^-}f(x)=f(a)$. 

Similarly, $f$ is **right-continuous** at $a$ if $\lim\limits_{x\rightarrow a^+}f(x)=f(a)$. 
::::::

::::::{prf:theorem} 
:label: Thm:Continuity:Continuityleftright

Suppose that the domain of $f$ contains an open interval $(b,c)$ and let $a$ in $(b,c)$. Then $f$ is continuous at $a$ precisely when $f$ is both left and right-continuous at $a$.
::::::

:::{admonition} Proof of {prf:ref}`Thm:Continuity:Continuityleftright`
:class: tudproof
A function is both left and right-continuous at $a$, when both identities $\lim\limits_{x\rightarrow a^-}f(x)=f(a)$ and $\lim\limits_{x\rightarrow a^+}f(x)=f(a)$ hold. By {prf:ref}`Theorem:LimitAtPoint:Leftrightequal` this happens precisely when $\lim\limits_{x\rightarrow a}f(x)=f(a)$, i.e. when $f$ is continuous at $a$.
:::

::::::{prf:example} 
:label: Example:Continuity:Continuityleftright

Consider the function

$$
f(x)=\left\{\begin{array}{ll}3x+4,&\text{if }\,x\leq 0,\\ \ln(x)+3,&\text{if }\,0<x<1,\\ 3-x,&\text{if }\,1\leq x. \end{array}\right.
$$

We want to find out at which points $f$ is continuous (either regular, left or right). Since the functions $3x+4$, $\ln(x)+3$ and $3-x$ are continuous on their domains, the only problems can arise at the points where we switch between which formula is used to describe the function values, i.e. at $0$ and $1$. We can evaluate

$$
\begin{align*}
 \lim\limits_{x\rightarrow 0^-}f(x)&=\lim\limits_{x\rightarrow 0^-}3x+4=4,\\
  \lim\limits_{x\rightarrow 0^+}f(x)&=\lim\limits_{x\rightarrow 0^+}\ln(x)+3=-\infty,\\
  f(0)&=4.
\end{align*}
$$

Hence, the limit $\lim\limits_{x\rightarrow 0}f(x)$ does not exist, so the function is not continuous at $0$. However, we do find that $\lim\limits_{x\rightarrow 0^-}f(x)=f(0)$. As such, the function is left-continuous at $0$ (but not right-continuous).

Similarly, we can evaluate

$$
\begin{align*}
 \lim\limits_{x\rightarrow 1^-}f(x)&=\lim\limits_{x\rightarrow 1^-}\ln(x)+3=3,\\
  \lim\limits_{x\rightarrow 1^+}f(x)&=\lim\limits_{x\rightarrow 1^+}3-x=2,\\
  f(1)&=2.
\end{align*}
$$

Hence, the limit $\lim\limits_{x\rightarrow 1}f(x)$ does not exist, so the function is not continuous at $1$. However, we do find that $\lim\limits_{x\rightarrow 1^+}f(x)=f(1)$. We conclude that the function is right-continuous at $1$ (but not left-continuous).

::::{applet}
:url: calculus/continuity/continuity_from_the_right
:name: Fig:Continuity:Continuityleftright
:class: dark-light

The function $f$ as an example for left and right continuity.
::::

::::::

::::{question}
:type: multiple-choice
:variant: multiple-select
:admonition:
:class: question
:showanswer:

Consider the next function $g$, of which the graph is shown in {numref}`Fig:Continuity:PollQuestionSlider2`:

$$
g(x)=\left\{\begin{array}{ll}-bx^4,&\text{if }\,x< 1,\\ b^2,&\text{if }\,x=1,\\ (b+1)x+1,&\text{if }\,x> 1. \end{array}\right.
$$

The value of the parameter $b$ can be changed using the slider, which in turn affects function $g$ and its graph.

_Select all values of $b$ for which $g$ is not continuous at $x=1$, but is continuous from the right or from the left._
---
[ ] $b=-3$.
> If $b=-3$, then $\lim\limits_{x\rightarrow 1^-}g(x)=\lim\limits_{x\rightarrow 1^-}3x^4=3$, $\lim\limits_{x\rightarrow 1^+}g(x)=\lim\limits_{x\rightarrow 1^+}-2x+1=-1$ and $g(1)=9$. Since the two limits are unequal, the function is not continuous at $1$. None of the two limits are equal to $g(1)$, so the function is neither left nor right-continuous at $1$.
[ ] $b=-2$.
> If $b=-2$, then $\lim\limits_{x\rightarrow 1^-}g(x)=\lim\limits_{x\rightarrow 1^-}2x^4=2$, $\lim\limits_{x\rightarrow 1^+}g(x)=\lim\limits_{x\rightarrow 1^+}-x+1=0$ and $g(1)=4$. Since the two limits are unequal, the function is not continuous at $1$. None of the two limits are equal to $g(1)$, so the function is neither left nor right-continuous at $1$.
[ ] $b=-1$.
> Indeed, if $b=-1$, then $\lim\limits_{x\rightarrow 1^-}g(x)=\lim\limits_{x\rightarrow 1^-}x^4=1$, $\lim\limits_{x\rightarrow 1^+}g(x)=\lim\limits_{x\rightarrow 1^+}1=1$ and $g(1)=1$. Since the two limits are equal to each other and equal to $g(1)$, the function is continuous at $1$.
[x] $b=0$.
> If $b=0$, then $\lim\limits_{x\rightarrow 1^-}g(x)=\lim\limits_{x\rightarrow 1^-}0=0$, $\lim\limits_{x\rightarrow 1^+}g(x)=\lim\limits_{x\rightarrow 1^+}x+1=2$ and $g(1)=0$. Since the two limits are unequal, the function is not continuous at $1$. Since the limit from the left is equal to $g(1)$, the function is left-continuous at $1$ (but not right-continuous).
[ ] $b=1$.
> If $b=1$, then $\lim\limits_{x\rightarrow 1^-}g(x)=\lim\limits_{x\rightarrow 1^-}-x^4=-1$, $\lim\limits_{x\rightarrow 1^+}g(x)=\lim\limits_{x\rightarrow 1^+}2x+1=3$ and $g(1)=1$. Since the two limits are unequal, the function is not continuous at $1$. None of the two limits are equal to $g(1)$, so the function is neither left nor right-continuous at $1$.
[x] $b=2$.
> If $b=2$, then $\lim\limits_{x\rightarrow 1^-}g(x)=\lim\limits_{x\rightarrow 1^-}-2x^4=-2$, $\lim\limits_{x\rightarrow 1^+}g(x)=\lim\limits_{x\rightarrow 1^+}3x+1=4$ and $g(1)=4$. Since the two limits are unequal, the function is not continuous at $1$. Since the limit from the right is equal to $g(1)$, the function is right-continuous at $1$ (but not left-continuous).
[ ] $b=3$.
> If $b=3$, then $\lim\limits_{x\rightarrow 1^-}g(x)=\lim\limits_{x\rightarrow 1^-}-3x^4=-3$, $\lim\limits_{x\rightarrow 1^+}g(x)=\lim\limits_{x\rightarrow 1^+}4x+1=5$ and $g(1)=9$. Since the two limits are unequal, the function is not continuous at $1$. None of the two limits are equal to $g(1)$, so the function is neither left nor right-continuous at $1$.
---

:::{applet}
:url: calculus/continuity/investigating_continuity_2
:name: Fig:Continuity:PollQuestionSlider2
:class: dark-light

A function $g(x)$ and a slider for the parameter $b$.

:::
::::

(Subsec:ContinuityGrasple)=

## Grasple exercises

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/29ea94e5-5bfa-4c89-8880-770e8e19beb9?id=133489
:label: Grasple:133489
:dropdown:
:description: Reading off continuity from a graph.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/9c8e1655-064b-435f-8206-781386033b26?id=133501
:label: Grasple:133501
:dropdown:
:description: Reading off continuity from a graph.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/2de547ab-01df-4451-b2c8-b2d565fb4845?id=134119
:label: Grasple:134119
:dropdown:
:description: Checking continuity.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/d5ad48e9-8320-474f-bce7-f711929da194?id=134120
:label: Grasple:134120
:dropdown:
:description: Checking continuity.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/17f576e3-ee15-4a9b-9ab4-a9e5deb87a04?id=134122
:label: Grasple:134122
:dropdown:
:description: Checking continuity.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/516eefd5-6e4d-42f0-9cf7-ea54159a3262?id=126101
:label: Grasple:126101
:dropdown:
:description: Continuity of piecewise defined function.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/2e8691ba-b5cd-48c7-bbc5-ca6a94481eda?id=126174
:label: Grasple:126174
:dropdown:
:description: Continuity of piecewise defined function.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/445e61d2-3524-494b-b2de-86e6ce4afdfb?id=71061
:label: Grasple:71061
:dropdown:
:description: Continuity of piecewise defined function.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/720c95b4-58da-476e-a7a6-489a0c11c98e?id=71067
:label: Grasple:71067
:dropdown:
:description: Continuity of piecewise defined function.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/1a52582e-aa31-4c85-907e-8f9d2dbfa64a?id=71084
:label: Grasple:71084
:dropdown:
:description: Continuity of rounding function.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/7a20b481-0633-4bbe-9ddd-ab543f3a8419?id=71860
:label: Grasple:71860
:dropdown:
:description: Continuity of fractional part.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/c142b871-cbf8-4b80-8d9e-4482a373fed3?id=71152
:label: Grasple:71152
:dropdown:
:description: Continuity of $\sin\left(\frac{1}{x}\right)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/d41b9b5f-ed30-4ff7-bf03-8fad78f2dc14?id=71154
:label: Grasple:71154
:dropdown:
:description: Continuity of $x\sin\left(\frac{1}{x}\right)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/db5adbfb-cc9f-4fdb-9192-204dad31bddd?id=70561
:label: Grasple:70561
:dropdown:
:description: Continuity of product function.

::::


::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/e5d12e97-b986-442c-9352-e38d034d61c7?id=130757
:label: Grasple:130757
:dropdown:
:description: Left- and right-continuity.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/8a96a8e7-62aa-40dc-bb17-2b3a76f579cd?id=130761
:label: Grasple:130761
:dropdown:
:description: Left- and right-continuity.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/50052d0d-a89a-4096-9d81-72c898a37d50?id=74182
:label: Grasple:74182
:dropdown:
:description: Limit at infinity involving sines and exponentials.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/69d04f22-bf0e-4c08-ab3e-3644096d2ffe?id=74229
:label: Grasple:74229
:dropdown:
:description: Limit at infinity involving cosines and logarithms.
::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/99ca75a4-5529-4236-96e4-612120d08955?id=75748
:label: Grasple:75748
:dropdown:
:description: Limit at infinity involving cosines and exponentials.
::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/4f72dd27-5d72-47a2-8ef1-f11f6c49ea7a?id=74228
:label: Grasple:74228
:dropdown:
:description: Limit at infinity involving exponentials.
::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/987e6761-2501-491b-b264-d649431f68ad?id=75627
:label: Grasple:75627
:dropdown:
:description: Limit at infinity (inverse) trigonometric function.
::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/ed59a9d8-4ba9-4d64-a252-1314e8265571?id=130748
:label: Grasple:130748
:dropdown:
:description: Location of root of polynomial.
::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/3e95271d-2875-4061-96e4-53be7714d50b?id=71159
:label: Grasple:71159
:dropdown:
:description: The Gamma function.
::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/498dd0b8-dee0-4907-978e-ac7abda596a8?id=71156
:label: Grasple:71156
:dropdown:
:description: Application: temperature on Earth.
::::

