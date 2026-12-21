# __The Mariot–Robinson Theorem in Spin-Coefficient Form: The Four Maxwell Equations, and the Two That Force Geodesy and Shear-Freeness__

----> <a href="../articles_physics_simplified/the-mariot-robinson-theorem-in-spin-coefficient-form-the-four-maxwell-equations-and-the-two-that-force-geodesy-and-shear-freeness_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Every earlier statement of the Mariot–Robinson theorem in the corpus quoted the same two lines: in a tetrad adapted to the principal direction, two of the Maxwell equations read $\kappa\digamma_{\mathrm{mxw},2}=0$ and $\sigma\digamma_{\mathrm{mxw},2}=0$, so a non-vanishing scalar forces geodesy and shear-freeness. The corpus carried the twelve spin coefficients as objects, in *The Twelve Spin Coefficients in the Null Tetrad*, and the null tetrad, in *The Newman–Penrose Formalism in Biquaternionic Form*. It did not carry the four equations that produce those two lines. This article supplies them, derives the two products, and states what the theorem gives and what it does not.

The equations are the resolution of the two Maxwell two-form equations in a null frame. They are four complex equations, that is eight real ones, and they are not an independent set of eight: the pair they come from is closed, and the closure is the statement that the two Bianchi-type identities hold identically. That is why a field with two polarisations satisfies eight equations.

**The normalisation, stated once.** The frame is $(\vec l,\vec n,\vec m,\bar{\vec m})$ with $\vec l$ and $\vec n$ real and null, $\vec m$ complex and null, and the normalisation $\vec l\cdot\vec n=1$, $\vec m\cdot\bar{\vec m}=-1$, all other products zero. The corpus's tetrad article uses $\vec l\cdot\vec n=-1$; the coefficients below change sign in pairs under that flip, and the two products of §*The Adapted Tetrad* are invariant up to the sign convention carried by $\kappa$ and $\sigma$ themselves. Nothing in the argument depends on which normalisation is used.

## The Four Scalars

The field is a complex two-form $C$, or equivalently a complex self-dual or anti-self-dual pair; the resolution below is the one that applies to a general complex field, of which the real field is the case where the two halves are conjugate. Its four frame components are grouped in three scalars,

$$
\digamma_{\mathrm{mxw},0}=C_{\vec l\vec m},\qquad \digamma_{\mathrm{mxw},1}=\tfrac12\bigl(C_{\vec l\vec n}+C_{\vec m\bar{\vec m}}\bigr),\qquad \digamma_{\mathrm{mxw},2}=C_{\bar{\vec m}\vec n},
$$

three complex numbers, six real parameters, which is the count of a real field. The second scalar is the trace, the first and third are the two transverse components at the two ends of the null leg. The names follow the standard order: the index counts the number of $\vec n$ legs in the component, and $\digamma_{\mathrm{mxw},2}$ carries none.

**Why one of them survives in the adapted frame.** If $\vec l$ is the principal null direction, the contraction of $C$ with $\vec l$ vanishes: $C_{\vec l\vec m}=C_{\vec l\vec n}=0$. The first of these is $\digamma_{\mathrm{mxw},0}=0$, and with it $\digamma_{\mathrm{mxw},1}=\tfrac12 C_{\vec m\bar{\vec m}}=0$ as well, because $\vec m$ and $\bar{\vec m}$ span the transverse plane in which the surviving component lies. What remains is $\digamma_{\mathrm{mxw},2}=C_{\bar{\vec m}\vec n}$, and it is the amplitude the theorem uses.

## The Four Equations

Resolving $dC=0$ and $d\star C=0$ in the frame, with $D=\vec l_{\imath}\partial_{\imath}$, $\Delta=\vec n_{\imath}\partial_{\imath}$, $\delta=\vec m_{\imath}\partial_{\imath}$, $\bar\delta=\bar{\vec m}_{\imath}\partial_{\imath}$ the four directional derivatives and $\kappa,\rho,\sigma,\tau,\alpha,\beta,\gamma,\varepsilon,\pi,\mu,\lambda,\nu$ the twelve spin coefficients, gives

$$
\begin{aligned}
D\digamma_{\mathrm{mxw},1}-\bar\delta\,\digamma_{\mathrm{mxw},0}&=(\pi-2\alpha)\,\digamma_{\mathrm{mxw},0}+2\rho\,\digamma_{\mathrm{mxw},1}-\kappa\,\digamma_{\mathrm{mxw},2},\\
D\digamma_{\mathrm{mxw},2}-\delta\,\digamma_{\mathrm{mxw},1}&=-\lambda\,\digamma_{\mathrm{mxw},0}+2\pi\,\digamma_{\mathrm{mxw},1}+(\rho-2\varepsilon)\,\digamma_{\mathrm{mxw},2},\\
\delta\,\digamma_{\mathrm{mxw},2}-\Delta\,\digamma_{\mathrm{mxw},1}&=-\nu\,\digamma_{\mathrm{mxw},0}+2\mu\,\digamma_{\mathrm{mxw},1}+(\tau-2\beta)\,\digamma_{\mathrm{mxw},2},\\
\bar\delta\,\digamma_{\mathrm{mxw},1}-\Delta\,\digamma_{\mathrm{mxw},0}&=(\mu-2\gamma)\,\digamma_{\mathrm{mxw},0}+2\tau\,\digamma_{\mathrm{mxw},1}-\sigma\,\digamma_{\mathrm{mxw},2}.
\end{aligned}
$$

Each equation is one directional derivative of one scalar minus another directional derivative of another, equated to a linear combination of the three with the twelve coefficients as coefficients. That is the whole structure, and it is the structure that does the work. The first equation propagates $\digamma_{\mathrm{mxw},1}$ along $\vec l$; the second propagates $\digamma_{\mathrm{mxw},2}$ along $\vec l$; the third propagates $\digamma_{\mathrm{mxw},2}$ along $\vec m$; the fourth propagates $\digamma_{\mathrm{mxw},1}$ along $\bar{\vec m}$. Two of them are the transport of the transverse amplitude in the two directions of the null plane, and two are the transport along the complex transverse directions.

**Where the equations come from.** The pair $dC=0$, $d\star C=0$ is eight real equations, and the four displayed lines are those eight, grouped in complex pairs. No term is added by hand: the connection terms are the spin coefficients, which are the projections of $\nabla\vec l$, $\nabla\vec n$ and $\nabla\vec m$ on the frame, and the derivative terms are the exterior derivative read in the frame. So the equations are the coordinate-free pair, and only their resolution is frame-dependent.

## The Adapted Tetrad

In the tetrad whose $\vec l$ is the principal null direction, $\digamma_{\mathrm{mxw},0}=\digamma_{\mathrm{mxw},1}=0$, and the four equations reduce to

$$
0=-\kappa\,\digamma_{\mathrm{mxw},2},\qquad D\digamma_{\mathrm{mxw},2}=(\rho-2\varepsilon)\,\digamma_{\mathrm{mxw},2},\qquad \delta\,\digamma_{\mathrm{mxw},2}=(\tau-2\beta)\,\digamma_{\mathrm{mxw},2},\qquad 0=-\sigma\,\digamma_{\mathrm{mxw},2}.
$$

Three of the four terms of the first and fourth lines have gone with the vanishing scalars, and each leaves one product. With $\digamma_{\mathrm{mxw},2}\ne0$ the two products force

$$
\kappa=0,\qquad \sigma=0 .
$$

$\kappa=\vec m_{\imath}D\vec l_{\imath}$ is the projection of the acceleration of $\vec l$ on $\vec m$: its vanishing is the statement that the integral curves of $\vec l$ are geodesic. $\sigma=\vec m_{\imath}\vec m_{\jmath}\nabla_{\imath}\vec l_{\jmath}$ is the complex shear of the congruence: its vanishing is the statement that the congruence is shear-free. Together they are the Mariot–Robinson theorem.

**What the other two equations do.** They transport $\digamma_{\mathrm{mxw},2}$ along $\vec l$ and along $\vec m$. The coefficients $\rho-2\varepsilon$ and $\tau-2\beta$ contain the expansion $\rho$, the acceleration $\varepsilon$ and the two connection coefficients $\tau$ and $\beta$. The expansion therefore enters the propagation of the amplitude and is not constrained by it: the theorem fixes $\kappa$ and $\sigma$ and leaves $\rho$ free. That is the precise sense in which the theorem constrains the congruence and not its expansion, and it is why the expansion is the quantity a separate article has to compute.

## What the Theorem Does and Does Not Give

**It gives an implication, not an equivalence.** The argument above runs from a non-vanishing null field to a geodesic shear-free congruence. The converse — every geodesic shear-free null congruence is the principal direction of some null field — is a separate existence statement, proved by integrating the two transport equations for $\digamma_{\mathrm{mxw},2}$ along the congruence: the pair $D\digamma_{\mathrm{mxw},2}=(\rho-2\varepsilon)\digamma_{\mathrm{mxw},2}$ and $\delta\digamma_{\mathrm{mxw},2}=(\tau-2\beta)\digamma_{\mathrm{mxw},2}$ is a first-order system, and its integrability is exactly the condition that the congruence be geodesic and shear-free. The solution exists locally and is determined up to one function of one variable, which is the profile freedom of the Bateman representation.

**It gives no value.** Nothing in the four equations fixes $\rho$, and nothing fixes the singular locus. A congruence can be geodesic and shear-free and have any expansion: the radial congruence has $\rho=1/r$, the plane wave has $\rho=0$, and the Kerr congruence has $\rho=-1/(r-ia\cos\theta)$. The theorem is indifferent to all three.

**It says nothing about non-null fields.** An electric Coulomb field has no principal null direction, and no congruence is associated with it. The theorem is a statement about the null stratum of the field space, and it is silent elsewhere.

## Checks

1. **The plane wave.** In the tetrad with $\vec l$ along the propagation direction the twelve coefficients vanish. The four equations then read $D\digamma_{\mathrm{mxw},1}-\bar\delta\digamma_{\mathrm{mxw},0}=0$ and its three companions, which for constant scalars are satisfied identically, and the second reduces to $D\digamma_{\mathrm{mxw},2}=0$, the statement that the amplitude is constant along the ray.
2. **The radial congruence.** With $\vec l=\vec u_t-\vec u_r$, $\kappa=\sigma=0$, $\varepsilon=0$ and $\rho=1/r$, the second equation reads $D\digamma_{\mathrm{mxw},2}=\digamma_{\mathrm{mxw},2}/r$. For the field of the null article, $\digamma_{\mathrm{mxw},2}=e^{i\theta_{\mathrm{azm}}}/(2r\cos^2(\theta/2))$, and $D=\partial_{r'_t}-\partial_r$ gives $D\digamma_{\mathrm{mxw},2}=+1/(2r^2\cos^2(\theta/2))=\digamma_{\mathrm{mxw},2}/r$, which matches.
3. **The products are sign-convention-free.** Under $\vec l\mapsto-\vec l$ the coefficient $\kappa$ changes sign and $\digamma_{\mathrm{mxw},2}$ does not, so $\kappa\digamma_{\mathrm{mxw},2}$ changes sign as a whole; the vanishing is unchanged. The same holds for $\sigma$. The two lines of the theorem are therefore statements about a product, and the product is what the frame-independent argument produces.
4. **The count.** Three complex scalars, four complex equations, and the pair $dC=0$, $d\star C=0$ whose resolution they are. The two extra equations are the two Bianchi-type identities, which hold because $d^2=0$; the independent content is the two polarisations of a massless field.

## Summary

The four complex Newman–Penrose Maxwell equations are the resolution of $dC=0$ and $d\star C=0$ in a null frame. In the frame adapted to the principal null direction two of the three scalars vanish, and two of the four equations reduce to the products $\kappa\digamma_{\mathrm{mxw},2}=0$ and $\sigma\digamma_{\mathrm{mxw},2}=0$; with a non-vanishing amplitude both coefficients vanish, which is geodesy and shear-freeness. The other two equations transport the amplitude and carry the expansion as a coefficient, so the theorem constrains the congruence and not its expansion. The converse is a local existence statement, determined up to one function of one variable, which is the profile freedom of the Bateman field. The theorem says nothing about non-null fields and nothing about the value of the expansion.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec l$, $\vec n$, $\vec m$, $\bar{\vec m}$ | The null tetrad, with $\vec l\cdot\vec n=1$ and $\vec m\cdot\bar{\vec m}=-1$ |
| $D$, $\Delta$, $\delta$, $\bar\delta$ | The directional derivatives along the four tetrad legs |
| $\digamma_{\mathrm{mxw},0}$, $\digamma_{\mathrm{mxw},1}$, $\digamma_{\mathrm{mxw},2}$ | The three Maxwell scalars $C_{\vec l\vec m}$, $\tfrac12(C_{\vec l\vec n}+C_{\vec m\bar{\vec m}})$, $C_{\bar{\vec m}\vec n}$ |
| $\kappa$, $\sigma$, $\rho$ | The spin coefficients of geodesy, shear and expansion |
| $\varepsilon$, $\beta$, $\tau$, $\pi$, $\alpha$, $\gamma$, $\mu$, $\lambda$, $\nu$ | The remaining spin coefficients, as named in *The Twelve Spin Coefficients in the Null Tetrad* |
| $C$ | The complex field two-form; $\star$ its Hodge dual |

## Further Reading

- [Null Maxwell Fields Are the Real Part of a Two-Eikonal Product: Bateman's Converse Derived Without Spin Coefficients](null-maxwell-fields-are-the-real-part-of-a-two-eikonal-product-batemans-converse-derived-without-spin-coefficients.html), for the proof of the converse half of the title, in a normal-form route that uses none of the spin coefficients derived here, and for why the two halves are independent.
- [The Twelve Spin Coefficients in the Null Tetrad](the-twelve-spin-coefficients-in-the-null-tetrad.html), for the coefficients as objects, their definitions as frame projections of the derivatives of the tetrad, and their geometric reading.
- [The Newman–Penrose Formalism in Biquaternionic Form](the-newman-penrose-formalism-in-biquaternionic-form.html), for the null tetrad of zero divisors, the four scalars, and the algebraic classification of the field.
- [Null Electromagnetic Fields: Two Eikonals Force the Principal Direction to Be Geodesic and Shear-Free](null-electromagnetic-fields-two-eikonals-force-the-principal-direction-to-be-geodesic-and-shear-free.html), for the theorem quoted, the Bateman representation, and the worked example on which check 2 is made.
- [The Optical Scalars of the Radial Null Congruence](the-optical-scalars-of-the-radial-null-congruence-zero-shear-zero-twist-and-the-expansion-that-follows-the-ray.html), for the expansion of the example and the energy it carries.
- [The String Is the Chart: Two Stereographic Charts, the Spinor Pair and the Locus That Does Not Move](the-string-is-the-chart-two-stereographic-charts-the-spinor-pair-and-the-locus-that-does-not-move.html), for the chart reading of the singular half-axis and the locus that survives a change of chart.
- [Nullness Is Not Radiation: A Static Null Field, Its Divergence-Free Flux and the Source Radiation Needs](nullness-is-not-radiation-a-static-null-field-its-divergence-free-flux-and-the-source-radiation-needs.html), for the static field that satisfies the null condition and radiates nothing.
- E. T. Newman and R. Penrose, "An Approach to Gravitational Radiation by a Method of Spin Coefficients," *Journal of Mathematical Physics* **3** (1962) 566–578, for the tetrad, the twelve coefficients and the four Maxwell equations in this form.
- S. Chandrasekhar, *The Mathematical Theory of Black Holes* (Oxford University Press, 1983), ch. 1, for the equations as displayed above and for the spin-coefficient form of the Mariot–Robinson theorem.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the theorem above holds in every frame. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. Here the declared axis is the principal null direction of the field, and the projection read is the frame in which the tetrad is adapted.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector. The tetrad of the computation above is read in them: the principal leg $\vec l$ is the null combination $\vec u_t+\vec u_{\mathrm r}$ or $\vec u_t-\vec u_{\mathrm r}$ according to which way the field runs, the second real leg $\vec n$ is the other combination, and the complex transverse leg $\vec m$ is $\vec u_{\mathrm r1}+i\vec u_{\mathrm r2}$ up to normalisation. Adapting the tetrad to the principal direction is the statement that $\vec l$ is the declared axis, and the two equations $\kappa\digamma_{\mathrm{mxw},2}=0$ and $\sigma\digamma_{\mathrm{mxw},2}=0$ are read in that frame. Each factor is a tetrad component and changes under a rotation of the tetrad; the vanishing of the product does not, which is why the conclusion is a property of the congruence and not of the tetrad that displays it.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ are idempotent, Hermitian and of vanishing norm, and their imaginary multiples are the two future rays along the declared axis,
$$
\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(i e_t-\vec u_{\mathrm r}\bigr),
\qquad
\langle\tilde{\mathcal L}_{\Phi,+}\rangle_{\natural}=0.
,\qquad 
\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(i e_t+\vec u_{\mathrm r}\bigr),
\qquad
\langle\tilde{\mathcal L}_{\Phi,-}\rangle_{\natural}=0.
$$
The two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are the two transverse directions. The principal null direction, the flagpole of the tetrad and one of the two idempotents are therefore one datum, and the choice between the two idempotents is the choice of which of the two rays along the axis carries the field. The identities, and the passage from the declared axis to the tetrad, are stated once and in order in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html) and [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is their instance here.
