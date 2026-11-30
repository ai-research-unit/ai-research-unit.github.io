# __The Quantum Apparatus of the Electroweak Particular Cases: Five Propagators, Four Ghost Pairs and One Parameter__

----> <a href="../articles_physics_simplified/the-quantum-apparatus-of-the-electroweak-particular-cases-five-propagators-four-ghost-pairs-and-one-parameter_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The electroweak particular cases have a broken phase, a fixing and ghosts. **What is the apparatus, counted once, that every worked article in this category uses?**

**The answer.**

$$
\boxed{\;\text{five propagator types, four ghost pairs, four gauge parameters or one common }\zeta,\text{ and the Goldstone equivalence theorem as the physical statement.}\;}
$$

**Two statements.** **The apparatus is borrowed, not derived here**: the fixing, the $R_\xi$ conditions and the ghost determinant are [*Fixing the Representative*](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html)'s, and this section is the inventory that lets the later articles cite one place. **And the inventory is not a second derivation**: what is counted here is what that article proves, with the measured masses of the broken phase in place of the symbolic $M$.

**The scope.** The electroweak theory below $M_{\mathrm{VR}}$, in the physical basis $(W_1,W_2,W_3,B)$ rotated to $(W^\pm,Z,A)$, with the doublet's three Goldstones and the Higgs. **The fermion propagators are the matter sector's** and are not part of this gauge-and-scalar count.

**Position.** The apparatus article of *Biquaternion Universe Electroweak Force: Particular Cases*. The derivation is the parent's; the count is this category's.

## The Five Propagator Types

**One formula covers the family.** With $\Pi\equiv-\sum_{\imath}p_{\imath}p_{\imath}$ the positive invariant and

$$
P_{\imath\jmath}=\delta_{\imath\jmath}+\frac{p_{\imath}p_{\jmath}}{\Pi},
\qquad
L_{\imath\jmath}=-\frac{p_{\imath}p_{\jmath}}{\Pi},
$$

**the propagator is**

$$
D_{\imath\jmath}(p)=\frac{P_{\imath\jmath}}{\Pi-M^{2}}+\frac{\zeta\,L_{\imath\jmath}}{\Pi-\zeta M^{2}}.
$$

**The five types are the five fields the formula covers.**

| field | propagator | pole |
| --- | --- | --- |
| massive vector | $\dfrac{P_{\imath\jmath}}{\Pi-M^{2}}+\dfrac{\zeta L_{\imath\jmath}}{\Pi-\zeta M^{2}}$ | $\Pi=M^{2}$, $\Pi=\zeta M^{2}$ |
| photon | $\dfrac{P_{\imath\jmath}}{\Pi}+\dfrac{\zeta_A L_{\imath\jmath}}{\Pi}$ | $\Pi=0$ only |
| Goldstone | $\dfrac{1}{\Pi-\zeta M^{2}}$ | $\Pi=\zeta M^{2}$ |
| ghost | $\dfrac{1}{\Pi-\zeta M^{2}}$ | $\Pi=\zeta M^{2}$ |
| physical scalar | $\dfrac{1}{\Pi-M_H^{2}}$ | $\Pi=M_H^{2}$ |

**The massive vector type is realised three times**, by $W^{+}$, $W^{-}$ and $Z$; the photon once; the Goldstone three times, two charged and one neutral; the ghost four times, two charged, one neutral and one photon; the physical scalar once. **The physical count is $12$**: three massive vectors at three polarisations each, the photon at two and the Higgs at one. **The three Goldstones and four ghosts are unphysical**; they are the price of a propagator and appear only inside loops.

**The photon is the $M=0$ case of the same formula.** Its longitudinal term is $\zeta_A L_{\imath\jmath}/\Pi$, and the pole at $\Pi=0$ is the only one; the photon has no $\zeta$-pole because it has no mass to make one. **The transverse residue at $\Pi=M^{2}$ is $P_{\imath\jmath}$ and carries no $\zeta$**, while the longitudinal pole at $\Pi=\zeta M^{2}$ is unphysical, so the mass shell is representative-independent.

## The Four Ghost Pairs

**The ghost sector is the Faddeev--Popov determinant of four functionals.**

$$
G_{a}=\partial\!\cdot\!W_{a}-\zeta M_W\xi_{a}\quad(a=1,2),
\qquad
G^{Z}=\partial\!\cdot\!Z-\zeta M_Z\xi_{0},
\qquad
G^{A}=\partial\!\cdot\!A.
$$

**Four functionals, four parameters if they are weighted independently, one if a common $\zeta$ is used.** The first two are the charged pair, the third is the neutral, and the fourth is the photon's ordinary Lorenz condition. **The $-\zeta M\xi$ insertion is the one addition the electroweak theory makes to the Yang--Mills functional**, and it does two jobs at once: it gives the Goldstone a mass $\zeta M^{2}$ and cancels the derivative mixing between the Goldstone and the vector that ate it.

**The ghosts are four pairs**, $c_{\pm}$ with multiplicity two, $c^{Z}$ with multiplicity one, and $c^{A}$ with multiplicity one. **Their masses follow the Goldstones**: $\zeta M_W^{2}$ for the charged pair, $\zeta M_Z^{2}$ for the neutral, and $0$ for the photon's ghost. **The zero is the statement that $\mathrm{U}(1)_{\mathrm{em}}$ is unbroken**, and the determinant of the neutral ghost mass matrix vanishes identically for every $\zeta$.

**The relative minus of a closed ghost loop is the measure's**, not the propagator's. **The ghost number is $+1$ for $c$ and $-1$ for $\bar c$**, and the ghost fields live in the Grassmann envelope $\mathbb{B}\otimes\Lambda$, not in $\mathbb{B}$ itself.

## The One Parameter

**$\zeta$ is not a physical parameter, but it is renormalised.** Three things move with it — the Goldstone mass, the ghost mass and the position of the longitudinal pole — and none of them appears in an $S$-matrix element. **A calculation that quotes one of them as a result has quoted a coordinate.**

**The three standard limits are the reason the family is used.**

- At $\zeta=1$ the propagator is diagonal in the Lorentz indices, the Goldstone and ghost have mass $M$, and the $\zeta$-cancellation is between fields of equal mass. **This is the Feynman--'t Hooft condition.**
- At $\zeta=0$ the longitudinal term is absent, the Goldstone and ghost become massless, and their poles move to $\Pi=0$. **This is the Landau condition**, the best representative for ultraviolet questions.
- At $\zeta\to\infty$ the vector propagator tends to the Proca form, and the Goldstone and ghost masses diverge and decouple. **This is the unitary condition**, exact for tree-level questions about the physical spectrum and wrong for loops.

**The unitary limit is exact because $p_{\imath}p_{\jmath}=-\Pi L_{\imath\jmath}$.** The deviation at finite $\zeta$ is $\Pi L_{\imath\jmath}/(M^{2}(\Pi-\zeta M^{2}))$, of order $1/\zeta$ and not of order of the off-shellness. **The Proca propagator is therefore the $\zeta\to\infty$ limit and not a separate object.**

## The Goldstone Equivalence Theorem

**The physical content of the construction is one property of the longitudinal polarisation vector.** At high energy, an external longitudinal $W$ or $Z$ is equivalent to the corresponding Goldstone, up to corrections of order $M/E$. **The theorem is the reason the Goldstones can be counted as degrees of freedom without being observed**, and it is the statement that the $R_\xi$ apparatus is a coordinate system on the same physics.

**The $\zeta$-pole is shared by the Goldstone and the ghost**, at $\Pi=\zeta M^{2}$, and at $\zeta=1$ all three poles coincide with the physical one. **That is the structural reason the $\zeta$-dependent parts cancel in loops**, and it is a statement about pole positions rather than about diagrams.

**The equivalence theorem is not a new vertex.** It is a relation between amplitudes, and it holds because the longitudinal polarisation vector grows with energy while the Goldstone coupling does not. **The apparatus that makes it manifest is the five-propagator table above**, and the theorem is the reason the table's unphysical entries are allowed to exist.

## What the Section Does Not Do

**It does not re-derive the fixing.** The Faddeev--Popov identity, the ghost action and the $R_\xi$ propagator are the parent article's; this section counts them.

**It does not add a sixth propagator type.** The fermions are the matter sector's, and the Higgs is the physical scalar already counted. **A "fermion propagator" here would be a different sector's line**, not a sixth gauge-and-scalar type.

**It does not make $\zeta$ physical.** The parameter is a coordinate, and the physical spectrum is the same at every $\zeta$; the section records that and does not promote the $\zeta$-pole to a particle.

## Checks

1. The five propagator types are massive vector, photon, Goldstone, ghost and physical scalar.
2. The massive vector is realised three times, the Goldstone three times, the ghost four times.
3. The physical count is $12$.
4. The four functionals give four ghost pairs: two charged, one neutral, one photon.
5. The ghost masses follow the Goldstones, and the photon ghost is massless.
6. The physical residue at $\Pi=M^{2}$ carries no $\zeta$.
7. The three limits are Feynman--'t Hooft, Landau and unitary.
8. The equivalence theorem relates longitudinal vectors to Goldstones up to $M/E$.

## Summary

**The electroweak apparatus is five propagator types, four ghost pairs and one parameter.** The five are the massive vector, the photon, the Goldstone, the ghost and the physical scalar; the four ghost pairs are charged, neutral and photonic; the parameter is $\zeta$, a coordinate whose pole is shared by the Goldstone and the ghost and whose physical residue is fixed. **The apparatus is borrowed from the parent article and counted here once**, and the Goldstone equivalence theorem is the statement that the unphysical entries are a coordinate system on the same physics.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Pi$ | the positive momentum invariant, $M^{2}$ on shell |
| $P,L$ | the transverse and longitudinal projectors |
| $\zeta$ | the $R_\xi$ gauge parameter |
| $\xi_{a},\xi_{0}$ | the charged and neutral Goldstones |
| $c_{\pm},c^{Z},c^{A}$ | the four ghost pairs |

## Further Reading

- [Fixing the Representative in the Electroweak Theory](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html). The derivation of the fixing, the ghosts and the propagators.
- [Electroweak Symmetry Breaking](electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html). The masses and the $12=12$ count.
- [The Yang--Mills Path Integral and the Faddeev--Popov Procedure](the-yang-mills-path-integral-and-the-faddeev-popov-procedure-in-biquaternionic-form.html). The general ghost construction.
- [Biquaternion Universe Electroweak Force: Particular Cases](../physics.html). The category.
