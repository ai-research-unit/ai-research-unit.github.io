# __Foldy–Wouthuysen Without a Field: The Four Terms That Survive and the Three That Do Not__ (simplified)

----> <a href="../articles_physics/foldy-wouthuysen-without-a-field-the-four-terms-that-survive-and-the-three-that-do-not.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The free reduction keeps the mass, the kinetic term and the two corrections $p^{4}/8m^{3}$ and $p^{6}/16m^{5}$. The Darwin, spin–orbit and magnetic-moment terms all carry $\mathbf E$ or $\mathbf B$ and vanish identically. The corner keeps the kinetic tower and loses every term through which the reduction would touch the spin.

$$
\boxed{\;H_{\mathrm{FW}}=\beta\sqrt{m^{2}+p^{2}}
=\beta\left(m+\frac{p^{2}}{2m}-\frac{p^{4}}{8m^{3}}+\frac{p^{6}}{16m^{5}}-\cdots\right),
\qquad
\text{no spin term at any order}.\;}
$$

## The Load-Bearing Ideas

### 1. The free transformation is closed form

$$
H=\boldsymbol\alpha\cdot\mathbf p+\beta m,
\qquad
U=\frac{E+m+\beta\boldsymbol\alpha\cdot\mathbf p}{\sqrt{2E(E+m)}},
\qquad
UHU^{\dagger}=\beta E .
$$

The transformed Hamiltonian is proportional to the identity in spin space. That single fact decides the article: every spin-dependent term of the general reduction must have come from the field.

### 2. The four survivors

$$
H_{\mathrm{FW}}=\beta m\left(1+\frac{p^{2}}{2m^{2}}-\frac{p^{4}}{8m^{4}}
+\frac{p^{6}}{16m^{6}}-\cdots\right).
$$

Mass, kinetic term, $p^{4}/8m^{3}$, $p^{6}/16m^{5}$. The coefficients are fixed by the square root and are not among the ten parameters.

### 3. The three casualties

| term | coefficient | why it vanishes |
|---|---|---|
| Darwin | $(e/8m^{2})\nabla\cdot\mathbf E$ | no field, and $e=0$ |
| spin–orbit | $(e/4m^{2})\boldsymbol\sigma\cdot(\mathbf E\times\mathbf p)$ | the cross product needs $\mathbf E$ |
| magnetic | $-(e/2m)\boldsymbol\sigma\cdot\mathbf B$ | no $\mathbf B$ |

Each is a product of a spin operator, a field strength and a power of $1/m$. The layer has the spin and the mass and not the field strength.

### 4. The spectrum is exactly degenerate

The eigenvalues are $\pm E$, each doubly degenerate, at every order. The degeneracy is the spin, and it is exact because the Hamiltonian contains no operator that would split it. In a field the spin–orbit and magnetic terms lift it; here nothing does.

### 5. The order of two operations

The corner $v\to0$ and the ray $e\to0$ do not commute in an interacting theory: the coupled reduction produces the three terms and then $e\to0$ removes them, while the free reduction never produces them. Both routes end at zero here, but the agreement is a coincidence of the endpoint, not a theorem. It is the coincidence that lets the free layer state the corner cleanly.

### 6. Sizes

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

At $3.27\times10^{-29}$ kinetic energy the electron has $v=1.98\times10^{-3}$, so the first correction is $v^{2}/4=9.8\times10^{-7}$ and the second is $v^{4}/8=1.9\times10^{-12}$. The tower converges fast, and every term of it is spin-blind.

### 7. The reduction is a rotation, and the angle is the corner

$$
U=\exp\!\left(-\tfrac{\theta}{2}\beta\,\boldsymbol\alpha\cdot\vec u_p\right),
\qquad \tan\theta=\frac{|\mathbf p|}{m},
\qquad UHU^{\dagger}=\beta\sqrt{m^{2}+\mathbf p^{2}} .
$$

The transformed Hamiltonian is diagonal exactly: no remainder, because $\beta$ and $\boldsymbol\alpha\cdot\vec u_p$
anticommute and square to one. A field would carry $\beta$-odd pieces the rotation cannot remove at any order.

The angle is the corner: $\theta\approx|\mathbf p|/m\approx v$, and $\theta\to0$ is the identity, so at rest the
Dirac Hamiltonian is already $\beta m$. Expanding the square root gives alternating signs, and no term carries a spin
matrix, because $U$ commutes with $\boldsymbol\Sigma$.

### 8. The four terms and the three, written out

$$
m,\qquad \frac{\mathbf p^{2}}{2m},\qquad -\frac{\mathbf p^{4}}{8m^{3}},\qquad +\frac{\mathbf p^{6}}{16m^{5}} .
$$

Those four survive, and their signs alternate because they are the expansion of a square root. The three that do not
survive are the Darwin term, the spin–orbit term and the magnetic-moment term, and each carries an $\mathbf E$ or a
$\mathbf B$.

The split is not a coincidence of the algebra: the surviving four are even in $\beta$ and the vanishing three are odd,
and the odd ones need a field to be nonzero.

## What the Article Does Not Claim

- It does not claim the tower is truncated; the square root is exact and the title counts the terms the plan uses.
- It does not claim the three terms are small; they are zero.
- It does not claim the two limits commute in general; they do not, and that is why the free case is a coincidence.
- It does not derive the Pauli equation; that needs a field.

## Five-Sentence Summary

1. The free Foldy–Wouthuysen rotation gives $\beta\sqrt{m^{2}+p^{2}}$, proportional to the identity in spin space.
2. Its expansion keeps the mass, the kinetic term and the two corrections $p^{4}/8m^{3}$ and $p^{6}/16m^{5}$.
3. The Darwin, spin–orbit and magnetic terms each carry a field strength and vanish identically.
4. The spectrum is therefore exactly two-fold degenerate at every order, with spin as a spectator.
5. The corner is a reduction of the energy and not of the spin.

## One-Sentence Version

Without a field the Foldy–Wouthuysen reduction keeps four spin-blind terms and loses three field terms, so the non-relativistic corner reduces the energy exactly and leaves the spin as a degeneracy.

## What This Simplification Omits

- The conventions preamble, the closed-form derivation, the density-level argument about the ray, the carrier comparison, the six checks, the notation table and the further reading.

Kept: the closed-form rotation; the four survivors; the three casualties and why; the exact degeneracy; the non-commutation warning; the sizes.
