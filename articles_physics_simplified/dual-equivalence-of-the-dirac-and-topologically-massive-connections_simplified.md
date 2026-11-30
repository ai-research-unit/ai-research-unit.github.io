# __Dual Equivalence of the Dirac and Topologically Massive Connections (simplified)__

----> <a href="../articles_physics/dual-equivalence-of-the-dirac-and-topologically-massive-connections.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A first-order parent action, linear in an auxiliary dual potential and quadratic in the Dirac field, yields either the Dirac Lagrangian in the vector representation or a second-order theory for the dual potential whose mass term carries one derivative and one power of the mass — the hallmark of a topological mass — so the topological mass of the connection and the phase mass of the Dirac field are the same object read in the two reductions.

**Symbols:** $G_\imath$ the Dirac field in the vector representation (the s-vector, a complex four-vector), $H_\imath$ the dual potential (complex four-vector), $B_\imath$ the three-dimensional complex potential, $A_\imath$ the electromagnetic potential, $\xi$ the scalar of the three-dimensional split with $G_\imath=G_{\mathrm{tr},\imath}-j_\imath\xi$; $m$ the mass, $a$ the $a$-term's coupling, $e$ the charge, $j$ the unit vector with $j\cdot j=-1$; $\check c_{\jmath\imath k}$ the structure constants of the algebra, $\check\varepsilon_{\jmath\imath k}=\sum_\rho\varepsilon_{\jmath\imath k\rho}j_\rho$ the slice's Levi-Civita symbol, $\epsilon=(1,-1,-1,-1)$ the sign vector; $\tilde\nabla_\Phi$ the gradient, $\Box_\Phi$ the d'Alembertian, $\Gamma$ the chirality, $G_{\mathrm R},G_{\mathrm L}$ the chiral parts; $p_{+,\imath\jmath}=\epsilon_\imath\delta_{\imath\jmath}+j_\imath j_\jmath$ the transverse projector; $\nu_m=\frac{mc}{h}$; $\theta_{\mathrm{wln}}=\int(eA_\jmath+mK_\jmath)\mathrm{d}x_\jmath$ the Wilson-type phase, $U_{\mathrm{vec}}$ the reconstructed vector.

## The Load-Bearing Ideas

### 1. Two kinds of mass, and one parent action between them

| mass | order | where it sits | its signature |
| --- | --- | --- | --- |
| Proca | second | a scalar term $\mu^{2}\sum_\imath\varepsilon_\imath A_\imath A_\imath$ in the Lagrangian | a Klein–Gordon factor in the propagator |
| Dirac / topological | first | a term coupling the field to its conjugate, relating the two chiral parts | one derivative and one power of the mass |

The parent action $S_{GH}=\int[(G_\jmath+\frac12H_\jmath)^{*}i\check c_{\jmath\imath k}\tilde\nabla_{\Phi,\imath,ea}H_\imath-(\tilde\nabla_{\Phi,\imath,ea}H_\jmath)^{*}i\check c_{\jmath\imath k}(\cdots)]$ is linear in the auxiliary field and quadratic in $G$, with the same $\check c$ contracting the Dirac field, the auxiliary field and the derivative. Eliminating $H_\imath$ leaves the Dirac Lagrangian in the vector representation, where the mass couples $G$ to $G^{*}$ — the two chiral parts — which is why the s-vector is not a pair of independent complex vectors. Eliminating $G_\jmath$ gives $(m-a)G_\imath=\sum\epsilon\epsilon(\tilde\nabla_{\Phi,\imath,ea}H_\jmath)^{*}i\check c_{\jmath\imath k}$, and substituting back leaves a second-order Lagrangian for $H_\imath$ with $1/(m-a)$ and a term with one derivative and no mass, the cubic form of the companion article. At $a=e=0$ its mass term carries one derivative and one power of $m$ — the hallmark of a topological mass, and the reason the two actions are called dual.

### 2. The three-dimensional reduction gives Maxwell plus Chern–Simons

The three-dimensional version separates the scalar first, taking the duality between $(G_\imath;\xi)$ and $(B_\imath;\xi)$ with the same $\xi$; varying $B_\imath$ returns the Dirac Lagrangian with $A_\imath=0$ and $G_\imath=G_{\mathrm{tr},\imath}-j_\imath\xi$, while varying $G_\jmath$ and substituting leaves $\mathcal L_G=-\frac{1}{4m}\sum\epsilon\epsilon F_{\imath k}F_{\imath k}+\frac14\sum\epsilon\epsilon\epsilon\,\check\varepsilon_{\jmath\imath k}(\cdots)$, Maxwell plus a Chern–Simons mass: first order in the derivative, one power of the mass, one Levi-Civita symbol of the slice. Its equation is $\sum_\jmath\epsilon_\jmath\partial F_{\jmath\imath}/\partial x_\jmath+\frac{m}{2}\sum_{\jmath,k}\epsilon_\jmath\epsilon_\imath\check\varepsilon_{\imath\jmath k}F^{*}_{\jmath k}=0$, and the scalar obeys its own massive equation, decoupled from $B$. The normalisation is the source's: the mass appears in the denominator of the Maxwell term and in the numerator of the Chern–Simons term.

### 3. Why the mass is topological

The Lagrangian is not invariant under the dual potential's redundancy $B_\imath\mapsto B_\imath+p_{+,\imath\jmath}\partial\Theta/\partial x_\jmath$ while the equations are: the mass term changes by a total derivative only, the Levi-Civita part of $\check c$ dying against the symmetric second derivative, and the surviving component being the one along $j$, where the condition is the wave equation $\check c_{\jmath\imath k}\partial^{2}\Theta/\partial x_\imath\partial x_\imath=\epsilon_\jmath j_\jmath\sum_\imath\epsilon_\imath\partial^{2}\Theta/\partial x_\imath^{2}$. There is also no Bianchi identity, because $\check c$ contains the antisymmetric (Lie) and the symmetric (Jordan) parts, so the two-form built from the potential is not the curl of anything. The symmetric part matters for reading the reduction: a sum over an antisymmetric $X$ vanishes, so the $r_t^{\prime}$ part is invisible to a field strength contracted with one.

### 4. The self-dual field strength carries three entries, not six

The two-form $H_{\imath\jmath}=\sum_\imath\epsilon_\imath G^{*}_\imath\check c_{k\imath\jmath}$ is not antisymmetric; it splits as $H_{(\imath\jmath)}=-\xi^{*}\epsilon_\imath\delta_{\imath\jmath}$ plus $H_{[\imath\jmath]}=-\frac{i}{2}\sum_{k,\rho}\varepsilon_{\imath\jmath k\rho}H_{[k\rho]}$ with $\xi^{*}=G^{*}\cdot j$. The symmetric part is pure trace — the signed scalar times the diagonal weight and nothing else — and the dual returns the same object, so half of the six entries are dependent: the map $G^{*}\mapsto H_{[\imath\jmath]}$ has complex rank three, verified, and the inverse reconstruction is $G^{*}_\imath=+\sum_\jmath\epsilon_\jmath H_{\imath\jmath}j_\jmath$. These signs are fixed and not conventional, with $\check c=(r_t^{\prime}-i\varepsilon)j$ and $j=(0,0,0,-1)$ as the corpus has them. The same construction runs backwards from the auxiliary potential: $H_{[\imath\jmath]}=\frac{i}{2(m-a)}\sum\epsilon\epsilon C_{\imath k\rho\jmath}F_{k\rho}$ with $C_{\imath\jmath k\rho}=t^{\prime}_{\imath\jmath k\rho}-i\varepsilon_{\imath\jmath k\rho}$, anti-self-dual for the same reason.

### 5. The mass is a non-integrable phase, like the charge

The mass enters as a shift of the covariant derivative, exactly as the charge does: the two chiral equations read $\sum\epsilon\epsilon\check c[\partial/\partial x_\jmath+i(eA_\jmath+mK_\jmath)]^{*}G_{\mathrm R,\imath}=0$ and the same without the star on $G_{\mathrm L}$, and the conjugation on the first line is what makes the mass phase of $G_{\mathrm R}$ the conjugate of that of $G_{\mathrm L}$. The shift integrates to a path-dependent phase, $G_{\mathrm R,\imath}=G_{0,\mathrm R,\imath}\exp(-i\theta^{*}_{\mathrm{wln}})$ and $G_{\mathrm L,\imath}=G_{0,\mathrm L,\imath}\exp(i\theta_{\mathrm{wln}})$ with $\theta_{\mathrm{wln}}=\int(eA_\jmath+mK_\jmath)\mathrm{d}x_\jmath\in\mathbb R$. The reconstructed $U_{\mathrm{vec},\imath}$, built from the two chiral parts as two currents weighted by the two chiral cross-norms, is form-invariant under the map, and the same vector appears in the derivative shift and in the reconstruction of the field from the two-form. So the topological mass and the phase mass are the same object read in the two reductions: in both, the mass is a first-order coupling carried by a direction-dependent shift.

### 6. What the equivalence is and is not

It is a duality of the strong–weak type, the source's reason being that a duality typically exchanges the regimes, $g\mapsto1/g$, so a weak-coupling description in one variable is a strong-coupling description in the other. It is not a new solution of either theory: it relates the descriptions, not the dynamics, and a solution of the Dirac equation maps to a solution of the connection equation and conversely. It is classical — both reductions are statements about actions and their variations, the source says "at least classically", and says nothing about the quantum theory.

## Five-Sentence Summary

1. Two kinds of mass exist, the Proca second-order scalar and the Dirac first-order one that couples the field to its conjugate, and a single parent action linear in an auxiliary potential yields either by one elimination.
2. Eliminating the auxiliary field gives the Dirac Lagrangian, and eliminating the Dirac field gives a second-order theory whose mass term carries one derivative and one power of the mass — the topological signature.
3. In three dimensions the same elimination gives Maxwell plus a Chern–Simons mass, first order in the derivative, with the equation $\sum\epsilon\partial F+\frac{m}{2}\sum\epsilon\epsilon\check\varepsilon F^{*}=0$ and a decoupled scalar.
4. The mass is topological because the Lagrangian changes by a total derivative under the dual potential's redundancy while the equations do not, and there is no Bianchi identity since $\check c$ has a symmetric part.
5. The two-form has complex rank three rather than six, and the mass is a path-dependent phase shift of the covariant derivative — so the connection's topological mass and the field's phase mass are one object in two reductions, related by a strong–weak duality of descriptions, not of dynamics.

## One-Sentence Version

Eliminating one field or the other from a linear-in-auxiliary first-order parent action produces either the Dirac Lagrangian with its conjugate-coupled mass or a Maxwell-plus-Chern–Simons theory with a one-derivative mass term, which is why the topological mass of the connection and the phase mass of the Dirac field are the same object seen in the two reductions.

## What This Simplification Omits

- The generator and chirality algebra, the bilinear identities of the s-vector, the explicit Lagrangian expansions, the two-sided Dirac equation and its chiral identifications, the open questions and the notation table.

Kept: the claim; the symbol list; the two-mass table and the parent action with both eliminations and the topological hallmark; the three-dimensional reduction with the Chern–Simons form and equation; the topological-mass arguments with the total-derivative redundancy and the absent Bianchi identity; the rank-three self-dual strength with its split and inverse; the mass-as-phase section with the phase integral and form invariance; and the is/is-not list.
