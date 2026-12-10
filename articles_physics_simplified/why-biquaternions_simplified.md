# __Why Biquaternions? (simplified)__

----> <a href="../articles_physics/why-biquaternions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ (the complexification of the quaternions over the reals) writes three bodies of physics — relativity, wave mechanics, and the fluid physics of the Dirac field — with one product, one element per point, one element per field and one element per derivative, and no matrix, column, minimal ideal, projector or basis anywhere in the equations.

The claim is about pertinence, not novelty: the framework predicts no number the standard formalism does not predict. What it offers is economy of one specific kind, and the article's own summary of the objection is that it is a reformulation — a claim the corpus accepts.

## The Load-Bearing Ideas

### 1. One algebra, eight coordinates, one unit

An element is $\tilde Q=Q_t e_t+\vec Q=Q_t e_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$, with complex coefficients $Q_{\imath}=q_{\imath}+iq'_{\imath}$ ($q_{\imath}$ the coefficient of $e_{\imath}$, $q'_{\imath}$ the coefficient of $ie_{\imath}$; the prime marks the slot carrying the central imaginary $i$, $i^{2}=-1$). The basis multiplies as the quaternions do: $e_t=1$ (the real unit), $\vec e_x^{2}=\vec e_y^{2}=\vec e_z^{2}=-e_t$ (the three quaternion units), and $\vec e_x\vec e_y=\vec e_z$ with its cyclic permutations. Every product in the article is this product.

The four coefficients are lengths and share one unit: $e_t=1$ means the temporal unit is the identity, so no constant stands between the temporal and the spatial coefficients. The corpus writes $r'_t$ (the temporal coordinate) where the standard formalism writes $t$. Every element splits uniquely into an anti-Hermitian part and a Hermitian part, $\mathbb{B}=\mathbb{B}_{\Phi}\oplus\mathbb{B}_{\Psi}$: $\mathbb{B}_{\Phi}$ (the material sector) carries the spacetime directions, the gradient, the four-velocity and the electric part of a field strength; $\mathbb{B}_{\Psi}$ (the informational sector) carries the observables, the magnetic part, and the states, which are its positive elements of trace one and form the Bloch ball. An equation of motion is one sector acting on the field by left multiplication, and the reading of the result is the other sector's business.

### 2. Relativity is a chapter of the multiplication table

The interval between two nearby points is the quaternionic norm of the displacement,

$$
ds^{2}=\langle d\tilde R_{\Phi}\rangle_{\natural}=d\tilde R_{\Phi}d\tilde R_{\Phi}^{\natural}=-d{r'_{t}}^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2},
$$

with ${}^{\natural}$ the quaternion conjugation. The Lorentzian minus is $i^{2}$: nothing else supplies it. The metric is the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$, diagonal with all four coefficients $+1$, read off the multiplication table and the same in both frames; no index is raised, and the minus appears once, in the square of the temporal direction.

A unit element $\tilde U$ acts by $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{\natural}$, and because the norm is a central scalar it passes through the factors: the action preserves the norm when $\langle\tilde U\rangle_{\natural}=1$. The converse is the interesting direction: ask which group the algebra forces when the norm is to be preserved, and the answer is the Lorentz group. Lorentz invariance is therefore not an input to be checked afterwards but a property of the multiplication. The four-velocity is $\tilde V_{\Phi}=\gamma(i\,e_t+\vec v)$ with $\tilde V_{\Phi}\tilde V_{\Phi}^{\natural}=-1$, so the mass shell and the four-force constraints are statements about one element and its norm.

Maxwell's four equations collapse into one, $\tilde\nabla_{\Phi}\tilde F=-Z\tilde J_{\Phi}$, with the field strength $\tilde F=i(\vec E+i\vec B)$ and the source one element. Read on the coefficients, the one equation is four: the scalar part of the product carries the two divergence equations and the vector part the two curl equations. The wave operator comes free, because the product of the gradient with its conjugate is central and scalar, $\tilde\nabla_{\Phi}(\tilde\nabla_{\Phi})^{\natural}=\Box_{\Phi}$; applying the conjugate gradient to Maxwell gives the wave equation for $\tilde F$ and, at the same stroke, the continuity of the current as the vanishing scalar part of the same product.

### 3. Wave mechanics is the same product at two orders

The Schrödinger equation is

$$
i\frac{1}{2\pi}\,\frac{\partial}{\partial r'_t}\tilde\Xi=\tilde H_{\Psi}\tilde\Xi, \qquad \tilde H_{\Psi}=h_t e_t+i\vec h_{\Psi}\in\mathbb{B}_{\Psi},
$$

with the Hamiltonian an element of the informational sector, the state $\tilde\Xi$ an element of the full algebra. Dividing by the central unit $i\frac{1}{2\pi}$ gives a second writing, $\partial_{\tilde r'_t}\tilde\Xi=2\pi(-i\tilde H_{\Psi})\tilde\Xi$ with $-i\tilde H_{\Psi}\in\mathbb{B}_{\Phi}$. The first writing names an observable, an energy in the informational sector; the second names a generator, an anti-Hermitian element of the material sector. They are one equation: the centrality of $i$ converts the one into the other exactly.

The Klein–Gordon equation is the same product squared, $\bigl(\tilde\nabla_{\Phi}(\tilde\nabla_{\Phi})^{\natural}-4\pi^{2}\nu_m^{2}\bigr)\tilde\Xi=0$ with $\nu_m=m$ (the mass wave number). Since $\Box_{\Phi}$ is central and scalar, the one equation holds coefficient by coefficient and mixes no two. The Schrödinger equation is first order in $r'_t$ and singles out one branch; the Klein–Gordon equation is second order and keeps both, which is why the negative-frequency sector exists at all.

Off the zero-divisor cone every element factors into four pieces, $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ — a scale $\varrho$, a central phase $\theta_{\mathrm{pha}}$, a boost $\tilde U_{\Psi,\mathrm b}$ and a spatial rotor $\tilde u_{\mathrm r}$ — and the derivative separates into four brackets with no remainder. In the scalar case the four collapse to two, a continuity equation for the density and a Hamilton–Jacobi equation with a quantum potential: Madelung's pair.

### 4. The Dirac field: one element, four brackets, Takabayasi's four equations

The Dirac field is one element $\tilde\Xi$ with four complex coefficients — the count a four-component column carries, with the object changed rather than the count. The equation is the chiral pair

$$
\tilde\nabla_{\Phi}\tilde\Xi_{R}=2\pi\nu_m\tilde\Xi_{L}, \qquad (\tilde\nabla_{\Phi})^{\natural}\tilde\Xi_{L}=2\pi\nu_m\tilde\Xi_{R}.
$$

The derivative multiplies on the left, and a product takes the value of its right factor, so a left multiplier cannot carry one part of the field into the other; read as two equations for two independent fields, the pair forces both to vanish. That is obstruction O22: multiplication is chirality-blind. The exchange of the two parts is carried on the right, by an invertible element $i\vec v$ (with $\vec v$ perpendicular to the axis) or by the coefficient conjugation, and the mass is its only home.

With the field in polar form, the derivative is $\tilde\Xi$ times a sum of four brackets, of four types:

| Bracket | Type | Zero when |
|---|---|---|
| $\tfrac12\partial_{\imath}\ln\rho_{\mathrm{num}}$ | real central scalar | the density is constant |
| $i\,\partial_{\imath}\theta_{\mathrm{pha}}$ | central imaginary | the angle is constant |
| $\tilde u_{\mathrm r}^{-1}\bigl(\tilde U_{\Psi,\mathrm b}^{-1}\partial_{\imath}\tilde U_{\Psi,\mathrm b}\bigr)\tilde u_{\mathrm r}$ | Hermitian | the boost is constant |
| $\tilde u_{\mathrm r}^{-1}\partial_{\imath}\tilde u_{\mathrm r}$ | real vector part | the rotor is constant |

These four are Takabayasi's four equations, one for one: the continuity equation for the density (1′), the guidance equation whose gradient is the momentum element (3′), the velocity transport, the logarithmic derivative of the boost (11′), and the spin transport, the precession of the spin direction (12′). The current and the spin read different factors: the velocity is $\tilde V_{\Phi}=i\,\tilde U_{\Psi,\mathrm b}^{-2}$, the current $\tilde J_{\Phi}=\rho_{\mathrm{num}}\tilde V_{\Phi}$, and the spin direction $\vec u_s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$ is the rotor's image of a declared axis; the phase is read by neither. The Gordon split separates the convection term (the central direction) from the spin term (the bivector direction), and the second fixes the tree-level gyromagnetic factor at $g=2$. The velocity's one-form is not closed in general: the vorticity $\omega_{\imath\jmath}=\partial_{\imath}v_{\Phi,\jmath}-\partial_{\jmath}v_{\Phi,\imath}$ is the antisymmetrised gradient of the frame, vanishing exactly where the frame is constant. Around a nodal line the circulation is quantised, $\oint\vec v\cdot d\vec l=\frac{1}{\nu_m}n$, with $n$ the degree of the phase map and independent of the loop's shape.

The convergence outside is evidence, and the article states its strength. Takabayasi (1952, 1957), the de Broglie–Bohm programme (Bohm 1952; Bohm, Schiller and Tiomno 1955; Holland 1993) and Hestenes found the same fluid in three different languages; spacetime algebra, Clifford analysis, Daviau and the algebraic-spinor tradition found the same object. The independence must not be overstated: two of the papers are of 1952 and Hestenes cites Takabayasi, so the convergence lies inside one school. Fabbri's *Dirac hydrodynamics in 19 forms* (2023) exhibits nineteen minimal fluid systems each equivalent to the Dirac equation; the algebra explains why a family exists — four brackets in four subspaces and no canonical closing rule — though not why the first tabulation has nineteen members.

### 5. The reach and the ceiling

The vector units of the material sector span $\mathfrak{su}(2)$, so a connection with values in $\mathfrak{su}(2)$ is a connection on the algebra itself, and instantons and solitons follow from the same product. The ceiling is exact: the algebra reaches $\mathrm{SU}(2)$ and not $\mathrm{SU}(3)$, so a three-valued index is outside the carrier; the weak isospin fits, the strong interaction does not. Antimatter is resolved as quantum field theory resolves it: if the modes commuted the energy would be unbounded below, and the anticommutator makes the negative-frequency modes positive-energy antiparticles. Imaginary time is a coordinate here, not a trick: the material time is $ir'_t$, so the continuation $r'_t\mapsto t'+i\beta$ of the KMS condition is a translation along the algebra's own temporal direction. The entropy functional $\mathcal{S}(\tilde\varsigma_{\Psi})=-2\,\mathrm{Sc}(\tilde\varsigma_{\Psi}\log\tilde\varsigma_{\Psi})$ vanishes exactly on the null cone and is maximal at the maximally mixed state. Gravity is a programme, not a result: linearised gravity and gravitational waves are written in the algebra, and curved spacetime and the tetrad remain open.

### 6. The price

The algebra is blind to chirality, so a direction must be declared once by a unit vector $\vec u$ (real, of square $\vec u^{2}=-e_t$), and a different $\vec u$ gives a different split. This is where the framework pays most visibly: the weak interaction distinguishes left from right, so the physics contains a direction, and in a gamma display that direction sits inside the array unnamed — exactly one of the three Pauli matrices is real and diagonal, so the decision is taken when the arrays are written. The coefficient array writes none: its diagonal basis operators are the four squares $e_te_t,\vec e_x\vec e_x,\vec e_y\vec e_y,\vec e_z\vec e_z$, and no slot is privileged. This settles the difference between $1+3$ and $2+2$: the biquaternion is scalar plus vector by its own structure, while the split into two copies of $\mathbb{C}^2$ arises only from a Peirce choice and imports the direction $\vec u$.

The polar word exists on the $N$-regular set, the elements whose quaternionic norm does not vanish; the excluded set is larger than the nodal set, since a part of definite value lies on the cone at every amplitude. What fails there is the reading, not the equation: the pair, the current and the spin need no word. The flow does not preserve the cone, because the mass couples the two chiral pieces. A numerical check fixes the statement: in the $2\times2$ image, with a Gaussian packet of width $2$ and the other chiral piece $0$ at $t=0$, on a periodic grid of $512$ points spanning $40$, with $2\pi\nu_m=1$ and step $5\times10^{-4}$, the modulus of the determinant is $0$ at $t=0$, $0.196$ at $t=0.2$ and $0.369$ at $t=0.4$; halving the step moves the last two by less than $10^{-8}$, doubling the grid by less than $2\times10^{-5}$, and $\nu_m=0$ leaves the value at $0$ for all time.

## What the Article Does Not Claim

- It does not predict a number the standard formalism does not predict. The parity list is the corpus's own: the Bloch ball, the Born rule and the projective update; the interval, the mass shell and the four-force constraints; Maxwell and Dirac as transcriptions; the hydrogen spectrum, the Casimir force, the Unruh temperature and the Bell bounds.
- It does not claim that nature uses biquaternions. It claims that this algebra is the natural home for the structures the traditions found; a convergence of derivations is evidence that the carrier is natural, not that it is physical.
- It does not claim the two writings of the Schrödinger equation are two dynamics: they are one equation.
- It does not claim that the domain of the polar word is invariant under the flow; it claims the algebraic form of the condition, not its conservation.
- It does not claim a gravity result, a strong group, or a closing condition for the four brackets.

## Five-Sentence Summary

1. The biquaternion algebra writes relativity, wave mechanics and the spin-half fluid with one product and one element per role, with no matrix, column, ideal or projector.
2. Relativity is a chapter of the multiplication table: the interval is the quaternionic norm, the Lorentzian minus is $i^{2}$, the metric is the unit metric $(1,1,1,1)$, the Lorentz group is the group the norm forces, and Maxwell's four equations are one equation whose types are the four.
3. Wave mechanics uses the same product at both orders: the Schrödinger equation is left multiplication by a Hermitian element of the informational sector with its anti-Hermitian mirror as the second writing, and the Klein–Gordon equation is the product of the gradient with its conjugate minus the mass term.
4. The Dirac field is where the algebra pays: the derivative multiplies on the left and cannot tell the two chiral parts apart, the mass alone carries the exchange and sits on the right, and the four brackets of the polar word are Takabayasi's continuity, guidance, velocity transport and spin transport.
5. The reach is $\mathrm{SU}(2)$, antimatter, KMS with imaginary time as a coordinate and a gravitational programme, while the ceiling is no $\mathrm{SU}(3)$, no curved spacetime and no new number; the price is a declared chirality direction and a polar word that fails on the zero-divisor cone.

## One-Sentence Version

The biquaternion algebra's one product writes relativity as the multiplication table, wave mechanics as left multiplication at two orders, and the Dirac field as one element whose four polar brackets are Takabayasi's four fluid equations — an economy of objects rather than of predictions, paid for by a declared chirality direction and a reading that stops on the zero-divisor cone.

## What This Simplification Omits

- The detailed derivation of the Lorentz action on an element and of the group as the norm's automorphism group.
- The full polar decomposition, the discussion of the two convergences' independence, and the account of Daviau, Clifford analysis and the algebraic-spinor tradition.
- The Gordon split's derivation from a spinor bilinear list, and the vorticity's relation to the frozen-frame scalar sector.
- The KMS strip, the entropy functional's properties, and the linearised-gravity and gravitational-wave constructions.
- The seven open questions, the four physical interpretations with their boundaries, the Summary of Notation and the Further Reading.
- The AXF matrix discussion and the full argument about the gamma display's hidden direction.

The numbers that bear on the retained argument are kept above. What the reader does not get is the derivations, the interpretive boundaries and the bibliographic detail.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
