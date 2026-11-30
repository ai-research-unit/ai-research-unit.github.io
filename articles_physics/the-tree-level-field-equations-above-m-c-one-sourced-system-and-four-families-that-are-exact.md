# __The Tree-Level Field Equations Above $M_{\mathrm{VR}}$: One Sourced Yang–Mills System, One Matrix Wave Equation and Four Families That Are Exact__

----> <a href="../articles_physics_simplified/the-tree-level-field-equations-above-m-c-one-sourced-system-and-four-families-that-are-exact_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The tree-level action](the-tree-level-action-above-m-c-eleven-rows-at-loop-order-zero-and-the-sixteen-tree-masses.html) writes eleven rows and fixes sixteen masses. **What equations does it produce, and which of their solutions can be written down?**

**The answer.**

$$
\boxed{\;\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=g_{4}j_{a,\jmath}\quad\big|\quad D^{2}\Xi+\tfrac12\nabla_{\Xi}V=\mathcal{Y}\quad\big|\quad\bigl(iD\!\!\!/\,+\mathbb M(\Xi)\bigr)\xi=0\;}
$$

**Three equations, and the first is sourced.** The connection's equation carries a current built from the fermions and from the scalar's covariant derivative, so the fifteen are coupled through it and no superposition holds. **The second is one matrix equation for sixteen real components**, and on its trace direction it is one scalar equation with an exact quartic coefficient. **The third is first order and linear in $\xi$ for a prescribed background**, and its mass matrix vanishes at the vacuum.

**The scope.** Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, fifteen massless connections, sixteen massless Weyl fields, one Hermitian $4\times4$ scalar. **Every equation below is the tree-level one** — the classical Euler–Lagrange system of the eleven rows — and no loop correction is included. The one-loop potential and the anomaly are named as absent where their absence matters.

**Position.** This article is the **parent** of [the field equations of the case with no force](the-field-equations-of-the-case-with-no-force-fifteen-free-connections-one-matrix-wave-equation-and-sixteen-massless-weyl-systems.html), which is what becomes of the system at $g_{4}=0$. **The relation is exact and the article uses it as the main check**: every term below either survives the limit or is the term the limit deletes.

**The received letters, recorded once.** The literature writes the canonical scalar φ; this article writes $\xi$.

## The Three Variations, With the Coupling Restored

**One variation per field, and the middle column is where the coupling sits.**

| varied field | equation | order | linear? | coupled to |
|---|---|---|---|---|
| $A_{a,\imath}$ | $\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=g_{4}j_{a,\jmath}$ | $2$ | **no** — $D$ contains $A$ | $\xi\bar\xi$ and $\Xi$ |
| $\Xi$ | $D^{2}\Xi+\tfrac12\nabla_{\Xi}V=\mathcal{Y}$ | $2$ | **no** — quartic and covariant | $\xi\bar\xi$ |
| $\bar\xi$ | $\bigl(iD\!\!\!/\,+\mathbb M(\Xi)\bigr)\xi=0$ | $1$ | in $\xi$, given $A$ and $\Xi$ | $A$ and $\Xi$ |

**Compare the third column with [the force-free table](the-field-equations-of-the-case-with-no-force-fifteen-free-connections-one-matrix-wave-equation-and-sixteen-massless-weyl-systems.html), where the first row reads *yes* and the last column reads *nothing*.** That is the whole difference between the two articles: **here the connection is sourced and therefore nonlinear, and the equation it obeys is the one the fluid chart calls the Euler equation.**

**The two covariant derivatives are the two ways the connection acts**, and both carry the single coupling:

$$
D_{\imath}\Xi=\partial_{\imath}\Xi-ig_{4}\sum_{a}A_{a,\imath}[t_{a},\Xi],
\qquad
D_{\imath}\xi_{f}=\partial_{\imath}\xi_{f}-ig_{4}\sum_{a}A_{a,\imath}\bigl(t_{a}\otimes\mathbb 1_{2}\bigr)\xi_{f}.
$$

**The scalar transforms in the adjoint and the fermion in the fundamental times a blind copy index**, so the commutator and the matrix are not two conventions but two representations.

## The Connection Equation: Sourced, Nonlinear and Fifteen at Once

**The equation, its current, and the two pieces of the current.**

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=g_{4}\,j_{a,\jmath},
\qquad
j_{a,\jmath}=\sum_{f}\bar\xi_{f}\gamma_{\jmath}t_{a}\xi_{f}+2i\operatorname{tr}\bigl((D_{\jmath}\Xi)[t_{a},\Xi]\bigr).
$$

**The first piece is the fermion's and the second is the scalar's, and they are not of the same kind.** The fermion bilinear is a number per label; the scalar piece is bilinear in $\Xi$ and carries a derivative, so it is the current of a field that is itself charged. **Both are what makes the fifteen equations one system**, and the second is [the fluid chart](su4-fluid-equations-from-the-primordial-action.html)'s centrifugal current: a flow of a stratified condensate carries charge in its internal rotation.

**Written out with ordinary derivatives, the equation shows its three pieces at once.**

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}
=-g_{4}\sum_{\imath}\varepsilon_{\imath}f_{abc}A_{b,\imath}F_{c,\imath\jmath}+g_{4}j_{a,\jmath}.
$$

**The middle term is the transport and it is the reason no superposition holds.** A sum of two solutions fails to be a solution because the transport term is quadratic in the fields; **a theory whose vorticity is transported by its own potential has no linear sector outside $g_{4}=0$.**

**The temporal component is the Gauss law and it is a constraint, fifteen times.** $\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath t}=g_{4}j_{a,t}$ has no second time derivative of $A_{a,t}$, so it constrains the canonical data rather than propagating; **fifteen first-class constraints, each generating one gauge transformation, each removing one canonical pair.** The count of physical polarisations follows: $2$ per label, $30$ in all.

**The divergence of the equation is the continuity equation, and it is covariant.** Contracting with $D$ kills the left side identically — because a matrix commutes with itself — and leaves $\sum_{\imath}\varepsilon_{\imath}D_{\imath}j_{a,\imath}=0$ **on shell**. **So continuity is not an independent equation here either**: it is what the Yang–Mills equation says when contracted, and its ordinary version fails by the same commutator that fails in the vorticity's transport.

**None of this survives at $g_{4}=0$, and the article's first check is that it becomes that article exactly.** Setting $g_{4}=0$ deletes the source, deletes the transport, flattens $D\to\partial$, and the fifteen become one prototype repeated. **The equation does not degenerate; it decouples**, and the difference between the two words is the content of the Force-Free category.

## The Scalar Equation: The Covariant Matrix Wave Equation

**One equation, sixteen real components, and a source that is a fermion bilinear.**

$$
D^{2}\Xi+\tfrac12\nabla_{\Xi}V=\mathcal{Y},
\qquad
\nabla_{\Xi}V=2\mu_{\Xi}\Xi+2\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1+(\text{four quartic gradients}),
$$

**with $\mathcal{Y}$ the variation of the Yukawa rows**, which is a bilinear in $\xi$ and therefore a source and not a coefficient.

**The covariant d'Alembertian is where the coupling re-enters**, and it produces two terms that are not in the force-free equation:

$$
D^{2}\Xi=\partial^{2}\Xi-2ig_{4}\sum_{\imath}\varepsilon_{\imath}\bigl[A_{\imath},\partial_{\imath}\Xi\bigr]-ig_{4}\sum_{\imath}\varepsilon_{\imath}\bigl[\partial_{\imath}A_{\imath},\Xi\bigr]-g_{4}^{2}\sum_{\imath}\varepsilon_{\imath}\bigl[A_{\imath},[A_{\imath},\Xi]\bigr].
$$

**The last term is a mass-like contribution with the connection's amplitude in place of a mass**, and it is what the fluid chart reads as the centrifugal drive of the frame's rotation. **So the scalar's mass is not only the potential's**: in a background connection the effective curvature is shifted, and that shift is the $g_{4}^{2}$ of the flow.

**Linearising about the vacuum is two lines, and they are the spectrum.**

$$
\Xi=\Xi_{0}+\frac{\xi}{\sqrt 8}\,\mathbb 1
\quad\Longrightarrow\quad
\partial^{2}\Xi_{0}+\mu_{\Xi}\Xi_{0}=0,
\qquad
\partial^{2}\xi+\bigl(\mu_{\Xi}+4\mu_{s}\bigr)\xi=0 .
$$

**The $\sqrt 8$ is what makes $\xi$ canonical**: $\operatorname{tr}(\partial\Xi)^{2}=\tfrac12\sum_{a}(\partial\chi_{a})^{2}+\tfrac12(\partial\xi)^{2}$ with $\Xi_{0}=\sum_{a}\chi_{a}t_{a}$, **so the two equations above are the spectrum in the field variables whose kinetic term has coefficient $\tfrac12$** — and the four in $\mu_{\Xi}+4\mu_{s}$ is $\operatorname{tr}\mathbb 1$, exactly as in [the force-free article](the-field-equations-of-the-case-with-no-force-fifteen-free-connections-one-matrix-wave-equation-and-sixteen-massless-weyl-systems.html). **The argument is unchanged because the covariant terms vanish at $\Xi=0$.**

**On the trace direction the equation is one scalar equation with an exact coefficient.** Setting $\Xi=c\,\mathbb 1$ annihilates every commutator with $A$ — the identity commutes — so the covariant d'Alembertian collapses to the ordinary one and

$$
\partial^{2}c+c\Bigl[\bigl(\mu_{\Xi}+4\mu_{s}\bigr)+2\Lambda_{4}c^{2}\Bigr]=0,
\qquad
\Lambda_{4}=\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4}.
$$

**This is the article's second check: the trace direction is the one place the scalar equation is exactly the force-free equation**, because a connection cannot act on the identity. **The four powers in $\Lambda_{4}$ are the four of $\operatorname{tr}\Xi^{4}$ counted at each monomial's degree in the trace**, and the evaluation on $c\,\mathbb 1$ produces them as $1,4,16,64$.

**The general solution is not available in closed form, and the obstruction is the same one the force-free case has plus one.** The quartic terms couple the trace to the traceless part, and the covariant terms couple $\Xi$ to $A$; **there is no superposition and no Fourier basis that diagonalises the system**, so the only exact statements are the linearised spectrum, the invariant trace direction, and the homogeneous reduction with $A=0$ — which is the Force-Free scalar sector entire.

## The Fermion Equation: A Mass Matrix That Vanishes at the Vacuum

**Sixteen first-order systems and one matrix.**

$$
\mathbb M(\Xi)=y\,\Xi_{0}+y'\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1,
\qquad
\bigl(iD\!\!\!/\,+\mathbb M(\Xi)\bigr)\xi=0 .
$$

**The mass matrix splits as $\Xi$ does, one term on the traceless block and one on the trace**, which is why there are two Yukawa matrices and eight numbers. **At the vacuum $\mathbb M(0)=0$**, since every term is linear in $\Xi$, so the equation is the free prototype sixteen times.

**In a constant background the matrix can be diagonalised, and its eigenvalues are the masses.** Each eigenvector of $\mathbb M(\bar\Xi)$ propagates with its eigenvalue; $\Xi_{0}$ acts on the quartet index, so its four eigenvalues supply four masses, and $y_{\alpha\beta}$, $y'_{\alpha\beta}$ weight which flavour pairs sit at which of them. **At $\bar\Xi=0$ all four vanish and all sixteen fields are massless** — the phase's tree spectrum, and the reason the corner article's fermions are free.

**Squaring the equation is legitimate only where the background is constant.** With $\Xi$ varying, $\mathbb M(\Xi)$ does not commute with $D\!\!\!/\,$, so $\bigl(iD\!\!\!/\,+\mathbb M\bigr)^{2}$ produces $D\!\!\!/\,\mathbb M$ terms that are not a mass. **That is the same condition under which the eigenvalues above are masses**, and it is why the corpus never quotes a position-dependent fermion mass.

**The covariant derivative in the equation is where the coupling reaches the fermions**, and it is the same $g_{4}$ as in the other two equations. **So the three equations carry one parameter between them**, and the tree-level theory's whole coupling content is that one number in three places.

## The Four Families, and Which Are Exact

**Four kinds of solution, and the count is smaller than the force-free case's because the system is coupled.**

**The gauge sector alone.** Take $\Xi=0$, $\xi=0$ and $A$ a solution of $\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=0$ — pure gauge, or an instanton, or a superposition of well-separated ones. **This is exact for the whole system**: the scalar equation is satisfied by $\Xi=0$ with nothing to source it, and the fermion equation by $\xi=0$. **It is exact and not closed-form**: the sourceless Yang–Mills equation is nonlinear, so the family is a family of known solutions and not a formula.

**The scalar sector alone.** Take $A=0$, $\xi=0$ and solve $D^{2}\Xi+\tfrac12\nabla V=0$, which with $A=0$ is $\partial^{2}\Xi+\tfrac12\nabla V=0$. **This is exact for the whole system** — the connection equation is satisfied at $A=0$ because both sides vanish — **and it is the force-free scalar problem verbatim.**

**The fermions alone.** Take $A=0$, $\Xi=0$: the equation is $i\partial\!\!\!/\,\xi=0$, **exact, and free**, sixteen massless Weyl fields with no interaction at this order because $\Xi=0$ kills the Yukawa vertex.

**The mixed family, and where exactness stops.** Take $\Xi$ a fixed solution and solve for $\xi$; the fermion equation is then linear and solvable. **It is exact for that background and not a solution of the coupled system**, because $\xi\ne0$ puts the bilinear $\mathcal{Y}$ into the scalar equation and $j$ into the connection equation. **The back-reaction is the reason the force-free category could list a family this article cannot.**

| family | exact for the whole system? | what it costs |
|---|---|---|
| $A$ alone, $\Xi=\xi=0$ | **yes**, but not closed-form | the sourceless Yang–Mills equation is nonlinear |
| $\Xi$ alone, $A=\xi=0$ | **yes** | the connection is trivial |
| $\xi$ alone, $A=\Xi=0$ | **yes** | the source is free |
| $\xi$ in a fixed $\Xi$ | no — back-reaction omitted | the bilinear source in both equations |
| coupled | not in closed form | — |

**The sharpest statement of what the coupling costs is the second row's caveat.** In the force-free case the family *connections at any amplitude with everything else at the vacuum* was the case's whole content; **here the same family exists but the connection's equation inside it is nonlinear**, so "any amplitude" becomes "any solution of a nonlinear equation". **That is the only place the two articles differ in the shape of their solution space, and it is a difference in what is known and not in what is true.**

## What Changes When the Coupling Returns

**Five statements, and each is the force-free statement with one word changed.**

| statement | at $g_{4}=0$ | here |
|---|---|---|
| the connection's equation | sourceless, linear, decoupled | sourced, nonlinear, coupled |
| the fifteen labels | exactly degenerate | split by the source's orientation |
| superposition | exact at any amplitude | false, from the transport term |
| the scalar's covariant d'Alembertian | ordinary | three extra terms, one of them mass-like |
| the fermion's mass matrix | zero at the vacuum | zero at the vacuum — **unchanged** |

**The last row is unchanged and it is worth saying why.** The Yukawa mass needs a nonzero $\Xi$ to multiply, and the coupling does not supply one. **So the phase is asymptotically free in the gauge sector and massless in the fermion sector at the same time**, which is the tree-level content of the corner's "nothing is eaten".

**The strongest objection.** *A system with no closed-form solution and no small parameter has no content beyond its definitions.* **The reply is the four families and the two exact reductions**: the trace direction, the constant-background fermion spectrum, the gauge sector's known solutions, and the linearised spectrum about the vacuum. **That is a solution space described by its islands rather than by its general element**, and the islands are exact.

## Checks

1. The current's sign: the variation gives $+g_{4}j_{a,\jmath}$ with $j$ carrying a lower index and no weight of its own, as [the fluid chart](su4-fluid-equations-from-the-primordial-action.html) derives it.
2. At $g_{4}=0$ the three equations become the force-free three term by term, including the $4\mu_{s}$ of the trace.
3. $\operatorname{tr}\mathbb 1=4$, so the trace's mass is $\mu_{\Xi}+4\mu_{s}$; the covariant terms vanish at $\Xi=0$ and do not change the count.
4. On $\Xi=c\,\mathbb 1$ every commutator with $A$ vanishes, so the trace direction is exactly the force-free reduction.
5. $\Lambda_{4}=\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4}$: the four monomials evaluate to $4c^{4}$, $16c^{4}$, $64c^{4}$, $256c^{4}$, all divided by $4c^{4}$.
6. Fifteen constraints, each first class, each removing one canonical pair: $2\times15=30$ transverse modes.
7. The component count matches: $60$ for $A$, $16$ for $\Xi$, $32$ for the Weyl pair, and the same number of equations.
8. Pure gauge with $\Xi=\xi=0$ satisfies all three equations, since $F=0$ and the sources vanish.

## Summary

**The tree-level system is one sourced Yang–Mills equation, one covariant matrix wave equation and sixteen first-order Weyl systems**, and it is the parent of the force-free system: setting $g_{4}=0$ deletes the source and the transport, flattens the covariant derivatives and decouples the fifteen.

**Three statements are exact and are the article's content.** The trace direction $\Xi=c\,\mathbb 1$ reduces the scalar equation to one scalar equation with the coefficient $\Lambda_{4}$, because the identity commutes with the connection. The linearised spectrum about the vacuum is fifteen at $\mu_{\Xi}$ and one at $\mu_{\Xi}+4\mu_{s}$. **And the fermion mass matrix vanishes at the vacuum**, which the coupling does not change.

**What is not available is a general solution**, and the obstruction has two sources: the quartic self-coupling and the covariant derivatives. **The solution space is therefore described by four exact families and not by a formula**, and the article's claim is that the families are enough to fix what the phase does at tree level.

## Summary of Notation

| symbol | meaning |
|---|---|
| $D_{\imath}$ | the covariant derivative: adjoint on $\Xi$, $t_{a}\otimes\mathbb 1_{2}$ on $\xi$ |
| $j_{a,\jmath}$ | the current: fermion bilinear plus $2i\operatorname{tr}((D_{\jmath}\Xi)[t_{a},\Xi])$ |
| $\mathcal{Y}$ | the Yukawa source in the scalar equation, bilinear in $\xi$ |
| $\mathbb M(\Xi)$ | the fermion mass matrix $y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1$ |
| $\Lambda_{4}$ | $\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4}$, the quartic on the trace direction |
| exact family | a solution of the complete system, not of one equation with the others frozen |

## Further Reading

- [The Field Equations of the Case With No Force](the-field-equations-of-the-case-with-no-force-fifteen-free-connections-one-matrix-wave-equation-and-sixteen-massless-weyl-systems.html). The $g_{4}=0$ limit, term by term.
- [The Tree-Level Action Above $M_{\mathrm{VR}}$](the-tree-level-action-above-m-c-eleven-rows-at-loop-order-zero-and-the-sixteen-tree-masses.html). The functional these equations vary.
- [The $\mathrm{SU}(4)$ Fluid Equations](su4-fluid-equations-from-the-primordial-action.html). The same system read as a fluid: transport, continuity, the Gauss law.
- [The $\mathrm{SU}(4)$ Instanton](the-su4-instanton-a-matrix-transcription-outside-the-algebra.html). The known solutions of the sourceless sector.
- [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html). $\nabla_{\Xi}V$ and the two blocks of the quadratic form.
- [The Yukawa Block Above $M_{\mathrm{VR}}$](the-yukawa-block-above-m-c-two-matrices-eight-numbers-and-no-phase.html). The matrix $\mathbb M$ and its eight numbers.
