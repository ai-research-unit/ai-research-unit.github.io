# __The Coupled Dirac Equation in a Constant Potential (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/the-coupled-dirac-equation-in-a-constant-potential.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A constant potential is a pure gradient, so the minimally coupled biquaternion Dirac equation it carries is the free equation at a shifted wavevector, $\tilde\Upsilon_{\Phi,\mathrm{gco}}=\tilde\Upsilon_\Phi+q\tilde A_\Phi$: the mass shell is translated and never resized, no constant potential opens a gap, and the conserved charges are the standard ones with the gradient made covariant — the covariant energy exceeding the canonical one by $qa_t$, which is the level shift read from the other side.

**Symbols:** $\tilde\Xi=\tilde\Xi_0e^{i\theta}$ the biquaternion Dirac field and its plane-wave form; $\tilde\Upsilon_\Phi=\frac{1}{2\pi}\tilde\nabla_\Phi\theta$ the canonical wavevector, $\tilde\Upsilon_{\Phi,\mathrm{gco}}=\tilde\Upsilon_\Phi+q\tilde A_\Phi$ the covariant one; $\tilde A_\Phi=i\,a_te_t+\vec A=\sum_{\imath} A_{\imath} e_{\imath}$ the constant potential, $a_t$ and $\vec A$ real, $q$ the charge, $\Gamma=-\sum_{\imath} A_{\imath} R_{\imath}$ the phase function that removes it; $\nu_m$ the mass wave number, the radius; $\kappa_t,\vec\kappa$ and $\pi_t,\vec\pi$ the kinetic and canonical components; $a_t$ the real scalar potential, $\tilde A_\Phi=i\,a_te_t+\vec A$; $c=1$; $\vec J$ the angular momentum with spin $\vec S$.

## The Load-Bearing Ideas

### 1. A constant potential is a pure gradient

On flat space $\Gamma=-\sum_{\imath} A_{\imath} R_{\imath}$ has $\partial_{\imath}\Gamma=-A_{\imath}$, so $\tilde A_\Phi=-\tilde\nabla_\Phi\Gamma$ up to a constant part that shifts nothing. The transformation $\tilde\Xi\mapsto\exp(-2\pi iq\sum_{\imath} A_{\imath} R_{\imath})\tilde\Xi$ is one central phase with a linear argument and carries the coupled equation to the free one. This is also why it is the only exact case: a constant connection is a multiplier, and a varying one turns the operator into a convolution with no wavevector to read.

### 2. One addition to the wavevector, and the translated hyperboloid

Acting on a plane wave, $\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi=2\pi i\tilde\Upsilon_{\Phi,\mathrm{gco}}\tilde\Xi$. The coupled pair becomes the free pair at the shifted argument, and eliminating one member gives the dispersion relation in two writings of one surface:

$$
\tilde\Upsilon_{\Phi,\mathrm{gco}}\tilde\Upsilon_{\Phi,\mathrm{gco}}^{\natural}=-\nu_m^{2},
\qquad
\bigl(\pi_t+qa_t\bigr)^{2}-\bigl\lvert\vec\pi+q\vec A\bigr\rvert^{2}=\nu_m^{2},
\qquad
\kappa_t^{2}-\lvert\vec\kappa\rvert^{2}=\nu_m^{2}.
$$

The radius is $\nu_m$ in all three; the potential moves the centre and nothing else. A uniform $a_t$ moves every level by $qa_t$ and leaves every spacing unchanged, and no constant potential opens a gap, because a shift of a variable cannot change a radius and a gap would need a scale of its own.

**The guard.** The norm of a sum is not the sum of the norms: the cross terms are the whole of the difference. Checked over five thousand random draws, the correct identity closes to $2\times10^{-14}$ while the additive form misses it by the whole cross term, of the size of the terms themselves. Dropping the cross terms would give a theory in which the potential rescales the mass.

### 3. The second-order reading says the same thing

For constant $\tilde A_\Phi$ the field strength vanishes, so the identity $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}=\sum_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}+2\pi iq\tilde F$ loses its curvature term and leaves the free wave operator with every component shifted. First order and second order are one statement, as a gauge transformation requires.

### 4. The charges, and the share the potential keeps

| charge | written | plane-wave value |
| --- | --- | --- |
| energy, $A$ static in $r'_t$ | $\int\mathrm{d}^3r\,\mathrm{Re}\,\mathrm{Sc}[\tilde\Xi^*\frac{i}{2\pi}\partial_{r'_t}\tilde\Xi]$ | $\kappa_t$ covariant, $\pi_t$ canonical, differing by $qa_t$ |
| momentum, $A$ static in $x_{\imath}$ | $\int\mathrm{d}^3r\,\mathrm{Re}\,\mathrm{Sc}[\tilde\Xi^*(-\frac{i}{2\pi})\vec\nabla_\Phi\tilde\Xi]$ | covariant = canonical shifted by $q\vec A$ |
| angular momentum | orbital part on $\nabla_{\mathrm{gco}}$, plus the spin $\vec S$ | the covariant orbital generator |

The pattern is one sentence: the canonical charge is the kinetic charge plus the potential's share. The angular-momentum modification is not optional — a rotation that moves the field and leaves the potential fixed is not a symmetry of the coupled equation, so with the ordinary derivative the orbital part alone would not be conserved. The charges are **formal**: convergence, regularisation and agreement with the operator expressions are not examined.

## Five-Sentence Summary

1. A constant potential is a pure gradient, so one central phase with a linear argument carries the coupled equation to the free one, and a constant connection is the only case where that substitution is exact.
2. On a plane wave the coupling is one addition to the wavevector, $\tilde\Upsilon_{\Phi,\mathrm{gco}}=\tilde\Upsilon_\Phi+q\tilde A_\Phi$, and the pair becomes the free pair at the shifted argument.
3. The mass shell is the free hyperboloid in the kinetic variables, so the potential translates it and cannot resize it: a uniform $a_t$ shifts every level by $qa_t$ and no constant potential opens a gap.
4. The second-order reading agrees because the curvature vanishes at constant $\tilde A_\Phi$, leaving the free wave operator with shifted components.
5. The conserved charges are the standard ones with the gradient made covariant, the covariant energy exceeding the canonical one by $qa_t$, and the angular momentum needs the covariant orbital generator because a rotation must move the potential with the field.

## One-Sentence Version

Because a constant potential is a pure gradient, the minimally coupled Dirac equation becomes the free equation at the shifted wavevector, so the mass shell is translated and not resized, no constant potential opens a gap, and the conserved charges differ from the free ones by exactly the potential's share, $qa_t$ in the energy.

## What This Simplification Omits

- The step-by-step removal of the connection in the full article's §*A Constant Potential Is a Pure Gradient*, the second-order derivation, and the section stating what is not claimed.

Kept: the claim; the symbol list; the pure-gradient argument with its reason for being the only exact case; the shifted pair with all three writings of the mass shell; the guard against adding norms, with its numbers; the second-order agreement; the charge table with the covariant orbital generator and the formal-charge caveat.
