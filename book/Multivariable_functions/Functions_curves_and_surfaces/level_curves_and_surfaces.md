(Section:Levelcurves)=

# Level curves and surfaces

(Subsec:Levelcurves:Intro)=
## Introduction

[^FootnoteAtlas]: It is named after a titan from Greek mythology. 

An **atlas**[^FootnoteAtlas] is book that contains a large collection of maps of (parts of) the world. These days, online versions of atlases are often perfered over their paper versions. One of the most standard types of maps is a so-called **elevation map**. In such a map, the elevation above sea level is displayed for a certain part of the world. Since this elevation is not constant, we can view elevation as a function of the position. Since position has two coordinates, this is a function of two variables. In {numref}`Subsec:Functionsmultivar:Graphs` we have seen that it is possible to graphically display a function of two variables by considering its graph. However, both in a paper and in a digital atlas this is not very practical: since we view the graph on either paper or a screen, we are only seeing a two-dimensional representation of a three-dimensional object, so we automatically lose a lot of information. And even if an online atlas were to use interactive graphs like we use in this book, it is still hard to easily read off information from a graph. Fortunately, graphs are not the only way we can graphically represent a function of two variables. In an elevation map in an atlas, you, typically, see lines that represent locations which share the same elevation. These lines are known as **level curves**. Even online maps which feature three-dimensional maps still display these level curves for visibility. By displaying level curves corresponding to different elevation levels, we can get a very good overview of the different elevation levels on the map. A map which contains several level curves is known as a **contour plot**.

In fact, contour plots are used very often in applications to graphically display the behaviour of a physical quantity that varies with the location, such as elevation, air pressure, temperature and so on. Mathematically speaking, contour plots are a similarly convenient way to display functions of two variables, as they are easier to draw than graphs of these functions, and often it is also easier to read off qualitative information about the function under consideration. In this section, we will define level curves and contour plots and see what the advantages, and limitations, are when using these to graphically display functions of two variables. In addition, we will consider level surfaces, which can be used to graphically represent functions of three variables.

## Level curves and contour plots

::::::{prf:definition} 
:label: Def:Levelcurves:Levelcurves
Let $f$ be a function of two variables and let $k$ be a real number. Then the solution set of the equation $f(x,y)=k$ is known as the **level curve** of $f$ at height $k$ or at function value $k$.

A plot with several level curves is called a **contour plot** or a **contour map**. 
::::::

That is, a level curve of a function of two variables $f$ is a set of points which share the same function value. As the name suggests, a level curve typically looks like a curve in $\mathbb{R}^2$, though it can also be empty, or consist of several curves, or even look a bit more exotic if the function is not continuous (see {numref}`Section:LimContnd`).  



:::{note}
When making a contour plot, using the level curves of the function $f$ at heights $k_1<k_2<\cdots<k_n$, it is customary to ensure that the distance between subsequent heights $k_{i+1}-k_i$ for $1\leq k\leq n-1$ is constant. This makes it easier to read off the qualitative behaviour of the function from the contour plot.
:::

:::{note}
When making a contour plot, it is customary to, for each level curve, leave out a part of the level curve and display the corresponding function value in the gap. If the contour maps contains many level curves, this is sometimes done for only some of the level curves, at each distance between the corresponding heights.
:::


::::::{prf:theorem} 
:label: Thm:Levelcurves:LevelcurvesInt
Let $f$ be a function of two variables. Then two level curves of $f$ corresponding to different function values do not intersect.
::::::


:::{admonition} Proof of {prf:ref}`Thm:Levelcurves:LevelcurvesInt`
:class: tudproof, dropdown
If the two level curves correspond to the function values $k_1$ and $k_2$, then these level curves intersect whenever there is a point $(x,y)$ that lies on both level curves. For this point, we should have both $f(x,y)=k_1$ and $f(x,y)=k_2$. Since the defining property of a function is that there is a single output corresponding to each input, this must mean that $k_1=k_2$. So it is impossible for level curves corresponding to different function values to intersect.

:::

::::::{prf:example} 
:label: Ex:Levelcurves:Levelcurvesellipse
We consider the function $f(x,y)=4-4x^2-y^2$. Then the level curve of $f$ at height $k$ is given by the solution set of the equation

$$
 4-4x^2-y^2=k,
$$

which we can rewrite into

$$
 4x^2+y^2=4-k.
$$

[^Footnoteheight]: Notice that we consider level curves for which the distance between subsequent heights is $1$ in each case.

We see that this equation has no solutions for $k>4$, while for $k=4$ we only obtain the point $\{(0,0)\}$. If we want to make a contour plot of this function, we could, for instance, consider the level curves corresponding to $k=0$, $k=1$, $k=2$ and $k=3$[^Footnoteheight]. We notice that for $k<4$ the level curve is an ellipse centered at the origin. From {prf:ref}`Thm:Curves:Ellipse` we find that the vertices of this ellipse are given by $\left(0,-\sqrt{4-k}\right)$ and $\left(0,\sqrt{4-k}\right)$, while the co-vertices are given by $\left(-\dfrac{1}{2}\sqrt{4-k},0\right)$ and $\left(\dfrac{1}{2}\sqrt{4-k},0\right)$. We obtain the countour plot that is shown in {numref}`Fig:Levelcurves:Levelcurvesellipse`.

:::{figure}
:name: Fig:Levelcurves:Levelcurvesellipse

A contour plot for the function $f(x,y)=4-4x^2-y^2$, using the level curves at heights $0$, $1$, $2$ and $3$.
:::

:::{todo}
Include in {numref}`Fig:Levelcurves:Levelcurvesellipse` an applet where a contour plot for $f(x,y)=4-4x^2-y^2$ is shown, using the level curves at heights $0$, $1$, $2$ and $3$.
:::

There is a close relation between this contour plot and the graph of the function. In particular, we obtain the level curve at height $k$ by intersecting the graph of $f$ with the plane $z=k$, as this gives all points $(x,y)$ with $f(x,y)=k$. This can also be seen in {numref}`Fig:Levelcurves:LevelcurvesellipseGraph`.

:::{figure}
:name: Fig:Levelcurves:LevelcurvesellipseGraph

Left panel: the graph of the function $f(x,y)=4-4x^2-y^2$ and the plane $z=k$. Right panel: the corresponding level curve of $f$ at height $k$.
:::

:::{todo}
Include in {numref}`Fig:Levelcurves:LevelcurvesellipseGraph` where on the left panel the graph of the function $f(x,y)=4-4x^2-y^2$ and the plane $z=k$ are shown, with a clear intersection curve, and on the right panel the corresponding level curve. There should be a slider for $k$ with default $k=0$.
:::
::::::

:::{todo}
Is it possible to somehow include the PRIME interactive video on level curves? Do we want that one, or do we want to make something ourselves? At least having an applet where you can enter a function, change the height and plot a contour maps seem like a must to include here.

:::

As we noted in {numref}`Subsec:Levelcurves:Intro`, contour plots are used often in all sorts of maps, such as elevation maps or weather maps. In the next example we can see that we can obtain a lot of information, though not all information, from such a level curve.



::::::{prf:example} 
:label: Ex:Levelcurves:Weathermap
Consider the following contour map, which shows the atmospheric pressure in a subregion of Europe.

:::{figure} images/Fig-Levelcurves-Pressure.jpg
:name: Fig:Levelcurves:LevelcurvesellipsePressure

Contour map of the atmospheric pressure in a part of Europe. The pressure is measured in hectopascals (hPa).
:::

:::{todo}
This picture is from the PRIME slides. I do not know where it originates and if we are free to use it.
:::

The black lines that are intermitted by numbers are the level curves for the atmospheric pressure as a function of location, and the numbers are the corresponding function values. We should read these lines as that on such a line the atmospheric pressure is constant. As usual, the difference in size between subsequent visible function values is constant; in this case the difference is always $4$ hPa. Note that the level curve corresponding to $1000$ hPa consists of two lines: one running from north to south through Norway, Sweden, Belgium and France, and one in the east in Russia. This means that the level curve corresponding to a certain atmospheric pressure does not need to be connected.

We can read off a lot of information from this contour map, but not everything. For instance, suppose that we want to read off the atmospheric pressure in Delft, the Netherlands. Delft lies somewhere in between the level curves corresponding to $996$ hPa and $1000$ hPa. The actual atmospheric pressure in Delft must lie somewhere in between these values, but we have no way of obtaining a more precise value than that.

::::::


::::::{prf:example} 
:label: Ex:Levelcurves:Elevationmap
Consider the following contour map, which shows the elevation of a fictitious region.

:::{figure} images/Fig-Levelcurves-Elevationmap.png
:name: Fig:Levelcurves:LevelcurvesellipseElevation

Elevation map for a fictitious, mountainous region.
:::

:::{todo}
This picture is from the PRIME slides. I do not know where it originates and if we are free to use it. At least it should be changed to not use backwards units (miles are yuck).
:::

The level curves show locations which share the same elevation level. We can read off quite a lot of qualitative behaviour from this contour plot. For instance, we can wonder which side of the mountain is the steepest. This means that we need to find out on which side of the mountain, for a fixed horizonal difference, we obtain the largest vertical distance. On the north-eastern side of the mountain the level curves are very close together, so a small horizontal displacement gives a relatively large vertical displacement. This means that the north-eastern side of the map is the steepest.

We can also wonder what the elevation as a function of time looks like for someone who walks from point $A$ to point $B$ on the map. The first thing that we should note is that there is no way to obtain this only from the contour map, as we do not know whether the walker walks with a constant speed (and it might, in a mountainous region like this one, perhaps be even unrealistic to assume that the speed is constant). Nevertheless, in order to sketch the elevation, we can assume that the speed is more or less constant. Still, we do not have the full information, as we do not know precisely what happens in between two level curves. For instance, in the south-west corner of the map there are two black lines, both corresponding to the level curve at height $900$. In between, we do not know much about what happens. We only know that there is no other level curve visible there, so the elevation cannot be lower than $800$ (otherwise, we would have seen a part of the level curve corresponding to height $800$), it cannot be higher than $1000$ (for a similar reason) and the elevation has to be either constantly lower than $900$ or constantly higher than $900$ (otherwise, we would have seen another part of the level curve corresponding to height $900$). More information cannot be read off directly from the contour map. We can only make a guess that, since there is a lake in between the two parts of the level curve at height $900$, this lake must lie somewhat lower, so that the elevation always has to between $800$ and $900$, but we do not know this for sure. In any case, the walker starts at height $900$, then probably descends a bit, then ascends until an elevation between $1600$ and $1700$ and then the walker descends the steep side of the mountain, ending again at an elevation of $900$. A possible sketch of the elevation as a function of time is given in 


:::{figure} images/Fig-Levelcurves-ElevationmapAB.png
:name: Fig:Levelcurves:LevelcurvesellipseElevationAB

Sketch of a possible graph of the elevation of a walker from point $A$ to point $B$ on the mountain from {numref}`Fig:Levelcurves:LevelcurvesellipseElevation` as a function of time.
:::

:::{todo}
Turn {numref}`Fig:Levelcurves:LevelcurvesellipseElevationAB` into an applet.
:::

:::{todo}
Make a multi-select question that asks for the same thing for the one going from C to D. There should be around 4 options, and the question is which could be correct. There should be 3 correct ones: continuous function that start at 1500, end at 1000 and only cross 1400, 1300, 1200 and 1100 once, but not all should be just strictly decreasing functions. Maybe one which is very "bumpy" and one which is constantly flat for quite a few times.
:::
::::::

## Level surfaces 

::::::{prf:definition} 
:label: Def:Levelcurves:Levelsurface
Let $f$ be a function of three variables and let $k$ be a real number. Then the solution set of the equation $f(x,y,z)=k$ is known as the **level surface** or **level set** of $f$ at the function value $k$.
::::::

As we have seen in {numref}`Subsec:Functionsmultivar:Graphs`, it is impossible to visualise the graph of a function of three variables, although it exists as a mathematical concept, since it is a subset of a four-dimensional space. Fortunately, a level surface of such a function typically looks like a surface in $\mathbb{R}^3$, which means that it is possible to plot a level surface. This means that level surfaces are the only method of graphically representing functions of three variables.

:::{note}
There is no commonly-used terminlogy for a collection of level surfaces. The terms **contour map** and **contour plot** are reserved exclusively for sets of level curves of a function of two variables. 
:::

::::::{prf:example} 
:label: Ex:Levelcurves:Levelsurfacesphere
Consider the function $f(x,y,z)=\sqrt{x^2+y^2+z^2}$. Then the solution set of the equation $f(x,y,z)=k$ is empty for $k<0$, while for $k\geq 0$ it can be rewritten into the equation

$$
 x^2+y^2+z^2=k^2.
$$

This is the equation for a sphere centered around the origin with radius $k$. This means that the level surfaces of $f$ are precisely these spheres. On each of these spheres, the function values are constant. If we plot several of these level surfaces, we obtain the plot that can be seen in {numref}`Fig:Levelcurves:Levelsurfacesphere`.

:::{figure} 
:name: Fig:Levelcurves:Levelsurfacesphere

A plot with several level surfaces of the function $f(x,y,z)=\sqrt{x^2+y^2+z^2}$.
:::

:::{todo}
Turn {numref}`Fig:Levelcurves:Levelsurfacesphere` into an applet.
:::
::::::

Although it is possible to extend {prf:ref}`Def:Levelcurves:Levelsurface` to functions of four or more variables, we will not do so here. The reason for this is that for these functions the level sets are subsets of an at least four-dimensional space, and we, therefore, cannot visualise these level sets.