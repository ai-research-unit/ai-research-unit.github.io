# __The Gauss Linking Number Is Parity-Odd: A Nonzero Link Cannot Be CP-Invariant__

----> <a href="../articles_physics_simplified/the-gauss-linking-number-is-parity-odd-a-nonzero-link-cannot-be-cp-invariant_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The corpus defines the Gauss linking number of two closed curves, computes it for the Hopf link, and uses the resulting integer as the exponent of a braiding phase and as the conserved charge of a braided excitation. The number is treated there as a topological invariant, which it is. One question about it is left unasked. How does it transform under the discrete operations?

The answer is that the linking number is a **pseudoscalar**. It is odd under every orientation-reversing rigid motion, and in particular under the framework's spatial inversion. It is even under charge conjugation, because charge conjugation acts on the algebra element and not on the worldline. The product $CP$ therefore acts on the linking number by a sign. A configuration with a nonzero linking number is not $CP$-invariant.

The result is exact, and it is short. It rests on one transformation of the integrand, on the standard rigidity of the integral under rigid motions, and on three numerical checks on the Hopf link. It carries no dynamics. Nothing here says which links exist, or that any link exists in nature. What it says is what a link would cost. If entanglement is a linking number, then an entangled pair is $CP$-odd, and no continuous adjustment can make it otherwise.

The article is organised as follows. The number and the two data it depends on are stated first. The action of spatial inversion, of time reversal and of charge conjugation on a worldline is then fixed from the corpus's own definitions. A table collects the signs. The Hopf link is computed under each operation. The consequences are drawn, and the last section separates what the algebra supplies from what is imported.

## The Number and Its Two Inputs

The linking number of two closed curves $\gamma_1$ and $\gamma_2$ is the Gauss integral

$$
Q_{\mathrm{link}}(\gamma_1,\gamma_2)
=\frac{1}{4\pi}\oint_{\gamma_1}\oint_{\gamma_2}
\frac{(\vec r_1-\vec r_2)\cdot\bigl(d\vec r_1\times d\vec r_2\bigr)}
{\lvert \vec r_1-\vec r_2\rvert^{3}},
$$

the formula the anyon article writes and evaluates for the Hopf link.

The integrand depends on two things, and it depends on nothing else. The first is the **pair of positions** $\vec r_1-\vec r_2$, which is odd under every inversion of the ambient space. The second is the **pair of tangents** $d\vec r_1\times d\vec r_2$, which is a two-form in the two parameters and reverses when one of the two parametrisations is reversed.

The number therefore depends on the curves as **oriented** objects. Two unoriented links have a linking number up to sign; the orientation is what removes the ambiguity. This is why the corpus's definition of a braided excitation carries an orientation and not only a knot type.

Two distinct closed curves are needed. The algebra is pointwise: it holds one position at a time, and separation enters only as a difference of two elements. So $Q_{\mathrm{link}}$ is not an object of $\mathbb{B}$. It is an object of the carried manifold, computed from positions the frame route supplies. This boundary is stated here and not crossed: the article computes properties of a number the corpus already uses, and does not claim to derive the number's existence from the algebra.

## The Three Discrete Operations

The three operations are fixed once, from the corpus's own definitions, so that the signs in the next section are not a matter of convention chosen here.

### Spatial Inversion

Spatial inversion on the material sector is quaternion conjugation,

$$
\tilde Q\mapsto\tilde Q^{\natural},
\qquad
i r'_{t}e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z
\mapsto
i r'_{t}e_t-r_x\vec e_x-r_y\vec e_y-r_z\vec e_z,
$$

which is the Poincaré article's statement that inversion is implemented by that anti-automorphism and not by an inner one. On positions it fixes the time coordinate and sends $\vec r\mapsto-\vec r$. On a pair of curves it sends both to their images and leaves the parametrisations alone.

### Time Reversal and Orientation Reversal

The corpus's $T$ reverses the time coordinate and the orientation of a worldline. For the linking number only the second half matters, because the integrand contains no time. Reversing the parametrisation of **one** component replaces $d\vec r_1$ by $-d\vec r_1$ and leaves every position where it was. Reversing **both** components does the same twice.

### Charge Conjugation

Charge conjugation is written on the element, $Q_{\mathrm c}=-e_y\bar Qe_y$, and it is conjugate-linear. It acts on the internal factor of the state. It does not act on the position element, and it therefore does not move a curve. The linking number is built from positions only, so $C$ leaves it fixed.

The one qualification is that $C$ reverses the scalar, so it reverses the sign of an overall complex phase. A linking number is real and integer, and has no phase to reverse.

## The Signs

The four entries follow from the transformations of the two inputs of the integrand.

| Operation | Action on positions | Action on the pair of tangents | Action on $Q_{\mathrm{link}}$ |
|---|---|---|---|
| proper rotation, $\det R=+1$ | $\vec r\mapsto R\vec r$ | $d\vec r_1\times d\vec r_2\mapsto R\,(d\vec r_1\times d\vec r_2)$ | $Q_{\mathrm{link}}\mapsto Q_{\mathrm{link}}$ |
| spatial inversion, $\det R=-1$ | $\vec r\mapsto-\vec r$ | unchanged | $Q_{\mathrm{link}}\mapsto-Q_{\mathrm{link}}$ |
| reversal of one component | unchanged | negated | $Q_{\mathrm{link}}\mapsto-Q_{\mathrm{link}}$ |
| reversal of both components | unchanged | unchanged | $Q_{\mathrm{link}}\mapsto Q_{\mathrm{link}}$ |
| charge conjugation | unchanged | unchanged | $Q_{\mathrm{link}}\mapsto Q_{\mathrm{link}}$ |
| exchange of the two components | labels exchanged | labels exchanged | $Q_{\mathrm{link}}\mapsto Q_{\mathrm{link}}$ |
| $CP$ | $\vec r\mapsto-\vec r$ | unchanged | $Q_{\mathrm{link}}\mapsto-Q_{\mathrm{link}}$ |

Two rows deserve a word, because they are the ones that are easy to get wrong.

**The general rigid motion.** Under $\vec r\mapsto R\vec r+\vec b$ the difference $\vec r_1-\vec r_2$ maps to $R(\vec r_1-\vec r_2)$, and the cross product maps to $(\det R)\,R(d\vec r_1\times d\vec r_2)$. The rotation cancels in the scalar product, and $\det R$ survives. So the number is invariant under proper rotations and changes sign under improper ones. That is the definition of a pseudoscalar, and it is the reason inversion and mirror reflection give the same sign.

**The exchange.** Swapping the two components swaps both the difference and the cross product, and the two signs cancel. The linking number is symmetric, $Q_{\mathrm{link}}(\gamma_1,\gamma_2)=Q_{\mathrm{link}}(\gamma_2,\gamma_1)$, which is why the corpus may write it without ordering the pair.

## The Verification

The Hopf link is the standard two-component link: a unit circle in the plane $z=0$, and a circle of radius $0.6$ in the plane $y=0$ centred at $(1,0,0)$, which threads the first once.

The Gauss integral was evaluated by a midpoint rule on $600\times600$ points in the two parameters.

| Configuration | $Q_{\mathrm{link}}$ |
|---|---|
| Hopf link as stated | $-1.000000$ |
| image under spatial inversion | $+1.000000$ |
| image under the reflection $z\mapsto-z$ | $+1.000000$ |
| one component with its parametrisation reversed | $+1.000000$ |
| the two components exchanged | $-1.000000$ |

The first row fixes the normalisation: the value is an integer to six places, and its sign is a choice of orientation. Each of the next three rows changes the sign, and the last row does not. The three sign changes are the content of the table above, measured rather than asserted.

One check needs a word, because a link with the wrong geometry returns zero and the zero is easy to mistake for a result. A second circle that passes through the spanning disc of the first must cross it an even number of times with opposite signs, and the integral then vanishes. The configuration used here has one crossing inside the disc and one outside, which is why it links. A first attempt of this article with both crossings inside gave $0.000000$ to machine precision, and that value is correct for that unlinked configuration.

## Consequences

### CP Invariance Forces the Unlink

Since $CP$ acts on the linking number by a sign, a configuration that is $CP$-invariant must have $Q_{\mathrm{link}}=0$. The $CP$-even sector of the theory of links is therefore the **unlink**: curves that can be separated without crossing.

The statement is not that links are forbidden. It is that a link and $CP$ invariance are incompatible, and that the incompatibility has no continuous escape: the number is an integer, so there is no value between zero and one to tune.

### The Charge Is Quantised

The linking number takes values in $\mathbb{Z}$ and is invariant under every continuous deformation of the curves that avoids crossings. A nonzero linking number is therefore both quantised and protected. This is the property the corpus relies on when it treats the number as a conserved charge: a charge that cannot be changed by a small perturbation needs no conservation law to protect it beyond the topology of the configuration.

### The Two CP-Odd Objects of the Corpus

The corpus holds one other parity-odd invariant, the second field-strength invariant $I_2=\vec E\cdot\vec B$, whose integral is the theta term. The two objects share their parity character and differ in their arithmetic.

| Object | Parity character | Possible values | Where it sits |
|---|---|---|---|
| $Q_{\mathrm{link}}$ | odd | integers | topology of two curves |
| the theta term, coefficient $\theta_{\mathrm{vac}}$ | odd | a continuous angle times an integer | the gauge action |

The comparison is worth making and its limit is worth stating. The linking number is the **discrete** member of the pair and the theta angle the continuous one. Both are odd under $P$, so both are odd under $CP$, and for both the $CP$-even configuration is the vanishing one. This article draws no further conclusion. It does not identify $\theta_{\mathrm{vac}}$ with a linking number, and it offers no mechanism relating the two; the theta article is explicit that $\theta_{\mathrm{vac}}$ is a parameter the algebra does not fix, and nothing here changes that.

### What the Result Rules Out

One reading is excluded by the table. A single conserved quantity cannot serve at once as the charge of an entangled configuration and as a $CP$-even label of it. If the charge is the linking number, then the configurations that carry it are exactly the ones that break $CP$.

That exclusion is narrow and it is cheap to state, and it is the reason the article is worth writing. Any proposal that assigns one topological integer to both the protection of a correlation and the strength of a $CP$-odd effect must accept that the $CP$-even sector is the sector with no correlation of that kind. The two roles are not independent, and the sign relation between them is fixed by the geometry rather than chosen.

## What the Algebra Supplies and What It Imports

**Supplied by the algebra, and recomputed here.** Spatial inversion as the anti-automorphism $\tilde Q\mapsto\tilde Q^{\natural}$ and its action $\vec r\mapsto-\vec r$ on the material sector; charge conjugation as the conjugate-linear map $Q_{\mathrm c}=-e_y\bar Qe_y$ and its action on the internal factor alone; the position element whose difference carries the separation; and the Hopf-link value of the integral, reproduced to six places.

**Imported.** The Gauss integral as the definition of the integer; the theorem that it is invariant under deformation and takes integer values; and the identification of the sign of the integral with the orientation of the pair of curves. These are standard results of knot theory and of the topology of curves in three dimensions, and the corpus cites them rather than proves them.

**Not supplied, and not claimed.** Any dynamics that produces, transports or destroys links; any statement about which linking numbers occur in nature; and any relation between the linking number and the theta angle beyond the parity character the two share.

## Summary

The Gauss linking number is a pseudoscalar. It is invariant under proper rotations, changes sign under every orientation-reversing rigid motion, changes sign when one component's orientation is reversed, and is unchanged when both are reversed or when the two components are exchanged.

The framework's spatial inversion is quaternion conjugation on the material sector, which sends $\vec r\mapsto-\vec r$ and leaves the time coordinate fixed, so it changes the sign of the linking number. The framework's charge conjugation acts on the algebra element and not on the worldline, so it leaves the linking number unchanged. The product $CP$ therefore changes the sign.

Three consequences follow, and each is exact.

- A $CP$-invariant configuration has $Q_{\mathrm{link}}=0$. The $CP$-even sector is the unlink.
- Since $Q_{\mathrm{link}}\in\mathbb{Z}$, a nonzero value cannot be tuned to zero continuously: the violation is quantised and topologically protected.
- If a single conserved charge is asked to serve both as the protection of a correlation and as a $CP$-odd label, the two roles are tied together by the sign, and the $CP$-even sector is the unlinked one.

The claim is narrow. Nothing here derives a link, predicts one, or assigns one to any physical system. What is established is the transformation law of a number the corpus already computes, and the incompatibility that follows from it.

## Summary of Notation

| Symbol | Meaning | Introduced or inherited |
|---|---|---|
| $\mathbb{B}$, $\mathbb{B}_{\Phi}$ | the biquaternion algebra and its anti-Hermitian material sector | inherited |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | quaternion basis, $\vec e_{\imath}^{2}=-e_t$ | inherited |
| $\tilde Q^{\natural}$ | quaternion conjugation; on $\mathbb{B}_{\Phi}$ it fixes $i r'_{t}e_t$ and negates the vector part | inherited |
| $Q_{\mathrm c}=-e_y\bar Qe_y$ | charge conjugation, conjugate-linear | inherited |
| $\gamma_1,\gamma_2$ | the two oriented closed curves | standard |
| $\vec r_1,\vec r_2$ | their position vectors in the carried manifold | standard |
| $Q_{\mathrm{link}}(\gamma_1,\gamma_2)$ | Gauss linking number, the integral displayed above | inherited from the anyon article |
| $I_2=\vec E\cdot\vec B$ | second field-strength invariant, parity-odd | inherited from the theta article |
| $\theta_{\mathrm{vac}}$ | theta angle, a parameter the algebra does not fix | inherited from the theta article |

## Further Reading

- [Anyons and Braid Statistics in Biquaternionic Form](anyons-and-braid-statistics-in-biquaternionic-form.html) — the Gauss integral, the Hopf-link value, the braid group, and the use of the linking number as the exponent of the braiding phase.
- [The Nodal Set and Quantized Circulation](../articles_internal/archives/Relativistic%20Quantum%20Theory/the-nodal-set-and-quantized-circulation.html) — closed curves in the material sector and the quantised circulation around a nodal line; the geometric setting the curves of this article live in.
- [The Poincaré Group and the Biquaternion Frame](the-poincare-group-and-the-biquaternion-frame.html) — spatial inversion as the anti-automorphism $\tilde Q\mapsto\tilde Q^{\natural}$ and the statement that it lies outside the connected Lorentz group.
- [Charge Conjugation and the Division Ring](../articles_internal/archives/Relativistic%20Quantum%20Theory/antilinear-structure-and-the-two-kinds-of-mass-in-biquaternionic-form.html) — the conjugate-linear form $Q_{\mathrm c}=-e_y\bar Qe_y$ and what charge conjugation acts on.
- [The Theta Parameter and Strong CP in Biquaternionic Form](the-theta-parameter-and-strong-cp-in-biquaternionic-form.html) — the parity-odd invariant $I_2$, the theta term, and the status of $\theta_{\mathrm{vac}}$ as a parameter.
- [Cosmology in the Biquaternion Framework: The Carried Metric and the Missing Source](cosmology-in-the-biquaternion-framework-the-carried-metric-and-the-missing-source.html) — the pointwise character of the algebra and the status of separation as a difference of two elements.
- [The CPT Theorem in Biquaternionic Form](the-algebraic-vocabulary-element-conjugations-six-subspaces-and-two-ledgers.html) — the discrete operations and the combination that the algebra preserves.
- *Knot Theory* and *Braid Groups*, for the deformation invariance of the linking number and its integrality.
