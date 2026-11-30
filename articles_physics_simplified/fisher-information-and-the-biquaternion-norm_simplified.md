# __Fisher Information and the Biquaternion Norm (simplified)__

----> <a href="../articles_physics/fisher-information-and-the-biquaternion-norm.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For the informational sector's state $\tilde{Ϛ}_{\Psi}=\frac12(e_t+i\vec s_{\Psi})$ the Fisher information of its spectral family is exactly the reciprocal of the biquaternion norm, $F_s=\frac{1}{1-|\vec s_{\Psi}|^{2}}=\frac{1}{4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}$ — a reciprocity between two readings of a state, global and local, which diverges on the zero-divisor cone where the pure states sit.

**Symbols:** $\tilde{Ϛ}_{\Psi}$ the state of the informational sector $\mathbb B_\Psi$, $\vec s_{\Psi}$ its Bloch vector with $|\vec s_{\Psi}|\le1$, $e_t$ the temporal basis element, $\mathrm{Sc}$ the scalar part; $\langle\tilde Q\rangle_{\natural}=\tilde QQ^{\natural}$ the biquaternion norm (the quadratic form), $\langle\cdot,\cdot\rangle_{\natural}$ the bilinear form, $\tilde Q^{\natural}$ the conjugate; $\eta_\pm=\frac12(1\pm|\vec s_{\Psi}|)$ the eigenvalue pair, $\tilde\Pi_{\mathrm{id},1,2}$ the spectral projectors, $\vec u_s=\vec s_{\Psi}/|\vec s_{\Psi}|$ the radial unit vector, $s=|\vec s_{\Psi}|$; $\vartheta_{\mathrm{stt}}$ a statistical parameter, $p$ outcome probabilities, $F$ the classical Fisher information, $g_{ij}$ its matrix, $m$ the sample count; $D$ the relative entropy; $d_{\rm FR}$ the Fisher–Rao distance; $g_{\rm Q}$ the quantum Fisher information, $L$ the symmetric logarithmic derivative.

## The Load-Bearing Ideas

### 1. The state, its norm, and the norm of a difference

The state is $\tilde{Ϛ}_{\Psi}=\frac12(e_t+i\vec s_{\Psi})$ with $\vec s_{\Psi}\in\mathbb R^3$, $|\vec s_{\Psi}|\le1$, $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})=1$ and purity $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}^{2})=\frac12(1+|\vec s_{\Psi}|^{2})$; its biquaternion norm is a multiple of the identity because the state is Hermitian, $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=\frac14(1-|\vec s_{\Psi}|^{2})e_t$, whose scalar coefficient is the biquaternion-norm defect, positive inside the Bloch ball and zero on its surface. On a difference the norm becomes a metric: $\tilde{Ϛ}_{\Psi,1}-\tilde{Ϛ}_{\Psi,2}=\frac i2(\vec s_{\Psi}-\vec s)$ and $\langle\tilde{Ϛ}_{\Psi,1}-\tilde{Ϛ}_{\Psi,2}\rangle_{\natural}=-\frac14\lvert\vec s_{\Psi}-\vec s\rvert^{2}e_t$, so the Euclidean distance and the norm carry the same information, $\lvert\vec s_{\Psi}-\vec s\rvert^{2}=-4\,\mathrm{Sc}\langle\tilde{Ϛ}_{\Psi,1}-\tilde{Ϛ}_{\Psi,2}\rangle_{\natural}$. The difference always has zero scalar part, so its norm is non-positive and vanishes iff the states coincide. This norm gives a global distance; the Fisher information gives the local quadratic form whose square root is the same geometry.

### 2. The classical Fisher information and its spectral family

For a family $p(x;\vartheta_{\mathrm{stt}})$, $F(\vartheta_{\mathrm{stt}})=\sum_x p(\partial_{\vartheta_{\mathrm{stt}}}\log p)^{2}=\sum_x(\partial_{\vartheta_{\mathrm{stt}}}p)^{2}/p$, and for several parameters it is the symmetric positive-semidefinite matrix $g_{ij}$; the Cramér–Rao bound says an unbiased estimator from $m$ samples has variance at least $1/(mF)$, so large information means a sharply determined parameter. The state carries a natural classical distribution, its two eigenvalues: $\tilde{Ϛ}_{\Psi}=\eta_+\tilde\Pi_{\mathrm{id},1}(\vec u_s)+\eta_-\tilde\Pi_{\mathrm{id},2}(\vec u_s)$ with $\eta_\pm=\frac12(1\pm|\vec s_{\Psi}|)$. Varying the Bloch radius at fixed direction gives $p_\pm(r)=\frac12(1\pm r)$, $\partial_s p_\pm=\pm\frac12$, and $F_s(s)=\frac{(\partial_s p_+)^{2}}{p_+}+\frac{(\partial_s p_-)^{2}}{p_-}=\frac14(\frac{1}{\eta_+}+\frac{1}{\eta_-})=\frac{1}{4\eta_+\eta_-}$, which collapses to $F_s=\frac{1}{1-s^{2}}$.

### 3. The reciprocity, checked and interpreted

The central identity $F_s(s)=\frac{1}{1-s^{2}}=\frac{1}{4\,\mathrm{Sc}\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}$ says the Fisher information of the spectral family is the reciprocal of the biquaternion norm — the denominator $1-s^{2}$ is the scalar part of the norm. The maximally mixed state carries the least radial information: at $\vec s_{\Psi}=0$ the norm is maximal, $\frac14e_t$, and $F_s=1$. The pure states carry unbounded radial information: at $|\vec s_{\Psi}|=1$ the norm vanishes and $F_s$ diverges — they are the zero divisors, the states whose logarithm does not exist and whose entropy is zero. So the states of maximal information are exactly the states on the zero-divisor cone. The information is a function of the norm and the direction alone. The metric is rank one, $g_{ij}(\vec s_{\Psi})=\frac{\vec u_{s,i}\vec u_{s,j}}{1-s^{2}}$, the outer product of the radial unit vector scaled by the reciprocal of the norm, with single nonzero eigenvalue $\frac{1}{1-s^{2}}=\frac{1}{4\,\mathrm{Sc}\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}$, checked numerically on the interior superposition: at $\vec s_{\Psi}=\frac12(\vec e_x+\vec e_y)$, $r^{2}=\frac12$, the trace is $2$ and the eigenvalue is $2=1/(1-\frac12)$.

### 4. The metric as the Hessian of relative entropy, and the Fisher–Rao distance

The relative entropy $D(\tilde{Ϛ}_{\Psi,1}\|\tilde{Ϛ}_{\Psi,2})=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi,1}(\log\tilde{Ϛ}_{\Psi,1}-\log\tilde{Ϛ}_{\Psi,2}))$ is the algebra's Kullback–Leibler divergence, and the information-geometric theorem makes the Fisher information its Hessian, $g_{ij}=\partial_i\partial_jD$ at the reference point. For the radial family $D(r\|r_0)=\eta_+(r)\log\frac{\eta_+(r)}{\eta_+(r_0)}+\eta_-(r)\log\frac{\eta_-(r)}{\eta_-(r_0)}$, whose second derivative at $r=r_0$ is $1/(1-r_0^{2})$; this was verified numerically at $r_0=0.4$: a central second difference at step $10^{-4}$ returns $1.1904761946$ against the exact $1/(1-0.16)=1.1904761905$. The statistical line element is $d\ell=\frac{ds}{\sqrt{1-s^{2}}}$ and the Fisher–Rao distance to radius $s$ is $d_{\rm FR}(s)=\arcsin s$, so from the maximally mixed state to the pure sphere $d_{\rm FR}(1)=\arcsin1=\frac{\pi}{2}$ — a finite distance, even though the information diverges: the rate of distinguishability blows up at the boundary, the boundary is not unreachable. The metric is degenerate, defining a length only for radial paths; angular displacements need the quantum Fisher information, $g_{\rm Q,ij}=\delta_{ij}+\frac{s^{2}\vec u_{s,i}\vec u_{s,j}}{1-s^{2}}$, with $g_{\rm Q,ij}-g_{ij}=\delta_{ij}-\vec u_{s,i}\vec u_{s,j}$ in the symmetric-logarithmic-derivative normalization.

### 5. The quantum bound and the limits of the treatment

The classical information depends on the measurement, and the Braunstein–Caves theorem bounds it by the quantum Fisher information, $F(\vartheta_{\mathrm{stt}})\leq F_Q(\vartheta_{\mathrm{stt}})=\max_{\text{measurements}}F$, with equality for the measurement in the eigenbasis of the symmetric logarithmic derivative; for the pure-state family $F_Q=|d\vec s_{\Psi}/d\vartheta_{\mathrm{stt}}|^{2}$, checked numerically on the unit-speed family $\vec s_{\Psi}=(\sin\vartheta_{\mathrm{stt}},0,\cos\vartheta_{\mathrm{stt}})$, where it equals $1$ and is attained by the optimal measurement. The general measurement formula is $F(\vartheta_{\mathrm{stt}})=\frac{(\vec u\cdot d\vec s_{\Psi}/d\vartheta_{\mathrm{stt}})^{2}}{1-(\vec u\cdot\vec s_{\Psi})^{2}}$, which also shows the divergence as $\vec u\cdot\vec s_{\Psi}\to\pm1$, when the outcome distribution becomes deterministic. The framework supplies no preferred measurement axis, so the classical information is measurement-dependent except in the spectral family; it supplies no angular part of the metric; and it predicts no departure from the standard information geometry of a two-level system, which it merely reformulates in the algebra's coordinates.

## What the Article Does Not Claim

It does not claim a preferred measurement axis: without one the classical information is measurement-dependent outside the spectral family. It does not supply the angular part of the metric, which is the quantum Fisher information. It predicts no departure from standard two-level information geometry. It does not derive the standard inputs: the Fisher information's definition and reparametrisation invariance, the Cramér–Rao bound, the Hessian theorem, the Braunstein–Caves bound and the Bures and Fubini–Study metrics are all imported as standard. It does not claim the classical metric is the full geometry: it is rank one and degenerate. It does not claim the divergence at the boundary makes it unreachable: the Fisher–Rao distance there is $\pi/2$, finite.

## Five-Sentence Summary

1. The sector's state has a biquaternion norm $\frac14(1-|\vec s_{\Psi}|^{2})e_t$, positive inside the Bloch ball and zero on its surface.
2. On differences that norm reproduces the Euclidean distance, so it gives a global geometry of states.
3. The spectral family's Fisher information is $F_s=1/(1-s^{2})$, exactly the reciprocal of the norm — the central reciprocity.
4. It is also the Hessian of the relative entropy, verified numerically, and its square root gives the Fisher–Rao distance $\arcsin s$ with finite boundary value $\pi/2$.
5. The classical metric is rank one and bounded by the quantum Fisher information, which supplies the angular directions the framework does not.

## One-Sentence Version

The Fisher information of the spectral family is exactly the reciprocal of the state's biquaternion norm, so maximal information sits on the zero-divisor cone, and the geometry is the local, rank-one, measurement-dependent shadow of a global norm.

## What This Simplification Omits

- The matrix derivation of the general measurement family; the two specialisations of the measurement formula; the full Braunstein–Caves and Bures discussion; the notation table and further reading; the summary's restatement.

Kept: the claim; the symbol list; the norm and the norm of a difference; the classical definition and Cramér–Rao; the spectral family and $F_s$; the reciprocity with both end states; the rank-one check at $\vec s_{\Psi}=\frac12(\vec e_x+\vec e_y)$; the Hessian check at $r_0=0.4$ with both numbers; the $\arcsin s$ and $\pi/2$; the quantum bound; every limitation.
