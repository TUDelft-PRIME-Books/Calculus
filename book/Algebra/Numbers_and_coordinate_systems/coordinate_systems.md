(Sec:CoordinateSystems)=
# Coordinate systems

- Cartesian coordinates in $\mathbb{R}^2$ and $\mathbb{R}^3$
- Polar coordinates in $\mathbb{R}^2$
- Cylindrical coordinates in $\mathbb{R}^3$:
  - Not only discuss with $z$ as height, but also $x$ or $y$ as height of the cylinder.
- Spherical coordinates in $\mathbb{R}^3$
- General coordinate systems in $\mathbb{R}^2$ and $\mathbb{R}^3$
- Some terminology in $\mathbb{R}^n$ such as coordinate hyperplane (space of the form $x_i=0$)

## Cartesian coordinates in $\mathbb{R}^2$ and $\mathbb{R}^3$

The **Cartesian coordinates** are a system used to pinpoint any location on a flat surface or in space using numbers. Invented in the 17th century by the French mathematician and philosopher [René Descartes (1596-1650)](https://en.wikipedia.org/wiki/Ren%C3%A9_Descartes) (whose Latinized name is *Cartesius*), this system bridges geometry (shapes and lines) with algebra (numbers and equations).

On a two-dimensional (2D) plane, you use two perpendicular number lines that intersect each other:

- The $x$-axis: the horizontal line (running left to right).
- The $y$-axis: the vertical line (running bottom to top).
- The origin ($O$): The point where both axes intersect, located at $(0,0)$.

You specify a location using an ordered pair, written as $(x,y)$. The first number tells you how far to move horizontally from the origin, and the second number tells you how far to move vertically.

- A positive number means moving right ($x$) or up ($y$).
- A negative number means moving left ($x$) or down ($y$).

:::::{prf:example}
:label: Ex:CoordinateSystems:Cartesian

:::{todo}
Een plaatje met een assenstelsel en gridlines met de genoemde punten aangegeven.
:::

- Point $(3,2)$: Start at the origin, move $3$ units right and $2$ units up.
- Point $(-2,4)$: Move $2$ units left and $4$ units up.
- Point $(-3,-1)$: Move $3$ units left and $1$ unit down.

:::::

### The four quadrants

The two axes divide the flat plane into four sections called **quadrants**. They are numbered counterclockwise using Roman numerals, starting in the top-right corner:

:::{todo}
Plaatje met de vier kwadranten aangeduid.
:::

1. Quadrant I: $x$ is positive, $y$ is positive (+,+)
2. Quadrant II: $x$ is negative, $y$ is positive (-,+)
3. Quadrant III: $x$ is negative, $y$ is negative (-,-)
4. Quadrant IV: $x$ is positive, $y$ is negative (+,-)

### Expanding to 3D

The system also works in three-dimensional (3D) space. You simply add a third axis &mdash; the $z$-axis &mdash; which is perpendicular to the other two and represents depth or height. A point is then written as $(x,y,z)$. This forms the foundation for 3D animation, architectural design software, and GPS navigation.

(Sec:CoordinateSystems:PolarCoordinates)=
## Polar coordinates in $\mathbb{R}^2$

Instead of using the Cartesian coordinates $x$ and $y$ to denote a point $(x,y)$ in $\mathbb{R^2}$, there are more ways to fix a point in $\mathbb{R}^2$. One way is to use **polar coordinates**.

Note that a point $P=(x,y)\neq(0,0)$ can be fixed by its distance $r$ to the origin and the angle $\theta$ of the line through $P$ and the origin and the positive $x$-axis. See Figure....

:::{todo}
Een plaatje met $r$ en $\theta$ aangeduid.
:::

Using the {prf:ref}`Pythagorean theorem <Thm:Trigonometry:Pythagoras>` we obtain that

$$
r=\sqrt{x^2+y^2}.
$$

Furthermore, we find that

$$
x=r\cos(\theta)\quad\text{and}\quad y=r\sin(\theta).
$$

:::::{prf:example}
:label: Ex:CoordinateSystems:PolarCoordinatesExample

1) If $r=2$ and $\theta=\frac{1}{6}\pi$, then we have

$$
x=r\cos(\theta)=2\cos(\tfrac{1}{6}\pi)=2\cdot\frac{1}{2}=1
$$

and

$$
y=r\sin(\theta)=2\sin(\tfrac{1}{6}\pi)=2\cdot\frac{1}{2}\sqrt{3}=\sqrt{3}.
$$

So, the point given by the polar coordinates $r=2$ and $\theta=\frac{1}{6}\pi$ equals $(1,\sqrt{3})$ in Cartesian coordinates.

2) For the point $(-1,1)$ in Cartesian coordinates, we have 

$$
r=\sqrt{(-1)^2+1^2}=\sqrt{2}
$$ 

and

$$
\sqrt{2}\cos(\theta)=-1\quad\text{and}\quad\sqrt{2}\sin(\theta)=1.
$$

This implies that $\cos(\theta)=-\frac{1}{\sqrt{2}}$ and $\sin(\theta)=\frac{1}{\sqrt{2}}$, which leads to $\theta=\frac{3}{4}\pi+2k\pi$ with $k\in\mathbb{Z}$. Usually, we choose $\theta$ in either $[0,2\pi)$ or $(-\pi,\pi]$. So, the point $(-1,1)$ in polar coordinates is given by $r=\sqrt{2}$ and $\theta=\frac{3}{4}\pi$.
:::::

Polar coordinates are usually used to describe points in circular regions. Note that

$$
\{(x,y)\,|\,x=R\cos(\theta)\;\text{and}\;y=R\sin(\theta)\;\text{with}\;0\leq\theta<2\pi\}
$$

is a description of the circle $x^2+y^2=R^2$ and

$$
\{(x,y)\,|\,x=r\cos(\theta)\;\text{and}\;y=r\sin(\theta)\;\text{with}\;0\leq r\leq R\;\text{and}\;0\leq\theta<2\pi\}
$$

is a description of the disk $x^2+y^2\leq R^2$.

(Sec:CoordinateSystems:CylindricalCoordinates)=
## Cylindrical coordinates in $\mathbb{R}^3$

Polar coordinates in $\mathbb{R}^3$ are usually called **cylindrical coordinates**. If one of the Cartesian coordinates is unchanged, we might apply *polar coordinates* to the other two. For instance, we have

$$
\begin{cases}x=r\cos(\theta)\\y=r\sin(\theta)\\z=z\end{cases}\quad\Longrightarrow\quad r^2=x^2+y^2\quad\text{and}\quad\tan(\theta)=\frac{y}{x}.
$$

```{figure} Images/cylindrical.png
---
width: 50%
name: cylindrical
align: center
---
Cylindrical coordinates.
```

The unchanged variable can be any of the three variables.

:::::{prf:example}
:label: Ex:CoordinateSystems:CylinderExample

Note that $\begin{cases}x=r\cos(\theta)\\z=r\sin(\theta)\end{cases}$ with $0\leq r\leq R$, $0\leq\theta<2\pi$ and $0\leq y\leq 10$ denotes the solid cylinder given in Figure~...

:::{todo}
Een bijbehorend plaatje.
:::

:::::

(Sec:CoordinateSystems:SphericalCoordinates)=
## Spherical coordinates in $\mathbb{R}^3$

The system of **spherical coordinates** specifies the position of a point in three-dimensional (3D) space using one distance and two angles instead of the standard $(x,y,z)$ Cartesian grid. These coordinates are

- The *radial distance* $\rho$. The straight-line distance from a fixed central point (the origin) to the point. So: $\rho\geq0$.
- The *azimuthal angle* $\theta$. The angle of rotation around the vertical axis, measured counterclockwise in the horizontal plane from a reference direction (the positive $x$-axis). So: $0\leq\theta<2\pi$.
- The *inclination* or *polar angle* $\phi$. The angle measured downward from a fixed vertical axis (the positive $z$-axis) to the radial line. So: $0\leq\phi\leq\pi$.

:::{note}
In physics the notation for the two angles is usually reversed. However, in mathematics we prefer this notation, since the azimuthal angle is the same as the angle in polar and cylindrical coordinates.
:::

$$
\begin{cases}x=\rho\sin(\phi)\cos(\theta)\\y=\rho\sin(\phi)\sin(\theta)\\z=\rho\cos(\phi)\end{cases}\quad\Longrightarrow\quad\rho^2=x^2+y^2+z^2.
$$

```{figure} Images/spherical.png
---
width: 50%
name: spherical
align: center
---
Spherical coordinates.
```

Note that 

$$
0\leq\rho\leq R,\quad0\leq\theta<2\pi\quad\text{and}\quad0\leq\phi\leq\pi
$$

denotes the solid sphere $x^2+y^2+z^2\leq R^2$ and

$$
\rho=1,\quad0\leq\theta<2\pi\quad\text{and}\quad0\leq\phi\leq\frac{1}{2}\pi
$$

denotes the upper half of the sphere $x^2+y^2+z^2=1$, so with $z\geq0$.

## General coordinate systems in $\mathbb{R}^2$ and $\mathbb{R}^3$
