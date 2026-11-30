# __The Coupled Schrödinger Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-coupled-schrodinger-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Minimal coupling in the algebra is one central operator in four slots, $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{2\pi iq}{h}\tilde A_\Phi$ with $\tilde A_\Phi=i(\omicron_{\mathrm{pot}}/c)e_t+\vec A$, and the coupled equation $i\frac{h}{2\pi}D_t\tilde\Xi=\frac{1}{2m}\sum_\imath(-i\frac{h}{2\pi}D_\imath)^{2}\tilde\Xi$ keeps the carrier, has an exact three-line covariance proof for a general element, and closes its current inside the algebra with no ingredient from outside $\mathbb B$.

**Symbols:** $\tilde\Xi\in\mathbb B$ the field; $D_t=\partial_{t'}-\frac{2\pi iq}{h}\omicron_{\mathrm{pot}}$ and $D_\imath=\partial_\imath+\frac{2\pi iq}{h}A_\imath$ the covariant derivatives; $\omicron_{\mathrm{pot}}$ the electric potential; $\vec A$ the vector potential; $q$ the coupling; $m$ the mass; $\nu_m$ the mass frequency; $\digamma_{\mathrm{cph}}=\exp(\frac{2\pi iq\Gamma}{h})$ the central unit of the local transformation; $\Gamma$ the local angle; $n=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ the density; $j_\imath$ the current; $\tilde H_{\mathrm{gco},\Psi}$ the shifted Hamiltonian.

## The Load-Bearing Ideas

### 1. The replacement is one rule applied slot by slot

The free equation has a fixed Hamiltonian with no room for a background acting at the position of the field; replacing the ordinary gradient by the covariant one gives $i\frac{h}{2\pi}D_t\tilde\Xi=\frac{1}{2m}\sum_\imath(-i\frac{h}{2\pi}D_\imath)^{2}\tilde\Xi$, which written out is $i\frac{h}{2\pi}\partial_{t'}\tilde\Xi+q\omicron_{\mathrm{pot}}\tilde\Xi=\frac{1}{2m}\sum_\imath(-i\frac{h}{2\pi}\partial_\imath+qA_\imath)^{2}\tilde\Xi$ with mechanical momentum $\vec\pi_\imath=-i\frac{h}{2\pi}D_\imath$. The equation has four copies and no more: $D_\imath$ has central coefficients, so it commutes with the units and acts on each of the four complex coefficients separately and identically. It is linear over $\mathbb C$ with a Hermitian operator, since $D_\imath$ is anti-Hermitian and $D_\imath^{2}$ Hermitian. Not this: it is not the second-order covariant d'Alembertian restricted to a slowly varying field.

### 2. Covariance is exact for a general element, in three lines

With $D'_\imath=\partial_\imath+\frac{2\pi iq}{h}A'_\imath$, $D'_\imath(\digamma_{\mathrm{cph}}\tilde\Xi)=\digamma_{\mathrm{cph}}(\partial_\imath+\frac{2\pi iq}{h}\partial_\imath\Gamma+\frac{2\pi iq}{h}A_\imath-\frac{2\pi iq}{h}\partial_\imath\Gamma)\tilde\Xi=\digamma_{\mathrm{cph}}D_\imath\tilde\Xi$: the two gradients cancel because one comes from the derivative of the central unit and the other from the connection's transformation, and nothing else could cancel them. Applying $D'_\imath$ again multiplies by $\digamma_{\mathrm{cph}}$ once more, and the temporal slot behaves the same, so the equation is form-invariant. The proof uses only the centrality of $\digamma_{\mathrm{cph}}$ and of the connection's coefficients: not commutativity of the field, not its reality, not the central field's collapse — which is why it holds for $\tilde\Xi\in\mathbb B$ and not only on a subclass.

### 3. The current closes inside the algebra

The phase symmetry's current is the free bilinear with every derivative covariant, $j_\imath=\frac{h}{4\pi mi}\mathrm{Sc}(\tilde\Xi^{*}D_\imath\tilde\Xi-(D_\imath\tilde\Xi)^{*}\tilde\Xi)=\frac{c}{2\pi\nu_m}\operatorname{Im}\mathrm{Sc}(\tilde\Xi^{*}D_\imath\tilde\Xi)$, with temporal component $n=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ and $\rho=2n$. The second equality is an identity: the bracket is $2i$ times a real number, so the current is real by construction and not by declaration. Conservation is exact off shell, $\partial_{t'}n+\sum_\imath\partial_\imath j_\imath=-\frac{1}{m}\operatorname{Im}\mathrm{Sc}[\tilde\Xi^{*}(\frac{1}{2m}\sum_\imath(-i\frac{h}{2\pi}D_\imath)^{2}-i\frac{h}{2\pi}D_t)\tilde\Xi]$, the right side being the residual contracted with the field and projected on the imaginary scalar part. Local invariance holds because the two factors of the bilinear acquire $\digamma_{\mathrm{cph}}$ and $\digamma_{\mathrm{cph}}^{-1}$; multiplying by $q$ gives the charge current $\vec J=q\vec j$, the source of $\tilde\nabla_\Phi\tilde F=-\mu\tilde J$, so the conservation of $J$ is the integrability condition of the connection's own equation. The sign of $n$ cannot be negative: $n$ is a sum of moduli and the density is a norm, not the temporal slot of a current — that is the second-order case's privilege.

### 4. The constant setting: two numbers shift

With constant $\tilde H_\Psi$ and constant connection, the coupled equation is the free one with $\tilde H_{\mathrm{gco},\Psi}=\tilde H_\Psi-q\omicron_{\mathrm{pot}}e_t+iq\vec A=(h_t-q\omicron_{\mathrm{pot}})e_t+i(\vec h_\Psi-q\vec A)$: the same form, two real numbers shifted, so every statement of the free article and its polar companion applies unchanged — the phase runs at $-(h_t-q\omicron_{\mathrm{pot}})\frac{2\pi}{h}$ and the rotor at the shifted vector. Read as a dictionary: $\vec h_\Psi$ was the free momentum and is now the mechanical momentum, $h_t$ was the energy and is now the canonical energy; the two shifts are the canonical-to-kinetic dictionary of the older literature. No local invariance is lost: under $\omicron_{\mathrm{pot}}\mapsto\omicron_{\mathrm{pot}}+\partial_{t'}\Gamma$ the phase rate would appear to change, but the phase's own shift compensates.

### 5. The non-relativistic limit of the coupled Klein–Gordon equation

The coupled Schrödinger system is the non-relativistic limit of the coupled Klein–Gordon system, scalar electrodynamics, in the same sense as in the free case: writing $(\sum_\imath D_\imath^{2}-\nu_m^{2})\tilde\Xi=0$ and setting $\tilde\Xi=e^{-ik_mr'_t}\tilde\Xi_{\mathrm{nr}}$ with $\nu_m=\frac{mc}{h}$ gives $i\frac{h}{2\pi}D_t\tilde\Xi_{\mathrm{nr}}\simeq\frac{1}{2m}\sum_\imath(-i\frac{h}{2\pi}D_\imath)^{2}\tilde\Xi_{\mathrm{nr}}$, with the same $D_\imath$ and $D_t$. The sign check that matters: the temporal slot of the Klein–Gordon equation carries $+\frac{2\pi iq}{h}A_t$ with $A_t=i\omicron_{\mathrm{pot}}/c$, and after the mass phase is removed it becomes the slot above. What the limit does not preserve: the Klein–Gordon density is the temporal slot of its current and changes sign with the branch, while the Schrödinger density is a norm — so the limit keeps the positive-frequency branch and discards the other. What the coupling does not add: no new prediction, no new solution, no new particle; the algebra's contribution is that the coupling is one element and the current needs no adjoint row.

## Five-Sentence Summary

1. Minimal coupling is one covariant derivative written in four slots, and the equation has four copies because its coefficients are central.
2. Covariance is exact for a general element and its proof uses only the centrality of the unit and the connection.
3. The current is a real derivative bilinear, conserved exactly off shell and invariant locally, and its charge form sources the field equation.
4. In the constant setting the coupling shifts two numbers and nothing else.
5. The coupled equation is the non-relativistic limit of the coupled Klein–Gordon equation, at the cost of discarding the negative-frequency branch and the signed density.

## One-Sentence Version

The coupled biquaternionic Schrödinger equation is the free one with one covariant derivative in place of the ordinary one, and it keeps its carrier, its covariance and its current without borrowing anything from outside the algebra.

## What This Simplification Omits

- The sign bookkeeping section; the derivation of the conservation identity's intermediate lines; the contrast with the spinor case; the open questions on domains, nonlinear coupling and many fields; the notation table and further reading.

Kept: the claim; the symbol list; the four-slot replacement; the covariance computation; the current with its identity and source; the constant-setting shifts; and the non-relativistic limit with its lost density sign.
