# __The LSZ Reduction Formula in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-lsz-reduction-formula-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** An S-matrix element is the on-shell residue of a time-ordered correlation function — four operations per external leg, Fourier transform, amputation by the wave operator, placement on shell, division by $\sqrt Z$ — and in the biquaternion framework the amputation is multiplication by the *central mass-shell operator* $\mathcal{M}(\tilde Q_{\Phi})=N(\tilde Q_{\Phi})-N(\tilde P_{\Phi})=N(\tilde Q_{\Phi})+m^{2}c^{2}$, a real central scalar for a scalar field and the action $\mathcal{A}_{p}-mc$ for a field with spin, whose common pole is the level set of the biquaternion norm $N(\tilde Q_{\Phi})=-m^{2}c^{2}$ and whose residue is the wave-function renormalization $Z$.

## The Load-Bearing Ideas

### 1. The formula and the four operations

For $n$ incoming and $m$ outgoing particles, with the wave biquaternion $\tilde Q_{\Phi}=i(E/c)e_{t}+\vec p$ (on or off shell), the particle's own momentum $\tilde P_{\Phi}=m\tilde V_{\Phi}$ held fixed with $\langle\tilde V_{\Phi}\rangle_{\natural}=-c^{2}$ and $N(\tilde P_{\Phi})=-m^{2}c^{2}$, and $G^{(n+m)}(x_{1},\dots)=\langle0|T\tilde\Xi(x_{1})\cdots\tilde\Xi(x_{n+m})|0\rangle$ the position-space correlator,

$$
\langle p_{n+1}\cdots p_{n+m}|S|p_{1}\cdots p_{n}\rangle
=\Bigl[\prod_{j}\int d^{4}r_{j}e^{i\theta_{\mathrm{pwp},j}}\Bigr]\Bigl[\prod_{i}\int d^{4}r_{i}e^{-i\theta_{\mathrm{pwp},i}}\Bigr]
\Bigl[\prod_{j=1}^{n+m}\bigl(\Box_{\Phi}-m^{2}\bigr)\Bigr]G^{(n+m)}\Big|_{on\ shell},
$$

with a factor $Z^{-1/2}$ per external leg. The formula is general and the external legs are the rung's: the amputation operator is the rung's mass-shell operator, the external wavefunction is the rung's plane wave, and the residue is a matrix in the internal space as soon as the field carries an index — the scalar reduction is worked here, the spin reduction stated, and the vector and matrix reductions not written, the matrix case for a structural reason: the fifteen Gauss laws mean not every external leg is a physical state, so amputation and the on-shell condition do not commute with the constraint.

### 2. The mass shell is a level set of the biquaternion norm

The mass shell is the zero set of the central mass-shell operator,

$$
\mathcal{M}(\tilde Q_{\Phi})=N(\tilde Q_{\Phi})-N(\tilde P_{\Phi})=N(\tilde Q_{\Phi})+m^{2}c^{2},\qquad
\mathcal{M}=0\iff N(\tilde Q_{\Phi})=-m^{2}c^{2}\iff E_{\vec p}^{2}=\vec p^{\,2}c^{2}+m^{2}c^{4},
$$

with $\tilde Q_{\Phi}^{\natural}=i(E/c)e_{t}-\vec p$; the sign comes from the central unit, $(iE/c)^{2}=-E^{2}/c^{2}$, and $\vec p^{\,2}=p_{x}^{2}+p_{y}^{2}+p_{z}^{2}$ is the Euclidean square because the quaternion square is $\vec p\,\vec p=-\vec p^{\,2}$ — which is why the product reads $-E^{2}/c^{2}+\vec p^{\,2}$ and not $-E^{2}-\vec p^{\,2}$. The product is central, $\tilde Q_{\Phi}\tilde Q_{\Phi}^{\natural}=(-E^{2}/c^{2}+\vec p^{\,2})e_{t}=N(\tilde Q_{\Phi})e_{t}$, so the mass shell is a level set of the biquaternion norm; for $m=0$ it is the zero-divisor cone, the light cone, so mass shell and light cone are the $m\ne0$ and $m=0$ members of one family. A numerical check with $m=0.7$ and $\vec p=(0.3,-0.9,1.1)$ gives $\vec p^{\,2}=2.11$ and $E_{\vec p}^{2}=2.60$, hence

$$
\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}=(iE/c)^{2}+\vec p^{\,2}=-2.60+2.11=-0.490000=-m^{2}c^{2},
$$

agreeing with $-m^{2}=-0.49$ to machine precision — the corpus's test point, which no other result of the article uses. And the mass is fixed while the argument is free: $m$ is an inserted constant of the species, the scale in $\tilde P_{\Phi}=m\tilde V_{\Phi}$, and the algebra derives no scale; the shell equation is a condition on the free argument and never a definition of $m$ — read as one it gives $m^{2}c^{2}=-N(\tilde Q_{\Phi})$ at whatever momentum is in hand and substitutes back to the empty identity $N(\tilde Q_{\Phi})-N(\tilde Q_{\Phi})=0$, a reading excluded here, since $\tilde Q_{\Phi}$ ranges over all of $\mathbb{B}_{\Phi}$, $\tilde P_{\Phi}$ stays fixed, and $\mathcal{M}$ vanishes exactly on the three-dimensional level set and nowhere else.

### 3. Amputation is inversion of the propagator

In momentum space $D_{F}(\tilde Q_{\Phi})=1/(\mathcal{M}(\tilde Q_{\Phi})-i\epsilon)$, so off the shell and with the prescription removed $\mathcal{M}D_{F}=(N+m^{2}c^{2})/(N+m^{2}c^{2}-i\epsilon)=1$ for $\mathcal{M}\ne0$, and with the prescription kept the product is $1$ up to $O(\epsilon/\mathcal{M})$; multiplying a correlator by $\mathcal{M}$ on a leg is exactly the inverse of attaching the propagator to that leg, and that is the whole content of "amputation". The Klein–Gordon Green's function is $G_{F}=1/(\vec p^{\,2}+m^{2}-p_{0}^{2}-i\epsilon)=1/(\mathcal{M}-i\epsilon)$, which satisfies $(\Box_{\Phi}-4\pi^{2}\nu_{m}^{2})G_{F}=-\delta^{(4)}$ with free-field residue $+1$; the textbook normalization $-1/(N+m^{2}c^{2}-i\epsilon)$ is its negative. The centrality is real centrality: $\mathcal{M}$ commutes with left and right multiplications and so disturbs no internal index, and on real momenta it is real, hence commutes with the conjugation $\flat$ — $(\mathcal{M}\tilde\Xi)^{\flat}=\bar{\mathcal{M}}\tilde\Xi^{\flat}=\mathcal{M}\tilde\Xi^{\flat}$, the twist of $\flat$ cancelling $\mathcal{M}^{\flat}=-\bar{\mathcal{M}}$ — so it maps each sector into itself; a central scalar that is *not* real does the opposite, since the unit $i$ exchanges them, $i\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi}$, and the $i\epsilon$ is exactly that non-real central factor, displacing the pole and exchanging the sectors rather than splitting the field into two independent copies. This distinction — central for all, real for the split — is the algebraic content of the scalar reduction.

### 4. The external wavefunctions and the residue

The external leg carries the central-phase plane wave

$$
\tilde\Xi_{\tilde P,\Phi}(\tilde R_{\Phi})=\tilde Q_{\mathrm{amp}}\,e^{-i\theta_{\mathrm{pwp}}},\qquad
\tilde R_{\Phi}=ir'_{t}e_{t}+r_{x}\vec e_{x}+r_{y}\vec e_{y}+r_{z}\vec e_{z},
$$

with $\tilde Q_{\mathrm{amp}}$ a constant biquaternion amplitude, the phase $\mathrm{Sc}(\tilde P_{\Phi}^{\natural}\tilde R_{\Phi})=-p\cdot x$ central and the mode angle $\theta_{\mathrm{pwp},i}=p_{i}\cdot x_{i}$ real — so the framework's free modes are the ordinary plane waves of the standard theory, the phase being central but complex and therefore re-mixing the two sectors instead of preserving them, which is why the sector split is a split of the field and never of the phase. The central operator acts on the exponential by its symbol, $\Box_{\Phi}\to-N=-\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}$, so $(\Box_{\Phi}-4\pi^{2}\nu_{m}^{2})\tilde\Xi_{\tilde P,\Phi}\to-(\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}+m^{2}c^{2})\tilde\Xi_{\tilde P,\Phi}=-\mathcal{M}\tilde\Xi_{\tilde P,\Phi}$, which vanishes on shell. The leg integrals produce the momentum-conserving delta $h^{4}\delta^{(4)}(\sum p_{i}-\sum p_{j})$, unaffected by the algebra — the conserved object being the wave biquaternion itself, whose $e_{t}$ coefficient is $iE$, so equality of coefficients is energy conservation with the central $i$ cancelling on both sides. The wave-function renormalization is the residue of the simple pole,

$$
Z=\lim_{N\to-m^{2}c^{2}}\bigl(N(\tilde Q_{\Phi})+m^{2}c^{2}\bigr)D_{F}(\tilde Q_{\Phi})=\lim_{\mathcal{M}\to0}\mathcal{M}(\tilde Q_{\Phi})D_{F},
$$

from the near-shell form $D_{F}=Z/(N+m^{2}c^{2}-i\epsilon)+c_{0}+c_{1}(N+m^{2}c^{2})+\cdots$, with $\sqrt Z$ per leg physically. For the free field $Z=1$ and the amputated two-point function is the constant $1$ — amputation removing the only propagator there was, so the free S-matrix is the identity — with a residual of order $\epsilon/\lvert\mathcal{M}\rvert$; for the model propagator $D(\mathcal{M})=Z/\mathcal{M}+c_{0}+c_{1}\mathcal{M}$ with $Z=2.3$, $c_{0}=0.4$, $c_{1}=-0.7$, $m=0.7$, a step $\delta=\pm10^{-6}$ gives $\delta D(\delta)=2.3000004$ and $2.2999996$, approaching $Z=2.3$ from both sides as the step is refined, the two differing by the second-order term — the residue insensitive to the regular part and to the direction of approach, as it must be. For a self-energy commuting with $\flat$, $D_{F}=D_{F-}+D_{F+}$ and the residue splits, $Z=Z_{-}+Z_{+}$, each leg carrying $\sqrt{Z_{\pm}}$ from the sector it propagates in; for a part that does not commute with $\flat$ — one exchanging the chiralities, as a mass does — $Z$ does not split and the residue is an action on the element: the assumption, not the algebra, produces the split.

### 5. Scalar and spin: one scalar factor versus one action

For a scalar field the amputator is the real central scalar $\mathcal{M}(\tilde Q_{\Phi})$, multiplying each of the four complex components by the same factor — one scalar reduction repeated four times, no mixing and no axis singled out, the sector parts amputated by the same scalar and still related by multiplication by the central $i$, a one-to-one map of real four-spaces and not a second independent field. That is a component count, and *not* a statement that a biquaternion scalar is a multiplicity of complex scalars. For a field with spin the amputator is the *momentum action*

$$
\mathcal{A}_{p}\tilde\Xi=ip_{0}\tilde\Xi\vec e_{x}-\sum_{\imath}ip_{\imath}\vec e_{\imath}\tilde\Xi\vec e_{y},
\qquad \mathcal{A}_{p}^{2}\tilde\Xi=-N\tilde\Xi,
$$

whose energy term has left factor $e_{t}$ unwritten, and $\mathcal{A}_{p}-mc$ is the symbol of the inverse propagator, with $p_{0}=E/c$ off shell, not $E_{\vec p}$. On a central-phase plane wave $\mathcal{A}_{p}$ is a constant action, so $\mathcal{A}_{p}^{2}=-N$ and $(\mathcal{A}_{p}^{2}-m^{2}c^{2})\tilde\Xi=-(N+m^{2}c^{2})\tilde\Xi=0$: the pole of every spin leg sits on the same norm level set — but the residue is not scalar, since

$$
(\mathcal{A}_{p}-mc)^{-1}=\frac{\mathcal{A}_{p}+mc}{-(N(\tilde Q_{\Phi})+h^{2}\nu_{m}^{2})}=\frac{\mathcal{A}_{p}+mc}{-\mathcal{M}(\tilde Q_{\Phi})},
$$

so the residue at $\mathcal{M}=0$ is the action $\mathcal{A}_{p}+mc$ (up to the overall $-i$ from the Feynman normalization), which the on-shell spin-sum identity writes as $\mathcal{A}_{p}+mc=\sum_{r=1}^{2}\tilde w^{(r)}(\vec p)\bar{\tilde w}^{(r)}(\vec p)$ and $\mathcal{A}_{p}-mc=\sum_{r=1}^{2}\tilde v^{(r)}\bar{\tilde v}^{(r)}$, each product being the action $\tilde\Xi\mapsto\tilde w\tilde\Xi\bar{\tilde w}$. A spin leg is therefore a sum of two spin-state reductions with a common central pole — not one scalar reduction, and not unfactorizable — and the reduction carries two independent signs per leg, $s_{j}=+1$ outgoing and $-1$ incoming from the Fourier phase, $\varepsilon_{j}=+1$ on a $\tilde\Xi$ leg and $-1$ on a $\tilde\Xi^{\natural}$ leg from the numerator. Chirality is the side assigning the values $L$ (minus) and $R$ (plus); the momentum action exchanges the two values and the mass keeps each, so $\mathcal{A}_{p}\tilde\Xi=m\tilde\Xi$ splits into $\mathcal{A}_{p}\tilde\Xi_{R}=m\tilde\Xi_{L}$ and $\mathcal{A}_{p}\tilde\Xi_{L}=m\tilde\Xi_{R}$ — one equation on one element, written apart because each line holds on a different part, not two dynamics. On $100$ random real four-momenta the identity $(\mathcal{A}_{p}-mc)(\mathcal{A}_{p}+mc)\tilde\Xi=-\mathcal{M}(\tilde Q_{\Phi})\tilde\Xi$ and $\mathcal{A}_{p}^{2}\tilde\Xi=-N\tilde\Xi$ hold with largest deviation of order $10^{-15}$, and right multiplication by $\vec e_{z}$ passes through the action and reverses its sign — $\vec e_{x}\vec e_{z}=-\vec e_{z}\vec e_{x}$, $\vec e_{y}\vec e_{z}=-\vec e_{z}\vec e_{y}$ — carrying $R$ into $L$ and $L$ into $R$. The corpus carries two Dirac equations and they are not the same operator: the one-sided pair $\tilde\nabla_{\Phi}\tilde\Xi_{R}=2\pi\nu_{m}\tilde\Xi_{L}$, $(\tilde\nabla_{\Phi})^{\natural}\tilde\Xi_{L}=2\pi\nu_{m}\tilde\Xi_{R}$ (gradient from the left, mass as the pairing) is the one reduced here; Kravchenko's two-sided form $-(\tilde\nabla_{\Phi})^{\natural}F-2\pi\nu_{m}i\bar F\vec e_{z}=0$ (mass from the right through $\vec e_{z}$, with the componentwise conjugation $\bar F$) is another writing whose reduction would have to carry a conjugation through every leg, and the corpus does not attempt it.

### 6. The one-mode shadow, and the gap

For a single fermionic mode the field is replaced by the ladders $\ell_{x}=\tfrac12(i\vec e_{x}-\vec e_{y})$ and $\ell_{y}=\tfrac12(i\vec e_{x}+\vec e_{y})$, and direct computation gives $\ell_{x}\ell_{y}+\ell_{y}\ell_{x}=e_{t}$, $(\ell_{x}\ell_{y})(\ell_{y}\ell_{x})=0$, $\mathrm{Sc}\,\ell_{x}\ell_{y}=\mathrm{Sc}\,\ell_{y}\ell_{x}=\tfrac12$; the time-ordered two-point function $\theta(r'_{t})\ell_{x}\ell_{y}-\theta(-r'_{t})\ell_{y}\ell_{x}$ has vacuum value $\theta(r'_{t})$, and its Fourier transform

$$
D(\omega)=\frac{i\,\ell_{x}\ell_{y}}{\omega+i\epsilon}+\frac{i\,\ell_{y}\ell_{x}}{\omega-i\epsilon}
$$

has residue $i(\ell_{x}\ell_{y}+\ell_{y}\ell_{x})=ie_{t}$ at $\omega=0$, so $Z=1$ exactly — the truncated space having no continuum to renormalize into, which makes this finite-dimensional instance of LSZ exact rather than approximate. The gap: the S-matrix of a field is an operator on an infinite-dimensional Fock space and the reduction is a statement about that operator; the algebra provides the mass-shell symbol, the plane waves and the spin amplitudes, but not the reduction theorem, which concerns the asymptotics of an infinite-dimensional theory — the same gap as in the Fock, S-matrix, Wick and Bogoliubov articles, located here at the placement of the external legs on shell.

## What the Article Does Not Claim

- It does not write the vector or matrix reductions, and at the matrix rung the obstruction is structural (the fifteen Gauss laws).
- It does not claim the algebra supplies the reduction theorem, the adiabatic switching, the $Z$ factors, the free-field limit or the momentum deltas: these are transcribed standard results.
- It does not claim a biquaternion scalar is several complex scalars: the four-component reading is a component count.
- It does not claim $Z$ splits in general: it splits only for a self-energy that respects $\flat$.
- It does not use Kravchenko's two-sided equation as the reduced one, and does not reduce in that form.

## Five-Sentence Summary

1. LSZ turns a time-ordered correlator into an S-matrix element by Fourier transforming, amputating, going on shell, and dividing by $\sqrt Z$ per leg.
2. In the framework the amputator is the central mass-shell operator, whose zero set is the biquaternion-norm level set $N(\tilde Q_{\Phi})=-m^{2}c^{2}$, checked at $m=0.7$, $\vec p=(0.3,-0.9,1.1)$.
3. Amputation inverts the propagator, and because $\mathcal{M}$ is real central it acts on each sector identically, the non-real $i\epsilon$ being what exchanges them.
4. The residue of the pole is the wave-function renormalization, a central scalar for scalars and the action $\mathcal{A}_{p}+mc$ of rank two for spin, verified at $Z=2.3$ and to $10^{-15}$ on $100$ momenta.
5. For one mode the reduction closes with $Z=1$ exactly, while the field-level theorem and the matrix-rung reduction lie outside the algebra.

## One-Sentence Version

The LSZ formula's amputation is multiplication by the central mass-shell operator, a norm level set that is the light cone at $m=0$, and its residue is the wave-function renormalization — scalar for a scalar field, the rank-two action $\mathcal{A}_{p}+mc$ for spin — with only the one-mode truncation closing inside the algebra.

## What This Simplification Omits

- The introduction's inventory of findings, the derivation of LSZ from asymptotic fields and from the functional integral, the spectral representation and residue section, the section separating established results from interpretation, the closing account of the legacy Pauli and gamma formulation, the summary, the summary of notation, and the further reading.

Kept: the four operations and the scope paragraph on which rungs are reduced; the mass-shell operator with the sign argument and the $m=0.7$, $\vec p=(0.3,-0.9,1.1)$, $2.11$, $2.60$, $-0.490000$ check; the mass-fixed/argument-free exclusion; amputation as inversion with the Green's-function normalization; real centrality and the split; the plane wave, momentum delta, $Z$ definition with $2.3$, $0.4$, $-0.7$, $10^{-6}$, $2.3000004$, $2.2999996$; the scalar component count; the momentum action, its square, the residue $\mathcal{A}_{p}+mc$, the spin sums, the two signs per leg, chirality, the $10^{-15}$ checks, and the one-sided versus two-sided distinction; and the one-mode ladders with $Z=1$ and the gap.
