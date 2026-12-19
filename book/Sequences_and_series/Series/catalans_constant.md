(Sec:CatalansConstant)=

# Catalan's constant

## Introduction

In the previous section we dealt with the Riemann zeta function, which gives rise to various absolutely convergent series for which it is not easy find the sum. In this section we consider another series, which is absolutely convergent and for which the sum is a mysterious number.

It turns out that this number appears in various branches of mathematics such as analysis, number theory and combinatorics.

We will also show the connection to the *Dirichlet beta function*, which is closely related to the *Riemann zeta function*.

## Definition and properties

**Catalan's constant** $G$, named after the French and Belgian mathematician [Eugène Charles Catalan (1814-1894)](https://en.wikipedia.org/wiki/Eug%C3%A8ne_Charles_Catalan), is defined as the sum of the series $\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)^2}$.

Note that this series is absolutely convergent. However, it is not easy to find its sum. We have

$$
G=\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)^2}\approx0.91597.
$$

Catalan's constant surprisingly appears in various branches of mathematics, such as number theory, analysis, geometry and combinatorics.

There are several alternative (integral) representations for this constant. Since 

$$
\arctan(x)=\sum_{n=0}^{\infty}\frac{(-1)^n}{2n+1}x^{2n+1}\quad\text{for}\quad |x|<1,
$$ 

we have

$$
\begin{align*}
\int_0^1\frac{\arctan(x)}{x}\,dx&=\sum_{n=0}^{\infty}\frac{(-1)^n}{2n+1}\int_0^1x^{2n}\,dx\\
&=\sum_{n=0}^{\infty}\frac{(-1)^n}{2n+1}\cdot\frac{x^{2n+1}}{2n+1}\eval{0}{1}\\
&=\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)^2}\\
&=G.
\end{align*}
$$

Using the substitution $x=e^{-t}$ and therefore $dx=-e^{-t}\,dt$ we obtain

$$
G=\int_0^1\frac{\arctan(x)}{x}\,dx=-\int_{\infty}^0\frac{\arctan\left(e^{-t}\right)}{e^{-t}}e^{-t}\,dt=\int_0^{\infty}\arctan\left(e^{-t}\right)\,dt.
$$

The substitution $\arctan(x)=t$ or $x=\tan(t)$ and therefore $dx=\dfrac{1}{\cos^2(t)}\,dt$ leads to

$$
\int_0^1\frac{\arctan(x)}{x}\,dx=\int_0^{\frac{1}{4}\pi}\frac{t}{\tan(t)}\cdot\frac{1}{\cos^2(t)}\,dt=\int_0^{\frac{1}{4}\pi}\frac{t}{\sin(t)\cos(t)}\,dt.
$$

This can be rewritten as

$$
G=\int_0^{\frac{1}{4}\pi}\frac{t}{\sin(t)\cos(t)}\,dt=\int_0^{\frac{1}{4}\pi}\frac{2t}{\sin(2t)}\,dt=\frac{1}{2}\int_0^{\frac{1}{2}\pi}\frac{x}{\sin(x)}\,dx.
$$

Using integration by parts we obtain

$$
\begin{align*}
\int_0^1x^n\ln(x)\,dx&=\frac{1}{n+1}x^{n+1}\ln(x)\eval{0}{1}-\frac{1}{n+1}\int_0^1x^{n+1}\cdot\frac{1}{x}\,dx\\
&=0-\frac{1}{n+1}\int_0^1x^n\,dx\\
&=-\frac{1}{(n+1)^2}x^{n+1}\eval{0}{1}\\
&=-\frac{1}{(n+1)^2},\quad n=0,1,2,\ldots.
\end{align*}
$$

With $\displaystyle\frac{1}{1+x^2}=\sum_{n=0}^{\infty}(-x^2)^n=\sum_{n=0}^{\infty}(-1)^nx^{2n}$ for $|x|<1$ this implies that

$$
\int_0^1\frac{\ln(x)}{1+x^2}\,dx=\sum_{n=0}^{\infty}(-1)^n\int_0^1x^{2n}\ln(x)\,dx=-\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)^2}=-G.
$$

Using the substitution $x=\dfrac{1}{t}$ we obtain

$$
G=-\int_0^1\frac{\ln(x)}{1+x^2}\,dx=-\int_{\infty}^1\frac{\ln\left(\frac{1}{t}\right)}{1+\left(\frac{1}{t}\right)^2}\cdot\left(-\frac{1}{t^2}\right)\,dt=\int_1^{\infty}\frac{\ln(t)}{1+t^2}\,dt.
$$

In {numref}`Grasple:133530` we proved that $\displaystyle\int_0^{\infty}\frac{\ln(x)}{1+x^2}\,dx=0$ by showing that

$$
-\int_0^1\frac{\ln(x)}{1+x^2}\,dx=\int_1^{\infty}\frac{\ln(x)}{1+x^2}\,dx.
$$

Now we see that both integrals equal Catalan's constant $G$.

Alternative forms of these integrals are obtained using certain substitutions.

If we set $t=\tan(\theta)$, then we have $dt=\left(1+\tan^2(\theta)\right)\,d\theta$ and therefore

$$
G=-\int_0^1\frac{\ln(t)}{1+t^2}\,dt=-\int_0^{\frac{1}{4}\pi}\frac{\ln\left(\tan(\theta)\right)}{1+\tan^2(\theta)}\,d\tan(\theta)
=-\int_0^{\frac{1}{4}\pi}\ln\left(\tan(\theta)\right)\,d\theta
$$

or

$$
G=\int_1^{\infty}\frac{\ln(t)}{1+t^2}\,dt=\int_{\frac{1}{4}\pi}^{\frac{1}{2}\pi}\ln\left(\tan(\theta)\right)\,d\theta. 
$$ 
 
Setting $\ln(t)=x$ or $t=e^x$ and using {prf:ref}`Def:PropertiesFunctions:Hyperbolic` we obtain

$$
\begin{align*}
G&=\int_1^{\infty}\frac{\ln(t)}{1+t^2}\,dt\\
&=\int_0^{\infty}\frac{x}{1+e^{2x}}e^x\,dx\\
&=\int_0^{\infty}\frac{x}{e^{-x}+e^x}\,dx\\
&=\frac{1}{2}\int_0^{\infty}\frac{x}{\cosh(x)}\,dx.
\end{align*}
$$

The relation

$$
\tan^2(\theta)=\frac{\sin^2(\theta)}{\cos^2(\theta)}=\frac{2\sin^2(\theta)}{2\cos^2(\theta)}=\frac{1-\cos(2\theta)}{1+\cos(2\theta)}
$$ 
 
leads to another interesting representation

$$
\begin{align*}
G&=-\int_0^{\frac{1}{4}\pi}\ln\left(\tan(\theta)\right)\,d\theta\\
&=-\frac{1}{2}\int_0^{\frac{1}{4}\pi}\ln\left(\tan^2(\theta)\right)\,d\theta\\
&=-\frac{1}{2}\int_0^{\frac{1}{4}\pi}\ln\left(\frac{1-\cos(2\theta)}{1+\cos(2\theta)}\right)\,d\theta,
\end{align*}
$$

which is equivalent to

$$
G=-\frac{1}{4}\int_0^{\frac{1}{2}\pi}\ln\left(\frac{1-\cos(x)}{1+\cos(x)}\right)\,dx\quad\text{or}\quad
G=\frac{1}{4}\int_0^{\frac{1}{2}\pi}\ln\left(\frac{1+\cos(x)}{1-\cos(x)}\right)\,dx.
$$ 
 
When we studied Serret's integral in {prf:ref}`Ex:Integration:SubstitutionTrigSerretsIntegral` we used the fact that 

$$
\int_0^{\frac{1}{4}\pi}\ln\left(\cos(\tfrac{1}{4}\pi-\theta)\right)\,d\theta=\int_0^{\frac{1}{4}\pi}\ln(\cos(t))\,dt.
$$ 

This integral can be evaluated in terms of Catalan's constant. Using the fact that $\cos(x)=\sin(\frac{1}{2}\pi-x)$ we obtain that

$$ 
\int_0^{\frac{1}{2}\pi}\ln(\sin(x))\,dx=\int_0^{\frac{1}{2}\pi}\ln(\sin(\tfrac{1}{2}\pi-x))\,dx=\int_0^{\frac{1}{2}\pi}\ln(\cos(x))\,dx. 
$$ 
 
Note that this implies that

$$ 
\int_0^{\frac{1}{2}\pi}\ln(\tan(x))\,dx=\int_0^{\frac{1}{2}\pi}\ln(\sin(x))\,dx-\int_0^{\frac{1}{2}\pi}\ln(\cos(x))\,dx=0. 
$$ 

Earlier we have seen that

$$
\int_0^{\frac{1}{4}\pi}\ln(\tan(x))\,dx=-G\quad\text{and}\quad\int_{\frac{1}{4}\pi}^{\frac{1}{2}\pi}\ln(\tan(x))\,dx=G.
$$ 
 
If we apply the substitution $2x=t$ we find that

$$
\begin{align*}
\int_0^{\frac{1}{2}\pi}\ln(\sin(2x))\,dx&=\frac{1}{2}\int_0^{\pi}\ln(\sin(t))\,dt\\
&=\frac{1}{2}\int_0^{\frac{1}{2}\pi}\ln(\sin(t))\,dt+\frac{1}{2}\int_{\frac{1}{2}\pi}^{\pi}\ln(\sin(t))\,dt.
\end{align*}
$$

Then we apply the substitution $t=\pi-x$ to the latter integral to find that

$$ 
\int_{\frac{1}{2}\pi}^{\pi}\ln(\sin(t))\,dt=-\int_{\frac{1}{2}\pi}^0\ln(\sin(\pi-x))\,dx=\int_0^{\frac{1}{2}\pi}\ln(\sin(x))\,dx.
$$ 
 
Hence, we have $\displaystyle\int_0^{\frac{1}{2}\pi}\ln(\sin(2x))\,dx=\int_0^{\frac{1}{2}\pi}\ln(\sin(x))\,dx$. 
 
Finally, we derive for $I=\displaystyle\int_0^{\frac{1}{2}\pi}\ln(\sin(x))\,dx=\int_0^{\frac{1}{2}\pi}\ln(\cos(x))\,dx$ that 

$$
\begin{align*}
I&=\int_0^{\frac{1}{2}\pi}\ln(\sin(x))\,dx\\
&=\int_0^{\frac{1}{2}\pi}\ln(\sin(2x))\,dx\\
&=\int_0^{\frac{1}{2}\pi}\ln(2\sin(x)\cos(x))\,dx\\
&=\int_0^{\frac{1}{2}\pi}\left(\ln(2)+\ln(\sin(x))+\ln(\cos(x))\right)\,dx\\
&=\int_0^{\frac{1}{2}\pi}\ln(2)\,dx+\int_0^{\frac{1}{2}\pi}\ln(\sin(x))\,dx+\int_0^{\frac{1}{2}\pi}\ln(\cos(x))\,dx\\
&=\frac{1}{2}\pi\ln(2)+2I,
\end{align*}
$$

which implies that $I=-\dfrac{1}{2}\pi\ln(2)$. The substitution $x=\dfrac{1}{2}\pi-t$ now leads to

$$ 
\int_{\frac{1}{4}\pi}^{\frac{1}{2}\pi}\ln(\sin(x))\,dx=-\int_{\frac{1}{4}\pi}^0\ln(\sin(\tfrac{1}{2}\pi-t)\,dt=\int_0^{\frac{1}{4}\pi}\ln(\cos(t))\,dt
$$

and

$$
\int_{\frac{1}{4}\pi}^{\frac{1}{2}\pi}\ln(\cos(x))\,dx=-\int_{\frac{1}{4}\pi}^0\ln(\cos(\tfrac{1}{2}\pi-t)\,dt=\int_0^{\frac{1}{4}\pi}\ln(\sin(t))\,dt.
$$

Hence, we have

$$
\begin{align*}
\int_0^{\frac{1}{4}\pi}\ln(\sin(x))\,dx+\int_0^{\frac{1}{4}\pi}\ln(\cos(x))\,dx&=\int_0^{\frac{1}{2}\pi}\ln(\sin(x))\,dx\\
&=\int_0^{\frac{1}{2}\pi}\ln(\cos(x))\,dx\\
&=-\frac{1}{2}\pi\ln(2)
\end{align*}
$$

and

$$
\int_0^{\frac{1}{4}\pi}\ln(\sin(x))\,dx-\int_0^{\frac{1}{4}\pi}\ln(\cos(x))\,dx=\int_0^{\frac{1}{4}\pi}\ln(\tan(x))\,dx=-G.
$$

This implies that

$$
\int_0^{\frac{1}{4}\pi}\ln(\sin(x))\,dx=-\frac{1}{2}G-\frac{1}{4}\pi\ln(2)
$$

and

$$
\int_0^{\frac{1}{4}\pi}\ln(\cos(x))\,dx=\frac{1}{2}G-\frac{1}{4}\pi\ln(2).
$$

Note that this implies that

$$
\int_0^{\frac{1}{4}\pi}\ln(2\sin(x))\,dx=-\frac{1}{2}G\quad\text{and}\quad\int_0^{\frac{1}{4}\pi}\ln(2\cos(x))\,dx=\frac{1}{2}G.
$$

## The Dirichlet beta function

The **Dirichlet beta function** $\beta(s)$ is defined as $\displaystyle\beta(s)=\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)^s}$ for $\operatorname{Re}(s)>0$. This function is closely related to the *Riemann zeta function*. See: {numref}`Sec:Series:RiemannZetaFunction`.

The *Dirichlet beta function* is named after the German mathematician [Johann Peter Gustav Lejeune Dirichlet (1805-1859)](https://en.wikipedia.org/wiki/Peter_Gustav_Lejeune_Dirichlet).

We will only consider real values of $s$; in that case we know that the series is absolutely convergent if $s>1$. Furthermore, for $0<s\leq1$ it is conditionally convergent because of the alternating series test. However, in general it is not very easy to find its sum.

In {prf:ref}`Ex:Series:Arctan` we have seen the *Leibniz formula* for $\pi$, which reads

$$
\beta(1)=\sum_{n=0}^{\infty}\frac{(-1)^n}{2n+1}=1-\frac{1}{3}+\frac{1}{5}-\frac{1}{7}+\cdots=\frac{1}{4}\pi.
$$

Furthermore, the definition of Catalan's constant implies that $\beta(2)=G$.

Finally, the value of $\beta(3)$ can be obtained from the Fourier sine series of the function $x(\pi-x)$ for $0\leq x\leq\pi$ (see: {numref}`Grasple:133624`):

$$
x(\pi-x)=\frac{4}{\pi}\sum_{n=1}^{\infty}\frac{1-(-1)^n}{n^3}\sin(nx)=\frac{8}{\pi}\sum_{k=0}^{\infty}\frac{\sin(2k+1)x}{(2k+1)^3}.
$$

For $x=\frac{1}{2}\pi$ this leads to

$$
\frac{1}{4}\pi^2=\frac{8}{\pi}\sum_{k=0}^{\infty}\frac{(-1)^k}{(2k+1)^3}\quad\Longrightarrow\quad\beta(3)=\sum_{k=0}^{\infty}\frac{(-1)^k}{(2k+1)^3}=\frac{1}{32}\pi^3.
$$

Note that {prf:ref}`Parseval's identity <Thm:Series:Parseval>` reads

$$
\frac{2}{\pi}\int_0^{\pi}x^2(\pi-x)^2\,dx=\frac{64}{\pi^2}\sum_{k=0}^{\infty}\frac{1}{(2k+1)^6}.
$$

Now we have

$$
\begin{align*}
\int_0^{\pi}x^2(\pi-x)^2\,dx&=\int_0^{\pi}x^2(\pi^2-2\pi x+x^2)\,dx\\
&=\left[\frac{1}{3}\pi^2x^3-\frac{1}{2}\pi x^4+\frac{1}{5}x^5\right]_0^{\pi}\\
&=\frac{1}{3}\pi^5-\frac{1}{2}\pi^4+\frac{1}{5}\pi^5\\
&=\frac{10-15+6}{30}\pi^5\\
&=\frac{1}{30}\pi^5.
\end{align*}
$$

Hence, we have

$$
\sum_{k=0}^{\infty}\frac{1}{(2k+1)^6}=\frac{2}{\pi}\cdot\frac{\pi^2}{64}\cdot\frac{\pi^5}{30}=\frac{\pi^6}{15\cdot64}=\frac{1}{960}\pi^6.
$$

Finally, Equation {eq}`Eq:Series:RiemannZetaFunction1` implies that

$$
\begin{align*}
&\sum_{n=0}^{\infty}\frac{1}{(2n+1)^6}=\left(1-\frac{1}{2^6}\right)\zeta(6)=\frac{63}{64}\zeta(6)\\
&{}\quad\Longrightarrow\quad\zeta(6)=\frac{64}{63}\cdot\frac{\pi^6}{15\cdot64}=\frac{\pi^6}{15\cdot63}=\frac{1}{945}\pi^6.
\end{align*}
$$

## Grasple exercises

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/9b971cd8-bb5b-4c6a-b7dd-fb12ae4f896f?id=133890
:label: Grasple:133890
:dropdown:
:description: Evaluate $\displaystyle\int_0^1\frac{\ln(x)}{1+x}\,dx$, $\displaystyle\int_0^1\frac{\ln(x)}{1+x^2}\,dx$, $\displaystyle\int_1^{\infty}\frac{\ln(x)}{1+x^2}\,dx$ and $\displaystyle\int_0^{\infty}\frac{\ln(x)}{1+x^2}\,dx$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/e349f0d2-1dc8-460d-9ca8-f0dfd7ddd703?id=134344
:label: Grasple:134344
:dropdown:
:description: Find the sum of $\displaystyle\sum_{n=0}^{\infty}\frac{1}{\left(4n+1\right)^2}$ and the sum of $\displaystyle\sum_{n=0}^{\infty}\frac{1}{\left(4n+3\right)^2}$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/91b9ccdb-917c-4e60-98f9-90b58ad55042?id=134412
:label: Grasple:134412
:dropdown:
:description: Find the sum of $\displaystyle\sum_{n=1}^{\infty}\frac{\left(-1\right)^{n-1}n}{\left(4n^2-1\right)^2}$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/8457415d-ee10-4df0-b634-83613b1e1aeb?id=134415
:label: Grasple:134415
:dropdown:
:description: Find the sum of $\displaystyle\sum_{n=1}^{\infty}\frac{\left(-1\right)^{n-1}}{\left(2n-1\right)^2\left(2n+1\right)}$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/ab6b2c08-28e9-4760-a252-652a7a1f55ac?id=134418
:label: Grasple:134418
:dropdown:
:description: Find the sum of $\displaystyle\sum_{n=1}^{\infty}\frac{\left(-1\right)^{n-1}}{\left(2n+1\right)^2\left(2n-1\right)}$.

::::
