# __The Fourier Transform and the Coupled Proca Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-coupled-proca-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The coupled Proca operator's symbol is the free symbol at a shifted four-wave-number plus one extra term that is the curvature, $\sigma_{\mathrm{gco}}(\pi)=(-\pi^{2}\delta_{\imath\jmath}-\pi_{\imath}\pi_{\jmath})+\frac{i\varkappa}{h}F_{\Phi,\imath\jmath}$ with $\pi_\imath=h\nu_\imath-qA_\imath$ — so the translation part is exact, the curvature part is an obstruction that no momentum reading can reproduce, and the mass sits in a different entry from the curvature and never enters it.

**Symbols:** $\pi_\imath=h\nu_\imath-qA_\imath$ the shifted four-momentum, with $h$ the action quantum, $\nu_\imath$ the wave number, $q$ the charge, $A_\imath$ the connection; $\delta_{\imath\jmath}$ the Kronecker delta; $\varkappa$ the coupling coefficient in the article's units; $F_{\Phi,\imath\jmath}=\partial_\imath A_\jmath-\partial_\jmath A_\imath$ the curvature; $\sigma_{\mathrm{gco}}$ the symbol; $\nu_m=\frac{mc}{h}$; $\tilde A$ the potential, $\tilde A_\Phi$ the connection, $\natural$ quaternion conjugation, $\operatorname{Vect}$ vector part; $\tilde\nabla_{\Phi,\mathrm{gco},\imath}$ the covariant derivative; $f_{\mathrm{frq}}$ the frequency, $\omicron_{\mathrm{pot}}$ the scalar potential, $c$ the speed of light.

## The Load-Bearing Ideas

### 1. The symbol splits into a translation and an obstruction

| term | what it is | how it behaves |
| --- | --- | --- |
| $-\pi^{2}\delta_{\imath\jmath}-\pi_{\imath}\pi_{\jmath}$ | the free Proca symbol with $\pi$ in place of $k$: one number times the identity plus a rank-one projector | exact wherever the coefficients are constant; moved by a gauge shift, since $\pi$ moves |
| $\frac{i\varkappa}{h}F_{\Phi,\imath\jmath}$ | the commutator of two covariant derivatives, antisymmetric and traceless in the four-vector reading | unmoved by a gauge shift, since $F$ does not move |

The identity behind the split is the corpus's own, $(\tilde\nabla_\Phi)^{\natural}_{\mathrm{gco}}\tilde\nabla_{\mathrm{gco},\Phi}=\sum_\imath\tilde\nabla_{\Phi,\mathrm{gco},\imath}^{2}+\frac{2\pi i\varkappa}{h}F_\Phi$, transformed term by term. The curvature term's trace vanishes, which is the parent's Lorenz argument in frequency space: taking the trace of the equation removes the commutator, so the curvature does not touch the constraint. A local transformation shifts $A_\imath$ by a gradient, hence shifts $\pi_\imath$ and leaves $F$ alone: the translation moves and the obstruction does not, which is the frequency-space form of covariance.

### 2. The translation is exact

With $F=0$ the second term vanishes identically, $\sigma_{\mathrm{gco}}(\pi)=-\pi^{2}\mathbb 1$, so the symbol's dependence on the coupling is entirely through $\pi_\imath=h\nu_\imath-qA_\imath$, and the mass shell reads $\pi^{2}=4\pi^{2}\nu_m^{2}$ — the parent's constant-background dispersion. The temporal component is $hf_{\mathrm{frq}}/c+\varkappa\omicron_{\mathrm{pot}}$, so the symbol's evenness is about $\omega=-\frac{2\pi\varkappa c\omicron_{\mathrm{pot}}}{h}$ rather than about zero, and $\vec\pi=h\vec\nu_\Phi-q\vec A$ puts the dispersion's minimum at $2\pi\vec\nu_\Phi=-\frac{\varkappa\vec A}{h}$, so a constant vector potential also shifts the axis of the inversion. The translation is the entire content of "the coupling is a shift".

### 3. The obstruction: same momentum, different curvature

Two connections can agree in $\pi$ at a point and disagree in $F$ there, and then the symbols differ, the difference being $\frac{2\pi i\varkappa}{h}(F^{(1)}-F^{(2)})$ and nothing else: so the symbol at a point is not a function of the momentum at that point. The example takes $A^{(1)}=0$ and $A^{(2)}$ with $A_2=0$ and $A_1=b\,r_2^{\prime}$, the parent's linear connection, whose curvature has $|F_{21}|=b=0.9$ and whose other components vanish, while at $r_0=(0,0,0,0)$ the two connections agree in every component because a linear connection vanishes there. The transform diagonalises a constant-coefficient operator and does nothing for a variable one: a background with curvature has no symbol, and the closest a symbol can come is the constant-connection symbol at each point. This is the position-space statement in another reading: the covariant field strength's extra term $\frac{2\pi i\varkappa}{h}\operatorname{Vect}(\tilde A_\Phi^{\natural}\tilde A)$ ranges from $0.7$ to $12$ over one hundred random draws at unit amplitude, so it is not a small correction. A two-form in four dimensions has rank four unless its invariants vanish, so the obstruction is a full-rank traceless addition in general — and the trace's vanishing is what leaves the constraint untouched.

### 4. The mass does not enter the obstruction

In the four-component reading $\sigma_{\mathrm{gco}}=(-\pi^{2}-4\pi^{2}\nu_m^{2})\delta_{\imath\jmath}+\frac{i\varkappa}{h}F_{\Phi,\imath\jmath}-\pi_{\imath}\pi_{\jmath}$, so the mass appears in one diagonal entry of the decomposition and the curvature in another, and neither can be written in terms of the other — the check being that the obstruction's trace is zero at every value of the mass. The mass's effect on the rank is the linear factor $-\nu_m^{2}$, the same at every curvature, while the curvature's effect is traceless and so cannot create or destroy that factor. With $F=0$ the eigenvalues are the free ones at $\pi$, and the multiplicities $\{\pi^{2}-\nu_m^{2},\pi^{2}-\nu_m^{2},\pi^{2}-\nu_m^{2},-\nu_m^{2}\}$ are unchanged in structure: what changes is the value, not the count. The independence does not say the coupling is spectroscopically invisible; it says the coupling's effect on the count is nil, while its effect on the values is the whole of the constant-background dispersion.

### 5. The extra term has no symbol, and the ladder says why

The covariant field strength's second term is a product of two fields, and a product is a convolution in frequency space, so the first term has a symbol and the second does not: the curvature's appearance as $\frac{2\pi i\varkappa}{h}F$ is a multiplier because a constant curvature is a constant, the product term is not. The companions' bench on a $256$-mode circle measures the three rungs: a delta is a multiplier and occupies one mode, a derivative of a delta is first order, a general function is a convolution and occupies all $256$ modes. Covariant differentiation is the derivative's floor, so a constant connection sits on the delta's rung, its curvature term being a multiplier there, and a varying one drops through the ladder. The free Proca symbol is exact because the coefficients are constant; the coupled one is exact only where the connection is.

### 6. The limits that every statement carries

The translation is exact for a constant connection and the obstruction is a multiplier only where the curvature is constant; every statement about the symbol carries that condition. The abelian case is the one treated: the commutator's value is the curvature with no second term from the algebra's non-commutativity, and a non-abelian coupling would add one. No sector is exchanged: the coupled field is one element with eight real parameters, its transform is $\mathbb B$-valued, and the symbol is a matrix only at a constant connection.

## Five-Sentence Summary

1. The coupled symbol is the free symbol at shifted four-momentum plus a curvature term that is the commutator of two covariant derivatives.
2. Where the curvature vanishes the symbol is exactly $-\pi^{2}$ times the identity, giving the mass shell $\pi^{2}=4\pi^{2}\nu_m^{2}$ and requiring a constant vector potential to shift the dispersion's minimum.
3. Two connections can share a momentum and differ in curvature, and then the symbols differ by exactly the curvature difference, so a curved background has no symbol at all.
4. The mass sits in a diagonal entry and the curvature in a traceless one, so the eigenvalues' multiplicities are unchanged in structure and the coupling's effect on the count is nil.
5. The field strength's product term has no symbol because a product is a convolution, and the mode ladder of one, first order and all $256$ says how far the exactness reaches.

## One-Sentence Version

Under the transform the coupled Proca operator becomes a shifted free symbol plus a curvature obstruction, exact at constant connection, unreproducible from momentum alone at a curved one, and invisible to the mass and to the count.

## What This Simplification Omits

- The conventions section, the transform's derivation of each term, the open questions, and the notation table.

Kept: the claim; the symbol list; the two-term table with the trace and covariance arguments; the translation with the mass shell, the shifted axis and the dispersion minimum; the obstruction with the shared-momentum example, $|F_{21}|=0.9$, the field-strength range and the rank-four remark; the mass entry with the multiplicity list; the product term's convolution argument with the $256$-mode ladder; and the three limits.
