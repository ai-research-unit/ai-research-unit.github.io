# __Fermion Doubling and the Nielsen–Ninomiya Theorem in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/fermion-doubling-and-the-nielsen-ninomiya-theorem-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Putting one Dirac fermion on a lattice yields $2^{d}$ species — sixteen in four dimensions — because the naive lattice symbol $\tilde\Upsilon_\Phi(p)=a^{-1}\sum_{\imath}\sin(p_{\imath} a)e_{\imath}$ vanishes at the sixteen corners $ap_{\imath}=\pi_{A\imath}$ with entries $0$ or $\pi$, and the biquaternion framework does not evade this: the doubling is a property of the difference operator — locality, hermiticity, translation invariance and oddness about $p=0$ — not of the algebra, and the Nielsen–Ninomiya theorem forbids any lattice theory carrying a single chiral species.

**Symbols:** $\tilde\Xi$ the biquaternion field; $\tilde\nabla_\Phi=\sum_{\imath} e_{\imath}\partial/\partial R_{\imath}$ the biquaternionic gradient, $(\tilde\nabla_\Phi)^{\natural}$ its quaternion conjugate, $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ the d'Alembertian; $a$ the lattice spacing; $D_{\imath}\tilde\Xi_n=\frac{\tilde\Xi_{n+\vec u_{\imath}}-\tilde\Xi_{n-\vec u_{\imath}}}{2a}$ the symmetric difference; $p$ the momentum; $m$ the mass; $\xi$ the chirality operator element, $\xi\tilde Q=-i\tilde Q\vec e_z$, with $L,R$ the two values; $\pi_A$ the sixteen corner vectors; $\mathcal S(p)$ the propagator; $\operatorname{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. Naive discretization: one field, symmetric differences, one scalar pole condition

The dynamics is the chiral pair $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$ with massless limit $\tilde\nabla_\Phi\tilde\Xi=0$; chirality is a right action $\xi\tilde Q=-i\tilde Q\vec e_z$ of spectrum $+1,+1,-1,-1$, and the side of the action is part of the definition. On a lattice of spacing $a$ each derivative becomes the symmetric difference, and the naive action is $S_{F,L}[\tilde\Xi]=a^{4}\sum_n\operatorname{Sc}[\tilde\Xi_n^{*}\tilde\nabla_{\Phi,L}\tilde\Xi_n]$ with $\tilde\nabla_{\Phi,L}=\sum_{\imath} e_{\imath} D_{\imath}$; the mass is not a term of this one-field action but the second line of the pair. The coordinates are the frame's own, with form $\sum_{\imath} Q_{\imath}^{2}$ having all four coefficients equal: the lattice is imposed on a Euclidean coordinate.

### 2. The propagator and the sixteen poles

On a plane wave the difference carries $i\sin(p_{\imath} a)/a$, so the lattice gradient becomes $2\pi i\tilde\Upsilon_\Phi(p)$ with $\tilde\Upsilon_\Phi(p)=a^{-1}\sum_{\imath}\sin(p_{\imath} a)e_{\imath}$, whose quaternion norm $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=a^{-2}\sum_{\imath}\sin^{2}(p_{\imath} a)$ is a scalar — verified at residual $5\times10^{-15}$ over $200$ random real momenta, with rank four of left multiplication wherever the norm is nonzero. The massive propagator is $\mathcal S(p)=-\frac{1}{m^{2}+a^{-2}\sum_{\imath}\sin^{2}(p_{\imath} a)}\begin{pmatrix}m&2\pi i\tilde\Upsilon_\Phi\\2\pi i\tilde\Upsilon_\Phi^{\natural}&m\end{pmatrix}$ with $\det\mathcal P(p)=(m^{2}+a^{-2}\sum_{\imath}\sin^{2}(p_{\imath} a))^{4}$, verified at residual $0$ for the inverse and $1\times10^{-12}$ for the determinant. The denominator vanishes at $m=0$ when $\sin(p_{\imath} a)=0$ for all four directions, i.e. $ap_{\imath}=\pi_{A\imath}$ with entries $0$ or $\pi$: sixteen points, one the origin and fifteen the doublers, each a distinct species. In lattice units $a=1$ the dispersion $\sinh^{2}\omega(\vec p)=m^{2}+\sum_{\imath\in\{x,y,z\}}\sin^{2}p_{\imath}$ has eight spatial minima, and the temporal direction doubles each since $\sin^{2}(p_ta)$ has period $\pi/a$: eight spatial corners times two.

### 3. The degeneracy is of the difference operator, not of the algebra

There are no sixteen species of the field to permute: the field is one element and its symbol is one element. The pole condition is one scalar equation depending on $\sin^{2}(p_{\imath} a)$ alone, so shifting $p_{\imath}\mapsto p_{\imath}+\pi/a$ on any subset $A$ of the four directions gives $\tilde\Upsilon_\Phi(p+\pi_A/a)=a^{-1}\sum_{\imath}(-1)^{\delta_{\imath\in A}}\sin(p_{\imath} a)e_{\imath}$, reversing signs only. The sixteen poles are exactly degenerate in the free theory, and cannot be discarded in an interacting theory because the lattice conserves momentum only modulo the zone.

### 4. The Nielsen–Ninomiya theorem: a no-go for one chiral species

Take $H=\sum_{x,y}\tilde\Xi^{\dagger}(x)F(x,y)\tilde\Xi(y)$ with a conserved charge $Q$; the theorem assumes translation invariance $F(x,y)=F(x-y)$, locality (fast enough decay for continuous Fourier derivatives), hermiticity $F(x)^{\dagger}=F(-x)$, and a local, quantized, exactly conserved charge. Under these, no regularized chiral fermion theory can simultaneously have the correct global symmetry, unequal numbers of $L$ and $R$ Weyl species, the correct chiral anomaly, and an action bilinear in the Weyl fields; the proof uses Poincaré–Hopf: locality makes the Fourier transform a continuous field on the Brillouin zone, and the count of $L$ and $R$ species is a topological identity, so the numbers are equal. It does not say how many doublers appear, only that at least one partner is forced, and it is vacuous in odd dimensions, where no chirality operator anticommutes appropriately.

### 5. Every resolution sacrifices a hypothesis

Any lattice fermion formulation must give up at least one hypothesis of the theorem, or the bilinear form of the action:

| Route | What it sacrifices |
| --- | --- |
| Wilson | adds a second-difference term; doublers get mass of order $1/a$, chiral symmetry explicitly broken |
| Ginsparg–Wilson | keeps only a remnant $\{D,\xi\}=aD\xi D$ in place of the continuum anticommutator |
| Domain wall | extra dimension; bulk mass breaks the value explicitly, restored as the dimension grows |
| Staggered (Kogut–Susskind) | sixteen tastes reduced to four, leaving only a discrete remnant of translation symmetry |
| Twisted-mass Wilson | adds a chirally twisted mass; twist protects a remnant of chiral symmetry |
| Symmetric mass generation | non-perturbative, gaps mirror fermions without breaking symmetries, evading the bilinear assumption |
| Non-local (perfect, SLAC, Stacey) | discontinuous propagator; non-local |
| One-sided differences | non-hermitian, so the hermiticity hypothesis fails; non-covariant and hard to renormalize |

What survives with experimental consequences is the correct anomaly structure in lattice QCD and the impossibility of a chirally invariant lattice discretization of a chiral connection theory. The framework supplies a continuum equation and a multivector structure whose natural discretization is the staggered one; it does not supply a lattice, a chirally invariant lattice formulation, a resolution of the doubling, or any modification of the theorem. Not claimed: no evasion of Nielsen–Ninomiya, and the one positive structural point — the biquaternion field sitting in the even part of a Dirac–Kähler multivector — is a proximity, not a solution.

## Five-Sentence Summary

1. Naive discretization replaces each derivative by a symmetric difference, giving the symbol $\tilde\Upsilon_\Phi(p)=a^{-1}\sum_{\imath}\sin(p_{\imath} a)e_{\imath}$.
2. Its scalar norm vanishes at the sixteen corners $ap_{\imath}=\pi_{A\imath}$, giving one species and fifteen doublers, eight spatial minima doubled by the temporal direction.
3. The degeneracy follows from the scalar pole condition and sign reversals, so it belongs to the difference operator and not to the biquaternion algebra.
4. Nielsen–Ninomiya forbids a single chiral species under translation invariance, locality, hermiticity and a conserved local charge, with equality of $L$ and $R$ counts as a topological identity.
5. Every known resolution instead gives up one hypothesis, and the framework itself evades nothing.

## One-Sentence Version

Lattice fermions double because the symmetric-difference symbol vanishes at sixteen zone corners, and no biquaternion structure evades the topological theorem that forces chiral partners.

## What This Simplification Omits

- The introduction's operator conventions; the taste-permutation discussion in full; the proof of the theorem; the Dirac–Kähler and index-theoretic remarks; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the naive action; the propagator with its verification residuals; the pole count and dispersion; the operator-not-algebra statement; the theorem's hypotheses and content; and the resolution table with what the framework does not supply.
