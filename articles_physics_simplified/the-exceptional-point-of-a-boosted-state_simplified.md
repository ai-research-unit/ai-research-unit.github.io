# __The Exceptional Point of a Boosted State (simplified)__

----> <a href="../articles_physics/the-exceptional-point-of-a-boosted-state.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The state $\tilde{Ϛ}_\Psi=\frac12(e_t+i\vec s_\Psi)$ has spectrum $\frac12(1\pm r)$ (with $r=\lvert\vec s_\Psi\rvert$ the Bloch radius) and degenerates only at the centre $\frac12e_t$, which is the exceptional point of the state — real, semi-simple, fixed by every channel, and carried by every boost to the axial state of its own rapidity — while every state, the centre included, is driven out to the ball's boundary without any finite boost reaching the trace-zero plane.

## The Load-Bearing Ideas

### 1. One spectral datum, degenerating only at the centre

Diagonalising along the axis of $\vec s_\Psi$ gives eigenvalues $\eta_\pm=\frac12(1\pm r)$, positive, summing to one, separated by the radius; the characteristic polynomial is $\eta^{2}-\eta+\frac14(1-r^{2})$ with discriminant $r^{2}/4$, so the spectrum is degenerate exactly at $r=0$. The radius is the only spectral datum — every state of radius $r$ has that spectrum, and the axis lives in the eigenvectors — so the state is pure at $r=1$, the purity being $\operatorname{tr}\tilde{Ϛ}_\Psi^{2}=\frac12(1+r^{2})$, and the information quantity $\frac14(1-r^{2})$ (the determinant) vanishes exactly on the boundary.

### 2. The centre is the exceptional point of the state

At $r=0$ the state is $\frac12e_t$: a scalar, with both eigenvalues $\frac12$, eigenspace the whole of $\mathbb{C}^{2}$, and no axis selected because none can be. Every other state has a unique axis and a unique orthogonal complement; the centre has neither. The congruence of the centre is $\tilde U(\frac12e_t)\tilde U^{*}=\frac12\tilde U\tilde U^{*}$: for a $*$-unitary $\tilde U$ it is fixed exactly (so the centre is the unique state fixed by all channels), while for a boost, being Hermitian, $\tilde U^{2}=\cosh\theta_{\mathrm{rap}}+i\sinh\theta_{\mathrm{rap}}\vec n$ and the image renormalises to the state of radius $\tanh\theta_{\mathrm{rap}}$ along the boost axis — the Gibbs state of the Hamiltonian with that axis and gap $\beta\omega=\theta_{\mathrm{rap}}$. The centre is the fixed point of the compact part and the starting point of every thermal path, which are one statement: it has no axis, so a channel has nothing to move and a boost has everything to give it. The degeneracy is stable — not a coincidence a perturbation splits but the vanishing of the only spectral datum — and the element is semi-simple, its minimal polynomial linear, so it is not a Jordan defect; it is the other kind of exceptional point, where the eigenvalue map itself is critical, a minimum of the spread and a maximum of the entropy $S(r)=-\frac{1+r}{2}\ln\frac{1+r}{2}-\frac{1-r}{2}\ln\frac{1-r}{2}$, which is $\ln2$ at $r=0$ and $0$ at $r=1$.

### 3. What a boost does, exactly

With the boost rotor $\tilde U_{\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec n$ (unit quaternionic norm, not $*$-unitary) and $\vec s_\Psi=s_\parallel\vec n+\vec s_\perp$ (components along and across the boost axis),

$$
2\,\mathrm{Sc}\bigl(\mathrm{Cg}_{\tilde U_{\mathrm b}}\tilde{Ϛ}_\Psi\bigr)=\cosh\theta_{\mathrm{rap}}+s_\parallel\sinh\theta_{\mathrm{rap}},\qquad
\mathrm{Cg}_{\tilde U_{\mathrm b}}\tilde{Ϛ}_\Psi=\tfrac12\bigl(\cosh\theta_{\mathrm{rap}}+s_\parallel\sinh\theta_{\mathrm{rap}}\bigr)e_t+\tfrac12 i\bigl(\vec s_\perp+(s_\parallel\cosh\theta_{\mathrm{rap}}+\sinh\theta_{\mathrm{rap}})\vec n\bigr),
$$

so the transverse part is carried unchanged while the axial part is replaced by $s_\parallel\cosh\theta_{\mathrm{rap}}+\sinh\theta_{\mathrm{rap}}$: a longitudinal part appears. At $\theta_{\mathrm{rap}}=0.8$ with $s_\parallel=0.6$ the doubled scalar part is $1.870299$, the axial coefficient becomes $0.845283$ and the renormalised radius is $0.903996$; the same boost applied to $s_\perp=0.6$ leaves the transverse coefficient at $0.300000$, creates the axial coefficient $0.444041$ and gives radius $0.801374$ — all four numbers being the formulas evaluated at those arguments. The renormalised radius is

$$
r'=\frac{\sqrt{s_\perp^{2}+(s_\parallel\cosh\theta_{\mathrm{rap}}+\sinh\theta_{\mathrm{rap}})^{2}}}{\cosh\theta_{\mathrm{rap}}+s_\parallel\sinh\theta_{\mathrm{rap}}},
$$

and the denominator is positive for every state and every finite rapidity, since $\cosh\theta_{\mathrm{rap}}>\lvert\sinh\theta_{\mathrm{rap}}\rvert$ and $\lvert s_\parallel\rvert<1$.

### 4. Every orbit runs to the boundary; no finite boost gets there

No finite boost sends a state to the trace-zero plane, because the denominator never vanishes — every image is a state after normalisation. For fixed $r<1$ numerator and denominator have the same leading behaviour, $\frac12(1+s_\parallel)e^{\theta_{\mathrm{rap}}}$ when $s_\parallel>-1$, so the leading terms cancel and $r'\to1$ from below, monotonically in $\theta_{\mathrm{rap}}$: the boundary is the limit set of every orbit and no orbit is a point inside. The only fixed points of the boost are the two ends of the axis, $\vec s_\Psi=\pm\vec n$, which sit on the boundary from the beginning; a pure state on the axis is fixed up to normalisation — it is the eigenstate of the boost — and a state off the axis runs out along a curve of constant perpendicular component, a hypercycle of the Klein ball and not a chord.

### 5. The two exceptional points are different in kind

| | material | informational |
|---|---|---|
| the degenerate element | the non-scalar part, $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}=0$ with $\vec Q\neq0$ | $\tilde{Ϛ}_\Psi=\frac12e_t$ |
| what degenerates | the eigenvalues and the eigenbasis | the eigenvalues only |
| the minimal polynomial | quadratic | linear |
| reached by | a complex isotropic momentum | nothing; it is the centre |
| the flow there | polynomial in the parameter | the identity |
| the physical name | an exceptional point of a generator | the maximally mixed state |

On the real slice $B^{2}$ is a sum of three real squares and vanishes only at $\vec Q=0$, so a real four-momentum is on the open stratum or the rest line and never on the non-scalar part; the informational point is a real element of a real three-dimensional ball that every observer can name. There the eigenvalues coalesce *and* the eigenbasis disappears (quadratic minimal polynomial, dual-number centraliser, double pole in the inverse, polynomial flow); here they coalesce and the eigenbasis becomes everything (scalar element, linear minimal polynomial, inverse a multiple of itself, identity flow). The material sector is non-compact with a complexified degenerate locus; the informational sector is compact, the ball bounded and its group $U(2)$, with a degenerate locus in the real interior. A single notion of exceptional point for both sectors does not exist, and the reason is the sign of the norm.

## What the Article Does Not Claim

- It does not claim the boost has a fixed point in the ball: the only fixed points of the flow are the two axial pure states, on the boundary.
- It does not claim the centre is a Jordan defect; the degeneracy is semi-simple and stable, of the critical-point kind rather than the defective kind.
- It does not claim one notion of exceptional point covers both sectors — one is unreachable and defective, the other unavoidable and harmless.
- It does not claim any finite rapidity reaches the boundary or the trace-zero plane, only that the limit is the boundary.

## Five-Sentence Summary

1. The state's spectrum is $\frac12(1\pm r)$, degenerate exactly at the centre $r=0$, where it is the scalar $\frac12e_t$ with no axis.
2. That centre is the exceptional point of the state: semi-simple, of stable degeneracy, fixed by every channel, moved by every boost to the axial state of radius $\tanh\theta_{\mathrm{rap}}$, and the maximum of the entropy at $\ln2$.
3. A boost rescales the state by $\cosh\theta_{\mathrm{rap}}+s_\parallel\sinh\theta_{\mathrm{rap}}$, leaves the transverse Bloch vector untouched, and adds the axial component $s_\parallel\cosh\theta_{\mathrm{rap}}+\sinh\theta_{\mathrm{rap}}$, as the numbers $1.870299$, $0.845283$, $0.903996$ and $0.300000$, $0.444041$, $0.801374$ at $\theta_{\mathrm{rap}}=0.8$ show.
4. The renormalised radius tends to one monotonically as the rapidity grows, so the boundary is the limit set of every orbit, no finite boost reaches the trace-zero plane, and the only fixed points are the two axial pure states.
5. The material exceptional point is a Jordan defect reached only by complexifying the momentum, whereas the informational one is a real, semi-simple, unavoidable point — the two ways a spectrum can degenerate, one supplied by each sector.

## One-Sentence Version

The centre of the Bloch ball is the state's exceptional point — a real, semi-simple, unavoidable degeneracy that every channel fixes and every boost carries to the axial state of its own rapidity — while the boost flow drives every state to a boundary no finite rapidity reaches.

## What This Simplification Omits

- The pointers to the three companion articles and the summary of notation table, the explicit $2\times2$ image of the state, the derivation of the entropy's extremality beyond the values at the two ends, the comparison of the two kinds of degeneration beyond the table's six rows, and the further reading.

Kept: the state and its spectrum with the discriminant, the radius as the only spectral datum, the purity and determinant; the centre as scalar with its fixed-point property under channels, its image under a boost with the Gibbs reading, the stability of the degeneracy, semi-simplicity, the entropy function and its endpoint values; the exact boost action with both component formulas, all six numbers at $\theta_{\mathrm{rap}}=0.8$, the renormalised-radius formula and the positivity of its denominator; the limit $r'\to1$ with the asymptotic argument, the absence of any finite boost reaching the trace-zero plane, the two axial fixed points and the hypercycle reading; the comparison table with the square-vanishing argument on the real slice and the compact/non-compact contrast; and all four disclaimers.
