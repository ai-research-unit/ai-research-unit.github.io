# __The Fourier Transform and the Schrödinger Fluid: The Quantum Potential Is Interference (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-schrodinger-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A single mode of the Schrödinger fluid has a constant density $\lvert a\rvert^{2}$, a constant velocity $\frac{h\vec\nu_\Phi}{m}$, no node, and $Q=0$ and $\sigma_{Q,ij}=0$ — one statement and not four, because all of these are functionals of the scale, whose derivatives of every order vanish — so the whole quantum layer of this fluid is inter-mode: the quantum potential, the quantum stress, the nodal set and the quantised circulation $hn/m$ are absent from a mode and present only between modes.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$; a mode is $\tilde\Xi=ae^{i(2\pi\vec\nu_\Phi\cdot\vec r-\omega t^{\prime})}e_t$ with $\varrho=\lvert a\rvert$ the scale, $\theta_{\mathrm{pha}}=2\pi\vec\nu_\Phi\cdot\vec r-\omega t^{\prime}+\arg a$ the angle, $\rho_{\mathrm{num}}=\lvert a\rvert^{2}$ the density, $\vec v=\frac{h\vec\nu_\Phi}{m}$ the velocity; $\vec\nu_\Phi$ the wave number, $\omega$ the angular frequency, $t^{\prime}$ the time coordinate, $m$ the mass, $h$ the action quantum, $c$ the speed of light, $\nu_m=\frac{mc}{h}$; $Q$ the quantum potential, $\sigma_{Q,ij}$ the quantum stress; $\digamma_{\mathrm{amp}}$ the added amplitude, $\Delta k$ the label separation, $\theta_n$ the $n$-th phase; $n$ the winding number; $\operatorname{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. The mode separates the two questions exactly

The mode's word separates the scale $\lvert a\rvert$, a constant, from the angle, which carries the whole of the wave number, so $\rho_{\mathrm{num}}=\lvert a\rvert^{2}$, $\vec v=\frac{h\vec\nu_\Phi}{m}$, $Q=0$ and $\sigma_{Q,ij}=0$, the last because $\vec\nabla_\Phi\ln\rho_{\mathrm{num}}$ vanishes identically when the scale is constant. The four checks are one check: each quantity is a functional of the scale and its derivatives, and a constant scale has vanishing derivatives of every order. The mode has no node, $\lvert\tilde\Xi\rvert=\lvert a\rvert>0$ everywhere, so no loop links a nodal line and the circulation is zero twice over — because $\vec v$ is constant and because it is a gradient. The transform of a mode is a delta at $\vec\nu_\Phi$ carrying the amplitude $a$ and nothing else, so the mode's own word is three constants and one label.

### 2. The cross term, and the non-additivity of the quantum potential

A superposition is not a mode: $\rho_{\mathrm{num}}=\sum_n\lvert a_n\rvert^{2}+2\sum_{n_{\mathrm{mode}}<n}\lvert a_{n_{\mathrm{mode}}}\rvert\lvert a_n\rvert\cos(\theta_{n_{\mathrm{mode}}}-\theta_n)$, an incoherent sum plus an interference sum. The quantum potential is a function of the sum, so $Q[\rho_1+\rho_2+\text{cross}]\ne Q[\rho_1]+Q[\rho_2]$, and the failure is not a small correction: on a grid of one hundred events a single mode gave $\max\lvert Q\rvert=4.2\times10^{-16}$ and a density spread of $6.7\times10^{-16}$, while a two-mode superposition at the same wave numbers gave $\max\lvert Q\rvert=4.36$ and a density spread of $3.20$ — the first floating-point zero, the second the interference term's. Precisely, $Q$ is homogeneous of degree zero in the amplitude and non-additive in the density: a common rescaling of all amplitudes leaves it unchanged. The interference's size is quadratic in both the added amplitude and the label separation, $\langle\frac{\vec\nabla_\Phi^{2}\varrho}{\varrho}\rangle=\frac12\digamma_{\mathrm{amp}}^{2}(\Delta k)^{2}+O(\digamma_{\mathrm{amp}}^{4})$, which is what a correlation supports. The objection that the mode decomposition is a choice of basis is answered by the fact that the quantum potential is degree zero and cannot be a pointwise object at any basis.

### 3. Three degrees, three behaviours

| degree in the field | the objects | in the label |
| --- | --- | --- |
| one | the field, the label, the left side of the equation | one point per label |
| two | the density, the stress | a correlation, supported at differences |
| zero | the velocity, the quantum potential, the equation of state | no label at all |

The first row is the mode, the second the cross term, and the third is why the section exists: a density is quadratic, and the square of a sum carries the differences of the labels. A degree-zero object is a ratio, and a ratio of two transforms is not the transform of a ratio — that single sentence is why the velocity and the quantum potential are objects no transform carries pointwise.

### 4. The nodal set and the circulation are inter-mode

A mode has $\lvert\tilde\Xi\rvert=\lvert a\rvert>0$ everywhere, so it has no nodal set; a superposition does, and the nodal set is inter-mode — the sharpest of the four statements. So the quantised circulation is inter-mode too: $\oint\vec v\cdot\mathrm d\vec l=\frac{cn}{\nu_m}$ around a loop that links a nodal line of winding $n$, and a mode has no such loop, so the quantum of circulation is invisible to every single mode. The vorticity does not follow the same rule: $\vec\nabla_\Phi\times\vec v=\frac{c}{2\pi\nu_m}\vec\nabla_\Phi\times\nabla\theta=0$ wherever the phase is twice differentiable — at a mode and at every superposition alike — so what a superposition supplies is not a vorticity but a place where the phase stops being a function, and this rung's rotation is topological and not local. Not claimed: no solution and no equation is added; the transform is the corpus's and the mode separation is exact, not an approximation.

## Five-Sentence Summary

1. A mode has a constant scale, so its density and velocity are constant and its quantum potential and quantum stress vanish — one check, not four.
2. The density is blind to the wave number and the velocity is read from it alone, because the two are functionals of different factors of the word.
3. The quantum potential is degree zero in the amplitude and non-additive in the density, giving $4.2\times10^{-16}$ for one mode against $4.36$ for two at the same wave numbers.
4. A mode has no node, so the nodal set and the circulation $cn/\nu_m$ are inter-mode.
5. The vorticity vanishes identically at every order of superposition, so the rotation is topological, and the phase bracket and the scale bracket being disjoint is why the free fluid is linear in the field and nonlinear in its data.

## One-Sentence Version

Because every quantum quantity of the Schrödinger fluid is a functional of the scale only, a single mode carries none of them, and the whole quantum layer — the potential, the stress, the nodes, the circulation quantum — is a statement about pairs of modes rather than about any one.

## What This Simplification Omits

- The conventions restatement; the rung-by-rung table of what the transform leaves; the limits-of-validity section; the open questions; the notation table and the further-reading list.

Kept: the claim; the symbol list; the mode's four vanishing checks; the cross term with the $4.2\times10^{-16}$/$4.36$ and $6.7\times10^{-16}$/$3.20$ numbers and the $\digamma_{\mathrm{amp}}^{2}(\Delta k)^{2}$ law; the three-degree table; and the nodal-set and circulation statements with the not-claimed list.
