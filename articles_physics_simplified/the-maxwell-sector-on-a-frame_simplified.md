# __The Maxwell Sector on a Frame (simplified)__

----> <a href="../articles_physics/the-maxwell-sector-on-a-frame.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The corpus's bigeneral bilinear $\mathsf{M}_{\imath\jmath}=\frac12\mathrm{Sc}(\tilde F e_{\imath}\tilde F^{*}e_{\jmath})$ is exactly the electromagnetic stress on an orthonormal frame, up to a fixed sign pattern of index placement, and it fails on every other frame — because it is homogeneous of degree two in the legs while the stress involves the inverse metric — so the object that transports is the metric formula, not the algebraic bilinear.

**Symbols:** $\tilde F=i\vec E-\vec B$ the field strength (pure vector), $\tilde F^{*}=i\vec E+\vec B$ its Hermitian conjugate, $\vec E$ and $\vec B$ the electric and magnetic fields; $e_{\imath}$ the algebra units with $e_0=ie_t$, $\mathrm{Sc}$ the scalar part over the four slots; $\mathsf{M}_{\imath\jmath}$ the bigeneral bilinear, $\mathsf{M}^{\mathsf T}$ its transpose; $\tilde E_{\Phi,\imath}=iE_{\imath0}e_t+E_{\imath1}\vec e_x+E_{\imath2}\vec e_y+E_{\imath3}\vec e_z$ the frame legs, $g_{\imath\jmath}$ the Gram matrix, $G_{\imath\jmath}$ its inverse, $\digamma_{\mathrm{met}}=\mathrm{diag}(-1,1,1,1)$, $\varepsilon_{\imath}$ signature signs; $W=\frac12(\epsilon\vec E^{2}+\mu^{-1}\vec B^{2})$ the energy density, $\vec S=\vec E\times\vec H$ the Poynting vector, $T_{\imath\jmath}$ the electromagnetic stress, $\sigma_{\imath\jmath}$ its spatial part, $F_{\imath\jmath}$ the field components, $F^{2}=\sum_{ab}\varepsilon_a\varepsilon_bF_{ab}F_{ab}$; the light speed, $\epsilon,\mu$ the permittivity and permeability, $Z$ an impedance, $\tilde J_\Phi$ a current, $A_{\jmath}$ a potential; $k_{\imath}$ a null wave covector.

## The Load-Bearing Ideas

### 1. On the flat frame the bilinear is the stress, exactly

With $\mathsf{M}_{\imath\jmath}=\frac12\mathrm{Sc}(\tilde F e_{\imath}\tilde F^{*}e_{\jmath})$ and $\mathrm{Sc}$ the scalar part of the biquaternion's four slots, and with $\vec E=(0.7,-0.3,0.5)$, $\vec B=(0.2,0.9,-0.4)$, the algebra gives a $4\times4$ array whose four blocks are the corpus's four blocks exactly: $\mathsf{M}_{00}=-W=-0.92$; $\mathsf{M}_{0\jmath}=S_{\jmath}=(-0.330,0.380,0.690)$ with $\vec S=\vec E\times\vec B$; $\mathsf{M}_{\jmath0}=-S_{\jmath}$; and $\mathsf{M}_{\jmath\imath}=-\sigma_{\jmath\imath}$ up to the sign pattern. It is not symmetric: $\mathsf{M}_{01}=-0.330$ against $\mathsf{M}_{10}=+0.330$, a difference of $0.66$ that is the whole of the corpus's dressing remark, and a statement about index placement rather than about the frame. For a plane wave with null wave vector $k$ the local stress is a null dust, $T_{\imath\jmath}\propto k_{\imath} k_{\jmath}$, rank one, with constant exactly $W$: for $k=(-1,\vec u_n)$ with $\omega=1$, amplitude $0.7$ and $B=\vec u_n\times E$, the array $T-Wk_{\imath} k_{\jmath}$ has largest entry $6\times10^{-17}$; and $p=\rho/3$ is its isotropic average.

### 2. On any other frame it does not transport

Replacing the units by the frame's legs, $e_{\imath}\mapsto\tilde E_{\Phi,\imath}$, gives a perfectly well-defined array, and the question is whether it is the stress. Three frames were used with the same field $\tilde F$:

| Frame | Gram matrix | $\max\lvert\mathsf{M}-\mathsf{M}^{\mathsf T}\rvert$ | Ratio $\mathsf{M}/T$ range | Weighted trace of $\mathsf{M}$ | Trace of $T$ |
| --- | --- | --- | --- | --- | --- |
| flat | $\digamma_{\mathrm{met}}$ | $1.38$ | exactly $\pm1$ | $+1.84$ | $0$ |
| diagonal, legs $1.07,1.03,0.97,1.05$ | diagonal | $1.55$ | $\lvert r\rvert\in[1.10,1.65]$ | $+1.84$ | $0$ |
| general, non-diagonal | non-diagonal | $1.46$ | $\lvert r\rvert\in[0.43,1.94]$ | $+1.84$ | $0$ |

Three readings of the table: the ratio is exactly $\pm1$ entrywise in the flat frame, so the construction is the stress up to the sign pattern of the dressing, while on the diagonal frame the modulus lies between $1.10$ and $1.65$ and on the general frame spans $0.43$ to $1.94$; the weighted trace stays $+1.84=2W$ in all three frames, independent of the frame, while the metric stress is traceless identically in any frame; and $\mathsf{M}$ is not symmetric in any frame, including the flat one, the asymmetry being the dressing's. Why it cannot transport, and this is the whole of it: $\mathsf{M}_{\imath\jmath}$ is a product of the field with two legs and is homogeneous of degree two, $\mathsf{M}_{\imath\jmath}(s_{\imath}\tilde E_{\Phi,\imath},s_{\jmath}\tilde E_{\Phi,\jmath})=s_{\imath} s_{\jmath}\mathsf{M}_{\imath\jmath}$, whereas the stress involves the inverse metric and is not; the frame's legs are units exactly when $g_{\imath\jmath}=(\digamma_{\mathrm{met}})_{\imath\jmath}$, which is the definition of an orthonormal frame, and every other frame's legs are not units.

### 3. The repair is the metric formula, and it is not algebraic

The object that transports is $T_{\imath\jmath}=F_{\imath a}\sum_a\varepsilon_aF_{\jmath a}-\frac14g_{\imath\jmath}\sum_{ab}\varepsilon_a\varepsilon_bF_{ab}F_{ab}$, which is traceless identically — for any antisymmetric $F$, in any frame — and reduces to the corpus's bilinear on the orthonormal frame up to the sign pattern. It needs $G_{\imath\jmath}$ for the contractions, so it is a metric formula and not an algebraic one, and that is the sector's sharpest negative result: the sharpest negative in the section, because the bilinear is the corpus's most algebraic object.

### 4. The trace is the diagnostic

The weighted trace $\sum_{\imath\jmath}\varepsilon_{\imath}\varepsilon_{\jmath} G_{\imath\jmath}\mathsf{M}_{\imath\jmath}$ equals $2W=1.84$ in all three frames, independent of the frame, while the stress is traceless in every frame tested. So the trace does not detect the failure: it is frame-independent while the entries are not, which is exactly the signature of an object built from legs rather than from the metric. What survives is the covariant statement: the metric formula needs no algebraic assumption and is the electromagnetic stress in any frame.

### 5. What the sector establishes and what it leaves open

Established: the bigeneral bilinear is exactly the electromagnetic stress on an orthonormal frame up to a fixed sign pattern, ratio $\pm1$ entrywise, verified; it does not transport — on a frame with leg scales $1.03$ to $1.07$ the ratio's modulus spreads over $[1.10,1.65]$ and on a general frame over $[0.43,1.94]$, while $\mathsf{M}$'s weighted trace stays $2W$ and the stress's is identically zero; the metric formula is the transporting object, traceless in every frame tested, agreeing with the bilinear on the orthonormal frame; and the local stress is a null dust, rank one along the wave vector, with $p=\rho/3$ its isotropic average. Left open: the field equation on a frame, since Maxwell's equation $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$ is the flat-frame form and its covariant generalisation needs the frame's connection and is transcribed, not derived; minimal coupling, since whether the field strength should be the exterior derivative of the potential, $F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$, or the curvature of a connection, is undecided; and the coupling to the frame's own geometry, since whether $\tilde F$ couples to torsion is untouched here.

## What the Article Does Not Claim

It does not claim the bilinear transports: it fails on every non-orthonormal frame. It does not claim the failure is a small correction: the ratio spreads to $[0.43,1.94]$ on a general frame. It does not claim the trace detects the failure: it is $2W$ in all three frames. It does not claim $\mathsf{M}$ is symmetric: it is not, in any frame. It does not claim the repair is algebraic: the metric formula needs the inverse metric. It does not claim the field equation on a frame is derived: it is transcribed. It does not claim minimal coupling or the torsion coupling is settled.

## Five-Sentence Summary

1. The bigeneral bilinear reproduces the electromagnetic stress on an orthonormal frame up to a fixed sign pattern of index placement.
2. It does not transport, because it is homogeneous of degree two in the legs while the stress contracts with the inverse metric.
3. On a frame with leg scales $1.03$ to $1.07$ the ratio spreads to $[1.10,1.65]$, and on a general frame to $[0.43,1.94]$.
4. The weighted trace stays $2W$ in every frame while the stress is traceless, and the metric formula is the object that transports.
5. The local stress is a null dust with $p=\rho/3$ on average, and the field equation, minimal coupling and torsion coupling are left open.

## One-Sentence Version

The corpus's most algebraic object is the electromagnetic stress only on an orthonormal frame, because it is quadratic in the legs while the stress needs the inverse metric, and the object that transports is the metric formula.

## What This Simplification Omits

- The index-bookkeeping of the flat construction; the detailed dressing discussion; the notation table and further reading.

Kept: the claim; the symbol list; the flat-frame components, the $0.66$ asymmetry and the null-dust check at $6\times10^{-17}$; the three-frame table with every entry; the homogeneity argument; the metric repair; the trace diagnostic; the established and open lists; every non-claim.
