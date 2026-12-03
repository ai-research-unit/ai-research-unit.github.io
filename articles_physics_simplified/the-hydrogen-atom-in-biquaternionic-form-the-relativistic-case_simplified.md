# __The Hydrogen Atom in Biquaternionic Form: The Relativistic Case (simplified)__

----> <a href="../articles_physics/the-hydrogen-atom-in-biquaternionic-form-the-relativistic-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The relativistic hydrogen atom is the Dirac–Coulomb problem — a spin-$\tfrac12$ particle of mass $m$ bound by $V(r)=-\frac{\kappa}{r}$ with $\kappa=\frac{\mathfrak Ze^{2}}{4\pi\epsilon_0}$ — and in the biquaternion framework the spin stops being a spectator because the spin–orbit operator is a Hermitian element of $\mathbb B_\Psi$, while the exact spectrum is the standard Sommerfeld–Dirac formula transcribed, not derived.

**Symbols:** $\mathbb B$ the biquaternion algebra, $\mathbb B_\Psi$ its informational sector; $\tilde\Xi$ the field; $\tilde\nabla_\Phi$ the corpus gradient with $(\tilde\nabla_\Phi)^{\natural}$ its conjugate; $\nu_m=\frac{mc}{h}$ the mass wave number, $m$ the mass, $h$ the action quantum, $c$ the speed of light; $\mathfrak Z$ the nuclear charge number, $e$ the elementary charge, $\epsilon_0$ the vacuum permittivity, $\alpha=\frac{e^{2}}{4\pi\frac{h}{2\pi}c\epsilon_0}$ the fine-structure constant, $\kappa=\mathfrak Z\frac{h}{2\pi}c\alpha$; $V$ the potential, $ϙ$ the charge, $\xi_{\mathrm{scl}}$ the scalar potential; $\vec\pi=\vec p-ϙ\vec A$ the kinetic momentum, $\vec A$ the vector potential; $L_{\mathrm{orb},k}$ the orbital angular momentum, $\tilde S_{\Psi,k}=\frac{h}{4\pi}i\vec e_\imath$ the spin element, $\tilde S_{\Psi,\mathrm{tot},k}=L_{\mathrm{orb},k}e_t+\tilde S_{\Psi,k}$ the total; $n$ the principal quantum number, $l$ the orbital one, $s_{\mathrm{tot}}$ the total (the literature's $j$), $s_{\mathrm{tot},z}$ its projection; $\delta_{s_{\mathrm{tot}}}$ the Sommerfeld parameter; $\beta,\alpha_\imath$ the basis operators; $\digamma_{\mathrm{cph}}=\exp(i\theta_{\mathrm{cph}})$ a central phase.

## The Load-Bearing Ideas

### 1. The Hamiltonian leaves the scalar slot

Non-relativistically the Hamiltonian is $\tilde H_\Psi=h_te_t$, a scalar multiple of the identity, and its vanishing vector part is what makes spin a spectator; relativistically the elimination of the small component at relative order $c^{-2}$ produces $H=\frac{\vec\pi^{2}}{2m}+ϙ\xi_{\mathrm{scl}}-\frac{ϙ}{m}\sum_\imath B_\imath\tilde S_{\Psi,k}-\frac{\vec\pi^{4}}{8m^{3}c^{2}}+\frac{1}{8\,4\pi^{2}\nu_m^{2}}\vec\nabla_\Phi^{2}V-\frac{ϙ}{2m^{2}c^{2}}\sum_\imath(\vec E\times\vec\pi)_\imath\tilde S_{\Psi,k}$, whose last three terms are the relativistic kinetic correction, the Darwin term and the spin–orbit coupling. The spin–orbit term becomes $\frac{1}{2m^{2}c^{2}}\frac1r\frac{\mathrm dV}{\mathrm dr}\sum_\imath L_{\mathrm{orb},k}\tilde S_{\Psi,k}$, and in the framework's operators the coupling is $\sum_\imath(L_{\mathrm{orb},k}e_t)\tilde S_{\Psi,k}=\frac{ih}{4\pi}\sum_\imath L_{\mathrm{orb},k}\vec e_\imath\in\mathbb B_\Psi$: a Hermitian element of the informational sector whose scalar part vanishes and whose vector part carries the spin — the orbital part in the scalar slot, the spin part in the vector slot. The spin is no longer a spectator, and the algebraic statement is the commutator structure: the spin–orbit operator commutes with the total angular momentum, $[\sum_\imath(L_{\mathrm{orb},k}e_t)\tilde S_{\Psi,k},\tilde S_{\Psi,\mathrm{tot},j}]=0$, but not with the orbital or the spin operators separately, so the total remains conserved while the spin has become dynamical. What removes $l$ is not either of those failures but the Dirac structure, and only in the exact problem: in a Dirac–Coulomb eigenstate the upper and lower components carry the two different orbital quantum numbers $l=j\mp\tfrac12$, so a single $l$ cannot label the state; and $[\sum_\imath(L_{\mathrm{orb},k}e_t)\tilde S_{\Psi,k},(L_{\mathrm{orb}})^{2}]=0$ and $[\sum_\imath(L_{\mathrm{orb},k}e_t)\tilde S_{\Psi,k},\tilde S_\Psi^{2}]=0$ show neither magnitude is lost.

### 2. The good quantum numbers

The total angular momentum is the sum $\tilde S_{\Psi,\mathrm{tot},k}=L_{\mathrm{orb},k}e_t+\tilde S_{\Psi,k}$, and because the two parts commute and each satisfies the angular-momentum algebra so does the sum, $[\tilde S_{\Psi,\mathrm{tot},i},\tilde S_{\Psi,\mathrm{tot},j}]=i\frac{h}{2\pi}\epsilon_{\imath\jmath\ell}\tilde S_{\Psi,\mathrm{tot},k}$, with the Casimir taking $\frac{h^{2}}{4\pi^{2}}s_{\mathrm{tot}}(s_{\mathrm{tot}}+1)$ on the coupled states and the branches $s_{\mathrm{tot}}=l\pm\tfrac12$ for $l\ge1$ and $s_{\mathrm{tot}}=\tfrac12$ for $l=0$. The relativistic Coulomb eigenstates are the coupled states $|n,l,s_{\mathrm{tot}},s_{\mathrm{tot},z}\rangle$ built with the Clebsch–Gordan coefficients of $\tfrac12\otimes l$; the good labels are $n$, $s_{\mathrm{tot}}$, $s_{\mathrm{tot},z}$ together with the parity, with ranges $s_{\mathrm{tot}}=\tfrac12,\tfrac32,\dots,n-\tfrac12$ and $s_{\mathrm{tot},z}=-s_{\mathrm{tot}},\dots,+s_{\mathrm{tot}}$; $l$ is not among them. What the relativistic treatment breaks is the degeneracy across different $s_{\mathrm{tot}}$ at fixed $n$, not the degeneracy inside a pair, which is the Coulomb accident surviving as the two $l$ values at fixed $s_{\mathrm{tot}}$.

### 3. The total Casimir is not a scalar — that is the slot split made visible

$L_{\mathrm{orb},k}$ is a real scalar and so occupies the $e_t$ slot; $\tilde S_{\Psi,k}=\frac{h}{4\pi}i\vec e_{\imath}$ is a vector and occupies a vector slot. The sum is Hermitian because each summand is.

The pure-spin Casimir is a **number in the algebra**: $\tilde S_{\Psi}^{2}=\frac{3h^{2}}{16\pi^{2}}e_t$, a scalar multiple of the identity, hence central in $\mathbb{B}$ strictly — it commutes with every element, not merely with the three spin operators. Adding orbital angular momentum destroys that:

$$
\tilde S_{\Psi,\mathrm{tot}}^{2}=\Bigl(L^{2}+\frac{3h^{2}}{16\pi^{2}}\Bigr)e_t+i\,\frac{h}{2\pi}\sum_{\imath}L_{\mathrm{orb},k}\vec e_{\imath},
$$

because the cross terms $2\sum_\imath(L_{\mathrm{orb},k}e_t)\tilde S_{\Psi,k}$ do not cancel. The total Casimir acquires a **vector part proportional to the spin–orbit operator**, so it is central only in the enveloping algebra of the rotation group on the coupled space, not in $\mathbb{B}$.

**"Central" has two meanings in this corpus and only one of them is algebraic.** A scalar multiple of $e_t$ is central in the algebra; an operator commuting with a chosen set of generators is central only relative to that set. The biquaternion setting makes the difference a **slot count**, which a matrix formulation hides.

**The spin–orbit eigenvalues.** $\vec L\cdot\vec S\to\frac{h^{2}}{8\pi^{2}}\bigl[s_{\mathrm{tot}}(s_{\mathrm{tot}}+1)-l(l+1)-\tfrac34\bigr]$, giving $+\frac{h^{2}l}{8\pi^{2}}$ for $s_{\mathrm{tot}}=l+\tfrac12$ and $-\frac{h^{2}(l+1)}{8\pi^{2}}$ for $s_{\mathrm{tot}}=l-\tfrac12$: the sign is the branch, the magnitude is $l$.

### 4. The exact spectrum, transcribed

$E_{ns_{\mathrm{tot}}}=mc^{2}[1+\frac{(\mathfrak Z\alpha)^{2}}{(n-\delta_{s_{\mathrm{tot}}})^{2}}]^{-1/2}$ with $\delta_{s_{\mathrm{tot}}}=s_{\mathrm{tot}}+\tfrac12-\sqrt{(s_{\mathrm{tot}}+\tfrac12)^{2}-(\mathfrak Z\alpha)^{2}}$, depending on $n$ and $s_{\mathrm{tot}}$ only. The formula is the standard exact Dirac–Coulomb result, quoted and not derived here, and it is not derived anywhere in the corpus from the algebra's own equation; its domain requires $\mathfrak Z\alpha<s_{\mathrm{tot}}+\tfrac12$, since otherwise the square root is imaginary, and at the endpoint the lowest state of that $s_{\mathrm{tot}}$ returns $E=0$, which is not the lower continuum — the free gap is $(-mc^{2},mc^{2})$, so $E=0$ lies halfway across it. Expanding in $(\mathfrak Z\alpha)^{2}$ gives $E_{ns_{\mathrm{tot}}}=mc^{2}-\frac{mc^{2}(\mathfrak Z\alpha)^{2}}{2n^{2}}-\frac{mc^{2}(\mathfrak Z\alpha)^{4}}{2n^{3}}(\frac{1}{s_{\mathrm{tot}}+1/2}-\frac{3}{4n})+O((\mathfrak Z\alpha)^{6})$: the leading term is the non-relativistic $E_n=-\frac{m\kappa^{2}}{2\frac{h^{2}}{4\pi^{2}}n^{2}}=-\frac{mc^{2}(\mathfrak Z\alpha)^{2}}{2n^{2}}$ and the next is the fine-structure shift $\delta E_{\mathrm{fs}}=-\frac{mc^{2}(\mathfrak Z\alpha)^{4}}{2n^{3}}(\frac{1}{s_{\mathrm{tot}}+1/2}-\frac{3}{4n})$, whose $s_{\mathrm{tot}}$-dependence is the $l$-splitting read off the exact formula; the expansion was recomputed exactly in rational arithmetic for every $n\le6$ and every allowed $s_{\mathrm{tot}}$. The total state count at each $n$ is unchanged and only redistributed, $2\sum_{s_{\mathrm{tot}}=1/2}^{n-3/2}(2s_{\mathrm{tot}}+1)+(2(n-\tfrac12)+1)=2n^{2}$, verified for $n\le6$. The fine-structure shift decomposes into three physical contributions — the relativistic kinetic correction, the spin–orbit term and the Darwin term — which the companion exercise obtains from the Foldy–Wouthuysen reduction.

### 5. Minimal coupling and the finite basis

The Coulomb field is introduced by minimal coupling into the linear, chirality-off-diagonal mass pair, and the coupled massive equation is exactly covariant, the central phase passing through the mass pair; the potential is the static point-nucleus case $\vec A=0$ with $\xi_{\mathrm{scl}}=\frac{\mathfrak Ze}{4\pi\epsilon_0r}$, so the potential energy of a charge $ϙ$ is $ϙ\xi_{\mathrm{scl}}=-\frac{\kappa}{r}$. A numerical realization needs a finite basis, which the corpus does not carry, and the framework puts one condition on it: the kinetic balance $\tilde\Xi_{\mathrm{sml}}=\frac{1}{2mc}\sum_\imath\pi_\imath\vec e_\imath\tilde\Xi_{\mathrm{lar}}\vec e_z+O(c^{-3})$, with a magnetic balance and the phase of the basis forced by the covariance identity. The condition supplies the basis, not the solution: it gives no radial function, no orbital dynamics and no value for $\kappa$ or $\alpha$, and the radial Dirac–Coulomb solution inside the algebra remains unwritten; what it does give is that the transcription, once discretized, carries the framework's non-relativistic relation and its covariance by construction.

### 6. The accounting

| feature | status |
| --- | --- |
| total angular momentum, its algebra and Casimir | algebraic, inherited and rechecked |
| spin–orbit operator and its eigenvalues | algebraic, inherited and rechecked |
| $l$ broken at fixed $n$, $(n,s_{\mathrm{tot}})$ labelling | derived from the spectrum and the Dirac structure |
| total state count $2n^{2}$, redistributed | recomputed |
| exact spectrum $E_{ns_{\mathrm{tot}}}$ | transcribed |
| fine-structure shift and its decomposition | verified, transcribed |
| Coulomb potential, $\kappa$, $\alpha$, $\mathfrak Z$ | input |
| algebra-level minimal coupling of the massive field | worked out, covariant in the algebra reading |
| finite basis | not in the corpus |
| kinetic balance and magnetic balance | algebraic, used as a condition / forced by covariance |
| deviation from standard physics | none found |

The algebraic content is real but narrow: the framework supplies the spin algebra, the sector placement of the spin–orbit coupling, and the bookkeeping, not the spectrum. Open: the algebra-level minimal coupling; the nature of the mass term; a framework derivation of the spectrum from the radial system; the supercritical regime where $\mathfrak Z\alpha$ passes $s_{\mathrm{tot}}+\frac12$; radiative corrections, which the classical equation does not contain; many-electron and finite-nuclear-size effects; the standing empirical question, since the spectrum predicts nothing beyond standard relativistic quantum physics for hydrogen; and a complex self-dual Coulomb field.

## Five-Sentence Summary

1. Relativistically the Hamiltonian acquires a vector part, and the spin–orbit coupling is the Hermitian element $\frac{ih}{4\pi}\sum_\imath L_{\mathrm{orb},k}\vec e_\imath$ of $\mathbb B_\Psi$, so the spin stops being a spectator.
2. The spin–orbit operator commutes with the total angular momentum but not with orbital or spin separately, and it is the Dirac structure, not either failure, that removes $l$ from the labels.
3. The good labels are $n$, $s_{\mathrm{tot}}$, $s_{\mathrm{tot},z}$ and the parity, with $s_{\mathrm{tot}}=\tfrac12,\dots,n-\tfrac12$, and the broken degeneracy is the one across $s_{\mathrm{tot}}$ at fixed $n$.
4. The exact spectrum is the transcribed Sommerfeld–Dirac formula with $\delta_{s_{\mathrm{tot}}}$, valid for $\mathfrak Z\alpha<s_{\mathrm{tot}}+\tfrac12$, whose expansion gives the non-relativistic term and the fine structure, checked in rational arithmetic for $n\le6$, with $2n^{2}$ states redistributed.
5. The finite basis needs the kinetic balance condition, and the accounting finds the algebra's contribution real but narrow, with the potential, constants, basis and any deviation from standard physics all outside.

## One-Sentence Version

The relativistic hydrogen atom in biquaternion form is the Dirac–Coulomb problem whose only genuinely algebraic contribution is the sector placement of the spin–orbit coupling and the spin algebra, the exact spectrum being the standard Sommerfeld–Dirac formula transcribed and predicting no deviation.

## What This Simplification Omits

- The operator-frame reading of the equation in basis operators, the full balance derivation, the legacy Pauli gamma section, the notation table, the further-reading list, the eight open questions in full and the sixteen-row accounting table.

Kept: the claim; the symbol list; the Hamiltonian's vector part with the spin–orbit commutators and the removal of $l$; the good quantum numbers; the slot split and the total Casimir's vector part, with the two senses of "central" and the spin–orbit eigenvalues; the exact spectrum with its domain, endpoint remark, fine structure and $2n^{2}$ count; minimal coupling with the kinetic balance; and the condensed accounting with the open questions.
