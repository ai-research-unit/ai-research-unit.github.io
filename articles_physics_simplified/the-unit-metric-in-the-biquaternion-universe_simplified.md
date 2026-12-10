# __The Unit Metric in the Biquaternion Universe (simplified)__

----> <a href="../articles_physics/the-unit-metric-in-the-biquaternion-universe.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The series carries one metric, the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$ — diagonal, all four coefficients $+1$, the matrix of the interval $\sum_{\imath}Q_{\imath}^{2}$ — and it is read off the multiplication table rather than postulated, leaves no index to raise, and makes the Lorentzian minus a fact of arithmetic instead of a convention each article must declare.

## The Load-Bearing Ideas

### 1. The metric is the coefficient tuple of the interval

For an element $\tilde Q=Q_t e_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ (with $e_t=1$, $\vec e_{\imath}^{2}=-e_t$ and $\vec e_x\vec e_y=\vec e_z$) the norm is

$$
\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}=\sum_{\imath,\jmath}\delta_{\imath\jmath}Q_{\imath}Q_{\jmath},
$$

with ${}^{\natural}$ the quaternion conjugation. The four squares enter with the same sign and there is no cross term, so the coefficient of $Q_{\imath}Q_{\jmath}$ is one on the diagonal and zero off it, and that coefficient is the metric. Each basis element has norm one: $e_t e_t^{\natural}=1$ and $\vec e_{\imath}\vec e_{\imath}^{\natural}=\vec e_{\imath}(-\vec e_{\imath})=-\vec e_{\imath}^{2}=+1$. No sign is inserted anywhere, because the quaternion conjugation supplies the sign and the square supplies it back. The Gram matrix of the quaternionic form $\langle e_{\imath},e_{\jmath}\rangle_{\natural}=\mathrm{Sc}(e_{\imath}^{\natural}e_{\jmath})=\delta_{\imath\jmath}$ (with $\mathrm{Sc}$ the scalar part) is therefore the identity, and the four units are pairwise orthogonal.

It has no free parameter. A symmetric $4\times4$ real matrix has ten independent entries; here four are fixed at $+1$ by the norms of the four units and six at $0$ by their orthogonality, and every one of the ten by the multiplication. There is no sign to pick, no scale to fix, no convention to declare.

A frame carries a coordinate, not a metric: both the $\mathbb{B}$ frame and the $\mathbb{B}_{\Phi}$ frame read the same $\delta_{\imath\jmath}$, because both read the same norm, and what separates them is the coordinate the norm is read in.

### 2. The order is inverted: norm primitive, metric derived

Two bilinear forms live on the algebra and differ in one slot. The plain form is $\mathrm{Sc}(\tilde Q_1\tilde Q_2)$; the quaternionic form conjugates the first slot, $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)$, and it is the one the quaternion conjugation supplies. On the base they read $\mathrm{Sc}(e_{\imath}e_{\jmath})=\varepsilon_{\imath}\delta_{\imath\jmath}$ and $\mathrm{Sc}(e_{\imath}^{\natural}e_{\jmath})=\delta_{\imath\jmath}$, with $\varepsilon=(1,-1,-1,-1)$ the plain weight: the conjugation leaves the temporal unit and negates the three space units, so the two forms differ by the weight applied entrywise, and the weight squares to the identity. The metric is what is left when the weight has been applied twice.

Solving the first display gives $\delta_{\imath\jmath}=\mathrm{Sc}(e_{\imath}e_{\jmath})/\mathrm{Sc}(e_{\imath}e_{\imath})$, since $\mathrm{Sc}(e_{\imath}e_{\imath})=\varepsilon_{\imath}$ and $\varepsilon_{\imath}^{2}=1$. Nothing on the right is a convention; the scalar part of a product of invertibles is computed from the multiplication.

In the textbook order the metric is an input and the interval is defined by it, $s^{2}=g_{\imath\jmath}x_{\imath}x_{\jmath}$, so the invariant cannot be checked without the object and a mis-signed entry of $g$ produces a wrong $s^{2}$ with nothing in the algebra objecting. Here the interval is the norm and the metric is read off afterwards. The inversion removes an input and, with it, the freedom to enter a wrong one: there is no array to mistype.

### 3. The sign is delivered by the coordinate

One formula serves every reading, because the metric is the same in all of them; what changes is the coordinate the coefficients are read in.

| Reading | Coordinate | Interval | Signs |
|---|---|---|---|
| $\mathbb{B}$ | $Q_{\imath}\in\mathbb{C}$ | complex in general | none until a sector is imposed |
| $\mathbb{B}_{H}$ | $q_{\imath}\in\mathbb{R}$ | $q_t^{2}+q_x^{2}+q_y^{2}+q_z^{2}$ | $(4,0)$ |
| $\mathbb{B}_{\Phi}$ | $Q_t=i q'_t$, $Q_{\imath}=q_{\imath}$ | $-{r'_{t}}^{2}+r_x^{2}+r_y^{2}+r_z^{2}$ | $(3,1)$ |
| $\mathbb{B}_{\Psi}$ | $Q_t=q_t$, $Q_{\imath}=i q'_{\imath}$ | $h_t^{2}-(h'_{x})^{2}-(h'_{y})^{2}-(h'_{z})^{2}$ | $(1,3)$ |

The metric did not move: in all four rows the coefficient tuple is $\delta_{\imath\jmath}=(1,1,1,1)$, and the column that changes is the coordinate. In the material reading the minus is $i^{2}=-1$, appearing at the squaring of the temporal coefficient and nowhere else; the real form has three positive directions and one negative, written $(3,1)$ with positive counted first. The informational reading is the mirror, $(1,3)$: the $i$ has moved from the temporal slot to the three spatial ones, and the three minuses have moved with it. So a metric of $1,1,1,1$ gives $-{r'_{t}}^{2}+r_x^{2}+r_y^{2}+r_z^{2}$ by giving four coefficients $+1$ and letting the coordinate supply the sign, and the sign is counted once: with the metric the identity there is no second slot that could hold another minus.

### 4. The sign cannot be wrong, and a reader can audit it

The objection, in its strongest form: a metric is a convention, papers use $(+,-,-,-)$ and $(-,+,+,+)$, both are correct, and fixing $1,1,1,1$ merely picks one. The answer has three steps. A convention is a choice between writings the algebra cannot tell apart; the tuple $1,1,1,1$ is not that, since it is the Gram matrix of the quaternionic form on the base, and given this base there is no second tuple the same product would support. The competing writing is distinguishable and in a specific place: it changes the coefficient tuple from $\delta_{\imath\jmath}$ to $-\varepsilon_{\imath}\delta_{\imath\jmath}$ and moves the $i$ from the coordinate into the array — a relocation of one symbol, not a value of a free parameter, hence a different notation for the same geometry. Therefore the sign is checkable in one scheme and not the other: in the unit scheme a reader checks the minus by squaring, $(i r'_t)^{2}=-{r'_{t}}^{2}$, and $i^{2}=-1$ is arithmetic; in the absorbed scheme the minus is an entry of an array, checked only against the author's declaration.

What the signs still are: the interval on $\mathbb{B}_{\Phi}$ has one negative direction and three positive, and that is a real statement, but it belongs to the form read on a sector, not to the metric. Read as a real quadratic form, $\delta_{\imath\jmath}$ is positive definite, and the $(3,1)$ of the material interval is what the complex coordinate does to the four coefficients. Confusing the two is the mistake the unit metric exists to prevent.

### 5. What the choice buys, and what the alternative costs

Four gains: no index is raised, so every index is written low and its position carries no information, the sign a raising would carry being carried by the weight; one substitution, $Q_t=i q'_t$, changes the frame, with no matrix, transpose or congruence; one formula serves every sector, the case being a condition on the coefficients and not a branch selected before computing; and one symbol does two jobs — the $i$ supplies the minus by $i^{2}=-1$ and marks the temporal coefficient as imaginary, which is what the material reading of time stands on.

The alternative, stated in full: take the real coordinate $x_0=r'_t$ and put the minus in a metric, $g=\mathrm{diag}(-1,1,1,1)$, so that $-{r'_{t}}^{2}+r_x^{2}+r_y^{2}+r_z^{2}=g_{\imath\jmath}x_{\imath}x_{\jmath}$. The $i$ has left the coordinate; if it is kept at all it reappears in rescaled generators, $\gamma'_{\imath}=i\mathbf{g}_{\imath}$. In one line, $g_{\imath\jmath}=-\varepsilon_{\imath}\delta_{\imath\jmath}$: the absorbed object is the weight the algebra already has, moved from the product into the metric and given an overall minus.

What it buys is familiarity, not content: the Clifford relation $\{\gamma'_{\imath},\gamma'_{\jmath}\}=2g_{\imath\jmath}I_4$ with the metric on the right carrying textbook signs, the language of general relativity, and a one-line translation ($g=-\varepsilon$, $\gamma'=i\gamma$). The article says the alternative is not wrong and the two are equivalent; it refuses the price.

What it costs: the $i$ is relocated rather than removed, sitting inside an object where a reader cannot see it (with the original generators the relation carries a stray minus, $\{\mathbf{g}_{\imath},\mathbf{g}_{\jmath}\}=-2g_{\imath\jmath}I_4$); two metrics instead of one, so each frame must be declared with its metric and every display must say which is in force; a congruence law $g_{\mathbb{B}_{\Phi}}=\Lambda^{\mathsf T}g_{\mathbb{B}}\Lambda$ in place of a substitution; the return of index machinery, so every index question has two parts; the loss of provenance for the sign, which can no longer be audited by squaring; the loss of the material reading's anchor, since a metric with $g_{00}=-1$ turns the sign into a property of a matrix; and a door opened to a mixed text that keeps $Q_t=i q'_t$ and also contracts with $g_{00}=-1$, applying the sign twice, so its time term reads $+{r'_{t}}^{2}$ — an error that is silent, because every other term is right and the algebra checks pass.

## Two Objections

- From gravity. General relativity needs a metric that varies from point to point, so a constant identity cannot be the metric of spacetime. The two objects are different and the series keeps both: the unit metric is the flat form of the tangent copy at a point, the Gram matrix of the norm with constant coefficients, saying nothing about curvature; a curved metric is carried by a frame field that identifies each tangent space with $\mathbb{B}_{\Phi}$. Curvature cannot reside in the algebra, since the copy is the same at every point and its norm has constant coefficients. The identity metric is not a rival of the dynamical $g_{\imath\jmath}(x)$ but the local flat form the dynamical metric reduces to at a point. The copies globalise to a bundle of algebras, constructed in *The Algebra Bundle over a Curved Base*.
- From invariants. Without a metric you cannot form an invariant or raise an index. The invariant is the norm, and the norm is a product: a boost is the rotor $B=\cosh\frac{\theta_{\mathrm{rpd}}}{2}+i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\vec u$ for a unit real vector $\vec u$ (with $\theta_{\mathrm{rpd}}$ the rapidity), acting by conjugation $\tilde Q\mapsto B\tilde Q B^{*}$, and the proof that the norm is fixed uses no metric, since $BB^{\natural}=1$ gives $B^{\natural}=B^{-1}$ and $B^{*}\bar B=\langle B^{*}\rangle_{\natural}=1$. As for the index, with $\delta$ the identity raising returns the same slot, so there is nothing to raise.

## The Plain Weight Is Not the Metric

The weight $\varepsilon=(1,-1,-1,-1)$ is the square of the units, $\mathrm{Sc}(e_{\imath}^{2})=\varepsilon_{\imath}$, and it is not a metric. One formula merges the two, $\mathrm{Sc}(e_{\imath}e_{\jmath})=\varepsilon_{\imath}\delta_{\imath\jmath}$, and the metric is the second factor while the weight is the first; reading the product as a single object is the error the article exists to prevent. The trap is that $g=-\varepsilon$, so contracting the real coordinate with $\varepsilon$ rather than with $g$ gives $+{r'_{t}}^{2}-x^{2}-y^{2}-z^{2}$, the overall negative of the interval; both objects are diagonal with entries $\pm1$, so the algebra does not catch the substitution and only the sign of the interval records it.

## Five-Sentence Summary

1. There is one metric in the series, the identity $\delta_{\imath\jmath}=(1,1,1,1)$, and it is not postulated but computed as the Gram matrix of the quaternionic form on the base.
2. The interval is the norm, a product of an element with its own conjugate, and the metric is read off afterwards, so an input is removed and with it the freedom to mistype one.
3. The Lorentzian interval follows from the same metric with the sign delivered by the coordinate: $(i r'_t)^{2}+r_x^{2}+r_y^{2}+r_z^{2}$ gives $-{r'_{t}}^{2}+r_x^{2}+r_y^{2}+r_z^{2}$, and the informational reading gives the mirror from a different coordinate.
4. The alternative — absorbing the $i$ into $g=\mathrm{diag}(-1,1,1,1)=-\varepsilon$ — is equivalent and familiar, and it is refused because it relocates the $i$, restores a per-frame metric, brings back index machinery, makes the minus un-auditable and opens the door to the mixed text whose symptom is a time term of $+{r'_{t}}^{2}$.
5. The series therefore keeps the metric $1,1,1,1$ and keeps the $i$ of $i r'_t$ and $i h'_{x_{\imath}}$ in the coordinate, separate and explicit.

## One-Sentence Version

The one metric of the biquaternion series is the identity, read off the multiplication table rather than postulated, and the Lorentzian minus is carried by the imaginary time coordinate rather than by a metric entry — a choice that costs a metric field's familiarity and buys an arithmetic, auditable sign.

## What This Simplification Omits

- The detailed derivations of the four forms and of the boost rotor's norm preservation, including the intermediate conjugation identities.
- The seven costs of absorption in their expanded form, each with its illustrative display.
- The physical readings of the choice (geometry in the algebra, the minus as arithmetic, time as measured and not touched) with their boundaries.
- The Summary of Notation and the Further Reading, and the cross-references to *Frame and Metric Conventions* and *The Temporal Dimension*.

Every quantitative value that bears on the argument is kept: the two tuples, the two sign patterns, the dimensions $(4,0)$, $(3,1)$ and $(1,3)$, the plus-one norm of each basis element, and the ten independent entries of a symmetric $4\times4$ matrix.
