# __The Connected Functional of the Standard Model: The Propagator Table and the Tree-Level Amplitude (simplified)__

----> <a href="../articles_physics/the-connected-functional-of-the-standard-model-the-propagator-table-and-the-tree-level-amplitude.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The broken phase's connected functional is one kernel's inverse with five types — massive vector, photon, Goldstone, ghost, physical scalar — because the fixing of a broken group must carry the Goldstones and the ghosts. The Ward identities are invariances of $Z$ and not of $W$, and the Goldstone equivalence theorem is the cancellation of the $\zeta$-dependent parts at the pole, which is why it is a statement about $W$.

## The Load-Bearing Ideas

### 1. Why five and not three

| type | denominator | pole |
|---|---|---|
| massive vector | $p^{2}-M^{2}$ (transverse) | $M_{W}^{2},M_{Z}^{2}$ |
| photon | $p^{2}$ (transverse) | $0$ |
| Goldstone | $p^{2}-\zeta M^{2}$ | $\zeta M^{2}$ |
| ghost | $p^{2}-\zeta M^{2}$ | $\zeta M^{2}$ |
| physical scalar | $p^{2}-m_{h}^{2}$ | $m_{h}^{2}$ |

A reader who counts physical particles counts two and loses the Goldstones ("eaten") and the ghosts ("unphysical"). In $Z$ they are neither: they are fields with propagators, and the cancellation that hides them is a cancellation between them, not an absence. The Goldstone's and the ghost's poles coincide because they are the two halves of one Jacobian.

The five types are not five fields. The quadratic form is a matrix in the twelve gauge fields and the four scalar components together, and the neutral block mixes $(W_{3},B)$ through a mass matrix whose eigenvalues are $M_{Z}^{2}$ and zero — the rotation that diagonalises it is the weak angle, and the massless eigenvector is the photon. The mixing is a property of the form and not of the group, which is why the photon's couplings are what they are after the rotation and not before. And the inverse is not the unbroken propagator with masses inserted: it has five behaviours because fixing a broken group must fix the directions the Goldstones parametrise.

### 2. The Ward identity is $Z$'s, not $W$'s

$Z$ is invariant only when the source is transformed too, and $W=-i\ln Z$ inherits the transformation and not the invariance. Writing "$W$ is gauge-invariant" drops the source's transformation — and the dropped term is exactly what the equivalence theorem is about. With the fixing, the identity becomes the Slavnov–Taylor one, with the ghost compensating the gauge field.

The general form is $0=\int\mathcal{D}\phi\,(\delta/\delta\phi)[\mathcal{O}[\phi]\,e^{i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}}}]$ along a gauge direction: with $\mathcal{O}=1$ it says the current's divergence is a contact term, with $\mathcal{O}$ a product of fields it relates an $n$-point function to an $(n-1)$-point one. The two-step reading is what keeps it honest — first $Z$'s response to a transformation of the source, then the residue at the pole once the sources are removed.

### 3. The identity written out

$$
D_{\imath\jmath}=\frac{-i}{k^{2}-M^{2}}\Bigl[\eta_{\imath\jmath}-\frac{k_{\imath}k_{\jmath}}{k^{2}}\Bigr]-\frac{i\zeta\,k_{\imath}k_{\jmath}}{k^{2}(k^{2}-\zeta M^{2})}.
$$

The second term is purely longitudinal, its pole is at $k^{2}=\zeta M^{2}$ — the Goldstone's pole — and its coefficient is $\zeta$, not one: it is the square of the Goldstone–gauge mixing vertex $\zeta M$ over the Goldstone's propagator, so the longitudinal piece and the Goldstone's exchange carry one $\zeta$ each and cancel between them. The three limits then read correctly: at $\zeta=1$ the two halves make the Feynman gauge, at $\zeta\to0$ the term vanishes with the Goldstone mass, and at $\zeta\to\infty$ it becomes $+ik_{\imath}k_{\jmath}/(k^{2}M^{2})$, which is unitary gauge. A coefficient of one would give a spurious pole at $k^{2}=0$.

The vertex identity reads $k_{\imath}\Gamma_{\imath\jmath}=M_{W}\Gamma_{\xi\jmath}-(\text{ghost term})$, with $M_{W}$, $M_{Z}$ and zero in the three cases; the zero is why the photon's identity is QED's.

The ghost term is not optional: dropping it gives a $\zeta$-dependent one-loop amplitude. **The mass in a Ward identity is the mass its Goldstone carries.**

### 4. Tree level

$$
W_{\mathrm{tree}}=S[\phi_{\mathrm{cl}}]+\langle J,\phi_{\mathrm{cl}}\rangle,
\qquad
\phi_{\mathrm{cl}}\big|_{\tilde J=0}=v/\sqrt2 ,
$$

so the tree amplitude is a product of vertices and propagators along each topology — not a sum over loop orders. Three statements follow: the $s$-channel pole's residue is transverse, so the $\zeta$-dependent part does not contribute (the amplitude-level shadow of the Ward identity); $G_{F}=1/(\sqrt2 v^{2})$ and $g^{2}/8M_{W}^{2}=1/(2v^{2})$, so $G_{F}$ is $v$'s and not a new parameter; and the triple-Higgs coupling is $\lambda v$, a measurement of $\lambda$.

The worked process makes the table concrete: $e_{+}e_{-}\to\mu_{+}\mu_{-}$ above $M_{Z}$ has one photon and one $Z$ diagram, the $Z$'s longitudinal factor contracts with a conserved external current and vanishes, and the interference of the two is what the forward–backward asymmetry measures. The check is the low-energy limit: the $W$'s propagator gives $g^{2}/8M_{W}^{2}=G_{F}/\sqrt2$ with no angle in it, while the $Z$'s gives $(g^{2}+g'^{2})/8M_{Z}^{2}$ and equal only because $\rho=1$. A reduction that misses $G_{F}/\sqrt2$ has a coupling wrong; one that reaches it from the $Z$ alone has used $\rho=1$ without saying so.

### 5. The equivalence theorem as a cancellation in $W$

Both $\zeta$-dependent pieces sit in $K^{-1}$'s longitudinal part; their sum is a contact term that does not contribute at the pole, so a longitudinal $W$ at high energy equals its Goldstone up to $M_{W}/E$. It licenses replacing a longitudinal vector and never a transverse one, and it does not hold off shell.

One absence is worth naming: the fifth type, the physical scalar, does not appear in the worked process at all, because no external Higgs is emitted. Four of the five types are present in one process and the fifth's absence is a statement about the process, not about the table.

## What to Remember

Five types, one parameter, two coincident poles; $W$ transforms where $Z$ is invariant; and the equivalence theorem is a cancellation in the quadratic part, not a coincidence of diagrams.
