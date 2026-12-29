# __The Dirac Transition: From the Gamma Matrices to the Free Biquaternionic Equation__

## Introduction

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

This article does one thing: it takes the Dirac equation in the form every textbook prints, with the four gamma matrices acting on a four-component column, and it walks, step by step, to the equation the physics series carries as its definition, the chiral pair

$$
\tilde\nabla_\Phi\tilde\Xi_{R} = 2\pi\nu_m\,\tilde\Xi_{L},
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L} = 2\pi\nu_m\,\tilde\Xi_{R},
$$

stated once for all in *The Free Dirac Equation in Biquaternionic Form*. The gamma symbol is used freely below, because the subject of the article is the passage from the gamma display and not the display itself; the physics articles of the series write the equation without it, for the reasons collected in *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*.

**What the article claims.** Three things, and the third is the one worth reading.

First, the five objects of the matrix formulation — the four gammas and $\gamma_5$ — are, under the dictionary of *Matrix Representations Conventions*, five basis operators of the biquaternion algebra: each is a product of a left multiplication and a right multiplication by a unit, and the anticommutation relations are computed from the multiplication of the algebra and are not imposed. This part is exact and is verified numerically below to machine precision. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

Second, the momentum contraction of the gamma equation, $\not p=\gamma_0E-\sum_{\imath}p_{\imath}\gamma_{\imath}$, is a single two-sided operator $\mathcal D$ on the algebra. Splitting the field by *value* turns $\not p\,\psi=m\psi$ into a pair of equations on the two values, with the mass, which is central, as the coefficient that relates them. This is the Dirac equation written on elements, and its solution space for one on-shell momentum is two complex dimensional, exactly as the four-component column has.

Third, the free equation is *not* a term-by-term substitution on that same field. It is the **factorised** form: the second-order Klein–Gordon equation $\Box_\Phi\tilde\Xi=4\pi^2\nu_m^2\tilde\Xi$ written as two first-order lines, in which the second component is defined as the gradient of the first. The operator that appears is the gradient $\tilde\nabla_\Phi$, which acts by left multiplication, and the two Weyl operators of the chiral gamma basis are exactly the two halves of that gradient, read off on a minimal left ideal. The passage from the value pair to the free pair is therefore a passage from "one element, two values, coupled by the mass" to "one element, its gradient, and the Klein–Gordon factorisation", and the price of the passage is stated in §*The Solution Count*: on the whole algebra the free pair has twice the solutions of the gamma equation, and it reproduces the gamma equation's solution space only when the field is confined to a minimal left ideal, which is the closure the physics series uses.

**What the article does not claim.** It does not value the mass, does not add a prediction, and does not identify the biquaternion equation with Kravchenko's or Daviau's two-sided equations; those are placed against it in *The Daviau Map and the Space Clifford Formulation of the Dirac Equation*. It fixes no representation of the gammas beyond the one the alphabet of physics uses, and it never mixes the display of the arrays with the algebra of the operators.

The order is the order of the derivation. §*The Mainstream Equation* states the gamma equation and its chiral reduction. §*Two Splits of the Four Components* fixes the algebra and the two ways of cutting four complex numbers into two and two. §*The Gammas as Basis Operators* is the dictionary and its anticommutators. §*The Momentum Contraction* is $\not p\mapsto\mathcal D$ and the value pair. §*The Weyl Factorisation* is the gradient, its symbol, and the free pair. §*The Transition, Step by Step* is the recipe, numbered. §*The Solution Count* is the counting that separates the three readings. §*What the Transition Does and Does Not Prove* closes the argument, and §*Checks* prints the residuals.

## The Mainstream Equation

### The Setting

**Quoted mainstream chart.** The gamma equation is quoted first on Minkowski space of signature $(+,-,-,-)$, with coordinate chart $x_{\mu}=(t,x,y,z)$ and metric $\eta_{\mu\nu}=\operatorname{diag}(1,-1,-1,-1)$; this is the textbook comparison, not a corpus carrier. Units have $c=1$ and the action quantum equal to one; the corpus keeps instead a time that is a length and a mass that is a wave number, and §*The Momentum Contraction* carries the bookkeeping between the two and replaces the chart by the material algebra element.

**The Clifford relation.** Four matrices $\gamma_{0},\gamma_{1},\gamma_{2},\gamma_{3}$ satisfy

$$
\{\gamma_{\mu},\gamma_{\nu}\}=\gamma_{\mu}\gamma_{\nu}+\gamma_{\nu}\gamma_{\mu}=2(\eta^{-1})_{\mu\nu}I_4 .
$$

They generate the Clifford algebra $\mathrm{Cl}_{1,3}(\mathbb C)\cong M_4(\mathbb C)$, of complex dimension $16$. The relation fixes the squares, $(\gamma_{0})^2=+I_4$ and $(\gamma_{\imath})^2=-I_4$, and makes distinct gammas anticommute; it does not fix the matrices, only their algebra, and the freedom left is the change of spinor basis.

**The equation.** For a field $\psi$ of mass $m$,

$$
\boxed{\;(i\gamma_{\mu}\partial_\mu-m)\psi=0\;}
$$

with $\psi$ a column of four complex numbers. The operator $i\gamma_{\mu}\partial_\mu$ is first order and, squared, gives $-(\eta^{-1})_{\mu\nu}\partial_\mu\partial_\nu=-\Box$ on shell, so the equation implies the Klein–Gordon equation $(\Box+m^2)\psi=0$ component by component. Dirac's requirement — first order in the derivatives and squaring to the wave operator — is the requirement that the coefficients be a Clifford set, and that is the whole reason the four gammas exist.

### The Chiral Basis

A basis of the spinor space is a choice, and one choice makes the structure visible. In the **chiral** (or Weyl) basis the four gammas and the fifth matrix are

$$
\gamma_{0}=\begin{pmatrix}0&I_2\\I_2&0\end{pmatrix},\qquad
\gamma_{\imath}=\begin{pmatrix}0&\sigma_{\imath}\\-\sigma_{\imath}&0\end{pmatrix},\qquad
\gamma_5=i\gamma_{0}\gamma_{1}\gamma_{2}\gamma_{3}=\begin{pmatrix}-I_2&0\\0&I_2\end{pmatrix},
$$

with $\sigma_{\imath}$ the three Pauli matrices. The basis is the one in which $\gamma_5$ is diagonal: its upper two entries, where $\gamma_5=-1$, are the left-handed components, and its lower two, where $\gamma_5=+1$, the right-handed ones. Write the column in the two blocks,

$$
\psi=\begin{pmatrix}\xi\\ \chi\end{pmatrix},
\qquad
\xi=\psi_L\ \text{(upper)},\quad \chi=\psi_R\ \text{(lower)} .
$$

The right-handed block is written $\chi$ and not $\eta$, because $\eta$ is the metric of §*The Setting* and the two in one display are a needless collision.

**Written out.** The five arrays in full, entry by entry:

$$
\gamma_0=\begin{pmatrix}0&0&1&0\\0&0&0&1\\1&0&0&0\\0&1&0&0\end{pmatrix},
\qquad
\gamma_1=\begin{pmatrix}0&0&0&1\\0&0&1&0\\0&-1&0&0\\-1&0&0&0\end{pmatrix},
\qquad
\gamma_2=\begin{pmatrix}0&0&0&-i\\0&0&i&0\\0&i&0&0\\-i&0&0&0\end{pmatrix},
$$

$$
\gamma_3=\begin{pmatrix}0&0&1&0\\0&0&0&-1\\-1&0&0&0\\0&1&0&0\end{pmatrix},
\qquad
\gamma_5=\begin{pmatrix}-1&0&0&0\\0&-1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix}.
$$

Every entry is $0$ or $\pm1$ except the four $\pm i$ of $\gamma_2$, and the two off-diagonal blocks of each array are the only nonzero ones: $\gamma_0$ and $\gamma_{\imath}$ are of the form $\begin{pmatrix}0&A\\B&0\end{pmatrix}$, which is at once the reason the equation splits into two lines and the reason each line is a $2\times2$ equation. The Dirac (standard) basis, in which $\gamma_0$ is diagonal, is a change of spinor basis and leaves every statement below untouched; it is displayed against this one in *Worked Examples of the Mainstream Dirac Equation*.

**The two Weyl equations.** Substituting the arrays and collecting the two blocks gives

$$
i(\partial_t+\vec\sigma\cdot\nabla)\,\chi=m\,\xi,
\qquad
i(\partial_t-\vec\sigma\cdot\nabla)\,\xi=m\,\chi .
$$

the two lines that replace the single gamma equation. Their operators are the **Weyl operators**

$$
D_+:=i(\partial_t+\vec\sigma\cdot\nabla),
\qquad
D_-:=i(\partial_t-\vec\sigma\cdot\nabla).
$$

Each is first order and each squares to the wave operator, $D_+D_-=\partial_t^2-\nabla^2=\Box$, so the two lines together imply the Klein–Gordon equation for either block.

**The multiplication that produces them, in full.** With $\vec\sigma\cdot\nabla=\sum_{\imath}\sigma_{\imath}\partial_{\imath}$,

$$
\gamma_{\mu}\partial_\mu
=\begin{pmatrix}0&I_2\\I_2&0\end{pmatrix}\partial_t
+\begin{pmatrix}0&\vec\sigma\cdot\nabla\\-\vec\sigma\cdot\nabla&0\end{pmatrix}
=\begin{pmatrix}0&\partial_t+\vec\sigma\cdot\nabla\\ \partial_t-\vec\sigma\cdot\nabla&0\end{pmatrix},
$$

so that $(i\gamma_{\mu}\partial_\mu-m)\psi=0$ acting on $\psi=(\xi,\chi)$ is the two lines

$$
i\bigl(\partial_t+\vec\sigma\cdot\nabla\bigr)\chi-m\,\xi=0,
\qquad
i\bigl(\partial_t-\vec\sigma\cdot\nabla\bigr)\xi-m\,\chi=0,
$$

the first multiplying the *lower* block and the second the upper. Nothing beyond the block structure of the arrays is used: the upper-left and lower-right blocks of every gamma vanish, which is why the two lines close on $\chi$ and $\xi$ respectively, and the mass is the only term outside the operator. This is the content the gamma equation carries in the chiral basis: two one-sided equations, each on a two-component spinor, tied by the mass.

**What the mass does.** At $m=0$ the two lines decouple, and $\xi$ and $\chi$ propagate independently — the two Weyl fermions. At $m\neq0$ each line feeds the other: $D_+\chi$ is a multiple of $\xi$ and $D_-\xi$ a multiple of $\chi$, so the mass is the sole term that pairs the two blocks. Every fact below is a translation of this one.

**The mass shell.** On a plane wave with momentum element $\tilde P_{\Phi}=iE e_t+\vec p_\Phi$ the derivatives give $\partial_t\to-iE$ and $\nabla\to i\vec p$, so the Weyl symbols are $D_+\to E-\vec p\cdot\vec\sigma$ and $D_-\to E+\vec p\cdot\vec\sigma$. The two lines are consistent only when the product of the symbols is $m^2$, that is $E^2-\vec p^{\,2}=m^2$: the mass shell is the compatibility condition of the two Weyl equations, and it is the same condition the gamma equation gives.

## Two Splits of the Four Components

The column $\psi$ has four complex entries. The algebra supplies two different ways to cut four into two and two, and the whole difficulty of the transition is that the gamma equation uses one and the free equation is built on the other.

### The Algebra and the Column

**The algebra.** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ has the basis $e_t,\vec e_x,\vec e_y,\vec e_z$ over $\mathbb C$, with $e_t$ the identity, $\vec e_{\imath}^{\,2}=-e_t$, $\vec e_x\vec e_y=\vec e_z$ cyclic, and $i$ central with $i^2=-1$. An element is $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ with four complex coefficients. The conjugation $\natural$ fixes $e_t$, negates the three $\vec e_{\imath}$, and is a $\mathbb C$-linear anti-automorphism of square one; the coefficient bar conjugates the four complex numbers and leaves the units. The two are different maps and neither is the other (*Algebra and Element Conventions*, §*The Conjugations*).

**The count.** An element of $\mathbb B$ carries four complex numbers, and the column of the matrix formulation carries four complex numbers. The counts agree; the objects do not. There the four numbers are entries of a column that a matrix multiplies from outside; here they are the coefficients of one element that the algebra multiplies from within. The identification of the column with the element is a *display*: it names a basis of $\mathbb B$ and reads the four entries as the four coefficients.

**The two regular matrices.** Multiplication by an element is a linear map of $\mathbb B$ to itself. Write

$$
L_{\tilde Q}\tilde X=\tilde Q\tilde X,
\qquad
R_{\tilde Q}\tilde X=\tilde X\tilde Q,
$$

for left and right multiplication. In the four-dimensional coefficient basis each is a $4\times4$ complex matrix, and the pair $(L,R)$ is a faithful representation of the algebra on its own carrier. Every operator of the transition lives in the algebra they generate, which is $M_4(\mathbb C)$ (*Matrix Representations Conventions*, §*The Two Regular Representations*).

### The Value Split

**The test.** One multiplication fixes a *value* for every element:

$$
\tilde X\vec e_z=-i\tilde X\ \Longrightarrow\ \tilde X\text{ has value }L,
\qquad
\tilde X\vec e_z=+i\tilde X\ \Longrightarrow\ \tilde X\text{ has value }R .
$$

The test is made with the frame's third direction $\vec e_z$ and returns one of two letters. An element that is neither satisfies the equation with a general right multiplier and is the sum of one part of each; the two values are of two complex dimensions each, and the field is their sum. Nothing is chosen to make the test: the frame supplies $\vec e_z$ and the element supplies the letter.

**The two ideals.** The value $L$ is the minimal left ideal $S_+=\mathbb B\tilde\Pi_{\mathrm{id},++}$ and the value $R$ is $S_-=\mathbb B\tilde\Pi_{\mathrm{id},--}$, with $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z)$ the two idempotents of the frame. Each is closed under left multiplication by an arbitrary element, which is what a carrier of a left-multiplying operator must be (*The Spin-Half Spaces*). So the value split *is* the ideal split: the two values are the two minimal left ideals, and the whole algebra is their direct sum.

**The arithmetic of the value.** Three rules follow from the test and are the whole calculus the equation needs. A product takes the value of its right factor, $(\tilde X\tilde Y)\vec e_z=\tilde X(\tilde Y\vec e_z)$. Left multiplication keeps the value, because it acts before the test. Right multiplication keeps the value for $e_t$ and $\vec e_z$, reverses it for $\vec e_x$ and $\vec e_y$, and returns no value for a general element. Each is one line of multiplication of units (*The Free Dirac Equation in Biquaternionic Form*, §*The Value Is a Rule*).

**What this says about left multipliers.** The gradient multiplies on the left, so it keeps the value: no left multiplication carries $L$ into $R$. This is the single most consequential fact of the transition. The gamma operator of the mainstream equation does carry $L$ into $R$ — that is what a Dirac mass does — and the free equation's gradient does not. The passage between the two is exactly the passage between the split the gamma equation uses and the split the gradient respects, and it is why the free pair cannot be a substitution on the same field.

## The Gammas as Basis Operators

### The Dictionary

The corpus's dictionary sends each gamma to a basis operator, a product $L_aR_b$ of one left and one right multiplication by a unit. In the axis-free spelling (*Matrix Representations Conventions*, §*The Rule on Pauli and Gamma Matrices*) it is

$$
\gamma_0=iL_{e_t}R_{\vec e_x}=iR_{\vec e_x},
\qquad
\gamma_{\imath}=iL_{\vec e_{\imath}}R_{\vec e_y},
\qquad
\gamma_5=-iR_{\vec e_z}.
$$

Three points fix it, and each is forced. The time gamma must square to $+I$, and $iR_{\vec e_x}$ does, because $R_{\vec e_x}^{\,2}=R_{\vec e_x^{\,2}}=R_{-e_t}=-I$ and $i^2=-1$ give $+I$. The spatial gammas must square to $-I$, and each $iL_{\vec e_{\imath}}R_{\vec e_y}$ does, because the two unit-squares contribute $(-e_t)(-e_t)=+e_t$ and the $i^2$ contributes $-1$. The fifth must be the chirality, and $-iR_{\vec e_z}$ acts as $-1$ on value $L$ and $+1$ on value $R$, which is the grading.

**The dictionary, printed.** Computed from the products of units, the Peirce array of $\gamma_0$ is the $\gamma_0$ display of §*The Chiral Basis*, that of $\gamma_1$ is its $\gamma_1$, and so on through $\gamma_5$: the five arrays are equal entry by entry, with residual zero on all five (§*Checks*). So the sentence that follows is an equality of computed objects and not an analogy; and one product is worth recording because it recurs in every Lorentz transformation of the column,

$$
\gamma_0\gamma_3=\bigl(iR_{\vec e_x}\bigr)\bigl(iL_{\vec e_z}R_{\vec e_y}\bigr)
=-L_{\vec e_z}R_{\vec e_y\vec e_x}=+L_{\vec e_z}R_{\vec e_z},
$$

using $R_aR_b=R_{ba}$ and $\vec e_y\vec e_x=-\vec e_z$. It is the two-sided multiplication $\tilde X\mapsto\vec e_z\tilde X\vec e_z$, a pure tensor with one left and one right factor, and its array is $\mathrm{diag}(-\sigma_3,\sigma_3)$.

Under the dictionary the four-component column is the coefficient column of the element in the Peirce display, and the arrays the textbooks print — $\gamma_0=\sigma_1\otimes I_2$, $\gamma_{\imath}=i\sigma_2\otimes\sigma_{\imath}$, $\gamma_5=-\sigma_3\otimes I_2$ — are the Peirce arrays of these five operators. The axis-free arrays are the conjugates of the Peirce arrays by the change of frame $C_{\Pi}$; the five operators are one set and the two families of arrays are one display each, and a statement about an array is a statement about a display (*Matrix Representations Conventions*, §*The Bridge to the $4\times4$ Displays*).

### The Anticommutators, Computed

The anticommutation is not imposed; it is a product of units. Take the two facts $\vec e_{\imath}^{\,2}=-e_t$, $\vec e_x\vec e_y=\vec e_z$ and the commutation of a left multiplier with a right multiplier.

*The square of the time gamma.* $\gamma_0^2=i^2R_{\vec e_x}^{\,2}=(-1)(-e_t)=+e_t=I$.

*The square of a spatial gamma.* $\gamma_{\imath}^2=i^2L_{\vec e_{\imath}^{\,2}}R_{\vec e_y^{\,2}}=(-1)(-e_t)(-e_t)=-e_t=-I$.

*A mixed anticommutator.* $\gamma_0\gamma_1=i^2L_{\vec e_x}R_{\vec e_x}R_{\vec e_y}=-L_{\vec e_x}R_{\vec e_y\vec e_x}=+L_{\vec e_x}R_{\vec e_z}$ and $\gamma_1\gamma_0=i^2L_{\vec e_x}R_{\vec e_y}R_{\vec e_x}=-L_{\vec e_x}R_{\vec e_x\vec e_y}=-L_{\vec e_x}R_{\vec e_z}$, opposite and equal in magnitude, so the sum vanishes; the same computation with the cyclic order gives the three spatial pairs. The fifth anticommutes with all four, because $R_{\vec e_z}$ anticommutes with $R_{\vec e_x}$ and with $R_{\vec e_y}$ once the left factor $L_{\vec e_{\imath}}$ is carried along, and $\gamma_5^2=(-i)^2R_{\vec e_z}^{\,2}=(-1)(-e_t)=+I$.

**The exact statement.** On the sixteen basis operators of $M_4(\mathbb C)$ the five satisfy

$$
\{\gamma_\mu,\gamma_\nu\}=2\varepsilon_\mu\,\delta_{\mu\nu}I_4,
\qquad
\varepsilon=(1,-1,-1,-1),
\qquad
\{\gamma_\mu,\gamma_5\}=0,
\qquad
\gamma_5^2=I_4,
$$

which is the Clifford relation in the corpus's orientation, and it holds to zero residual on the basis operators (§*Checks*). The Clifford algebra of the mainstream equation is thus the algebra of the two-sided operators: the five gammas are a frame of $\mathrm{Cl}_{1,3}(\mathbb C)\cong M_4(\mathbb C)$, and the sixteen products $L_{e_{\imath}}R_{e_{\jmath}}$ span the whole operator algebra.

**One operator, two sides.** A single gamma is a product of one left and one right multiplication — a pure tensor. The momentum contraction below is a *sum* of such products, and a sum of pure tensors is a general element of the operator algebra, not a pure one. This is the technical reason the gamma operator and the gradient are different objects: the gradient is a single left multiplication (a pure tensor on the left), and the gamma operator is not.

## The Momentum Contraction

### From $\not p$ to $\mathcal D$

A plane wave with momentum element $\tilde P_{\Phi}=iE e_t+\vec p_\Phi$ has $\partial_\mu\to-ip_\mu$, so the gamma operator becomes the matrix $\not p=\gamma_0E-\sum_{\imath}p_{\imath}\gamma_{\imath}$. Substituting the dictionary gives the operator

$$
\mathcal D(p):=E\gamma_0-\sum_{\imath}p_{\imath}\gamma_{\imath}
=iE\,R_{\vec e_x}-i\sum_{\imath}p_{\imath}\,L_{\vec e_{\imath}}R_{\vec e_y},
$$

a two-sided operator on $\mathbb B$, written with two right multiplications and three left ones and with no object other than the element, the units, and the numbers $E$ and $p_{\imath}$. It is the exact image of $\not p$ under the dictionary; nothing is chosen beyond the dictionary itself.

**The operator, printed.** Read in the Peirce display, its array is the block matrix

$$
\mathcal D\;\widehat{=}\;
\begin{pmatrix}0&E-\vec p\cdot\vec\sigma\\ E+\vec p\cdot\vec\sigma&0\end{pmatrix}
$$

which at $E=2$, $\vec p=(1.2,\,0.5,\,0.8)$ is

$$
\begin{pmatrix}
0&0&1.2&-1.2+0.5i\\
0&0&-1.2-0.5i&2.8\\
2.8&1.2-0.5i&0&0\\
1.2+0.5i&1.2&0&0
\end{pmatrix},
$$

and this is $E\gamma_0-\sum_{\imath} p_{\imath}\gamma_{\imath}$ entry by entry, with residual zero (§*Checks*). The array makes two things visible at once. The two nonzero blocks are $E\mp\vec p\cdot\vec\sigma$, which are, up to the $-2\pi$ of the gradient's own normalisation, the two Weyl symbols of §*The Weyl Factorisation*: the equality that section proves is already readable here. And the array is block-*off*-diagonal, which is the value-exchanging property computed in the next subsection: a left multiplication, in this same display, is block-*diagonal*, because a left multiplier keeps each value: the array of $L_a$ for a general $a$ has two $2\times2$ diagonal blocks and zeros in the other two, whereas the array of $R_a$ has all four blocks nonzero, which is the display's form of the statement that a general right multiplication has no definite value. The off-diagonal shape is the display of the exchange, and it is not what makes the value pair exist: what makes it exist is that $iR_{\vec e_z}$ is an involution, a statement about one multiplication by one unit and about no array.

### The Square and the Value

**It squares to the mass shell.** Every term of $\mathcal D$ is a product of an even number of units with the two explicit $i$'s, and left multipliers commute with right ones, so

$$
\mathcal D^2=\Bigl(iE R_{\vec e_x}\Bigr)^2+\Bigl(i\sum_{\imath}p_{\imath}L_{\vec e_{\imath}}R_{\vec e_y}\Bigr)^2
=-E^2R_{-e_t}-\sum_{\imath}p_{\imath}^{\,2}L_{\vec e_{\imath}^{\,2}}R_{-e_t}
=E^2-\vec p^{\,2},
$$

the cross terms cancelling because $R_{\vec e_x}R_{\vec e_y}=-R_{\vec e_y}R_{\vec e_x}$. So $\mathcal D^2=p^2=E^2-\vec p^{\,2}$, and $(\mathcal D-m)(\mathcal D+m)=p^2-m^2$: the value pair below is consistent exactly on the mass shell.

**It exchanges the values.** The time term carries $R_{\vec e_x}$, which reverses the value; the spatial terms carry $L_{\vec e_{\imath}}R_{\vec e_y}$, and the left factor keeps the value while $R_{\vec e_y}$ reverses it; the exchange survives. Hence $\mathcal D$ maps the value-$R$ part to the value-$L$ part and the value-$L$ part to the value-$R$ part. The mass, multiplied from the left, is central and keeps the value. So

$$
\mathcal D\tilde\Xi_R=\nu_m\tilde\Xi_L,
\qquad
\mathcal D\tilde\Xi_L=\nu_m\tilde\Xi_R,
$$

which is the gamma equation $(\not p-m)\psi=0$ read on the two values. Here $\nu_m=m$ is the mass wave number of the corpus, the reciprocal of the Compton wavelength; the mainstream $m$ and the corpus's $\nu_m$ are one number in two units.

**The solution count.** For one on-shell momentum the kernel of $\mathcal D-\nu_mI_4$ is two complex dimensional, the two spin states of a particle of that momentum; the two signs of the energy double it to four over the whole field, which is the four components of the column. This is the Dirac solution space, and the value pair carries exactly it.

## The Weyl Factorisation

The free equation is not the value pair. It is the value pair's second-order shadow written in first order, and the operator that does the writing is the gradient.

### The Gradient and Its Symbol

**The gradient.** The Dirac operator of the algebra is

$$
\tilde\nabla_\Phi=e_t\frac{\partial}{\partial R_t}+\vec e_x\frac{\partial}{\partial R_x}+\vec e_y\frac{\partial}{\partial R_y}+\vec e_z\frac{\partial}{\partial R_z},
$$

a single left multiplication by a *symbol* once a plane wave is inserted. It is first order, and its product with its conjugate is the scalar wave operator, $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\Box_\Phi$.

**The symbol on a plane wave.** Write a plane wave of four-momentum as $\tilde\Xi=\tilde w\exp\!\bigl(i\,\mathrm{Sc}(2\pi\tilde{\mathcal P}\tilde Q^{\natural})\bigr)$, with $\mathrm{Sc}$ the scalar part, $\tilde{\mathcal P}=iEe_t+\sum_{\imath}p_{\imath}\vec e_{\imath}$ the four-momentum element, $\tilde Q$ the position element and $Q_t=i q'_t$ the corpus's time coordinate (*Operator and Calculus Conventions*, §*The Two First-Order Equations and Their Symbol*; *Algebra and Element Conventions*, §*The Elements and their Coefficients*). The gradient multiplies such a wave by the fixed element

$$
\tilde\upsilon_\Phi:=-2\pi E\,e_t+2\pi i\sum_{\imath}p_{\imath}\vec e_{\imath}=-2\pi\bigl(E\,e_t-i\vec p\bigr),
\qquad
\tilde\upsilon_\Phi^{\natural}=-2\pi\bigl(E\,e_t+i\vec p\bigr),
$$

so that $\tilde\nabla_\Phi\tilde\Xi=\tilde\upsilon_\Phi\tilde\Xi$ and $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi=\tilde\upsilon_\Phi^{\natural}\tilde\Xi$ on the wave. The conjugate is the same element with the three spatial units negated, $\natural(\tilde\upsilon_\Phi)=\tilde\upsilon_\Phi^{\natural}$, which is the statement that the two gradients differ only in the sign of the momentum.

**It squares to the wave operator.** $\tilde\upsilon_\Phi\tilde\upsilon_\Phi^{\natural}=4\pi^2\bigl(E^2-\vec p^{\,2}\bigr)=4\pi^2p^2$, since $i\vec p$ and $-i\vec p$ multiply to $\vec p^{\,2}$ and the cross terms cancel. This is the Fourier image of $\Box_\Phi=4\pi^2p^2$.

### The Two Weyl Operators Are the Two Halves of the Gradient

Here the chiral basis and the algebra meet. Restrict the algebra to one minimal left ideal; on an ideal, left multiplication by $\tilde\upsilon_\Phi$ is a $2\times2$ complex matrix, the image $\mathsf M_2(\tilde\upsilon_\Phi)$ under the isomorphism $\mathsf M_2:\mathbb B\to M_2(\mathbb C)$ with $\mathsf M_2(e_t)=I_2$ and $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$. A one-line computation gives

$$
\mathsf M_2(\tilde\upsilon_\Phi)=-2\pi\bigl(E\,I_2-\vec p\cdot\vec\sigma\bigr),
\qquad
\mathsf M_2(\tilde\upsilon_\Phi^{\natural})=-2\pi\bigl(E\,I_2+\vec p\cdot\vec\sigma\bigr),
$$

and these are, up to the overall $-2\pi$, the two Weyl symbols of §*The Mainstream Equation*: $\mathsf M_2(\tilde\upsilon_\Phi)$ is $-2\pi D_+$ and $\mathsf M_2(\tilde\upsilon_\Phi^{\natural})$ is $-2\pi D_-$. Each is checked to $1.8\times10^{-15}$ (§*Checks*).

**The statement, stated exactly.** Restricted to a minimal left ideal, left multiplication by $\tilde\upsilon_\Phi$ is $-2\pi D_+$ and left multiplication by its conjugate is $-2\pi D_-$. The gradient does not merely resemble the Weyl operator; on an ideal it *is* it, and that is the exact point of contact between the gamma equation and the free equation. It needs the module to be an ideal, because only there does left multiplication collapse to a $2\times2$ matrix.

**What is identified is the coefficient space, not the value.** Here the precision matters, and a careless sentence is easy to write. Three statements are true and a fourth is false.

- *True.* Let $S=\mathbb B\tilde Q_{\mathrm{id}}$ be any minimal left ideal. Fixing a basis of $S$ over $\mathbb C$ identifies $S$ with $\mathbb C^2$, and under that identification $\tilde\upsilon_\Phi\tilde\Xi$ reads as $\mathsf M_2(\tilde\upsilon_\Phi)\,\xi$ for $\Xi\in S$ with coefficient column $\xi$.
- *True.* The matrix is the same on **every** ideal. Left multiplication acts on $S_+$ and on $S_-$ by the same $2\times2$ matrices, because both ideals are isomorphic to the one simple module and the action is the algebra product. So one identity, $\mathsf M_2(\tilde\upsilon_\Phi)=-2\pi D_+$, covers both Weyl blocks.
- *True.* The two Weyl symbols $D_+$ and $D_-$ are therefore the two components of *one* left multiplication, one for the gradient and one for its conjugate, separated by the sign of the momentum and not by the value.
- *False.* That $\xi$ and $\chi$ are respectively $\tilde\Xi_L$ and $\tilde\Xi_R$ in the sense of the value. In the gamma column $\xi$ and $\chi$ are the two blocks $\psi_L,\psi_R$, and they sit in **opposite** ideals: the upper block is of value $L$ and the lower of value $R$ (§*The Chiral Basis*). The free pair cannot reproduce that, because $\tilde\nabla_\Phi$ and $(\tilde\nabla_\Phi)^{\natural}$ are left multiplications and keep the value; on a nonzero solution $\tilde\Xi_R$ and $\tilde\Xi_L$ lie in the **same** ideal (row two of the table in §*The Solution Count*).

**The correct statement of the transition.** What passes from the gamma equation to the free pair is a **solution-space isomorphism on one ideal**: the two-component coefficient space $\mathbb C^2$ of a single minimal left ideal, with the two Weyl operators acting on it as $D_+$ and $D_-$. It is not a term-by-term identification of the two chiral blocks with the two algebraic values. The gamma equation reads the column's two blocks as two values; the free pair reads one value as two components. Both are two-dimensional, and the isomorphism is between those two-dimensional spaces, not between the labels.

**The two lines.** With the coefficient space of one ideal named twice — $\tilde\Xi_R$ and $\tilde\Xi_L$ are two elements of the same $S$, distinguished by the two lines of the pair and not by a value — the two Weyl equations become

$$
\tilde\upsilon_\Phi\tilde\Xi_R=-2\pi\nu_m\tilde\Xi_L,
\qquad
\tilde\upsilon_\Phi^{\natural}\tilde\Xi_L=-2\pi\nu_m\tilde\Xi_R ,
$$

and the corpus writes the same pair with both coefficients positive,

$$
\boxed{\;
\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L,
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R \;}
$$

### Sign and Normalisation Convention

The passage from the unboxed pair to the boxed one looks like a division by $-2\pi$ and is not. It is two steps, and neither is a division.

**The $2\pi$ is not divided out, it is kept.** The gradient already carries its own normalisation: $\tilde\upsilon_\Phi=-2\pi(Ee_t-i\vec p)$, with the $2\pi$ coming from the $2\pi$ in the plane wave's exponent. The Weyl operator is the gradient divided by $-2\pi$, $D_+=\mathsf M_2(\tilde\upsilon_\Phi)/(-2\pi)$, and the mass relation $D_+\chi=m\xi$ then reads on the algebra as $\tilde\upsilon_\Phi\tilde\Xi_R=-2\pi m\tilde\Xi_L$. The free pair is written with the *unnormalised* gradient, so the coefficient is $2\pi\nu_m$ and not $\nu_m$. The $2\pi$ is the choice to keep the gradient as it stands; the value pair of §*The Momentum Contraction* uses $\nu_m$ because its operator $\mathcal D$ is a momentum contraction with no $2\pi$ in it. One number, $\nu_m=m$, and two normalisations of the operator that carries it.

**The sign is a convention and it is the phase of the plane wave.** With the phase $e^{-i(Et-\vec p\cdot\vec x)}$ the symbols are $\tilde\upsilon_\Phi=-2\pi(Ee_t-i\vec p)$ and the derived coefficient is $-2\pi\nu_m$. The corpus's pair carries $+2\pi\nu_m$. The difference is the sign of the symbol, that is the choice of which branch of the exponential carries the *positive* frequency:

$$
\tilde\upsilon_\Phi\tilde\Xi_R=-2\pi\nu_m\tilde\Xi_L
\quad\Longleftrightarrow\quad
(-\tilde\upsilon_\Phi)\tilde\Xi_R=+2\pi\nu_m\tilde\Xi_L ,
$$

and $-\tilde\upsilon_\Phi=-2\pi(-Ee_t+i\vec p)$ is the symbol of the conjugate wave, of momentum $(-E,-\vec p)$, which is the same mass shell. Equivalently the corpus's gradient is the negative of the one this phase convention produces, or the corpus writes $\nu_m\to-\nu_m$; the three descriptions are one convention.

**What the convention does not touch.** Both lines carry the *same* sign, in either convention, and that is the invariant statement. A convention that gave the two lines opposite signs would flip the relative sign and would change the mass shell from $E^2-\vec p^{\,2}=\nu_m^2$ to $E^2-\vec p^{\,2}=-\nu_m^2$, which is not a convention. Everything in §*The Solution Count* and §*Checks* is independent of the overall sign, because it is a statement about kernels and $\mathcal D^2$.

**Why the article does not fix one.** The two formulations are used in different places: the value pair with $\mathcal D$ and $\nu_m$ in §*The Momentum Contraction*, the free pair with $\tilde\nabla_\Phi$ and $2\pi\nu_m$ in the corpus. The passage between them is what the article is about, so it is stated once, at the sign, and every later display is read with it.

### The Factorisation

**Each part obeys the Klein–Gordon equation.** Apply $(\tilde\nabla_\Phi)^{\natural}$ to the first line and substitute the second:

$$
(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\tilde\Xi_R=\Box_\Phi\tilde\Xi_R=2\pi\nu_m\,(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=4\pi^2\nu_m^2\tilde\Xi_R,
$$

so $(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi_R=0$, and the same for $\tilde\Xi_L$. The pair is the first-order factorisation of this second-order equation: the first line *defines* $\tilde\Xi_L$ as the gradient of $\tilde\Xi_R$, and the second line is the Klein–Gordon equation rewritten for $\tilde\Xi_L$. There is no independent dynamics in the second line; it is the consistency condition of the first.

**What the factorisation is.** The free equation is the biquaternion form of the identity $(\Box_\Phi-4\pi^2\nu_m^2)=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi-4\pi^2\nu_m^2$, split into two first-order pieces. The gamma equation is not a factorisation: it is the first-order equation $(\not p-m)\psi=0$ whose square is the Klein–Gordon equation. The two are related as the first-order Dirac operator and the graded sum of two Weyl operators; the free pair keeps the first-order structure of the Weyl system but writes it with the single algebra operator $\tilde\nabla_\Phi$, and the price is the one counted next.

## The Transition, Step by Step

The recipe, from the gamma equation to the free pair, one operation per step. Each step is a display with nothing hidden.

**Step 1 — Fix the metric and the Clifford relation.** $\eta=(+,-,-,-)$ and $\{\gamma_{\mu},\gamma_{\nu}\}=2(\eta^{-1})_{\mu\nu}I_4$. Nothing is chosen yet; this is the definition.

**Step 2 — Write the gamma equation.** $(i\gamma_{\mu}\partial_\mu-m)\psi=0$, a column of four complex numbers.

**Step 3 — Go to the chiral basis.** $\gamma_0=\sigma_1\otimes I_2$, $\gamma_{\imath}=i\sigma_2\otimes\sigma_{\imath}$, $\gamma_5=-\sigma_3\otimes I_2$, and split $\psi=(\xi,\chi)$.

**Step 4 — Read the two Weyl equations.** $D_+\chi=m\xi$, $D_-\xi=m\chi$ with $D_\pm=i(\partial_t\pm\vec\sigma\cdot\nabla)$. This is the Dirac equation's content in the basis the algebra will match.

**Step 5 — Identify the column with the coefficient column of an element.** The four entries of $\psi$ are the four coefficients of $\tilde\Xi\in\mathbb B$ in a display. The display is a choice of basis and nothing more; the Peirce display is the one whose arrays are the chiral arrays.

**Step 6 — Write the dictionary.** $\gamma_0=iR_{\vec e_x}$, $\gamma_{\imath}=iL_{\vec e_{\imath}}R_{\vec e_y}$, $\gamma_5=-iR_{\vec e_z}$.

**Step 7 — Check the Clifford relation on the basis operators.** $\{\gamma_\mu,\gamma_\nu\}=2\varepsilon_\mu\delta_{\mu\nu}I_4$, $\{\gamma_\mu,\gamma_5\}=0$, $\gamma_{52}=I_4$. This confirms the dictionary is a representation and not a guess.

**Step 8 — Contract with momentum.** $\not p\mapsto\mathcal D=E\gamma_0-\sum p_{\imath}\gamma_{\imath}=iER_{\vec e_x}-i\sum p_{\imath}L_{\vec e_{\imath}}R_{\vec e_y}$.

**Step 9 — Check the square and the value.** $\mathcal D^2=E^2-\vec p^{\,2}$, and $\mathcal D$ reverses the value while the mass keeps it. This yields the value pair $\mathcal D\tilde\Xi_R=\nu_m\tilde\Xi_L$, $\mathcal D\tilde\Xi_L=\nu_m\tilde\Xi_R$.

**Step 10 — Replace momentum by the derivative.** $p_\mu\mapsto -i\partial_\mu$ restores the differential operator $i\gamma_{\mu}\partial_\mu$, whose chiral blocks are the two Weyl operators.

**Step 11 — Recognise the Weyl blocks as left multiplications.** On a minimal left ideal, $\mathsf M_2(\tilde\upsilon_\Phi)=-2\pi D_+$ and $\mathsf M_2(\tilde\upsilon_\Phi^{\natural})=-2\pi D_-$: the two Weyl operators are the gradient and its conjugate, on the *same* ideal and not one on each value. What passes is the two-component coefficient space.

**Step 12 — Keep the gradient's normalisation and fix the sign.** The gradient multiplies a plane wave by $\tilde\upsilon_\Phi=-2\pi(Ee_t-i\vec p)$. The free pair keeps that $-2\pi$ rather than dividing it out, so the mass coefficient is $2\pi\nu_m$; the phase convention $e^{+i(Et-\vec p\cdot\vec x)}$, equivalently $-\tilde\upsilon_\Phi$, makes both coefficients positive. Neither step divides anything, and the relative sign of the two lines is fixed by the mass shell.

**Step 13 — Write the free pair.** $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$.

**Step 14 — Verify the factorisation.** $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\Box_\Phi=4\pi^2p^2$ and each part obeys $(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi=0$.

**Step 15 — Count the solutions on the carrier's closure.** On one minimal left ideal the free pair has the gamma equation's two solutions per on-shell momentum; on the whole algebra it has four. §*The Solution Count* states the three readings and the count each returns.

The chain is exact at every step. Steps 1–9 are the gamma equation and its value form; steps 10–14 are the factorisation; step 15 is the carrier condition that makes the factorised form *the same equation* and not a larger one.

## The Solution Count

The free pair carries a field of four complex numbers, as the column does, but the two do not always describe the same solution space. The difference is the carrier, and the count separates three readings. For one on-shell four-momentum the numbers are:

| reading of the free pair | carrier of $\tilde\Xi_R,\tilde\Xi_L$ | kernel |
|---|---|---|
| both parts taken as the two *values* | $\tilde\Xi_R$ of value $R$, $\tilde\Xi_L$ of value $L$ | $0$ |
| $\tilde\Xi_R$ in one minimal left ideal, $\tilde\Xi_L$ its gradient | one value, two complex | $2$ |
| both parts general elements of $\mathbb B$ | whole algebra, four complex | $4$ |
| the gamma equation (value pair of §*The Momentum Contraction*) | one element, two values | $2$ |

The first row is the free article's own warning: a pair whose two lines equated a value-$L$ part with a value-$R$ part has only the zero solution, because the gradient keeps the value and the mass is central. The second row is the Dirac reading: the field is a Weyl spinor and its gradient, of two complex numbers each, and the kernel is the two spin states. The third row is the Klein–Gordon reading: a general element has four complex coefficients, and the pair, being the factorisation of $\Box-4\pi^2\nu_m^2$, does not constrain them beyond the mass shell, so the kernel is four. The fourth row is the gamma equation, with kernel two.

**The consequence.** The free pair reproduces the gamma equation's solution space on the closure of the *spinor carrier* — one minimal left ideal, the second row — where both kernels are two. On the whole algebra it is the Klein–Gordon equation and has twice the solutions. So the transition from the gamma equation to the free pair is exact as a statement about operators and symbols (§§*The Gammas as Basis Operators*–*The Weyl Factorisation*), and it matches the gamma equation's solution count only when the carrier is restricted to the ideal. The free article states the carrier once, in its Introduction, and the restriction is that statement; a reader who forgets it will read the free pair as a larger equation than Dirac's, and the count of the third row is what he will get.

**Why the counting is the point.** The gamma equation's operator $\mathcal D$ is a sum of a time term and a spatial term, and both reverse the value; the free equation's operator $\tilde\nabla_\Phi$ is a single left multiplication and keeps it. On the ideal the value is not available as a degree of freedom — the ideal is one value — so the gradient's inability to cross it costs nothing, and the two descriptions agree. On the whole algebra the value is a degree of freedom, the gradient cannot reach it, and the free pair loses the constraint that the gamma equation supplies. The carrier is not a technicality; it is the object that makes the two equations the same.

## What the Transition Does and Does Not Prove

**It proves an exact operator identity.** The five gammas are the five basis operators of the dictionary, and the Clifford relation is a product of units, computed and not imposed. This part carries no choice beyond the metric and the frame, and it holds to machine precision.

**It proves an exact symbol identity.** On a minimal left ideal the gradient and its conjugate are the two Weyl operators, and the symbols match to $1.8\times10^{-15}$. The free pair is the Weyl system written with the algebra's Dirac operator.

**It proves a conditional equivalence of solution spaces.** The free pair equals the gamma equation on the spinor carrier and doubles it on the whole algebra. The condition is the carrier of *The Spin-Half Spaces*, and the count of §*The Solution Count* is the exact statement.

**It does not prove that the two equations are the same on an unrestricted element.** They are not: on the whole algebra the free pair is the Klein–Gordon equation. Anyone who writes the pair on a general element and calls it the Dirac equation is using the third row of the table, not the second, and the difference is a factor of two in the solution space.

**It does not value the mass, add a prediction, or change the physics.** The mass is one number, $\nu_m=m$, carried as $\nu_m$ by the value pair and as $2\pi\nu_m$ by the free pair, the $2\pi$ coming from the gradient's own normalisation (§*Sign and Normalisation Convention*); the free pair is an equivalent rewriting on its carrier, in keeping with the status of every equivalent rewriting in the series.

**It does not identify the equation with Kravchenko's or Daviau's.** Those two-sided equations carry a fixed right multiplier and a conjugate-linear mass; they are placed against the chiral pair in *The Daviau Map and the Space Clifford Formulation of the Dirac Equation*, and the free pair is the chiral pair in its factorised form, not a third two-sided equation.

**It does not depend on a basis.** Every operator above is a product of left and right multiplications by units, and every claim about the two values is a claim about $R_{\vec e_z}$ and its two eigenvalues. The arrays are displays of those operators in the Peirce display; a reader who changes the display changes the arrays and no statement, which is why the value pair, the square and the exchange are stated as products of multiplications and only then printed.

**It does not promote the gamma display.** The gammas appear here because the subject is the passage from them. In the physics articles the operators are written and the arrays are not, and the reason is the reason of *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*: an array is a display of a frame, and the equation distinguishes no frame beyond the one that supplies $\vec e_z$.

## Checks

Every algebraic statement above was recomputed on the coefficient basis over $\mathbb C$, with the units represented in $M_2(\mathbb C)$ and left and right multiplication built as $4\times4$ matrices. Two tables: the first lists residuals, the Euclidean maxima over the sample; the second lists kernel dimensions, which are integers and not residuals.

**Residuals.**

| statement | sample | residual |
|---|---|---|
| $\{\gamma_\mu,\gamma_\nu\}=2\varepsilon_\mu\delta_{\mu\nu}I_4$ | all $10$ pairs | $0$ |
| $\{\gamma_\mu,\gamma_5\}=0$, $\gamma_{52}=I_4$ | $4$ pairs and the square | $0$ |
| $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$, $\mathsf M_2(e_t)=I_2$ | the units | $0$ |
| $\mathcal D^2=p^2$ | $100$ random momenta | $1.8\times10^{-15}$ |
| $\{$time term, space term$\}=0$ in $\mathcal D$ | $100$ random momenta | $0$ |
| $\mathcal D$ reverses the value | $100$ random elements | exact |
| $\tilde\upsilon_\Phi\tilde\upsilon_\Phi^{\natural}=4\pi^2p^2$ | $100$ random momenta | $5.7\times10^{-14}$ |
| $\mathsf M_2(\tilde\upsilon_\Phi)=-2\pi(E-\vec p\cdot\vec\sigma)$ | $E=1.7$, $\vec p=(.3,.4,.5)$ | $1.8\times10^{-15}$ |
| $\mathsf M_2(\tilde\upsilon_\Phi^{\natural})=-2\pi(E+\vec p\cdot\vec\sigma)$ | the same | $1.8\times10^{-15}$ |
| $L_{\tilde\upsilon_\Phi}$ has one matrix on $S_+$ and on $S_-$ | $E=1.7$, $\vec p=(.3,.4,.5)$ | $3.6\times10^{-15}$ |
| the Peirce array of $\gamma_\mu$ equals the chiral array | five operators | $0$ |
| the Peirce array of $\mathcal D$ equals $\not p$ | $E=2$, $\vec p=(1.2,.5,.8)$ | $0$ |
| $\gamma_0\gamma_3=L_{\vec e_z}R_{\vec e_z}$ | the product of units | $0$ |
| $L_a$ has zero blocks in the value-exchange positions of the Peirce display | $a=e_t+0.3\vec e_x-0.7\vec e_y+0.2\vec e_z$ | $0$ |

**Kernel dimensions.** The nullity of the momentum-space system, computed by singular value decomposition, in the four readings of §*The Solution Count*.

| system | sample | nullity |
|---|---|---|
| $\mathcal D-\nu_mI_4$, the value pair | $3$ on-shell momenta | $2$ |
| the free pair, both parts taken as values | $2$ on-shell momenta | $0$ |
| the free pair, both parts in one ideal | $3$ on-shell momenta | $2$ |
| the free pair, whole algebra | $1$ on-shell momentum | $4$ |

The samples are $E=2$, $\vec p=(1.2,.5,.8)$; $E=1.5$, $\vec p=0$; and $E=3$, $\vec p=(0,0,2.97)$. The Clifford residuals are exactly zero because the products are exact in the coefficient basis, and the floating residuals of the momentum statements are the round-off of double precision.

## Summary

The gamma equation is $(i\gamma_{\mu}\partial_\mu-m)\psi=0$, a first-order equation on a four-component column whose coefficients are a Clifford set. In the chiral basis it splits into the two Weyl equations $D_+\chi=m\xi$, $D_-\xi=m\chi$, with the mass as the only coupling between the two blocks.

The five gammas are five basis operators of the biquaternion algebra: $\gamma_0=iR_{\vec e_x}$, $\gamma_{\imath}=iL_{\vec e_{\imath}}R_{\vec e_y}$, $\gamma_5=-iR_{\vec e_z}$. The Clifford relation is a product of units and holds exactly. The momentum contraction is the two-sided operator $\mathcal D=iER_{\vec e_x}-i\sum p_{\imath}L_{\vec e_{\imath}}R_{\vec e_y}$, which squares to $p^2$, reverses the value, and turns the gamma equation into the value pair $\mathcal D\tilde\Xi_R=\nu_m\tilde\Xi_L$, $\mathcal D\tilde\Xi_L=\nu_m\tilde\Xi_R$.

The free equation is the *factorised* form. On a minimal left ideal, left multiplication by the gradient symbol $\tilde\upsilon_\Phi=-2\pi(Ee_t-i\vec p)$ is the Weyl operator $D_+$ and left multiplication by its conjugate is $D_-$; the two Weyl equations become the chiral pair $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$, whose product gives $\Box_\Phi=4\pi^2p^2$ and the Klein–Gordon equation for each part. What is identified is the two-component coefficient space of **one** ideal, not the two chiral blocks with the two values: the gradient keeps the value, so the two members of the free pair share one, while the gamma column's two blocks sit in opposite ones.

The transition is exact as an identity of operators and symbols. It is exact as an identity of solution spaces only on the spinor carrier's closure: on one minimal left ideal the free pair has the gamma equation's two solutions per on-shell momentum; read as two values it has none; read on the whole algebra it has four and is the Klein–Gordon equation. The carrier is the object that makes the two equations the same, and §*The Solution Count* states the count that separates them.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\eta=(+,-,-,-)$ | the metric; $\gamma_0^2=+I$, $\gamma_{\imath,2}=-I$ |
| $\gamma_0,\gamma_{\imath},\gamma_5$ | the four gammas and the chirality; $\gamma_5=i\gamma_0\gamma_1\gamma_2\gamma_3$ |
| $\psi=(\xi,\chi)$ | the four-component column in the chiral basis, upper $\xi=\psi_L$ left-handed, lower $\chi=\psi_R$ right-handed; $\chi$ is written for the mainstream $\eta$, since $\eta$ is the metric |
| $D_\pm=i(\partial_t\pm\vec\sigma\cdot\nabla)$ | the two Weyl operators; symbols $E\mp\vec p\cdot\vec\sigma$ |
| $\mathbb B$ | the biquaternion algebra with units $e_t,\vec e_x,\vec e_y,\vec e_z$, $i$ central |
| $L_a,R_b$ | left and right multiplication, $L_a\tilde X=a\tilde X$, $R_b\tilde X=\tilde Xb$ |
| $\natural$ | quaternion conjugation, $e_t\mapsto e_t$, $\vec e_{\imath}\mapsto-\vec e_{\imath}$ |
| $\mathsf M_2$ | the isomorphism $\mathbb B\to M_2(\mathbb C)$, $\mathsf M_2(e_t)=I_2$, $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ |
| value | $\tilde X\vec e_z=-i\tilde X$ for $L$, $\tilde X\vec e_z=+i\tilde X$ for $R$ |
| $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ | $\tfrac12(e_t\pm i\vec e_z)$; $S_+=\mathbb B\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb B\tilde\Pi_{\mathrm{id},--}$ the two minimal left ideals |
| $\tilde\nabla_\Phi$ | the gradient $\sum_{\imath}e_{\imath}\partial_{R_{\imath}}$; $(\tilde\nabla_\Phi)^{\natural}$ its conjugate; $\Box_\Phi=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi$ |
| $\mathcal D$ | the momentum contraction $E\gamma_0-\sum p_{\imath}\gamma_{\imath}=iER_{\vec e_x}-i\sum p_{\imath}L_{\vec e_{\imath}}R_{\vec e_y}$ |
| $\tilde\upsilon_\Phi$ | the gradient symbol $-2\pi(Ee_t-i\vec p)$; $\tilde\upsilon_\Phi^{\natural}=-2\pi(Ee_t+i\vec p)$ |
| $\nu_m$ | the mass wave number, $\nu_m=m$; the value pair carries $\nu_m$ because $\mathcal D$ has no $2\pi$, the free pair carries $2\pi\nu_m$ because the gradient does |
| $\vec p\cdot\vec\sigma$ | $\sum_{\imath}p_{\imath}\sigma_{\imath}$ |

## Further Reading

- [The Free Dirac Equation in Biquaternionic Form](the-free-dirac-equation-in-biquaternionic-form.html), for the chiral pair, the carrier, and the value as a rule.
- [The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit](the-dirac-equation-in-biquaternionic-form-solutions-and-the-non-relativistic-limit.html), for the action operator $\mathcal D$, the plane-wave solutions, and the gamma comparison.
- [Matrix Representations Conventions](matrix-representations-conventions.html), §*The Rule on Pauli and Gamma Matrices* and §*The Bridge to the $4\times4$ Displays*, for the dictionary and the two families of arrays.
- [Algebra and Element Conventions](algebra-and-element-conventions.html), for the units, the conjugations, and the coefficient basis.
- [Operator and Calculus Conventions](operator-and-calculus-conventions.html), for the gradient, its conjugate, the d'Alembertian, and the two sides of an operator.
- [The Spin-Half Spaces](the-spin-half-spaces.html), for the carrier, the minimal left ideals, and why a spin-half field cannot be confined to the material sector.
- [The Dirac Pair and the Mass Term](the-dirac-pair-and-the-mass-term.html), for the $4\times4$ representatives in the chiral basis and the mass as the one term with no side.
- [The AXF Matrices: Axis-Free, Integer Entries](the-axf-matrices-axis-free-integer-entries.html), §*Why the Pauli and the Gamma Displays Are Refused*, for why the physics series writes the operators and not the arrays.
- [Operator Chirality on the Biquaternion Algebra](../articles_maths/operator-chirality-on-the-biquaternion-algebra.html), for the chirality basis operator and the distinction between the value of an element and the side of an operator.
