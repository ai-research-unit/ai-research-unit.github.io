# __The Chiral Condensate and Dynamical Symmetry Breaking in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-chiral-condensate-and-dynamical-symmetry-breaking-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** A chiral condensate is a nonzero vacuum expectation value of a fermion bilinear, $\langle\tilde{\Xi}^*iR_{\mathrm{axf},\vec e_x}\tilde{\Xi}\rangle\neq0$, in a theory whose Lagrangian contains no such term — the order parameter of a symmetry the Lagrangian respects and the vacuum does not — and the framework's mass term is precisely that bilinear, so the mass coefficient *is* the condensate up to the coupling:

$$
m\longleftrightarrow-2G\langle\tilde{\Xi}^*iR_{\mathrm{axf},\vec e_x}\tilde{\Xi}\rangle,
$$

with $\tilde{\Xi}$ the Dirac field of the companion articles, $R_{\mathrm{axf},\vec e_x}$ the right multiplication by the frame vector $\vec e_x$, and $G$ the coupling of the four-fermion interaction that produces the condensate.

The article's three-way ledger: what is *established and recomputed* is the algebraic carrier — the two phase symmetries of the massless equation, the bilinear odd under the chirality operator, and its rotation; what is *transcribed* is the Nambu–Jona-Lasinio dynamics, the critical coupling and the Goldstone counting, with every number recomputed from the integral; and what is *gap* is the strong dynamics itself.

## The Load-Bearing Ideas

### 1. The pair, the chirality operator, and what the mass term is

The mass is the linear, value-mixing pair

$$
\tilde{\nabla}_\Phi\tilde{\Xi}_R=2\pi\nu_m\tilde{\Xi}_L,\qquad(\tilde{\nabla}_\Phi)^{\natural}\tilde{\Xi}_L=2\pi\nu_m\tilde{\Xi}_R,
$$

with $\nu_m=m$ the mass wave number, the inverse of the mass length. The gradient equation acts by left multiplication only, so no chirality term is among its terms; the chirality is the frame's fifth basis operator, $\xi:Q\mapsto-iQ\vec e_z$, a right multiplication by $\vec e_z$.

The massless two-sided equation $\mathcal{D}\tilde{\Xi}=0$ therefore carries two phase symmetries: the vector phase $\tilde{\Xi}\mapsto\exp(i\theta_{\mathrm{cen}})\tilde{\Xi}$ on the left by a central element, and the axial phase $\tilde{\Xi}\mapsto\tilde{\Xi}\exp(\theta_{\mathrm{axi}}\vec e_z)$ on the right. The central phase passes through the linear chiral pair and is conserved; the axial phase does not and is broken — which is the whole breaking pattern of the article.

### 2. The bilinear is the order parameter, and it rotates into its partner

The scalar bilinear $\tilde{\Xi}^*iR_{\mathrm{axf},\vec e_x}\tilde{\Xi}$ is real, value-odd, carries no vector index, and vanishes on an element of a single value — so it pairs the two values and never one with itself.

Under the axial transformation it is not invariant but rotates into its pseudoscalar partner,

$$
A:\ \tilde{\Xi}^*iR_{\mathrm{axf},\vec e_x}\tilde{\Xi}\mapsto\cos(2\theta_{\mathrm{axi}})\,\tilde{\Xi}^*iR_{\mathrm{axf},\vec e_x}\tilde{\Xi}+\sin(2\theta_{\mathrm{axi}})\,\tilde{\Xi}^*iR_{\mathrm{axf},\vec e_x}(\tilde{\Xi}\vec e_z),
$$

with the partner rotating back — the angle being $2\theta_{\mathrm{axi}}$ and not $\theta_{\mathrm{axi}}$ because the rotation is applied once on each side of the pairing, and $\vec e_z\vec e_x\vec e_z=-\vec e_x$ together with $\vec e_z\vec e_x=-\vec e_x\vec e_z$ doubles the factors and cancels the cross term.

So a nonzero $\langle\tilde{\Xi}^*iR_{\mathrm{axf},\vec e_x}\tilde{\Xi}\rangle=-\Sigma^3\neq0$, with $\Sigma>0$ of mass dimension and the cube the bilinear's dimension, rotates into the pseudoscalar direction unless it vanishes: a nonzero condensate forces the axial symmetry to be broken, because *some* direction in the pair's plane must be chosen. Read back into the algebra, the number sits on the real scalar line $\mathbb{R}e_t\subset\mathbb{B}_C$ — the framework's exact way of saying the condensate is a Lorentz scalar and vector-neutral.

### 3. The gap equation and the critical coupling, transcribed and recomputed

The Nambu–Jona-Lasinio Lagrangian is $\mathcal{L}=\tilde{\Xi}^*iR_{\mathrm{axf},\vec e_x}\mathcal{D}\tilde{\Xi}+G[(\tilde{\Xi}^*iR_{\mathrm{axf},\vec e_x}\tilde{\Xi})^2+(\tilde{\Xi}^*iR_{\mathrm{axf},\vec e_x}(\tilde{\Xi}\vec e_z))^2]$, with $G$ of mass dimension $-2$; the combination is invariant under the axial rotation because the two bilinears rotate as a two-vector.

Linearising about the condensate replaces the four-fermion term by $m=-2G\langle\tilde{\Xi}^*iR_{\mathrm{axf},\vec e_x}\tilde{\Xi}\rangle$, and self-consistency gives the gap equation for $N_c$ spatial lines and a sharp cutoff $\Lambda$:

$$
m=4N_c\,G\,m\,I_1(m),\qquad I_1(m)=\int_0^{\Lambda}\frac{d^3p}{h^3}\frac{1}{\sqrt{\vec p^2+m^2}}.
$$

The chiral solution $m=0$ always exists; a nontrivial one needs $1=4N_cGI_1(m)$, and since $I_1$ decreases with $m$ the threshold sits at $m=0$: $1=4N_cG\Lambda^2/4\pi^2$, hence $G_c=\pi^2/(N_c\Lambda^2)$ — for $G>G_c$ the chiral solution is unstable and the transition is second order in mean field.

Recomputed directly from the integral, in units of the cutoff, for $N_c=3$ and $\Lambda=2.1263\times10^{-20}$:

| Quantity | Value |
|---|---|
| $I_1(0)=\Lambda^2/4\pi^2$ | $1.1425\times10^{-41}$ |
| $G_c=\pi^2/(N_c\Lambda^2)$ | $7.3051\times10^{38}$ |
| $I_1(m)$ at $m=0.3$ | $8.9049\times10^{-42}$ |
| $1/(4N_cI_1(m))$ | $9.3656\times10^{38}$ |
| $\langle\tilde{\Xi}^*iR_{\mathrm{axf},\vec e_x}\tilde{\Xi}\rangle$ at $m=0.3$ | $-5.2325\times10^{-60}$ |

**Two printed values disagree with the page's own arithmetic by a factor ten, in opposite directions:** the coupling column is ten times smaller than $1/(4N_cI_1)$ evaluated from the $I_1$ column beside it, and the last row's energy-cubed form is ten times larger than the cube of its own mass root. The numbers here are the printed ones, converted; the discrepancy is a slip on the page and is recorded in its migration report rather than repaired.

The fourth row is the coupling that makes $m=0.3$ a solution — $28\%$ above $G_c$, so a modest overshoot of the critical coupling sustains a constituent mass of that size. A constituent mass of order $9.8066\times10^{-21}$ with a cutoff of order $2.1263\times10^{-20}$ produces a condensate of order $-(8.1752\times10^{-21})^3$, which is the accepted size of the quark condensate. The multiplicity $N_c=3$ belongs to the transcribed model, not the framework, which has no strong group.

### 4. The coefficient is a genuine mass

Apply the conjugate gradient to the first member of the pair and use the second: $(\tilde{\nabla}_\Phi)^{\natural}(\tilde{\nabla}_\Phi\tilde{\Xi}_R)=2\pi\nu_m(\tilde{\nabla}_\Phi)^{\natural}\tilde{\Xi}_L=4\pi^2\nu_m^2\tilde{\Xi}_R$, and since $(\tilde{\nabla}_\Phi)^{\natural}\tilde{\nabla}_\Phi=\Box_\Phi$,

$$
\Box_\Phi\tilde{\Xi}_R=4\pi^2\nu_m^2\tilde{\Xi}_R\qquad\text{and symmetrically}\qquad\Box_\Phi\tilde{\Xi}_L=4\pi^2\nu_m^2\tilde{\Xi}_L:
$$

the coupling of the two values has rotated into the mass-shell condition of each half, which is the framework's positive statement that a condensate-generated $m$ is a physical mass and not a bookkeeping device.

The mean-field energy agrees: with $\sigma=-2G\langle\tilde{\Xi}^*iR_{\mathrm{axf},\vec e_x}\tilde{\Xi}\rangle$ the order parameter, $V(\sigma)=\frac{\sigma^2}{4G}-2N_c\int^{\Lambda}\frac{d^3p}{h^3}\sqrt{\vec p^2+\sigma^2}$, whose stationarity $1=4N_cGI_1(\sigma)$ is exactly the gap equation at $\sigma=m$ — self-consistent mass and minimised energy are the same statement, and $m=0$ is a minimum for $G<G_c$ and a maximum for $G>G_c$. But the condensate and $G_c$ depend on $\Lambda$, and only combinations fixed by the renormalised dynamics are physical: the table is a demonstration of size, not a prediction.

### 5. Which symmetry breaks, and where the pion is

A nonzero condensate breaks $\mathrm{U}(1)_A$ for one flavour and $\mathrm{SU}(N_f)_A$ for $N_f$ flavours down to the vector subgroup $\mathrm{SU}(N_f)_V$ — the vector symmetry, generated by the framework's central phase, is *not* broken.

The Goldstone count is $\dim G_{\mathrm{ch}}-\dim H=2(N_f^2-1)-(N_f^2-1)=N_f^2-1$: three pions for $N_f=2$ and eight for $N_f=3$; the modes are pseudoscalars, being the rotations of the partner $\tilde{\Xi}^*iR_{\mathrm{axf},\vec e_x}(\tilde{\Xi}\vec e_z)$ by the broken axial generators.

The count is $N_f^2-1$ and not $N_f^2$ because the axial abelian factor is broken by the same condensate — a naive count would add one mode — but the anomaly breaks $\mathrm{U}(1)_A$ explicitly, so its would-be Goldstone boson is the heavy $\digamma_{\mathrm{mes}}'$. With a nonzero bare quark mass the axial symmetry is broken explicitly as well as spontaneously, the Goldstones acquire mass and the condensate tilts — and the framework's linear chiral pair carries that explicit breaking by construction, since its coefficient is the mass. The spin-$0$ effective description — chiral Lagrangian, nonlinear sigma model, pion, and the decay constant's relation to the condensate — belongs to the spin-$0$ subcategory and is not developed here.

### 6. What is supplied, transcribed, and missing

Supplied: the linear chiral pair and with it the carrier of the condensate; the chirality operator and its two readings — commutation on the algebra, anticommutation on the two-sided equation; the bilinear odd under the chirality operator and its rotation; the axial current identity; and the exact placement of the order parameter on $\mathbb{R}e_t$.

Transcribed: NJL, the gap equation, $G_c$, the condensate's size, the Goldstone counting and theorem. Missing: the strong connection dynamics that produces the condensate in nature, the value of $G$, the scale $\Lambda$, and therefore the numerical value of the condensate and of the constituent mass — the framework is scale-free until these are supplied, and since the compact algebra inside $\mathbb{B}$ is at most $\mathrm{U}(2)$ of real dimension four, with every complex representation of even dimension, $\mathrm{SU}(3)$ is absent and a QCD-like condensate cannot be *derived*.

And the second kind of mass is not involved: the condensate is a chiral pairing, linear and built on the chiral pairing, not the antilinear self-pairing built on the real structure $\flat$, which the framework keeps strictly separate.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the equation is printed; the mass is the off-diagonal entry.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Five-Sentence Summary

1. A chiral condensate is a nonzero expectation of the bilinear odd under the chirality operator in a massless Lagrangian, and in the framework that bilinear is exactly what the linear chiral pair multiplies, so the mass coefficient equals the condensate times $-2G$.
2. The bilinear rotates into its pseudoscalar partner by twice the axial angle, so a nonzero condensate forces the axial symmetry to break while the central vector phase survives.
3. The NJL gap equation $m=4N_cGmI_1(m)$ gives a critical coupling $G_c=\pi^2/(N_c\Lambda^2)=7.3051\times10^{38}$ for $N_c=3$ and $\Lambda=2.1263\times10^{-20}$, with a second-order transition.
4. The coefficient is a real mass, since the pair implies $\Box_\Phi\tilde{\Xi}_R=4\pi^2\nu_m^2\tilde{\Xi}_R$, and the effective potential's stationarity is the same gap equation.
5. The breaking is $\mathrm{SU}(N_f)_A\to\mathrm{SU}(N_f)_V$, giving $N_f^2-1$ pseudoscalar Goldstones — three pions, eight for $N_f=3$ — with $\mathrm{U}(1)_A$'s would-be mode kept heavy by the anomaly, while the framework supplies the carrier and not the strong dynamics.

## One-Sentence Version

The framework supplies the exact algebraic carrier for a chiral condensate — the bilinear odd under the chirality operator whose expectation is the coefficient of its own mass term, rotating into its pseudoscalar partner under the axial phase — while the Nambu–Jona-Lasinio dynamics that makes it nonzero is transcribed and the strong group that would produce it is absent.

## What This Simplification Omits

- The long introduction, the action and generator-action formalism, the fixed-point-frame discussion, the derivation of the axial current identity, the detailed biquaternion reading list, the summary, the notation table and the further reading.

Kept: the claim with the bilinear and the $m\leftrightarrow-2G\langle\cdots\rangle$ identification; the three-way ledger; the linear pair with $\nu_m=m$; the chirality operator and the two phases; the bilinear's properties and its rotation with the $2\theta_{\mathrm{axi}}$ doubling and both unit relations; the order parameter $-\Sigma^3$ and its placement on $\mathbb{R}e_t$; the NJL Lagrangian with $G$'s dimension; the linearisation, the gap equation, $I_1$, $G_c$ and the second-order transition; all five recomputed values; the $28\%$ overshoot; the $9.8066\times10^{-21}$ and $-(8.1752\times10^{-21})^3$ comparison; the $N_c=3$ caveat; the mass-shell derivation in both chiralities; the effective potential, its stationarity and the minimum/maximum at $m=0$; the cutoff caveat; the breaking pattern with $\mathrm{SU}(N_f)_V$; the count $N_f^2-1$ with its $N_f^2$ contrast and the $\digamma_{\mathrm{mes}}'$; the explicit-breaking remark; and the supplied/transcribed/missing ledger with the $\mathrm{U}(2)$ and even-dimension reasons.
