(Sec:Algebra:Trigonometry)=

# Trigonometry

## Introduction

In this section we will introduce some basic concepts of trigonometry. Trigonometry is the branch of mathematics that studies the relations between the angles and the lengths of the sides of triangles. It has many applications in science and engineering, such as in physics, computer graphics, signal processing and navigation.

## Angles

:::{prf:definition}
:label: Def:Trigonometry:AngleIntuitive

An **angle** is a measure for the amount of space between two half lines.

:::

Angles can be measured in degrees or in radians (abbreviated as $\text{rad}$). The angle given by a complete revolution equals $360^{\circ}$, which is the same as $2\pi$ rad. Therefore:

$$\pi\;\text{rad}=180^{\circ}\quad\Longrightarrow\quad 1\;\text{rad}=\left(\dfrac{180}{\pi}\right)^{\circ}\quad\text{and}\quad 1^{\circ}=\dfrac{\pi}{180}\;\text{rad}.$$ 

In calculus we use radians to measure angles except when otherwise indicated. Moreover, we leave out "$\text{rad}$".

:::{note}
In geography and navigation a degree is divided into $60$ minutes and a minute into $60$ seconds.
This is called the DMS (Degrees, Minutes, Seconds) notation: 

$$
\text{dd}^{\circ}\text{mm}'\text{ss}''.
$$ 

For instance, the location of the statue of Hugo de Groot (or Hugo Grotius) in the centre of Delft in decimal GPS (Global Positioning System) coordinates is $52.01203^{\circ}$ (N) and $4.35982^{\circ}$ (E), which translates into $52^{\circ}00'43.308''$ (N) and $04^{\circ}21'35.352''$ (E) in DMS notation. 
:::

:::{admonition} Converting decimal degrees into DMS notation
:class: bonus, dropdown

Converting $52.01203^{\circ}$ we start with $52^{\circ}$. Then

$$
0.01203\times 60=0.7218\quad\longrightarrow\quad 00'
$$

and

$$
0.7218\times 60=43.308''.
$$

Converting $4.35982^{\circ}$ we start with $4^{\circ}$. Then

$$
0.35982\times 60=21.5892\quad\longrightarrow\quad 21'
$$

and

$$
0.5892\times 60=35.352''.
$$

:::

:::{note}
:name: Note:Trigonometry:HourAngles
In astronomy and celestial navigation also so-called *hour angles* are used. Then a $24$ hour angle corresponds to $360^{\circ}$ or $2\pi$, which implies that $1$ hour equals $15^{\circ}$ or $\frac{1}{12}\pi$.
:::

:::{note}
:name: Note:Trigonometry:Gradians
In surveying, mining and geology angles are sometimes measured in *gradians* or *gons*. Then the angle given by a complete revolution equals $400^{g}$, which is the same as $2\pi$ rad. Therefore:

$$\pi\;\text{rad}=200^{\text{g}}\quad\Longrightarrow\quad 1\;\text{rad}=\left(\dfrac{200}{\pi}\right)^{\text{g}}\quad\text{and}\quad 1^{\text{g}}=\dfrac{\pi}{200}\;\text{rad}.$$ 

We will not use these *gradians* or *gons* in this book.
:::

::::::{prf:definition} Angle between two half lines
:label: Rem:Trigonometry:AngleBetweenTwoLines

An angle between two intersecting half lines is always in $[0,\pi]$. An angle of $\frac{1}{2}\pi$ is called a **right angle**. An angle between $0$ and $\frac{1}{2}\pi$ is called **acute** and an angle between $\frac{1}{2}\pi$ and $\pi$ is called **obtuse**. An angle of $\pi$ is called a **stretched angle**.

::::::

::::::{prf:definition}
:label: Def:Trigonometry:Angle

Angles are always measured from an **initial side** to a **terminal side**. The **vertex** of the angle is the common endpoint of the two sides.

The **standard position** of an angle occurs when we place its vertex at the origin of a coordinate system with two variables and its initial side on the positive horizontal axis.

A **positive angle** is obtained by rotating the initial side counterclockwise until it coincides with the terminal side. Likewise, **negative angle**s are obtained by clockwise rotation.

::::::

{numref}`Fig:Trigonometry:Trig` shows an angle $\theta$ in standard position within the $xy$-plane.

:::{applet}
:url: calculus/trigonometry/angle_in_standard_position
:name: Fig:Trigonometry:Trig
:class: dark-light

An angle $\theta$ in the $xy$-plane in standard position. You can drag the _pulsing point_ to change the direction of the half line and with it the angle $\theta$.
:::

(Subsec:TrigonRatio)=
## Trigonometric ratios

Using angles, we define three trigonometric ratios: the sine, the cosine and the tangent.

We start with a right-angled triangle as shown in {numref}`Fig:Trigonometry:AcuteAngle`. Then for acute angles the trigonometric ratios can be described as ratios of the lengths of the sides of the triangle.

::::::{prf:definition}
:label: Def:Trigonometry:TrigonometricRatiosTriangle

If the sides of a triangle are labelled "$\operatorname{opp}$" for the opposite side, "$\operatorname{adj}$" for the adjacent side of the angle $\theta$ and "$\operatorname{hyp}$" for the hypotenuse of the triangle (as shown in {numref}`Fig:Trigonometry:AcuteAngle`), then we have:

- $\sin(\theta)=\dfrac{\operatorname{opp}}{\operatorname{hyp}}$;

- $\cos(\theta)=\dfrac{\operatorname{adj}}{\operatorname{hyp}}$;

- $\tan(\theta)=\dfrac{\operatorname{opp}}{\operatorname{adj}}$.


:::{applet}
:url: calculus/trigonometry/a_right-angled_triangle
:name: Fig:Trigonometry:AcuteAngle
:class: dark-light

An acute angle $\theta$ in a right-angled triangle with the indicated names of the sides.
:::

::::::

For general angles this is generalised as follows.

::::::{prf:definition}
:label: Def:Trigonometry:TrigonometricRatios

For a general angle $\theta$ in standard position in the $xy$-plane we let $P(x,y)$ be any point on the terminal side of $\theta$ and we let $r>0$ be the distance between $O$ and $P$, see {numref}`Fig:Trigonometry:Trig`.

Then we define:

- The **sine** of $\theta$ as:
  
  $$
  \sin(\theta)=\dfrac{y}{r}.
  $$
- The **cosine** of $\theta$ as:
  
  $$
  \cos(\theta)=\dfrac{x}{r}.
  $$
- The **tangent** of $\theta$ as:
  
  $$
  \tan(\theta)=\dfrac{\sin(\theta)}{\cos(\theta)}=\dfrac{y}{x},
  $$

  provided that $x\neq0$.

::::::

If we take the point $P(x,y)$ on the **unit circle** (the circle with the origin as centre and radius $r=1$, see {numref}`Fig:Trigonometry:UnitCircle`), we have $x=\cos(\theta)$ and $y=\sin(\theta)$.

:::{applet}
:url: calculus/trigonometry/trigonometric_ratios_and_the_unit_circle
:name: Fig:Trigonometry:UnitCircle
:class: dark-light

The unit circle and the three trigonometric ratios $\sin(\theta)$, $\cos(\theta)$ and $\tan(\theta)$. The tangent is shown on the so-called *tangent axis*, the vertical dashed line at $x=1$.
:::

::::::{admonition} Additional trigonometric ratios
:class: bonus, dropdown

Next to the three trigonometric ratios defined above, there are three more trigonometric ratios, which are defined as follows: 

- The **cosecant** of $\theta$ as:
  
  $$
  \csc(\theta)=\dfrac{r}{y}=\dfrac{1}{\sin(\theta)}.
  $$
- The **secant** of $\theta$ as:
  
  $$
  \sec(\theta)=\dfrac{r}{x}=\dfrac{1}{\cos(\theta)}.
  $$
- The **cotangent** of $\theta$ as:
  
  $$
  \cot(\theta)=\dfrac{\cos(\theta)}{\sin(\theta)}=\dfrac{x}{y},
  $$

  provided that $y\neq0$.

However, in this book we will not use these three additional trigonometric ratios.

All six trigonometric ratios can be displayed in one picture:

:::{applet}
:url: calculus/trigonometry/six_trigonometric_ratios
:name: Fig:Trigonometry:TrigRatios
:class: dark-light
:nonumber: 

The six trigonometric ratios. The value of each trigonometric ratio is the length of the line segment of the same color. 
:::

::::::


Commonly powers of trigonometric ratios are used, such as $(\sin(\theta))^2$ and $(\cos(\theta))^3$. For brevity we will write these as $\sin^2(\theta)$ and $\cos^3(\theta)$, respectively, or more generally:

::::::{prf:notation} Powers of trigonometric ratios
:label: Not:Trigonometry:Powers

For any positive integer $n$ we use the following notation:

$$
\sin^n(\theta)=(\sin(\theta))^n;
$$

$$
\cos^n(\theta)=(\cos(\theta))^n;
$$

$$
\tan^n(\theta)=(\tan(\theta))^n.
$$
::::::

Before we proceed with properties of the sine, the cosine and the tangent we deal with two ancient theorems named after [Thales of Miletus (c. 624 - c. 545 BC)](https://en.wikipedia.org/wiki/Thales_of_Miletus) and [Pythagoras of Samos (c. 570 - c. 495 BC)](https://en.wikipedia.org/wiki/Pythagoras).

## Thales's theorem

Let $AB$ be any *diameter* of a circle with centre $M$, id est, $A$ and $B$ lie on the circle and $M$ lies on the line segment from $A$ to $B$ as shown in {numref}`Fig:Trigonometry:Thales`. Let $C$ be an arbitrary point on the circle not equal to $A$ or $B$.

:::{applet}
:url: calculus/trigonometry/thales’s_theorem
:name: Fig:Trigonometry:Thales
:class: dark-light

An illustration for Thales's theorem.
:::

In {numref}`Fig:Trigonometry:Thales` you might notice that the angle $\angle ACB$ looks like a right angle. Thales's theorem states that this is indeed the case:

::::::{prf:theorem} Thales's theorem
:label: Thm:Trigonometry:Thales

If $AB$ is a diameter of a circle and $C$ is an arbitrary point on the circle, not equal to $A$ or $B$, then the angle $\angle ACB$ equals $\frac{1}{2}\pi$.
::::::

::::::{admonition} Proof of {prf:ref}`Thm:Trigonometry:Thales`
:class: tudproof, dropdown

Consider the angles $\alpha$ and $\beta$ as indicated in {numref}`Fig:Trigonometry:Thales`. Since the triangle $\triangle AMC$ is isosceles ($AM$ and $MC$ are both equal to the radius of the circle), we have $\angle ACM=\alpha$. Likewise, the triangle $\triangle BMC$ is isosceles ($BM$ and $MC$ are both equal to the radius of the circle) and therefore $\angle BCM=\beta$. So, we have to prove that $\alpha+\beta$ equals $\frac{1}{2}\pi$.

Because the sum of all angles in a triangle equals $\pi$, we have in triangle $\triangle AMC$ that $\angle AMC=\pi-2\alpha$. Similarly, using triangle $\triangle BMC$ we find $\angle BMC=\pi-2\beta$. Further we have $\angle AMC+\angle BMC=\pi$. Hence

$$
\begin{align*}
&~ & \angle AMC+\angle BMC &= \pi \\
&\Longleftrightarrow & (\pi-2\alpha)+(\pi-2\beta) &= \pi \\
&\Longleftrightarrow & -2\alpha-2\beta &= -\pi \\
&\Longleftrightarrow & \alpha+\beta &= \tfrac{1}{2}\pi.
\end{align*}
$$

::::::

This theorem also has a more general version:

::::::{prf:theorem} Inscribed angle theorem
:label: Thm:Trigonometry:InscribedAngle 

If $AB$ is a chord of a circle with centre $M$ and $C$ is an any point on the circle lying on the same side of the chord $AB$ as $M$, then

$$
\angle ACB = \frac12\angle AMB.
$$

::::::

::::::{admonition} Proof of {prf:ref}`Thm:Trigonometry:InscribedAngle`
:class: tudproof, dropdown

Let $\alpha=\angle ACM$ and $\beta=\angle MCB$. Since $MA=MC=MB$, the radius of the circle, triangles $\triangle AMC$ and $\triangle BMC$ are isosceles. Hence

$$
\begin{align*}
\angle AMC &= \pi - 2\alpha, \\
\angle CMB &= \pi - 2\beta,
\end{align*}
$$

Because $C$ lies on the same side as the chord $AB$ as $M$,

$$
\angle AMB +\angle AMC +\angle CMB = 2\pi.
$$

Substituting gives

$$
\angle AMB = 2\pi -(\pi-2\alpha) - (\pi-2\beta)=2(\alpha+\beta).
$$

But $\angle ACB = \alpha+\beta$ and therefore

$$
\angle ACB = \frac12\angle AMB.
$$
::::::

## The Pythagorean theorem

Another very important theorem in trigonometry is the Pythagorean theorem, which is about the relation between the lengths of the sides of a right-angled triangle, such shown in {numref}`Fig:Trigonometry:RightTriangle`. The right angle is indicated by the small square. $a$ and $b$ are commonly referred to as the *legs* and $c$ as the *hypotenuse* of the triangle.

:::{applet}
:url: calculus/trigonometry/another_right-angled_triangle
:name: Fig:Trigonometry:RightTriangle
:class: dark-light

A right-angled triangle, with sides $a$, $b$ and $c$. 
:::

::::::{prf:theorem} Pythagorean theorem
:label: Thm:Trigonometry:Pythagoras

In a right-angled triangle with legs $a$ and $b$ and hypotenuse $c$ we have:

$$
a^2+b^2=c^2.
$$

::::::

::::::{admonition} Proof of {prf:ref}`Thm:Trigonometry:Pythagoras`
:class: tudproof, dropdown

An elegant proof of the Pythagorean theorem is based on the following figure:

:::{applet}
:url: calculus/trigonometry/pythagorean_theorem
:name: Fig:Trigonometry:PythagorasProof
:class: dark-light
:nonumber:

Four equal right-angled triangles forming a large square.
:::

The area of the large square is $(a+b)^2$. By {prf:ref}`Thm:Trigonometry:Thales` the inner element with all sides equal to $c$ has only right angles, which means it is a square with area $c^2$.

The area of each of the four triangles is $\frac{1}{2}ab$.

So we have:

$$
\begin{align*}
&~ & (a+b)^2 &= c^2+4\cdot\frac{1}{2}ab \\
&\Longleftrightarrow & a^2+2ab+b^2 &= c^2+2ab \\
&\Longleftrightarrow & a^2+b^2 &= c^2.
\end{align*}
$$

::::::

## The law of cosines

The *law of cosines* is a generalisation of the {prf:ref}`Pythagorean theorem <Thm:Trigonometry:Pythagoras>`, and regards arbitrary triangles as shown in {numref}`Fig:Trigonometry:LawOfCosines`.

:::{applet}
:url: calculus/trigonometry/an_arbitrary_triangle
:name: Fig:Trigonometry:LawOfCosines
:class: dark-light

An arbitrary triangle $\triangle ABC$ with sides $a$, $b$ and $c$ opposite to angles $\alpha$, $\beta$ and $\gamma$, respectively.
:::

::::::{prf:theorem} Law of cosines
:label: Thm:Trigonometry:LawOfCosines

In an arbitrary triangle with sides $a$, $b$ and $c$ opposite to angles $\alpha$, $\beta$ and $\gamma$, respectively we have (see {numref}`Fig:Trigonometry:LawOfCosines`):

$$
a^2=b^2+c^2-2bc\cos(\alpha).
$$

::::::

::::::{admonition} Proof of {prf:ref}`Thm:Trigonometry:LawOfCosines`
:class: tudproof, dropdown

Consider the perpendicular from $C$ to the opposite side $AB$, as shown below.

:::{applet}
:url: calculus/trigonometry/law_of_cosines
:name: Fig:Trigonometry:LawOfCosinesProof
:class: dark-light
:nonumber:

An illustration for the law of cosines.
::: 

Then we have according to the Pythagorean theorem:
$h^2=b^2-e^2$ and $h^2=a^2-(c-e)^2$. Hence

$$
b^2-e^2=a^2-c^2+2ce-e^2\quad\Longleftrightarrow\quad b^2=a^2-c^2+2ce.
$$

Now we have $\cos(\alpha)=\dfrac{e}{b}$, which implies that $e=b\cos(\alpha)$. So:

$$
a^2=b^2+c^2-2bc\cos(\alpha).
$$

::::::

::::::{prf:corollary} Law of cosines
:label: Cor:Trigonometry:LawOfCosinesVariants

Note that we also have 

$$
b^2=a^2+c^2-2ac\cos(\beta)
$$ 

and 

$$
c^2=a^2+b^2-2ab\cos(\gamma).
$$

Furthermore, if one of the angles is a right angle the law of cosines using that same angle reduces to the Pythagorean theorem.
::::::

## The law of sines

Further we have the *law of sines*, which relates the lengths of the sides of an arbitrary triangle and the sines of the opposite angles to the radius of the circumscribed circle, as shown in {numref}`Fig:Trigonometry:LawOfSines`.

:::{applet}
:url: calculus/trigonometry/law_of_sines_1
:name: Fig:Trigonometry:LawOfSines
:class: dark-light

An arbitrary triangle $\triangle ABC$ with sides $a$, $b$ and $c$ opposite to angles $\alpha$, $\beta$ and $\gamma$, respectively, and its circumscribed circle.
:::

::::::{prf:theorem} Law of sines
:label: Thm:Trigonometry:LawOfSines

In an arbitrary triangle as in {numref}`Fig:Trigonometry:LawOfSines` we have

$$
\frac{a}{\sin(\alpha)}=\frac{b}{\sin(\beta)}=\frac{c}{\sin(\gamma)}=2r
$$

with $r$ the radius of the circumscribed circle of the triangle.
::::::

::::::{admonition} Proof of {prf:ref}`Thm:Trigonometry:LawOfSines`
:class: tudproof, dropdown

Consider the perpendicular from $C$ to the opposite side $AB$, as shown below.

:::{applet}
:url: calculus/trigonometry/law_of_sines_2
:name: Fig:Trigonometry:LawOfSinesProof0
:class: dark-light
:nonumber:

An illustration for the law of sines.
:::
 
Then we have $\sin(\alpha)=\dfrac{h}{b}$ and $\sin(\beta)=\dfrac{h}{a}$. Hence $b\sin(\alpha)=h=a\sin(\beta)$ or equivalently 

$$
\frac{a}{\sin(\alpha)}=\frac{b}{\sin(\beta)}.
$$

Similarly, drawing the perpendicular from $A$ to the opposite side $BC$, we also have

$$
\frac{b}{\sin(\beta)}=\frac{c}{\sin(\gamma)},
$$

and from $B$ to the opposite side $AC$ gives

$$
\frac{a}{\sin(\alpha)}=\frac{c}{\sin(\gamma)}.
$$

So, we conclude that

$$
\frac{a}{\sin(\alpha)}=\frac{b}{\sin(\beta)}=\frac{c}{\sin(\gamma)}.
$$

Now we consider the circumscribed circle of the triangle as shown next:

:::{applet}
:url: calculus/trigonometry/law_of_sines_3
:name: Fig:Trigonometry:LawOfSinesProof
:class: dark-light
:nonumber:

Another illustration for the proof of the law of sines.
:::

Consider the line segment $BD$ with length $|BD|=2r$ through the centre $M$ of the circumscribed circle of the triangle. According to {prf:ref}`Thales's theorem <Thm:Trigonometry:Thales>` the triangle $\triangle ABD$ then is a right-angled triangle. Since $C$ and $D$ are two points on the same circle, which are connected to the same chord $AB$, we have $\gamma=\delta$ by {prf:ref}`Thm:Trigonometry:InscribedAngle`. Then we have

$$
\sin(\gamma)=\sin(\delta)=\frac{c}{2r}\quad\Longleftrightarrow\quad\frac{c}{\sin(\gamma)}=2r.
$$

This proves the theorem.
::::::

## Standard values

For certain special angles the trigonometric ratios can be evaluated exactly.

First consider a right-angled isosceles triangle with two equal sides of length $1$, as shown in {numref}`Fig:Trigonometry:IsoscelesTriangle`. Then the {prf:ref}`Pythagorean theorem <Thm:Trigonometry:Pythagoras>` implies that the hypotenuse has length $\sqrt{2}$. The two equal angles are $\frac{1}{4}\pi$, which implies that $\cos(\frac{1}{4}\pi)=\frac{1}{2}\sqrt{2}=\sin(\frac{1}{4}\pi)$.

:::{applet}
:url: calculus/trigonometry/a_right-angled_isosceles_triangle
:name: Fig:Trigonometry:IsoscelesTriangle
:class: dark-light

A right-angled isosceles triangle with equal sides of length $1$.
:::

Secondly, consider an equilateral triangle with three equal sides of length $2$, as shown in {numref}`Fig:Trigonometry:EquilateralTriangle`. Then the line segment from the top perpendicular to the opposite side leads to two right-angled triangles with one side of length $1$ and hypotenuse of length $2$. Then the {prf:ref}`Pythagorean theorem <Thm:Trigonometry:Pythagoras>` implies that the vertical line segment has length $\sqrt{3}$. Note that the three equal angles are $\frac{1}{3}\pi$ and that the angle at the top of each of the two right-angled triangles is $\frac{1}{6}\pi$. Then we easily deduce that $\cos(\frac{1}{3}\pi)=\frac{1}{2}=\sin(\frac{1}{6}\pi)$ and $\cos(\frac{1}{6}\pi)=\frac{1}{2}\sqrt{3}=\sin(\frac{1}{3}\pi)$.

:::{applet}
:url: calculus/trigonometry/an_equilateral_triangle
:name: Fig:Trigonometry:EquilateralTriangle
:class: dark-light

An equilateral triangle with three equal sides of length $2$.
:::

This leads to the following table of standard values:


```{list-table} Standard values of sine, cosine and tangent.
:name: Tab:Trigonometry:StandardValues
:header-rows: 2
:align: center
:class: mid-align centre-align

* - $\theta$ (in radians)
  - $0$
  - $\frac{1}{6}\pi$
  - $\frac{1}{4}\pi$
  - $\frac{1}{3}\pi$
  - $\frac{1}{2}\pi$
  - $\frac{2}{3}\pi$
  - $\frac{3}{4}\pi$
  - $\frac{5}{6}\pi$
  - $\pi$
  - $\frac{3}{2}\pi$
  - $2\pi$
* - $\theta$ (in degrees)
  - $0^{\circ}$
  - $30^{\circ}$
  - $45^{\circ}$
  - $60^{\circ}$
  - $90^{\circ}$
  - $120^{\circ}$
  - $135^{\circ}$
  - $150^{\circ}$
  - $180^{\circ}$
  - $270^{\circ}$
  - $360^{\circ}$
* - $\sin(\theta)$
  - $0$
  - $\frac{1}{2}$
  - $\frac{\sqrt{2}}{2}$
  - $\frac{\sqrt{3}}{2}$
  - $1$
  - $\frac{\sqrt{3}}{2}$
  - $\frac{\sqrt{2}}{2}$
  - $\frac{1}{2}$
  - $0$
  - $-1$
  - $0$
* - $\cos(\theta)$
  - $1$
  - $\frac{\sqrt{3}}{2}$
  - $\frac{\sqrt{2}}{2}$
  - $\frac{1}{2}$
  - $0$
  - $-\frac{1}{2}$
  - $-\frac{\sqrt{2}}{2}$
  - $-\frac{\sqrt{3}}{2}$
  - $-1$
  - $0$
  - $1$
* - $\tan(\theta)$
  - $0$
  - $\frac{\sqrt{3}}{3}$
  - $1$
  - $\sqrt{3}$
  - 
  - $-\sqrt{3}$
  - $-1$
  - $-\frac{\sqrt{3}}{3}$
  - $0$
  - 
  - $0$
```

Note that $\tan(\frac{1}{2}\pi)$ and $\tan(\frac{3}{2}\pi)$ are not defined since $\cos(\frac{1}{2}\pi)=0$ and $\cos(\frac{3}{2}\pi)=0$. We also omitted in this table the angles within the third and fourth quadrant, since their sine, cosine and tangent values can be derived from the above values using the identities listed in the next section.

These standard values can also be visualised using the unit circle, as shown in {numref}`Fig:Trigonometry:UnitCircleStandardValues`.

:::{applet}
:url: calculus/trigonometry/standard_angles
:name: Fig:Trigonometry:UnitCircleStandardValues
:class: dark-light

The unit circle with standard angles marked.
:::

:::{note}
It is important to memorise these standard values. It might be helpful to note that

```{list-table} Standard values of sine and cosine for angles in the first quadrant.
:header-rows: 2
:align: center
:class: mid-align centre-align

* - $\theta$ (in radians)
  - $0$
  - $\frac{1}{6}\pi$
  - $\frac{1}{4}\pi$
  - $\frac{1}{3}\pi$
  - $\frac{1}{2}\pi$
* - $\theta$ (in degrees)
  - $0^{\circ}$
  - $30^{\circ}$
  - $45^{\circ}$
  - $60^{\circ}$
  - $90^{\circ}$
* - $\sin(\theta)$
  - $\frac{\sqrt{0}}{2}$
  - $\frac{\sqrt{1}}{2}$
  - $\frac{\sqrt{2}}{2}$
  - $\frac{\sqrt{3}}{2}$
  - $\frac{\sqrt{4}}{2}$
* - $\cos(\theta)$
  - $\frac{\sqrt{4}}{2}$
  - $\frac{\sqrt{3}}{2}$
  - $\frac{\sqrt{2}}{2}$
  - $\frac{\sqrt{1}}{2}$
  - $\frac{\sqrt{0}}{2}$
```

The other standard values can be deduced from these.
:::

## Trigonometric identities

Now we have the basics, we can proceed with some important identities involving the sine, the cosine and the tangent.

::::{prf:theorem} Pythagorean identity
:label: Thm:Trigonometry:UnitCircleIdentity

For any angle $\theta$ we have

$$
\sin^2(\theta)+\cos^2(\theta)=1.
$$

::::

::::::{admonition} Proof of {prf:ref}`Thm:Trigonometry:UnitCircleIdentity`
:class: tudproof, dropdown

Using {numref}`Fig:Trigonometry:UnitCircle` and the {prf:ref}`Pythagorean theorem <Thm:Trigonometry:Pythagoras>` with $a=x=\cos(\theta)$ and $b=y=\sin(\theta)$ and $c=1$ we have:

$$
\begin{align*}
\sin^2(\theta)+\cos^2(\theta) &= y^2+x^2 \\
&= x^2 +y^2 \\
&= a^2+b^2 \\
& = c^2 \\
& = 1.
\end{align*}
$$
::::::

::::::{prf:theorem} Periodicity
:label: Thm:Trigonometry:Periodicity

For any angle $\theta$ we have

::::{math}
:label: Eq:Trigonometry:SinePeriodicity

\sin(\theta+2\pi)=\sin(\theta),
::::

::::{math}
:label: Eq:Trigonometry:CosinePeriodicity

\cos(\theta+2\pi)=\cos(\theta),
::::

and

::::{math}
:label: Eq:Trigonometry:TangentPeriodicity

\tan(\theta+\pi)=\tan(\theta).
::::

::::::

::::::{admonition} Proof of {prf:ref}`Thm:Trigonometry:Periodicity`
:class: tudproof, dropdown

Consider the point $P$ in {numref}`Fig:Trigonometry:UnitCircle`. Rotating the point $P$ by $2\pi$ leads to the same point $P$. Hence the sine and cosine values do not change, by {prf:ref}`Def:Trigonometry:Angle`.

Finally, rotating the point $P$ by $\pi$ leads to the point $R$, which has coordinates $(-x,-y)$. Hence we have $\tan(\theta+\pi)=\dfrac{-y}{-x}=\dfrac{y}{x}=\tan(\theta)$.

::::::

::::::{prf:definition} Periodicity
:label: Def:Trigonometry:Period

The value $2\pi$ in Equations {eq}`Eq:Trigonometry:SinePeriodicity` and {eq}`Eq:Trigonometry:CosinePeriodicity` is called the **period** of the sine and the cosine. This means that the sine and the cosine repeat their values every $2\pi$.

The value $\pi$ in Equation {eq}`Eq:Trigonometry:TangentPeriodicity` is called the **period** of the tangent. This means that the tangent repeats its values every $\pi$.

::::::

::::::{prf:theorem} Negative angles
:label: Thm:Trigonometry:NegativeAngles

For any angle $\theta$ we have

$$
\sin(-\theta)=-\sin(\theta),
$$

$$
\cos(-\theta)=\cos(\theta),
$$

and

$$
\tan(-\theta)=-\tan(\theta).
$$

::::

::::::

::::::{admonition} Proof of {prf:ref}`Thm:Trigonometry:NegativeAngles`
:class: tudproof, dropdown

:::{applet}
:url: calculus/trigonometry/negative_angles
:name: Fig:Trigonometry:NegativeAnglesProof
:class: dark-light
:nonumber:

An illustration for the proof of the negative angles identities.
:::

Consider mirroring the point $P$ in the image above across the $x$-axis to obtain the point $Q$. Then the $x$-coordinate of $Q$ equals the $x$-coordinate of $P$, while the $y$-coordinate of $Q$ equals the negative of the $y$-coordinate of $P$. As a result of the mirroring, the angle has become $-\theta$. So we find 

$$
\sin(-\theta) = -\sin(\theta)\quad\text{and}\quad\cos(-\theta) = \cos(\theta).
$$

For the tangent function we have 

$$
\tan(-\theta)=\dfrac{\sin(-\theta)}{\cos(-\theta)}=\dfrac{-\sin(\theta)}{\cos(\theta)}=-\tan(\theta).
$$

::::::

Two angles are called **complementary** if their sum is equal to $\frac{1}{2}\pi$.

::::::{prf:theorem} Complementary angle identities
:label: Thm:Trigonometry:ComplementaryAngles

For any angle $\theta$ we have

$$
\sin(\tfrac{1}{2}\pi-\theta)=\cos(\theta)
$$

and

$$
\cos(\tfrac{1}{2}\pi-\theta)=\sin(\theta).
$$
::::::

::::::{admonition} Proof of {prf:ref}`Thm:Trigonometry:ComplementaryAngles`
:class: tudproof, dropdown

:::{applet}
:url: calculus/trigonometry/complementary_angles
:name: Fig:Trigonometry:ComplementaryAnglesProof
:class: dark-light
:nonumber:

An illustration for the proof of the complementary angles identities.
:::

Consider the point $P$ in the image above with angle $\theta$ and the point $Q$ with angle $\frac{1}{2}\pi-\theta$. Then the $y$-coordinate of $Q$ equals the $x$-coordinate of $P$, while the $x$-coordinate of $Q$ equals the $y$-coordinate of $P$. So we find 

$$
\sin(\tfrac{1}{2}\pi-\theta) = \cos(\theta)\quad\text{and}\quad\cos(\tfrac{1}{2}\pi-\theta) = \cos(\theta).
$$

::::::

Two angles are called **supplementary** if their sum is equal to $\pi$.

::::::{prf:theorem} Supplementary angle identities
:label: Thm:Trigonometry:SupplementaryAngles

For any angle $\theta$ we have

$$
\sin(\pi-\theta)=\sin(\theta),
$$

$$
\cos(\pi-\theta)=-\cos(\theta),
$$

and

$$
\tan(\pi-\theta)=-\tan(\theta).
$$
::::::

::::::{admonition} Proof of {prf:ref}`Thm:Trigonometry:SupplementaryAngles`
:class: tudproof, dropdown

:::{applet}
:url: calculus/trigonometry/supplementary_angles
:name: Fig:Trigonometry:SupplementaryAnglesProof
:class: dark-light
:nonumber:

An illustration for the proof of the supplementary angles identities.
:::

Consider mirroring the point $P$ in the image above across the $y$-axis to obtain the point $Q$. Then the $y$-coordinate of $Q$ equals the $y$-coordinate of $P$, while the $x$-coordinate of $Q$ equals the negative of the $x$-coordinate of $P$. As a result of the mirroring, the angle has become $\pi-\theta$. So we find 

$$
\sin(\pi-\theta) = \sin(\theta)\quad\text{and}\quad\cos(\pi-\theta) = -\cos(\theta).
$$

For the tangent function we have 

$$
\tan(\pi-\theta)=\dfrac{\sin(\pi-\theta)}{\cos(\pi-\theta)}=\dfrac{\sin(\theta)}{-\cos(\theta)}=-\tan(\theta).
$$

::::::

::::{question}
:type: short-answer
:variant: blocks
:columns: 2
:class: question
:admonition:
:showanswer:

Fill in the correct answer in the input fields.
---
M[-\frac{\sqrt{2}}{2}] $\sin(\frac{5}{4}\pi)=$
= For instance, 

$$
\begin{align*}
\sin(\tfrac{5}{4}\pi)&=\sin(\pi-\tfrac{5}{4}\pi)\\
 &=\sin(-\tfrac{1}{4}\pi)\\
 &=-\sin(\tfrac{1}{4}\pi)\\
 &=-\frac{\sqrt{2}}{2}.
\end{align*}
$$
> Use $\sin(x)=\sin(\pi-x)$ for instance.

M[\frac{\sqrt{2}}{2}] $\cos(\frac{7}{4}\pi)=$
= For instance, 

$$
\begin{align*}
\cos(\tfrac{7}{4}\pi)&=-\cos(\pi-\tfrac{7}{4}\pi)\\
 &=-\cos(-\tfrac{3}{4}\pi)\\
 &=-\cos(\tfrac{3}{4}\pi)\\
 &=\frac{\sqrt{2}}{2}.
\end{align*}
$$
> Use $\cos(x)=-\cos(\pi-x)$ for instance.

M[-\frac{1}{2}] $\sin(\frac{7}{6}\pi)=$
= For instance, 

$$
\begin{align*}
\sin(\tfrac{7}{6}\pi)&=\sin(\pi-\tfrac{7}{6}\pi)\\
 &=\sin(-\tfrac{1}{6}\pi)\\
 &=-\sin(\tfrac{1}{6}\pi)\\
 &=-\frac{1}{2}.
\end{align*}
$$
> Use $\sin(x)=\sin(\pi-x)$ for instance.

M[\frac{\sqrt{3}}{2}] $\cos(\frac{11}{6}\pi)=$
= For instance, 

$$
\begin{align*}
\cos(\tfrac{11}{6}\pi)&=-\cos(\pi-\tfrac{11}{6}\pi)\\
 &=-\cos(-\tfrac{5}{6}\pi)\\
 &=-\cos(\tfrac{5}{6}\pi)\\
 &=\frac{\sqrt{3}}{2}.
\end{align*}
$$
> Use $\cos(x)=-\cos(\pi-x)$ for instance.

M[-\frac{\sqrt{2}}{2}] $\cos(\frac{19}{4}\pi)=$
= For instance, 

$$
\begin{align*}
\cos(\tfrac{19}{4}\pi)&=\cos(4\pi+\tfrac{3}{4}\pi)\\
 &=\cos(\tfrac{3}{4}\pi)\\
 &=-\frac{\sqrt{2}}{2}.
\end{align*}
$$
> Use $\cos(x)=\cos(x+2\pi)$.

M[\frac{1}{2}] $\sin(\frac{25}{6}\pi)=$
= For instance, 

$$
\begin{align*}
\sin(\tfrac{25}{6}\pi)&=\sin(4\pi+\tfrac{1}{6}\pi)\\
 &=\sin(\tfrac{1}{6}\pi)\\
 &=\frac{1}{2}.
\end{align*}
$$
> Use $\sin(x)=\sin(x+2pi)$.
---

::::

::::::{prf:theorem} Addition and subtraction formulas
:label: Thm:Trigonometry:AdditionSubtractionFormulas

For every $x,y\in\mathbb{R}$ we have

$$
\begin{align*}
\sin(x+y) &= \sin(x)\cos(y)+\cos(x)\sin(y), \\
\cos(x+y) &= \cos(x)\cos(y)-\sin(x)\sin(y),
\end{align*}
$$

$$
\begin{align*}
\sin(x-y) &=\sin(x)\cos(y)-\cos(x)\sin(y), \\
\cos(x-y) &=\cos(x)\cos(y)+\sin(x)\sin(y),
\end{align*}
$$

and

$$
\begin{align*}
\tan(x+y) &=\frac{\tan(x)+\tan(y)}{1-\tan(x)\tan(y)}, \\
\tan(x-y) &=\frac{\tan(x)-\tan(y)}{1+\tan(x)\tan(y)}.
\end{align*}
$$
::::::

::::::{admonition} Proof of {prf:ref}`Thm:Trigonometry:AdditionSubtractionFormulas`
:class: tudproof, dropdown

For this proof, we need the following figure:

:::{applet}
:url: calculus/trigonometry/addition_and_subtraction_formulas
:name: Fig:Trigonometry:CosineDifference
:class: dark-light
:nonumber:

An illustration for the proof of the addition and subtraction formulas.
:::

In order to prove the summation formulas, we consider the figure above with $\angle QOP=\beta-\alpha$. Hence we have $P=(\cos(\alpha),\sin(\alpha))$ and $Q=(\cos(\beta),\sin(\beta))$. The distance between $P$ and $Q$ can be computed using the {prf:ref}`law of cosines <Thm:Trigonometry:LawOfCosines>` as

$$
|PQ|^2=|OP|^2+|OQ|^2-2|OP||OQ|\cos(\alpha-\beta)=2-2\cos(\alpha-\beta).
$$

On the other hand, this distance can also be computed using the {prf:ref}`Pythagorean theorem <Thm:Trigonometry:Pythagoras>` as

$$
\begin{align*}
|PQ|^2&=(\cos(\beta)-\cos(\alpha))^2+(\sin(\beta)-\sin(\alpha))^2\\
&=\cos^2(\beta)-2\cos(\alpha)\cos(\beta)+\cos^2(\alpha)\\
&{}\hspace{25mm}{}+\sin^2(\beta)-2\sin(\alpha)\sin(\beta)+\sin^2(\alpha)\\
&=2-2\left(\cos(\alpha)\cos(\beta)+\sin(\alpha)\cos(\alpha)\right).
\end{align*}
$$
This implies that $\cos(\alpha-\beta)=\cos(\alpha)\cos(\beta)+\sin(\alpha)\sin(\beta)$.

Replacing $\beta$ with $-\beta$ we obtain that $\cos(\alpha+\beta)=\cos(\alpha)\cos(\beta)-\sin(\alpha)\sin(\beta)$.

In {prf:ref}`Thm:Trigonometry:ComplementaryAngles` we obtained that $\sin(\frac{1}{2}\pi-\theta)=\cos(\theta)$ and $\cos(\frac{1}{2}\pi-\theta)=\sin(\theta)$. Using these complementary angles formulas, we obtain

$$
\begin{align*}
\sin(\alpha+\beta)&=\cos(\tfrac{1}{2}\pi-\alpha-\beta)\\
&=\cos(\tfrac{1}{2}\pi-\alpha)\cos(\beta)+\sin(\tfrac{1}{2}\pi-\alpha)\sin(\beta)\\
&=\sin(\alpha)\cos(\beta)+\cos(\alpha)\sin(\beta).
\end{align*}
$$
Replacing $\beta$ with $-\beta$ we obtain $\sin(\alpha-\beta)=\sin(\alpha)\cos(\beta)-\cos(\alpha)\sin(\beta)$.

Now the summation formulas for the tangent follow from these summation formulas for the sine and the cosine:

$$
\begin{align*}
\tan(x+y)&=\frac{\sin(x+y)}{\cos(x+y)}\\
&=\frac{\sin(x)\cos(y)+\cos(x)\sin(y)}{\cos(x)\cos(y)-\sin(x)\sin(y)}\\
&=\frac{\dfrac{\sin(x)\cos(y)}{\cos(x)\cos(y)}+\dfrac{\cos(x)\sin(y)}{\cos(x)\cos(y)}}{\dfrac{\cos(x)\cos(y)}{\cos(x)\cos(y)}-\dfrac{\sin(x)\sin(y)}{\cos(x)\cos(y)}}\\
&=\frac{\dfrac{\sin(x)}{\cos(y)}+\dfrac{\sin(y)}{\cos(y)}}{1-\dfrac{\sin(x)}{\cos(x)}\dfrac{\sin(y)}{\cos(y)}}\\
&=\frac{\tan(x)+\tan(y)}{1-\tan(x)\tan(y)}.
\end{align*}
$$

Replacing $y$ with $-y$ we obtain $\tan(x-y)=\dfrac{\tan(x)-\tan(y)}{1+\tan(x)\tan(y)}$.

::::::

::::::{prf:corollary} Product formulas
:label: Thm:Trigonometry:ProductFormulas

For every $x,y\in\mathbb{R}$ we have

$$
2\sin(x)\cos(y)=\sin(x-y)+\sin(x+y),
$$

$$
2\cos(x)\cos(y)=\cos(x-y)+\cos(x+y)
$$

and

$$
2\sin(x)\sin(y)=\cos(x-y)-\cos(x+y).
$$

::::::

::::::{prf:corollary} Double-angle formulas
:label: Thm:Trigonometry:DoubleAngleFormulas

For every $x\in\mathbb{R}$ we have

$$
\sin(2x)=2\sin(x)\cos(x)
$$

and

$$
\cos(2x)=\cos^2(x)-\sin^2(x).
$$

Combination of the latter formula with {prf:ref}`Thm:Trigonometry:UnitCircleIdentity` leads to

$$
\cos(2x)=2\cos^2(x)-1\quad\text{and}\quad\cos(2x)=1-2\sin^2(x).
$$

::::::

::::::{prf:corollary} Half-angle formulas
:label: Thm:Trigonometry:HalfAngleFormulas

For every $x\in\mathbb{R}$ we have

$$
\sin^2(x)=\frac{1-\cos(2x)}{2}
$$

and

$$
\cos^2(x)=\frac{1+\cos(2x)}{2}.
$$

::::::

## The area of a triangle

Using the fact that a right-angled triangle is half of a rectangle, the area $S$ equals half the product of its legs. We can use this for an arbitrary triangle as in {numref}`Fig:Trigonometry:Area`.

The left triangle has area $\frac12eh$, while the right triangle has area $\frac12(c-e)h$. Adding these together gives the generale rule: half the product of a base and the corresponding height of a general triangle gives the area $S=\frac{1}{2}ch$.

:::{applet}
:url: calculus/trigonometry/law_of_cosines
:name: Fig:Trigonometry:Area
:class: dark-light

The area $S$ of a triangle $\triangle ABC$.
:::

However, it is not always easy to find this height $h=b\sin(\alpha)$ or $h=a\sin(\beta)$.

There is a formula for the area of a triangle, that only needs the lengths of the three sides. This formula is called Heron's formula named after the Greek mathematician [Heron of Alexandria (probably 1st century AD)](https://en.wikipedia.org/wiki/Hero_of_Alexandria).

::::::{prf:theorem} Heron
:label: Thm:Trigonometry:Heron

:::{applet}
:url: calculus/trigonometry/an_arbitrary_triangle
:name: Fig:Trigonometry:Heron
:class: dark-light

A triangle $\triangle ABC$.
:::

Let $s=\frac{1}{2}(a+b+c)$ be the semiperimeter of the triangle in {numref}`Fig:Trigonometry:Heron`, then the area $S$ of this triangle equals

$$
S=\sqrt{s(s-a)(s-b)(s-c)}.
$$

::::::

::::::{admonition} Proof of {prf:ref}`Thm:Trigonometry:Heron`
:class: tudproof, dropdown

Consider the perpendicular from $C$ to the opposite side $AB$, as shown in {numref}`Fig:Trigonometry:Area`.

Using the Pythagorean theorem we have $h^2=b^2-e^2$ and $h^2=a^2-(c-e)^2$. This implies that $b^2-e^2=a^2-(c-e)^2$ or equivalently $b^2=a^2-c^2+2ce$. Hence we have $e=\dfrac{b^2+c^2-a^2}{2c}$. Then we have

$$
\begin{align*}
h^2&=b^2-e^2 \\
&= b^2-\frac{(b^2+c^2-a^2)^2}{4c^2} \\
&= \frac{4b^2c^2-(b^2+c^2-a^2)^2}{4c^2}\\
&=\frac{(2bc+b^2+c^2-a^2)(2bc-b^2-c^2+a^2)}{4c^2}\\
&=\frac{((b+c)^2-a^2)(a^2-(b-c)^2)}{4c^2}\\
&=\frac{(b-c+a)(b-c-a)(a+b-c)(a-b+c)}{4c^2}.
\end{align*}
$$

Now the area $S$ of the triangle equals $S=\frac{1}{2}ch$ which reads

$$
\begin{align*}
&\frac{c}{2}\sqrt{\frac{(b-c+a)(b-c-a)(a+b-c)(a-b+c)}{4c^2}}\\
&{}\quad{}=\frac{1}{4}\sqrt{(b-c+a)(b-c-a)(a+b-c)(a-b+c)}.
\end{align*}
$$

Let $s=\dfrac{a+b+c}{2}$, then $s-a=\dfrac{b+c-a}{2}$, $s-b=\dfrac{a+c-b}{2}$ and $s-c=\dfrac{a+b-c}{2}$.

Now we conclude that the area $S$ of the triangle equals

$$
\sqrt{\frac{a+b+c}{2}\cdot\frac{b+c-a}{2}\cdot\frac{a+b-c}{2}\cdot\frac{a+c-b}{2}}=\sqrt{s(s-a)(s-b)(s-c)}.
$$

::::::

## The sine as a product

Although we will not cover infinite products in this book we mention the following about the sine.

::::::{prf:Remark}
:label: Ex:Integration:IntroductionExamplesProductSine
It can be shown that

$$
\sin(\pi x)=\pi x\prod_{n=1}^{\infty}\left(1-\frac{x^2}{n^2}\right).
$$

The factors of this infinite product give rise to all zeros of $\sin(\pi x)$ being $0,\pm1,\pm2,\ldots$.
::::::

## Grasple exercises

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/7d46a09a-3e76-4729-9b9e-0d7805e15a0d?id=133108
:label: Grasple:133108
:dropdown:
:description: Show that $\tan^2(x)+1=\dfrac{1}{\cos^2(x)}$ for $\cos(x)\neq0$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/09ea2686-97cd-4b4d-8281-a64ab0ee9273?id=134129
:label: Grasple:134129
:dropdown:
:description: Show that $\sin(x+y)\sin(x-y)=\sin^2(x)-\sin^2(y)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/284cdfe7-31f0-4479-8ed0-74713506beea?id=134131
:label: Grasple:134131
:dropdown:
:description: Show that $\cos(x+y)\cos(x-y)=\cos^2(x)-\sin^2(y)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/167538c5-a40d-4c58-8fff-f7cce19ea4bb?id=133112
:label: Grasple:133112
:dropdown:
:description: Show that $2\sin(x+y)\cos(x-y)=\sin(2x)+\sin(2y)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/7d139b7c-c13c-40a2-942f-6e51855e281b?id=133113
:label: Grasple:133113
:dropdown:
:description: Show that $2\cos(x+y)\sin(x-y)=\sin(2x)-\sin(2y)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/30366c26-2670-43c6-a844-609a4a4b0446?id=133115
:label: Grasple:133115
:dropdown:
:description: Find the exact values of $\sin(\frac{1}{12}\pi)$, $\cos(\frac{1}{12}\pi)$ and $\tan(\frac{1}{12}\pi)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/4a5d9bf1-be49-4c1e-987c-267ddd768fe1?id=133117
:label: Grasple:133117
:dropdown:
:description: Find the exact values of $\sin(\frac{5}{12}\pi)$, $\cos(\frac{5}{12}\pi)$ and $\tan(\frac{5}{12}\pi)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/fb80c9db-a324-4602-bdbe-7f23d96759a2?id=133119
:label: Grasple:133119
:dropdown:
:description: Find the exact values of $\sin(\frac{7}{12}\pi)$, $\cos(\frac{7}{12}\pi)$ and $\tan(\frac{7}{12}\pi)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/7bc18d29-3a62-41b4-88ce-a44051b5a335?id=131798
:label: Grasple:131798
:dropdown:
:description: Find the exact values of $\cos(\frac{1}{5}\pi)$, $\cos(\frac{2}{5}\pi)$, $\cos(\frac{3}{5}\pi)$ and $\cos(\frac{4}{5}\pi)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/eac637c2-33bf-4bf2-ad68-303be6eb510d?id=131804
:label: Grasple:131804
:dropdown:
:description: Find the exact values of $\tan(\frac{1}{8}\pi)$ and $\tan(\frac{3}{8}\pi)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/2826163a-c5a2-4ec2-9938-298efa7518c0?id=131809
:label: Grasple:131809
:dropdown:
:description: Find the exact value of $\cos(\frac{1}{7}\pi)\cos(\frac{2}{7}\pi)\cos(\frac{3}{7}\pi)$ using a picture.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/c1a7039f-2c5a-4910-a270-21055320b6b3?id=131810
:label: Grasple:131810
:dropdown:
:description: Find the exact value of $\cos(\frac{1}{7}\pi)\cos(\frac{2}{7}\pi)\cos(\frac{3}{7}\pi)$ using formulas.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/4abf7525-6919-47fa-9d92-f1718bbf25a8?id=131811
:label: Grasple:131811
:dropdown:
:description: Find the exact value of $\cos(\frac{1}{5}\pi)+\cos(\frac{3}{5}\pi)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/a95120c5-0ed0-42f3-8cb4-4a9c9e1e766f?id=131812
:label: Grasple:131812
:dropdown:
:description: Find the exact value of $\cos(\frac{1}{7}\pi)+\cos(\frac{3}{7}\pi)+\cos(\frac{5}{7}\pi)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/719dcbd5-c115-43bb-ba0b-fab62a592161?id=133322
:label: Grasple:133322
:dropdown:
:description: Show that $\displaystyle\frac{\sin(\alpha)+\sin(\beta)}{\cos(\alpha)+\cos(\beta)}=\tan\left(\frac{\alpha+\beta}{2}\right)$ for $-\pi<\alpha+\beta<\pi$.

::::

In the exercises below we consider an arbitrary triangle $ABC$ with vertices $A$, $B$ and $C$, sides $a$, $b$ and $c$, and angles $\alpha$, $\beta$ and $\gamma$ as indicated.

:::{applet}
:url: calculus/trigonometry/an_arbitrary_triangle
:name: Fig:Trigonometry:ABCTriangle
:align: center

Triangle $\triangle ABC$ with sides $a$, $b$ and $c$ opposite to angles $\alpha$, $\beta$ and $\gamma$ respectively.
:::

So we have $\alpha+\beta+\gamma=\pi$ and therefore, for instance,

$$
\sin(\alpha+\beta)=\sin(\pi-\gamma)=\sin(\gamma)\quad\text{and}\quad\cos(\alpha+\beta)=\cos(\pi-\gamma)=-\cos(\gamma).
$$

Furthermore, it might come in handy to use (see: {numref}`Grasple:134129`, {numref}`Grasple:134131` and {numref}`Grasple:133112`)

::::{math}
:label: Eq:Trigonometry:Exercise1

\sin(x+y)\sin(x-y)=\sin^2(x)-\sin^2(y),
::::

::::{math}
:label: Eq:Trigonometry:Exercise2

\cos(x+y)\cos(x-y)=\cos^2(x)-\sin^2(y)
::::

and

::::{math}
:label: Eq:Trigonometry:Exercise3

\sin(2x)+\sin(2y)=2\sin(x+y)\cos(x-y).
::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/3b8bab93-8132-41bc-bd75-2c28ea644608?id=133901
:label: Grasple:133901
:dropdown:
:description: Use Equation {eq}`Eq:Trigonometry:Exercise1` to show that $a\sin(\beta-\gamma)+b\sin(\gamma-\alpha)+c\sin(\alpha-\beta)=0$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/c22fea42-315a-4954-a89e-763162283329?id=133905
:label: Grasple:133905
:dropdown:
:description: Use Equation {eq}`Eq:Trigonometry:Exercise2` to show that $\sin^2(\alpha)+\sin^2(\beta)+\sin^2(\gamma)=2+2\cos(\alpha)\cos(\beta)\cos(\gamma)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/9e40f143-5a2b-4e1b-9d67-bf080b03c30f?id=133908
:label: Grasple:133908
:dropdown:
:description: Use Equation {eq}`Eq:Trigonometry:Exercise2` to show that $\cos^2(\alpha)+\cos^2(\beta)+\cos^2(\gamma)=1-2\cos(\alpha)\cos(\beta)\cos(\gamma)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/30f15c3f-bdec-473b-ae94-75d605b6fcc9?id=134134
:label: Grasple:134134
:dropdown:
:description: Use Equation {eq}`Eq:Trigonometry:Exercise3` to show that $\sin(2\alpha)+\sin(2\beta)+\sin(2\gamma)=4\sin(\alpha)\sin(\beta)\sin(\gamma)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/ae3c7477-310e-4bab-a0d8-c94d2d020e5f?id=134136
:label: Grasple:134136
:dropdown:
:description: Show that $\tan(\alpha)+\tan(\beta)+\tan(\gamma)=\tan(\alpha)\tan(\beta)\tan(\gamma)$.

::::

::::{grasple}
:iframeclass: dark-light
:url: https://embed.grasple.com/exercises/6212bac3-6ded-4d16-a9fe-1dc67014e99d?id=131813
:label: Grasple:131813
:dropdown:
:description: Use Heron's formula to find the area of a triangle.

::::
