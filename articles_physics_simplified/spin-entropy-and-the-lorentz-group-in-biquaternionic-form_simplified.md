# __Spin Entropy and the Lorentz Group in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/spin-entropy-and-the-lorentz-group-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The spin entropy of a state $\tilde\varpi_\Psi=\frac12(e_t+i\vec s_\Psi)$ is $S=h(\frac{1+\lvert\vec s_\Psi\rvert}{2})$, which is exactly $h(\frac{1+\sqrt{1-4\langle\tilde\varpi_\Psi\rangle_{\natural}}}{2})$ — a function of the single algebraic invariant, the biquaternion norm — and the Lorentz group's action on it is controlled entirely by what the group does to the trace: the $*$-unitary Wigner rotation preserves both and makes the entropy invariant at sharp momentum, the non-$*$-unitary congruence preserves the norm but rescales the trace and therefore is not a state transformation, and the momentum-averaged channel restores trace preservation and makes the change of entropy genuine.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$; $\tilde\varpi_\Psi=\frac12(e_t+i\vec s_\Psi)$ the state with Bloch vector $\vec s_\Psi$ and $\lvert\vec s_\Psi\rvert\le1$; $\eta_i$ the eigenvalues, $S$ the von Neumann entropy, $h(p)=-p\log_2p-(1-p)\log_2(1-p)$ the binary entropy in bits; $\langle\cdot\rangle_{\natural}$ the biquaternion norm, written $N=\langle\tilde\varpi_\Psi\rangle_{\natural}\in[0,\frac14]$; $\tilde\Pi_{\mathrm{id},1,2}=\frac12(e_t\pm i\vec s_\Psi/\lvert\vec s_\Psi\rvert)$ the idempotents along the Bloch direction, $w_\pm$ the Born weights; $\tilde Q,\tilde U$ elements with $\tilde U_{\mathrm{Wig}}$ the Wigner rotation and $\tilde V_\Phi$ the four-velocity; $\theta_{\mathrm{rpd}}$ the rapidity, $\vec u_{\mathrm b}$ the boost axis; $\alpha$ the Wigner angle, $\vec u_{\mathrm r}$ the Wigner axis, $\cos\alpha$ the damping factor; $\operatorname{Sc}$ the scalar part; $s$ the spin quantum number, $m$ the mass, $c$ the speed of light, $W_\imath$ the Pauli–Lubanski vector.

## The Load-Bearing Ideas

### 1. The entropy is a function of the biquaternion norm

The state's eigenvalues are $\frac12(1\pm\lvert\vec s_\Psi\rvert)$, so its entropy is $S=-\sum_i\eta_i\log_2\eta_i=h(\frac{1+\lvert\vec s_\Psi\rvert}{2})$: zero on the pure states $\lvert\vec s_\Psi\rvert=1$, maximal and equal to $\log_22=1$ bit on the maximally mixed state $\vec s_\Psi=0$, monotonically decreasing in the radius, with values $1.000000$, $0.954434$, $0.811278$, $0.543564$ and $0$ at $\lvert\vec s_\Psi\rvert=0$, $0.25$, $0.5$, $0.75$ and $1$. The biquaternion norm is $\langle\tilde\varpi_\Psi\rangle_{\natural}=\frac14(1-\lvert\vec s_\Psi\rvert^{2})e_t$, because the scalar part contributes $\frac14$ and the vector term $-\frac14(i\vec s_\Psi)^{2}=-\frac14\lvert\vec s_\Psi\rvert^{2}$; hence $\lvert\vec s_\Psi\rvert=\sqrt{1-4\langle\tilde\varpi_\Psi\rangle_{\natural}}$ and $S=h(\frac{1+\sqrt{1-4\langle\tilde\varpi_\Psi\rangle_{\natural}}}{2})$. The entropy is therefore intrinsic to the algebra rather than to a chosen representation: it is computed from the biquaternion norm and the binary entropy, with no reference to a basis, a Hamiltonian, or a frame. The Born pairing gives the same number — $w_\pm=\frac{2\operatorname{Sc}(\tilde\varpi_\Psi\tilde\Pi_{\mathrm{id},1,2})}{2\operatorname{Sc}(\tilde\varpi_\Psi)}$ with $w_++w_-=1$, and $S=-w_+\log_2w_+-w_-\log_2w_-$ — as it must, because both are built from the trace and the involution.

### 2. The entropy is the coordinate on the little group's orbit space

The biquaternion norm is multiplicative and $\langle\tilde U\rangle_{\natural}=\langle\tilde U^{*}\rangle_{\natural}=1$ for $*$-unitary $\tilde U\in SU(2)$, so $\langle\tilde U\tilde\varpi_\Psi\tilde U^{*}\rangle_{\natural}=\langle\tilde\varpi_\Psi\rangle_{\natural}$ and the entropy is invariant. The $SU(2)$ action on the Bloch ball is rotation, whose orbits are the spheres $\lvert\vec s_\Psi\rvert=\text{const}$, so the quotient is the interval of radii $[0,1]$ and the entropy is a continuous bijection onto $[0,1]$ bit: two states are related by a rotation if and only if they have the same entropy. The entropy is thus the coordinate on the orbit space of the little group — the group-theoretic content of "the spin is the only internal degree of freedom": up to a rotation, a massive particle's internal state is exhausted by its entropy.

### 3. At sharp momentum the entropy is a Lorentz invariant

The physical action is the Wigner rotation, $\tilde\varpi_\Psi\mapsto\tilde U_{\mathrm{Wig}}\tilde\varpi_\Psi\tilde U_{\mathrm{Wig}}^{*}$ with $\tilde U_{\mathrm{Wig}}\in SU(2)$, so $\langle\tilde U_{\mathrm{Wig}}\tilde\varpi_\Psi\tilde U_{\mathrm{Wig}}^{*}\rangle_{\natural}=\langle\tilde\varpi_\Psi\rangle_{\natural}$ and $S$ is unchanged. The result is exact and holds for every rapidity and every boost direction: a frame change rotates the spin along its $SU(2)$ orbit, and the entropy is constant on the orbit.

### 4. The non-$*$-unitary congruence is not a state transformation

The congruence $\tilde\varpi_\Psi\mapsto\tilde U_{\mathrm{lor}}\tilde\varpi_\Psi\tilde U_{\mathrm{lor}}^{*}$ preserves the unnormalized biquaternion norm but not the trace, so the physical state is the normalized element and its norm becomes $N=\frac{\langle\tilde\varpi_\Psi\rangle_{\natural}}{2\operatorname{Sc}(\tilde U_{\mathrm{lor}}\tilde\varpi_\Psi\tilde U_{\mathrm{lor}}^{*})^{2}}$. For the maximally mixed state twice the scalar part is $\cosh\theta_{\mathrm{rpd}}$, giving $N=\frac{1/4}{\cosh^{2}\theta_{\mathrm{rpd}}}$ and $\lvert\vec s_\Psi\rvert=\tanh\theta_{\mathrm{rpd}}$: the congruence carries the maximally mixed state to $\vec s_\Psi=\tanh\theta_{\mathrm{rpd}}\vec u_{\mathrm b}$, a state closer to the pure boundary, with entropy decreasing from $0.971713$ at $\theta_{\mathrm{rpd}}=0.2$ through $0.839942$ at $0.5$, $0.527065$ at $1.0$, $0.275360$ at $1.5$ to $0.057967$ at $2.5$. A genuine quantum channel is linear and trace-preserving and cannot rescale a state's trace; a unital channel cannot raise its purity — the congruence does both, which is decisive. It is a map on the algebra, correct on the spinor ray and the unnormalized idempotent, but not the transformation of the physical spin state.

### 5. At uncertain momentum the channel dephases by the Wigner angle

With uncertain momentum the physical spin state is the output of $\tilde\varpi_\Psi\mapsto\sum_iw_i\tilde U_{\mathrm{Wig},i}\tilde\varpi_\Psi\tilde U_{\mathrm{Wig},i}^{*}$ with $\tilde U_{\mathrm{Wig},i}=\tilde U_{\mathrm{Wig}}(\tilde U_{\mathrm{lor}},\tilde V_{\Phi,i})$, which is unital because every branch rotor is $*$-unitary, so the maximally mixed state is invariant. In the symmetric two-branch configuration the channel dephases about the Wigner axis with damping $\cos\alpha$: $\vec s_\Psi\mapsto(\vec s_\Psi\cdot\vec u_{\mathrm r})\vec u_{\mathrm r}+\cos\alpha(\vec s_\Psi-(\vec s_\Psi\cdot\vec u_{\mathrm r})\vec u_{\mathrm r})$, so $\lvert\vec s_{\Psi,2}\rvert^{2}=(\vec s_\Psi\cdot\vec u_{\mathrm r})^{2}+\cos^{2}\alpha(\lvert\vec s_\Psi\rvert^{2}-(\vec s_\Psi\cdot\vec u_{\mathrm r})^{2})$ and $S_2=h(\frac{1+\lvert\vec s_{\Psi,2}\rvert}{2})$, unchanged only for $\vec s_\Psi\parallel\vec u_{\mathrm r}$ or $\alpha=0$. For a rapidity-$1$ boost at transverse momentum, $\alpha=14.11732^\circ$ and $\cos\alpha=0.969798$, the cases give:

| $\lvert\vec s_\Psi\rvert$ | angle to $\vec u_{\mathrm r}$ | $\lvert\vec s_{\Psi,2}\rvert$ | $S_2$ |
| ---: | ---: | ---: | ---: |
| $1$ | $45^\circ$ | $0.985015$ | $0.063669$ |
| $1$ | $90^\circ$ | $0.969798$ | $0.112969$ |
| $0.5$ | $45^\circ$ | $0.492507$ | $0.817162$ |
| $0.5$ | $90^\circ$ | $0.484899$ | $0.823027$ |
| $0.25$ | $60^\circ$ | $0.244359$ | $0.956488$ |

In every case the entropy increases, more so for a purer state and for transverse orientation, and the maximally mixed state is fixed for every $\alpha$: the component along the Wigner axis is the decoherence-free direction. Across rapidities the Wigner angle runs $7.50939^\circ$ at $0.5$, $14.11732^\circ$ at $1.0$, $23.06780^\circ$ at $2.0$, $27.26584^\circ$ at $3.0$ and $29.61619^\circ$ at $5.0$, with entropies $0.039902$, $0.112969$, $0.242196$, $0.309540$ and $0.348220$, saturating at $h(\frac{1+\sqrt{1-v^{2}/c^{2}}}{2})$, which for $v=0.5c$ is $h(0.933013)=0.354578$ — only as $v\to c$ does the saturating entropy reach one bit. The increase is bounded by one bit for a qubit and is invisible in the maximally mixed state. For a massless particle the little group is $E(2)$ and the finite-dimensional representations are labelled by helicity, so a helicity eigenstate has a one-dimensional internal space and zero entropy. Not claimed: the entropy is not a Casimir — the pair $(m,s)$ labels the representation with $P^{2}=m^{2}c^{2}$ and $-W^{2}=m^{2}c^{2}s(s+1)$, while the entropy is a function on the representation space, constant on the little-group orbits.

## Five-Sentence Summary

1. The spin entropy is the binary entropy of the Bloch radius, hence a function of the biquaternion norm alone.
2. It is the coordinate on the orbit space of the little group, so two states are rotation-related exactly when their entropies agree.
3. At sharp momentum the physical action is the $*$-unitary Wigner rotation and the entropy is a Lorentz invariant.
4. The non-$*$-unitary congruence rescales the trace and raises purity, so it is not a state transformation.
5. With uncertain momentum the unital dephasing channel raises the entropy by an amount fixed by the Wigner angle, bounded by one bit.

## One-Sentence Version

The spin entropy is the binary entropy of the biquaternion norm, invariant under the $*$-unitary little group and hence under any boost at sharp momentum, while only the trace-rescaling congruence and the dephasing channel of uncertain momentum change it — and the first of those is not a physical state transformation at all.

## What This Simplification Omits

- The conventions restatement; the spin-entropy section's eigenvalue derivation; the little-group representation discussion in full; the two-regimes summary; the notation table and the further-reading list.

Kept: the claim; the symbol list; the norm expression with the entropy table values; the orbit-space statement; the invariance at sharp momentum; the congruence's trace rescaling with its entropy numbers; and the dephasing formula with its table, the Wigner-angle series and the saturation value.
