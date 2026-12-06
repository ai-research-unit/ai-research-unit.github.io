# __The Newtonian Limit: Closing the Chain (simplified)__

----> <a href="../articles_physics/the-newtonian-limit-closing-the-chain.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The chain from a static density to Newton's potential closes — $\rho\to\bar h_{00}=4GM/(c^{2}r)\to g_{00}=-(1-r_{s}/r)\to\xi_{\mathrm{grv}}=-GM/r$ — with one constant calibrated rather than chosen and $\gamma=1$ produced for free, but the head of the chain, the equation $\Box_\Phi\bar h_{\imath\jmath}=-(16\pi G/c^{4})T_{\imath\jmath}$, is transcribed and not derived.

**Symbols:** $\rho$ the mass density, $M$ a point mass, $r$ radius, $T_{\imath\jmath}$ the energy–momentum array with $T_{00}=\rho c^{2}$; $h_{\imath\jmath}$ the metric perturbation with $|h_{\imath\jmath}|\ll1$, $\bar h_{\imath\jmath}=h_{\imath\jmath}-\frac12\digamma_{\imath\jmath}h$ its trace-reversed form, $h$ the trace, $\digamma_{\mathrm{met}}=\mathrm{diag}(-1,1,1,1)$; $\Box_\Phi=-\partial^{2}_{r'_t}+\partial^{2}_{r_x}+\partial^{2}_{r_y}+\partial^{2}_{r_z}$ the biquaternionic d'Alembertian in material coordinates $x_\imath=(r'_t,r_x,r_y,r_z)$ with $r'_t=ct$, $\Delta_\Phi$ its spatial part; $\mathcal G_{\imath\jmath}=-\frac12\Box_\Phi\bar h_{\imath\jmath}$ the linearised Einstein tensor; $g_{\imath\jmath}$ the metric, $G_{\imath\jmath}$ its inverse, $\sqrt{|g|}$ the volume density, $\Gamma_{k,00}$ the Christoffel symbol; $\xi_{\mathrm{grv}}=-GM/r$ the Newtonian potential, $r_s=2GM/c^{2}$ the Schwarzschild radius, $\kappa^{2}=16\pi G/c^{4}$ the coupling; $\gamma$ the parametrised post-Newtonian parameter; $\tilde E_{\Phi,\imath}$ the frame legs, $f^{2}=1-r_s/r$, $\theta,\theta_{\mathrm{azm}}$ spherical angles; $G$ Newton's constant, $c$ the light speed, $\tau$ proper time.

## The Load-Bearing Ideas

### 1. The source in the static weak field, and the trace reversal

A static, non-relativistic distribution has one component that matters, $T_{00}=\rho c^{2}$, and the corpus's linearised equation in the harmonic fixing is $\Box_\Phi\bar h_{\imath\jmath}=-(16\pi G/c^{4})T_{\imath\jmath}$, with $\mathcal G_{\imath\jmath}=-\frac12\Box_\Phi\bar h_{\imath\jmath}$ the linearised Einstein tensor; static fields have no time dependence, so $\Delta_\Phi\bar h_{00}=-(16\pi G/c^{4})\rho c^{2}=-(16\pi G/c^{2})\rho$. With $\Delta_\Phi(1/r)=-4\pi\delta^{(3)}(\vec r)$ and a point mass $M$ at the origin, the solution vanishing at infinity is $\bar h_{00}=(16\pi G/c^{2})M(1/4\pi r)=4GM/(c^{2}r)=2r_s/r$. Only $\bar h_{00}$ is nonzero at this order, so $\bar h=\digamma_{00}\bar h_{00}=-\bar h_{00}=-2r_s/r$, and the inverse transformation gives $h_{00}=\bar h_{00}-\frac12\digamma_{00}\bar h=2r_s/r-\frac12(-1)(-2r_s/r)=r_s/r$ and $h_{ij}=\bar h_{ij}-\frac12\digamma_{ij}\bar h=0-\frac12(+1)(-2r_s/r)=+r_s/r$ for $i=j\in\{x,y,z\}$, the off-diagonal entries zero. The interval is then $g_{00}=-1+r_s/r=-(1-r_s/r)$ and $g_{ij}=(1+r_s/r)\delta_{ij}$; comparing with the Newtonian form $g_{00}=-(1+2\xi_{\mathrm{grv}}/c^{2})$ gives $2\xi_{\mathrm{grv}}/c^{2}=-r_s/r=-2GM/(c^{2}r)$, hence $\xi_{\mathrm{grv}}=-GM/r$. Nothing was inserted between the density and the potential except the transcribed equation and one trace reversal: one equation, one source component, one reversal, one identification, of which three are arithmetic and one is the imported input.

### 2. The constant is calibrated, not chosen

Carry $\kappa^{2}$ through as an unknown: the Poisson equation becomes $\Delta_\Phi\bar h_{00}=-\kappa^{2}\rho c^{2}$, whose solution is $\bar h_{00}=\kappa^{2}Mc^{2}/(4\pi r)$, and the potential read off is $\xi_{\mathrm{grv}}=-\kappa^{2}Mc^{4}/(16\pi r)$ — the factor sixteen rather than eight coming from the trace reversal, which halves the time-time entry at this order, since $\bar h_{00}=2h_{00}$ and $\xi_{\mathrm{grv}}$ reads $h_{00}$ and not $\bar h_{00}$. Matching $\xi_{\mathrm{grv}}=-GM/r$ fixes $\kappa^{2}=16\pi G/c^{4}$ uniquely. It is not fixed by the algebra, and that is the corpus's position: the coupling constant is transcribed, and whether any normalisation intrinsic to the algebra fixes it is open — a derivation would be a genuine result and would make the framework predictive rather than transcriptionally faithful, and the Newtonian limit cannot decide between the two.

### 3. The spatial part, and $\gamma=1$ for free

The trace reversal did two things at once: $h_{ij}=(r_s/r)\delta_{ij}$ came out of the same operation that gave $h_{00}=r_s/r$, with no additional input. In the parametrised post-Newtonian form $g_{00}=-(1-2GM/(c^{2}r))$, $g_{ij}=(1+2\gamma GM/(c^{2}r))\delta_{ij}$, and $2GM/(c^{2}r)=r_s/r$, so the framework's carried metric has $\gamma=1$. That is not nothing, since $\gamma$ is measured — the Shapiro delay, the deflection of light and the Cassini bound constrain it at the $10^{-5}$ level — but the qualification must be kept: $\gamma=1$ is exactly general relativity's value, so in this sector the framework makes *no* prediction that differs from general relativity.

### 4. The frames that carry it

A metric is carried when a frame exists whose Gram matrix is that metric, and both the weak-field and the exact static metrics are exhibited. The weak-field frame in isotropic coordinates is $\tilde E_{\Phi,0}=i\sqrt{1-r_s/r}\,e_t$ and $\tilde E_{\Phi,k}=\sqrt{1+r_s/r}\,\vec e_k$ for $k\in\{x,y,z\}$, whose Gram matrix is $\mathrm{diag}(-(1-r_s/r),1+r_s/r,1+r_s/r,1+r_s/r)$ by $\langle ie_t,ie_t\rangle_{\natural}=-1$ and $\langle\vec e_k,\vec e_l\rangle_{\natural}=\delta_{kl}$, the cross terms vanishing. The exact frame carries the Schwarzschild exterior $ds^{2}=-f^{2}c^{2}dt^{2}+dr^{2}/f^{2}+r^{2}d\Omega^{2}$ with $f^{2}=1-r_s/r$ through $\tilde E_{\Phi,0}=if\,e_t$, $\tilde E_{\Phi,r}=(1/f)\vec e_r$, $\tilde E_{\Phi,\theta}=r\vec e_\theta$ and $\tilde E_{\Phi,\theta_{\mathrm{azm}}}=r\sin\theta\,\vec e_{\mathrm{frm},\theta_{\mathrm{azm}}}$, whose Gram matrix is $\mathrm{diag}(-f^{2},1/f^{2},r^{2},r^{2}\sin^{2}\theta)$. The check: evaluated at $r=3r_s$ and $r=10r_s$ with $\theta=0.9$ and $\theta_{\mathrm{azm}}=1.3$, the diagonal entries reproduce $-f^{2}$, $1/f^{2}$ and $r^{2}$ to machine precision, and the largest off-diagonal entry at $r=10r_s$ is $3.5\times10^{-8}$ against $g_{\theta\theta}=8.7\times10^{8}$ — a relative $4\times10^{-17}$, the round-off of the arithmetic and not a residual of the frame.

### 5. Matter falls with the potential it made

For the static weak metric, $\Gamma_{k,00}=-\frac12\partial_k g_{00}=\partial_k\xi_{\mathrm{grv}}/c^{2}$ to first order, and the geodesic equation for a slow test mass with $x^{0}=ct$ and $dx^{0}/d\tau\approx c$ gives $d^{2}x_k/d\tau^{2}=-\Gamma_{k,00}(dx^{0}/d\tau)^{2}\approx-\partial_k\xi_{\mathrm{grv}}$, so $\ddot{\vec r}=-\nabla\xi_{\mathrm{grv}}$: a test mass accelerates toward the source with the potential the source produced. The content is that the $\xi_{\mathrm{grv}}$ in the acceleration is the $\xi_{\mathrm{grv}}$ in $g_{00}$, and $g_{00}$ is the component the density produced — there is no second potential and no second constant, which is what makes the chain a theory rather than a parametrisation. The same conclusion follows from the source side alone, through the divergence identity the corpus's conservation article records. What is not closed: the head of the chain, since the equation is transcribed and an action for the frame would replace transcription by derivation; the non-linear completion, since the chain is first order in $h$ and an exact-in-$r_s/r$ solution requires the full equation; the cosmological term, for which there is no field equation to sit in, no trace-free structure to make it an integration constant, and no reading; and the empirical content, since nothing in the chain predicts a deviation from general relativity.

## What the Article Does Not Claim

It does not claim the equation is derived: it is transcribed, and that is the break. It does not claim the coupling is chosen: it is calibrated by the Newtonian limit. It does not claim the algebra fixes $\kappa^{2}$. It does not claim a prediction beyond general relativity: $\gamma=1$ is exactly its value. It does not claim the non-linear completion is reached. It does not claim $\Lambda$ has a reading here. It does not claim the chain is empirical: it reproduces, and does not distinguish.

## Five-Sentence Summary

1. A static density produces $\bar h_{00}=4GM/(c^{2}r)$ through the transcribed linearised equation, and one trace reversal turns it into $g_{00}=-(1-r_s/r)$.
2. The potential read off is $\xi_{\mathrm{grv}}=-GM/r$, with nothing inserted but the equation and the reversal.
3. The coupling $\kappa^{2}=16\pi G/c^{4}$ is fixed by matching and by nothing in the algebra, which is the corpus's stated position.
4. The same reversal gives the spatial part with $\gamma=1$ for free, matching general relativity exactly and therefore predicting nothing new.
5. Matter falls with the potential it produced, and the frame carries both the weak-field and exact static metrics; the head of the chain, the non-linear completion and any cosmological reading remain open.

## One-Sentence Version

The Newtonian chain closes from density to potential with one calibrated constant and $\gamma=1$ for free, resting on a transcribed equation whose derivation, non-linear completion and cosmological extension are all still owed.

## What This Simplification Omits

- The detailed Grassmann-index bookkeeping of the trace reversal; the full conservation cross-reference; the notation table and further reading.

Kept: the claim; the symbol list; the source, solution, trace reversal and interval with every factor; the calibration argument with the factor sixteen; $\gamma=1$ and the $10^{-5}$ Cassini bound; both frames and the check at $r=3r_s$, $10r_s$; the geodesic link; the four unclosed items; every non-claim.
