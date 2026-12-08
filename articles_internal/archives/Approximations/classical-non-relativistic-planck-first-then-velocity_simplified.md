# __Classical Non-Relativistic: $h\to0$ First, Then $v/c\to0$ (simplified)__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="classical-non-relativistic-planck-first-then-velocity.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Move two coordinates, and move them in this order — $h\to0$ (the constant of action) first, then $v/c\to0$ (the velocity over the speed of light) — and the result is Newtonian mechanics with a spin, whose spin–orbit coupling carries one half of the coefficient a naive substitution gives:

$$
H=\frac{p^2}{2m}+V+\underbrace{\frac{1}{2m^2c^2}\frac{1}{r}\frac{dV}{dr}\,\mathbf{L}\cdot\mathbf{S}}_{\text{one half of the naive coefficient}}+\cdots
$$

That half is the Thomas factor, and it exists in this order because the spin was still relativistic when the frame started to be non-relativistic. The order is the content: the reversed order gives a Galilean spin that does not precess and a spin–orbit coefficient with no factor of one half in it — both orders are legitimate limits of the same Lagrangian, they are limits of different sequences, and the difference between them is a physical term rather than a remainder.

## The Load-Bearing Ideas

### 1. Both limits act on one row, and the second deletes a term

$$
\bar{\tilde{\Xi}}\bigl(i\sum_\mu\varepsilon_\mu\gamma_\mu D_\mu-m\bigr)\tilde{\Xi}\;\xrightarrow{h\to0\ \text{at tree level}}\;\xrightarrow{v/c\to0}\;\tilde{\Xi}^\dagger\Bigl(\frac{\mathbf{p}^2}{2m}+V+\frac{1}{2m^2c^2}\frac1r\frac{dV}{dr}\,\mathbf{L}\cdot\mathbf{S}\Bigr)\tilde{\Xi},
$$

with $\mathbf{L}$ the orbital angular momentum, $\mathbf{S}$ the spin and $V(r)$ the central potential. The corner's Lagrangian is the point-particle one, the spin–orbit term being the whole content of the second arrow:

$$
L=\tfrac12m\mathbf{v}^2-V(r)+\frac{1}{2m^2c^2}\frac1r\frac{dV}{dr}\,\mathbf{L}\cdot\mathbf{S}+\mathcal{O}\!\left(\frac{v^4}{c^4}\right),
$$

and in field language the same expression is a Pauli density with the gauge sector shrunk to the Coulomb field. What is deleted is the lower Dirac component, the magnetic field's radiation, and every $\mathcal{O}(v^4/c^4)$ term; what is kept is one component, one scalar potential, and the $1/2$ in the spin–orbit coefficient — and read the other way round the coefficient comes out twice too large and the half has to be inserted by hand.

### 2. The arrow: Larmor plus Thomas

Step one is $h\to0$: the fermion is a classical spinning particle with a trajectory $x_\mu(\tau)$, a four-velocity $u_\mu$, and a spin four-vector $s_\mu$ with $s\cdot u=0$, obeying the BMT precession equation, and the gauge fields and the scalar are classical — the spin is a *vector* and not a two-component object.

Step two is $v/c\to0$: expanding the BMT equation in powers of $v/c$ and keeping the leading correction splits the precession rate into two pieces of different origin.

| Piece | Origin | Size |
|---|---|---|
| Larmor precession | the magnetic field in the particle's rest frame | $\mathcal{O}(v/c)$ |
| Thomas precession | the rotation of the comoving frame, i.e. the Wigner rotation | $\mathcal{O}(v^2/c^2)$, opposite sign |

For a central potential the two give $\boldsymbol{\omega}_{\mathrm{L}}=\tfrac{1}{2m^2c^2}\frac1r\frac{dV}{dr}\mathbf{L}$ and $\boldsymbol{\omega}_{\mathrm{T}}=-\tfrac12\boldsymbol{\omega}_{\mathrm{L}}$, so the net coefficient is one half of the Larmor value — in the atom this is the spin–orbit coupling, and in a storage ring it is the dominant precession.

Where a naive calculation goes wrong: a scalar's orbital angular momentum in a central field precesses at the Larmor rate, and treating the spin as a small vector carried along by that precession omits the fact that the frame in which the spin is defined is itself rotating as the particle turns — that rotation is the Thomas term, and a calculation starting from a Galilean spin has no frame left to rotate.

### 3. The two readings of the same expansion

The expansion is shared; what differs is whether the phase is a variable or an operator.

Read as classical mechanics, the result is a Kepler problem with a spin: the orbit is an ellipse, the spin precesses about the orbital angular momentum, and the precession rate contains the Thomas term — the observable being the polarisation of a stored beam. Read as quantum mechanics, re-quantising the same expanded Hamiltonian gives the Pauli equation with its relativistic corrections: the spin–orbit term just derived, the Darwin term from the non-relativistic reduction of the Dirac equation, and the relativistic kinetic correction $-\mathbf{p}^4/8m^3c^2$ — the three together giving the fine structure of hydrogen.

The two readings agree because the half is kinematic: it comes from the Lorentz group and not from the quantisation, so it is the same number whether the spin is a classical vector or a Pauli matrix — which is why the factor is quoted as a property of the corner rather than of the representation.

### 4. What the corner reproduces

The Bohr spectrum: the leading non-relativistic Hamiltonian is $p^2/2m-e^2/4\pi r$ and its spectrum is $E_n=-4.4439\times10^{-28}/n^2$, reproduced as the corner's zeroth order — a check on the potential and not on the expansion.

The fine structure in its $j$-dependent part: expanding the exact Dirac spectrum in $(Z\alpha)^2$ gives levels depending on $j$ and not on $\ell$, and the corner's expansion reproduces that dependence including the correct coefficient of the spin–orbit term — a genuine check because the exact Dirac spectrum is known independently.

The Thomas factor from a measurement: the precession of a polarised muon beam in a storage ring is measured to high precision and the rate contains the Thomas term with the factor one half, so a corner producing the Larmor value alone would disagree by the size of the Thomas term. The classical limit of the orbit: for $\mathbf{S}\to0$ the corner reduces to the Kepler problem with zero perihelion advance — correctly, because the relativistic precession of the *orbit* is a different term of order $(Z\alpha)^2$ that this corner keeps only partially.

### 5. Three failures, and the error bar

The Lamb shift is absent at every order: the corner keeps the Dirac degeneracy of $2s_{1/2}$ and $2p_{1/2}$, because the degeneracy is a property of the exact relativistic one-particle spectrum and the expansion preserves it, while the measured splitting is $1.4295\times10^{-34}$ and is a loop effect the corner has removed — no rearrangement of its series produces it, so the failure is structural, which is why the fine structure is called partial.

The anomalous moment does not enter, so the fine structure is off by a computable amount: with $g=2$ exactly here, the terms involving $g$ are off by a relative $\alpha/2\pi\approx1.2\times10^{-3}$ of their own size, and since the fine structure is a $(Z\alpha)^2$ effect the correction is $(Z\alpha)^2\alpha/2\pi=6\times10^{-8}$ in hydrogen. The hyperfine structure is present only in its leading form: the dipole–dipole interaction is in the corner, but the proton's structure enters as a form factor and a Zemach radius, both matching coefficients from a lower-energy corner, so the $1.9188\times10^{-34}$ line is reproduced to the accuracy of the proton's magnetic radius and not better.

| Source | Size in hydrogen | Note |
|---|---|---|
| the non-relativistic expansion at $\mathcal{O}(v^2/c^2)$ | $5.3\times10^{-5}$ | the coordinate of this corner |
| the next order, $\mathcal{O}(v^4/c^4)$ | $2.8\times10^{-9}$ | the first neglected term of the same series |
| the loop, absent by construction | $1.2\times10^{-3}$ | larger than both, and not in the series |

This table is the article's most important statement: a reader who takes the corner's fine structure as "hydrogen to $10^{-5}$" has quoted the smallest of the three numbers, since the correction the corner omits is a hundred times larger than the term it keeps beyond leading order.

## Five-Sentence Summary

1. Taking $h\to0$ before $v/c\to0$ yields a Pauli Hamiltonian whose spin–orbit coupling carries one half of the naive coefficient, the Thomas half.
2. That half is the sum of Larmor precession at $\mathcal{O}(v/c)$ and Thomas precession at $\mathcal{O}(v^2/c^2)$ with the opposite sign, the latter being the Wigner rotation of the comoving frame.
3. The corner reproduces the Bohr spectrum at $-4.4439\times10^{-28}/n^2$, the $j$-dependent fine structure, the measured Thomas factor and the zero perihelion advance of a spinless orbit.
4. It cannot produce the Lamb shift at $1.4295\times10^{-34}$, is off by $(Z\alpha)^2\alpha/2\pi=6\times10^{-8}$ in the fine structure, and keeps the hyperfine structure only to the proton's magnetic radius.
5. Its three error sources are $5.3\times10^{-5}$, $2.8\times10^{-9}$ and $1.2\times10^{-3}$, and the largest is the loop it deliberately removed.

## One-Sentence Version

Taking the classical limit before the non-relativistic one keeps the Thomas half in the spin–orbit coupling, making this corner a fine-structure theory at $10^{-5}$ of the fine structure whose largest error, $1.2\times10^{-3}$, is the loop it removed.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, the printed Pauli density, the fine-structure expansion details, and the cross-references to the lattice, classical-relativity, Thomas-precession, Madelung and Pauli-exercise articles.

Kept: the claim with the boxed Hamiltonian and the half; the order-is-the-content argument with the reversed-order result; the two-step row reduction with every deleted item named; the point-particle Lagrangian and the Coulomb-shrunk field version; the two precession pieces table with their sizes; the $\tfrac12$ relation and both physical settings; the naive-calculation failure; both readings with the Darwin and $-\mathbf{p}^4/8m^3c^2$ terms; the kinematic explanation of the half; all four reproductions with $-4.4439\times10^{-28}/n^2$; all three failures with $1.4295\times10^{-34}$, $1.2\times10^{-3}$ and $6\times10^{-8}$ and $1.9188\times10^{-34}$; and the three-row error table with its hundred-times remark.
