# __The Higgs Mechanism in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-higgs-mechanism-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The connection mass is not written by hand but produced by the scalar's invariant kinetic term: at a constant vacuum $\langle\tilde{\Xi}\rangle=\langle\xi\rangle e_t$ the covariant derivative is proportional to the connection, $D_{\imath}\tilde{\Xi}|_{\langle\tilde{\Xi}\rangle}=2\pi\,iQA_{\imath}\langle\tilde{\Xi}\rangle$, so the quadratic kinetic term becomes quadratic in the connection and $M_A=2\pi\,Qv$.

**Symbols:** $\tilde{\Xi}=\xi e_t\in\mathbb{B}_C$ the complex central scalar with $\xi\in\mathbb{C}$; $Q$ the charge; $h$ the constant carried by the units; $\Gamma$ the real local parameter with $\theta_{\mathrm{cph}}=Q2\pi\Gamma$ the connection angle; $A_{\imath}$ the abelian connection with $\tilde{A}_{\Phi,2}=\tilde{A}_{\Phi}-\tilde{\nabla}_\Phi\Gamma$; $v$ the vacuum value; $\beta>0$ the quartic coupling; $h(\tilde{Q})$ the radial fluctuation; $\vartheta_{\mathrm{fld}}$ the angular fluctuation with $\theta_{\mathrm{gld}}=\vartheta_{\mathrm{fld}}/v$.

The covariant derivative is $D_{\imath}=\partial/\partial R_{\imath}+2\pi\,iQA_{\imath}$.

## The Load-Bearing Ideas

### 1. The abelian case is the clean one because the connection is central

The connection coefficients $A_{\imath}$ are complex scalars and therefore central, so left and right multiplication by them agree; acting on $\tilde{\Xi}=\xi e_t$, the connection term stays proportional to $e_t$: $D_{\imath}\tilde{\Xi}=(\partial_{\imath}\xi+2\pi\,iQA_{\imath}\xi)e_t=(D_{\imath}\xi)e_t$.

The covariant derivative of the scalar is again a scalar, acquiring no components along $\vec e_x,\vec e_y,\vec e_z$ — exactly the property that fails in the non-abelian case, where the connection does not commute with the field and $D_{\imath}\tilde{\Xi}$ acquires directions the field did not have. That is the reason the abelian mechanism closes here and the non-abelian one does not.

### 2. The vacuum is a circle, and the mechanism has two halves

With $V(\xi^*\xi)=\beta(\xi^*\xi-\frac{v^2}{2})^2$ the minimum is the circle $|\xi|=v/\sqrt2$: every point minimises $V$, the action is invariant under $\xi\mapsto e^{i\theta_{\mathrm{cen}}}\xi$, but no single minimum is — the phase rotates the vacuum into a different, equally good vacuum.

Writing $\xi=\frac{1}{\sqrt2}(v+h)e^{i\theta_{\mathrm{gld}}}$ with $h$ and $\vartheta_{\mathrm{fld}}$ real, the radial mode has $m_h^2=2\beta v^2$ while the angular field has no potential at all: it is the would-be Goldstone boson, a coordinate on the circle of minima, and a change of it is a local transformation.

Before any connection is considered, the scalar alone contributes $2$ real degrees of freedom, and the vacuum leaves one massive and one massless.

### 3. No mass term may be written by hand; the kinetic term supplies it

Under $\tilde{A}_{\Phi,2}=\tilde{A}_{\Phi}-\tilde{\nabla}_\Phi\Gamma$ the combination $\langle\tilde{A}_\Phi\rangle$ does not return to itself in general, so $m^2\sum_{\imath} A_{\imath} A_{\imath}$ is exactly the term the symmetry forbids, and the mechanism must generate it from something invariant. The invariant object available is the scalar's kinetic term.

At $\xi=v/\sqrt2$ the ordinary derivative vanishes and only the connection term survives: $D_{\imath}\xi|_{\mathrm{vac}}=2\pi\,iQA_{\imath}\frac{v}{\sqrt2}$ — the covariant derivative is proportional to the connection once the scalar is frozen.

Inserting this in $-\sum_{\imath,\jmath}g_{\imath\jmath}(D_{\imath}\xi)^*(D_{\jmath}\xi)$ gives $-\frac{Q^2v^2}{2h^2/4\pi^2}\sum_{\imath,\jmath}g_{\imath\jmath}A_{\imath}^*A_{\jmath}$, and with the biquaternion norm $\sum_{\imath,\jmath}g_{\imath\jmath}A_{\imath}^*A_{\jmath}=\mathrm{Sc}(\tilde{A}_\Phi^{\natural}\tilde{A}_\Phi)$ (whose $A_0$ is imaginary, so $A_0^2=-|A_0|^2$) a Proca mass term whose comparison with $-\tfrac12M_A^2\mathrm{Sc}(\tilde{A}_\Phi^{\natural}\tilde{A}_\Phi)$ gives

$$
M_A^2=(2\pi)^2Q^2v^2,\qquad\text{i.e.}\qquad M_A=2\pi\,Qv.
$$

Three traps avoided: the mass came from the kinetic term, with the potential used only to supply $v$ — its curvature gives the scalar mass $m_h^2=2\beta v^2$ and $M_A$ involves $\beta$ not at all; no connection mass term was written by hand; and the kinetic term itself remains invariant, since $D_{\imath}\xi\mapsto e^{i\theta_{\mathrm{cph}}}D_{\imath}\xi$ and $|e^{i\theta_{\mathrm{cph}}}|^2=1$.

In the $ir'_t$ form the same result reads $-\sum_{\imath,\jmath}g_{\imath\jmath}(D_{\imath}\xi)^*(D_{\jmath}\xi)|_{\mathrm{vac}}=\frac{Q^2v^2}{2h^2/4\pi^2}(a_0^2-a_1^2-a_2^2-a_3^2)$, and the standard cross-check $\langle|\xi|\rangle=v/\sqrt2$ fixes the factor $\tfrac12$.

### 4. The phase is a redundant direction, and the count balances

Choosing $\Gamma(\tilde{Q})=-\frac{1}{2\pi Qv}\vartheta_{\mathrm{fld}}(\tilde{Q})$ gives $\xi\mapsto e^{-i\theta_{\mathrm{gld}}}\xi=\frac{1}{\sqrt2}(v+h)$, real: the angular field is removed, and this choice is the unitary fixing condition for the abelian model, leaving the single real field $h$ with $m_h^2=2\beta v^2$.

The phase does not disappear; the same transformation shifts the connection, $A_{2,\imath}=A_{\imath}+\frac{1}{2\pi Qv}\partial_{\imath}\vartheta_{\mathrm{fld}}$, so the invariant combination depends on $A_{\imath}$ plus that gradient — what the connection gained as a mass is exactly the longitudinal component it lacked as a massless field.

The count in four dimensions: before, the complex scalar has $2$ real massless components and the massless connection has $4$ field components with local invariance removing $2$, leaving $2$ transverse polarisations — total $2+2=4$. After, the scalar has $1$ physical component and the massive connection has $3$ polarisations — total $1+3=4$. It balances only because the connection gained one polarisation and the scalar lost one mode: the two events are the same event, and the number of would-be Goldstones equals the number of broken generators, here $1$.

The count is a check on the construction, not a restatement of it: if the potential had left the vacuum symmetric, nothing would have moved. And $m_h^2=2\beta v^2$ is a second prediction of the same potential, independent of $M_A$ — the connection mass from the shape of the kinetic term at the vacuum, the scalar mass from the curvature of $V$.

### 5. What the framework does not supply, and the external claim

The framework has a non-abelian algebra but not a settled non-abelian connection, and the sharpest obstacle is that its scalar is a singlet of the non-abelian factor: $\tilde{\Xi}=\xi e_t$ lies in the centre, commutes with every element, and every rotor fixes it, $\mathrm{Sd}_{\tilde{U}}(\xi e_t)=\tilde{U}\xi e_t\tilde{U}^*=e_t\xi$ — and a central scalar cannot break $\mathrm{SU}(2)$.

The repair is a rotor condition: a scalar the rotor turns. Of the three carriers examined, the whole algebra is preserved but reducible and contains the centre as a direct summand; a minimal left ideal $S_\pm(\vec{u}_{\mathrm r})$ is preserved and irreducible with the circle $e^{i\theta\vec{u}_{\mathrm r}}$ as stabiliser — the shape the electroweak pattern needs — but it carries spin one-half, so a field on it is a fermion; and the vector part $\mathfrak{k}$ is not preserved by left multiplication at all. What is not claimed: that a fourth carrier exists, that one of the three can be reinterpreted as a scalar, or that the potential, $\digamma_{\mathrm{qtc}}$, $v$ or $\omicron_{\mathrm{hgs}}$'s normalisation follows from any of this. There is no electroweak doublet, no hypercharge assignment, and no constructed fermion mass; the selection rule that a bare Dirac mass is invariant only when the left and right charges are equal leaves the Yukawa construction open.

One external treatment claims to close the sector without a symmetry-breaking scalar: Gsponer and Hurni, in a four-page contribution to the Cornelius Lanczos centenary conference (published 1994, arXiv:hep-ph/0112317), report a quaternionic replacement for Dirac's equation giving class 1 point-like partons with correct charges and zero neutrino and u-quark masses by eigenvalue equations, and class 2 extended hadrons with no simple mass eigenvalue. Their electroweak claim is that the sector is identical to the Standard Model with the same two parameters $e$ and $\sin^2\theta_{\mathrm{wbn}}$ and needs no Higgs — so nothing is derived about the couplings and the novelty is confined to mass generation, which they link to a maximally parity-violating field. The immediate test is that the Standard Model's scalar is not optional merely because masses can be eigenvalues, since the same sector gives the $W$ and $Z$ their masses.

## Five-Sentence Summary

1. The scalar is the complex central field $\xi e_t$, its potential has a circle of minima at $|\xi|=v/\sqrt2$, and the radial mode has $m_h^2=2\beta v^2$ while the phase has no potential.
2. At the vacuum the covariant derivative is proportional to the connection, so the invariant kinetic term becomes a Proca mass term with $M_A^2=(2\pi)^2Q^2v^2$, that is $M_A=2\pi Qv$, independent of $\beta$.
3. The would-be Goldstone phase is a redundant direction removed by the unitary fixing condition, and its removal shifts the connection by exactly the gradient that becomes its longitudinal polarisation.
4. The degree-of-freedom count balances as $2+2=1+3=4$, because one scalar mode ceases to be independent and one longitudinal polarisation is gained, and the two are the same event.
5. The framework's scalar is central and cannot break $\mathrm{SU}(2)$, so the electroweak case is a gap; the Gsponer–Hurni claim removes the scalar from mass generation instead, at the cost of assuming the electroweak sector identical to the Standard Model.

## One-Sentence Version

In the biquaternion algebra the abelian Higgs mechanism is exact — a central scalar's vacuum makes the covariant derivative proportional to the connection, giving $M_A=2\pi Qv$ and a balanced $2+2=1+3$ count — but the framework's scalar is central and so cannot break $\mathrm{SU}(2)$, leaving the electroweak case as its visible gap.

## What This Simplification Omits

- The introduction's list of established, interpreted and gap items, the derivation of the covariant derivative from the minimal-coupling article, the summary, the notation table, the further reading, and most of the open questions.

Kept: the claim and the vacuum covariant derivative; the symbol list; the abelian centrality argument with both products; the circle of minima and both fluctuation modes; the prohibition on a hand-written mass term; the vacuum evaluation; the full kinetic-term computation in both norms with the $A_0$ sign caveat; both mass formulas; the three traps; the $ir'_t$ cross-check; the unitary-fixing choice with $\Gamma$; the shifted connection; the full $2+2=1+3$ count and the "same event" reading; the independence of $m_h^2$; the singlet obstruction with $\mathrm{Sd}$; the three carriers and the not-claimed sentence; the absent doublet, hypercharge and Yukawa; and the Gsponer–Hurni claim with its two parameters, classes and test.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the vacuum's selected direction, and the projection read is the mass the doublet acquires.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
