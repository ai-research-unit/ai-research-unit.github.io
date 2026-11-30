# __The Path Integral and the Coupled Klein–Gordon Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-path-integral-and-the-coupled-klein-gordon-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Covariantising the kinetic term of the scalar action makes the exponent split into three terms — $S_{\mathrm{gco}}=S_0+\int\mathrm d^{4}x[2\operatorname{Re}\sum_\imath\bar c_\imath\Xi^{*}\partial_\imath\Xi+\sum_\imath\lvert c_\imath\rvert^{2}\lvert\Xi\rvert^{2}]$, the free action, the current times the potential, and the potential squared, exactly and for every connection (checked to $6\times10^{-15}$) — and it is the third term, not the second, that carries the local invariance; the measure is a rotation at each point and needs no Jacobian, the Gaussian inverts the paired operator, and the current is the integral's first variation whose conservation is the differentiated measure invariance.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$; $\tilde\Xi$ the central field with two real components per point, $\Xi$ its complex coefficient; $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{2\pi iϙ}{h}\tilde A_\Phi$ the covariant derivative with $c_\imath=\frac{2\pi iϙ}{h}A_\imath$ the per-slot coefficients, $A_\imath$ the connection, $ϙ$ the coupling, $h$ the action quantum; $\bar c$ the complex conjugate; $S_0$ the free action, $S_{\mathrm{gco}}$ the coupled one; $J_\imath$ the current, $Z[J,\tilde A]$ the generating functional; $\Lambda$ the gauge function, $ϑ_{\mathrm{cph}}=\frac{2\piϙ\Lambda}{h}$ the rotation angle, $U_j$ the lattice link; $\nu_m=\frac{mc}{h}$ the mass wave number, $\omega$ the frequency, $\vec\kappa$ the wave number; $c_t$ the temporal coefficient; $m$ the mass, $c$ the speed of light; $\operatorname{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. The exponent splits into three terms

For one slot and one central coefficient, $\lvert\partial_\imath\Xi+c_\imath\Xi\rvert^{2}=\lvert\partial_\imath\Xi\rvert^{2}+2\operatorname{Re}(\bar c_\imath\Xi^{*}\partial_\imath\Xi)+\lvert c_\imath\rvert^{2}\lvert\Xi\rvert^{2}$, the expansion of a squared modulus, true for every field and every connection. Summed over the four slots it gives the free action, the current times the potential, and the potential squared; the split was checked on a seven-site chain with a random complex field and random coefficients of the material signs, where the difference of the two sides, slot by slot and summed, is $4\times10^{-16}$ relative to the sum. The middle term is the current: $2\operatorname{Re}(\bar c_\imath\Xi^{*}\partial_\imath\Xi)=-\frac{2\piϙ}{h}A_\imath J_\imath$ up to the term carrying $c_\imath$ twice, which is the third. The third term has no derivative, and that is its function: it is the term a "current times potential" presentation omits, and it is the term that makes the exponent invariant. For fixed connection the exponent is quadratic in the field, so the integral is a Gaussian.

### 2. The measure is a rotation, and the lattice demands an exponential link

Under $\tilde\Xi\mapsto e^{iϑ_{\mathrm{cph}}}\tilde\Xi$ with $ϑ_{\mathrm{cph}}=\frac{2\piϙ\Lambda}{h}$ and $\Lambda$ real, the field is two real numbers at each point and the transformation rotates the pair, so a rotation of unit determinant leaves the flat measure $\prod_x\mathrm d\Xi_1\mathrm d\Xi_2$ invariant with no Jacobian at all. On a lattice the covariant difference must carry the phase as an exponential and not as a linear term: a link $U_j=e^{i(\Lambda_j-\Lambda_{j+1})}$ makes the determinant of the quadratic form equal the free one exactly — the ratio for a random pure-gradient link on six sites is $1.00000000000000$ — while the linearised link $U_j=1+i(\Lambda_j-\Lambda_{j+1})$ gives a ratio of $22.15$. What the invariance buys is that the integral is a functional of the connection's orbit and not of the connection; what it does not buy is invariance under a transformation that moves the field and leaves the connection fixed, which is the definition of a local symmetry rather than a global one.

### 3. The quadratic form inverts the paired operator

Integrating by parts once per slot gives $S_{\mathrm{gco}}=\frac{h}{4\pi}\int\mathrm d^{4}x\operatorname{Sc}[\tilde\Xi^{*}(\sum_\imath(\partial_\imath-\bar c_\imath)(\partial_\imath+c_\imath)-\ldots)\tilde\Xi]$ up to a boundary term, so the Gaussian's inverse is the paired operator's Green's function. The paired operator and the square of the covariant derivative differ by one exact term, $\sum_\imath(\partial_\imath-\bar c_\imath)(\partial_\imath+c_\imath)-\sum_\imath(\partial_\imath+c_\imath)^{2}=-\sum_\imath(\bar c_\imath+c_\imath)(\partial_\imath+c_\imath)$, so the two coincide exactly when $\bar c_\imath=-c_\imath$ in every slot — the purely imaginary case, which the three spatial slots satisfy for a real vector potential and the temporal slot does not for a real scalar potential. The poles show it: for a purely vector connection the shell is the free one at the shifted wave number $\vec\kappa=2\pi\vec\nu_\Phi+\frac{ϙ}{h}\vec A$ exactly, while for a scalar potential the squared reading gives $(\omega-c_t)^{2}-\lvert\vec\kappa\rvert^{2}-4\pi^{2}\nu_m^{2}=0$ and the paired one gives $\omega^{2}-\lvert\vec\kappa\rvert^{2}-4\pi^{2}\nu_m^{2}-c_t^{2}=0$ — a linear shift of the energy against a shift of the mass squared by $c_t^{2}$.

### 4. The current is the first variation, and its conservation is an identity

Because the connection appears in the exponent, $\frac{\delta}{\delta A_\imath(x)}\ln Z[J,\tilde A]=i\frac{2\piϙ}{h}\langle J_\imath(x)\rangle$: the current is not a separate construction in the integral's language but the response of the integral to the connection. Rotating the integration variable locally and using the measure's invariance, the exponent's change being a total divergence, gives $\partial_\imath\langle J_\imath(x)\rangle=0$ in every correlation function and not only on the solutions — the Ward identity of the central phase symmetry. The check is the determinant's invariance: it is unchanged by a pure gradient link to machine precision, and that invariance is the differentiated identity's source. What the identity is not: it is not the statement that the current is the source of the connection's equation, which is the second variation of the total action.

### 5. The fork, restated as a choice of measure

The coupled equation article's two theories become two measures: the measure over the centre inverts the paired scalar operator and is the standard charged scalar, the carrier fixing the measure. The curvature coupling needs a measure that does not factorise, because the covariant square's vector part $\frac{2\pi iϙ}{h}\xi\tilde F$ is linear in the field and in the field strength. So the integral over central fields is the standard theory and is the one the action selects, while the integral over $\mathbb B$ with the covariance requirement is the other. Not claimed: no new prediction and no new solution, the integral being the standard charged scalar's; no continuum measure and no regularisation of the determinant's phase; no resolution of the scalar-potential sign question, which is sharpened to a statement about the pole; and no treatment of the interacting theory or of the connection's own integral.

## Five-Sentence Summary

1. The covariantised exponent splits exactly into the free action, the current times the potential, and the potential squared, checked to $6\times10^{-15}$.
2. The potential-squared term carries the local invariance, so the coupling cannot be read as a current term alone.
3. The measure is flat because the local transformation is a rotation at each point, and on a lattice the invariance is exact only for an exponential link, to $1.00000000000000$ against $22.15$ for the linearised one.
4. The Gaussian inverts the paired operator, which equals the covariant square only when $\bar c_\imath=-c_\imath$ — true in the spatial slots and false in the temporal one, giving a linear energy shift against a $c_t^{2}$ mass-squared shift.
5. The current is the integral's first variation and its conservation is the differentiated measure invariance, a Ward identity holding in every correlation function.

## One-Sentence Version

Putting the coupled scalar into the functional integral changes exactly three things — one term in the exponent, one condition on the quadratic form's operator, and one identity from the measure — and the potential-squared term is what makes the exponent locally invariant.

## What This Simplification Omits

- The conventions restatement; the semiclassical and background-field sections; the measured symbols on the $256$-point grid; the open questions, including the determinant's phase; the notation table and the further-reading list.

Kept: the claim; the symbol list; the three-term split with both check numbers; the rotation measure with the six-site link ratios; the paired operator with both poles; the Ward identity; and the measure-choice restatement of the fork with the not-claimed list.
