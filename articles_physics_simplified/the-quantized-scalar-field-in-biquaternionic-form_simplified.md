# __The Quantized Scalar Field in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-quantized-scalar-field-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The operator-valued field of the framework is biquaternionic in its phases only: it is an operator-valued distribution, $\tilde\Xi_{\mathrm{fop}}(\tilde R_\Phi)=\xi_{\mathrm{fop}}e_t$, whose value space is the centre — so it commutes with every element of the algebra, has no spin part in its Lorentz transformation, and is not itself an element of $\mathbb B$ — and whose only algebra is a central phase, $\exp(\pm i\theta_{\mathrm{pwp}})$, so its commutator $[\xi_{\mathrm{fop}}(x),\xi_{\mathrm{fop}}^{\dagger}(y)]=i\mathcal P_{\mathrm{PJ}}(x-y)$ is a c-number and it generates a CCR algebra on a module.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$; $\tilde R_\Phi$ the position element, $f$ a test function, $\tilde\Xi_{\mathrm{fop}}(f)=\int\mathrm d^{4}r\,f(x)\tilde\Xi_{\mathrm{fop}}(\tilde R_\Phi)$ the smeared field; $\xi_{\mathrm{fop}}$ the coefficient operator with $\xi_{\mathrm{fop}}^{\dagger}$ its adjoint; $\theta_{\mathrm{pwp}}=\frac{2\pi p\cdot x}{h}=\omega_{\vec p}r_t^{\prime}-\vec p\cdot\vec r$ the plane-wave angle; $A_{\vec p}^{2}=\frac{hc}{4\pi E_{\vec p}}$ the mode amplitude squared (a length), $E_{\vec p}$ the mode energy; $a_{\vec p}$, $b_{\vec p}$ the particle and antiparticle annihilators with $a_{\vec p}^{\dagger}$, $b_{\vec p}^{\dagger}$; $\xi_{\mathrm{fop}}^{(+)}$ and $\xi_{\mathrm{fop}}^{(-)}$ the positive- and negative-frequency parts; $h$ the action quantum, $c$ the speed of light, $\omega_{\vec p}$ the angular frequency, $\vec p$ the momentum, $t^{\prime}$ and $\vec r$ the coordinates; $\mathcal C$ charge conjugation, $Ϙ_{\mathrm{fop}}$ the charge; $\mathcal P_{\mathrm{PJ}}$ the Pauli–Jordan function, $W$ the Wightman function, $\mathcal G_F$ the Feynman propagator; $\tilde P_\Phi=i\omega e_t+\vec p$ the four-momentum, $\mu$ the mass parameter, $N=-\omega^{2}+\vec p^{\,2}$, $\epsilon$ the prescription's small parameter, $\mathrm J$ the step function; $\flat$ the anti-Hermitian conjugation, $\operatorname{Sc}$ the scalar part, $T$ time ordering.

## The Load-Bearing Ideas

### 1. The value space is the centre, with three consequences

Quantization replaces the field by an operator-valued distribution, $\tilde\Xi_{\mathrm{fop}}(f)=\int\mathrm d^{4}r\,f(x)\tilde\Xi_{\mathrm{fop}}(\tilde R_\Phi)$, the smeared object being the well-defined operator on the Fock space, and its value space is the centre: $\tilde\Xi_{\mathrm{fop}}=\xi_{\mathrm{fop}}e_t$ with every coefficient multiplying the central unit. Three consequences follow: the field commutes with the algebra, $[\tilde\Xi_{\mathrm{fop}}(f),\tilde Q]=0$ for every $\tilde Q\in\mathbb B$; there is no spin part to its Lorentz transformation, since a field in a nontrivial representation would transform by a rotor $\tilde U\in\mathbb B_\Psi$; and the field is not an element of $\mathbb B$, its coefficients $a_{\vec p}$ and $b_{\vec p}$ not being in the algebra, as the trace argument shows.

### 2. The two frequency parts, and their invariance

The decomposition is the operator form of the parent's two-branch structure: $\xi_{\mathrm{fop}}^{(+)}=\int\frac{\mathrm d^{3}p}{h^{3}}A_{\vec p}a_{\vec p}e^{-i\theta_{\mathrm{pwp}}}$ and $\xi_{\mathrm{fop}}^{(-)}=\int\frac{\mathrm d^{3}p}{h^{3}}A_{\vec p}b_{\vec p}^{\dagger}e^{+i\theta_{\mathrm{pwp}}}$, with $\xi_{\mathrm{fop}}=\xi_{\mathrm{fop}}^{(+)}+\xi_{\mathrm{fop}}^{(-)}$. Because $a_{\vec p}\lvert0\rangle=0$ for every $\vec p$, $\xi_{\mathrm{fop}}^{(+)}\lvert0\rangle=0$ and $\langle0\lvert\xi_{\mathrm{fop}}^{(-)}=0$: the positive-frequency part is the annihilation part and the negative-frequency part the creation part. The split is Lorentz invariant, because it is defined by the sign of the energy and the sign of the energy is preserved by orthochronous Lorentz transformations.

### 3. Real and complex, and the conjugation that is not charge conjugation

In the complex (charged) case $\xi_{\mathrm{fop}}^{\dagger}\ne\xi_{\mathrm{fop}}$ and the expansion carries two independent operator sets. Charge conjugation is $\mathcal C:\xi_{\mathrm{fop}}\mapsto\xi_{\mathrm{fop}}^{\mathcal C}=\xi_{\mathrm{fop}}^{\dagger}$ with $a_{\vec p}\leftrightarrow b_{\vec p}$ and $Ϙ_{\mathrm{fop}}\mapsto-Ϙ_{\mathrm{fop}}$, and it leaves the commutators and the Hamiltonian invariant. In the real (neutral) case $\xi_{\mathrm{fop}}^{\dagger}=\xi_{\mathrm{fop}}$ forces $b_{\vec p}=a_{\vec p}$, so the field creates and destroys its own antiparticle, the charge vanishes identically, and the $\mathrm U(1)$ symmetry is absent. The algebra's anti-Hermitian conjugation $\tilde\Xi^{\flat}=-\tilde\Xi^{*}$, which on a central element is $\xi e_t\mapsto-\xi^{*}e_t$, is not charge conjugation: it is the real structure of the algebra, not the particle–antiparticle exchange.

### 4. The commutator is a c-number, so the algebra is a CCR algebra

From the mode algebra, $[\xi_{\mathrm{fop}}(x),\xi_{\mathrm{fop}}^{\dagger}(y)]=\int\frac{\mathrm d^{3}p}{h^{3}\frac{hc}{4\pi E_{\vec p}}}(e^{-ip\cdot(x-y)\frac{2\pi}{h}}-e^{+ip\cdot(x-y)\frac{2\pi}{h}})\equiv i\mathcal P_{\mathrm{PJ}}(x-y)$, while $[\xi_{\mathrm{fop}}(x),\xi_{\mathrm{fop}}(y)]=0$ and $[\xi_{\mathrm{fop}}^{\dagger}(x),\xi_{\mathrm{fop}}^{\dagger}(y)]=0$. The right-hand side is a multiple of the identity, so the field generates a CCR algebra whose brackets are central: the field is an operator, but the algebra it generates is commutative in the algebraic sense that all its brackets are numbers. The three physical properties hold: at equal times the commutator vanishes because the momentum integrand is odd, and it vanishes for spacelike separations.

### 5. The two-point function and the propagator's pole

The Wightman function is $W(x-y)=\langle0\lvert\xi_{\mathrm{fop}}(x)\xi_{\mathrm{fop}}^{\dagger}(y)\rvert0\rangle=\int\frac{\mathrm d^{3}p}{h^{3}\frac{hc}{4\pi E_{\vec p}}}e^{-ip\cdot(x-y)\frac{2\pi}{h}}$, the positive-frequency part of the commutator function, annihilated by the Klein–Gordon operator in each variable, $(\Box_\Phi-\mu^{2})W=0$, because every mode is on shell. The Feynman propagator is the time-ordered combination $\mathcal G_F(x-y)=\mathrm J(x_0-y_0)W(x-y)+\mathrm J(y_0-x_0)W(y-x)$, with momentum-space form $\mathcal G_F(p)=\frac{-i}{N+\mu^{2}-i\epsilon}$ and $N=-\omega^{2}+\vec p^{\,2}$, the $i\epsilon$ selecting the positive-frequency part for forward propagation. The biquaternion reading is a rewriting of the denominator: $-(N+\mu^{2})=-(\langle\tilde P_\Phi\rangle_{\natural}+\mu^{2})$, so the pole is the mass-shell level set $\langle\tilde P_\Phi\rangle_{\natural}=-\mu^{2}$. Not claimed: no spin part, no non-commutative bracket, and no element of $\mathbb B$ in the operator's coefficients. Left open: whether the field should be $\mathbb B$-valued rather than central; whether a Fock space native to $\mathbb B$ exists; and how the vacuum energy's quartically divergent constant is to be regularized or interpreted.

## Five-Sentence Summary

1. The quantized field is an operator-valued distribution whose value space is the centre, so it commutes with the algebra, has no spin part, and is not an element of $\mathbb B$.
2. Its positive-frequency part annihilates the vacuum and its negative-frequency part creates, and the split is Lorentz invariant because the sign of the energy is.
3. The complex case has two operator sets and charge conjugation $a\leftrightarrow b$ with $Ϙ\mapsto-Ϙ$; the real case sets $b=a$ and loses the charge and the $\mathrm U(1)$ symmetry.
4. Its commutator $i\mathcal P_{\mathrm{PJ}}(x-y)$ is a c-number, so the field generates a CCR algebra with central brackets, vanishing at equal times and at spacelike separation.
5. The Wightman function is on shell and the Feynman propagator's pole is the mass-shell level set $\langle\tilde P_\Phi\rangle_{\natural}=-\mu^{2}$.

## One-Sentence Version

The quantized scalar field is biquaternionic only in its phases — an operator-valued distribution over the centre, with central commutators and a mass-shell pole — and everything else about it is the standard scalar field's structure carried on a module.

## What This Simplification Omits

- The conventions restatement; the transformation of the field operator; the Schrödinger functional and the field basis; the fuller list of what is standard and what is open; the notation table and the further-reading list.

Kept: the claim; the symbol list; the centre's three consequences; the frequency split; real versus complex with the conjugation distinction; the c-number commutator; and the two-point functions with the pole statement and the not-claimed list.
