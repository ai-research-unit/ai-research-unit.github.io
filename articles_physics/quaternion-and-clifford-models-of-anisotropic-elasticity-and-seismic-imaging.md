# __Quaternion and Clifford Models of Anisotropic Elasticity and Seismic Imaging__

----> <a href="../articles_physics_simplified/quaternion-and-clifford-models-of-anisotropic-elasticity-and-seismic-imaging_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->


## Introduction

An elastic solid of general anisotropy is fixed by the fourth-rank tensor of elastic moduli $C_{\imath\jmath k l}$: symmetric in the first pair, in the second pair, and under the exchange of the two pairs, so $21$ independent real numbers in a triclinic crystal. Isotropy leaves two (the Lamé moduli). A plane wave of wavevector direction $\vec u_{\mathrm{dir}}$ sees the Christoffel matrix $\Gamma_{\imath k}(\vec u_{\mathrm{dir}})=C_{\imath\jmath k l}\vec u_{\mathrm{dir}}_\jmath\vec u_{\mathrm{dir}}_l$, a real symmetric $3\times3$ matrix; its three eigenvalues $\rho c^2$ are the three body-wave speeds along $\vec u_{\mathrm{dir}}$: the quasi-compressional, the quasi-shear, and (away from the symmetry planes) the two shears split. Everything below is that matrix, its eigenvalues, its eigenvectors, the ray, and the seismic imaging step that consumes the speeds.

What the algebra contributes and what it does not is stated in one place: the polarisation of a wave is a real pure quaternion in the material sector, and the elasticity tensor itself splits under the rotation group as $1\oplus1\oplus5\oplus5\oplus9$ ($21$); the two scalars are the two isotropic moduli, the two $5$'s are the quadrupole (spin-two) pieces of the corpus, the $9$ is the spin-four piece. The quaternion carrier organises the reading; the numbers are the same numbers.

## The Elasticity Tensor and Its Count

**Definition.** The strain is $\digamma_{\mathrm{str},\imath\jmath}=\tfrac12(\partial_\imath u_\jmath+\partial_\jmath u_\imath)$ and the stress is $\sigma_{\imath\jmath}=C_{\imath\jmath k l}\digamma_{\mathrm{str},k l}$ with $C_{\imath\jmath k l}=C_{\jmath\imath k l}=C_{\imath\jmath l k}=C_{k l\imath\jmath}$. The tensor has one datum per pair of unordered pairs, and there are $\binom{3+1}{2}=6$ unordered pairs, so the Voigt $6\times6$ matrix is symmetric and carries $6\cdot7/2=21$ entries.

| Material class | Independent moduli |
|---|---|
| Triclinic | 21 |
| Orthorhombic | 9 |
| Transversely isotropic (VTI) | 5 |
| Cubic | 3 |
| Isotropic | 2 |

**The $21$ under the rotation group.** A fourth-rank tensor symmetric in the pairs splits as $V^{\mathrm{sym}}\otimes V^{\mathrm{sym}}$ with $\mathrm{dim}\,V^{\mathrm{sym}}=6$: $6\otimes6$ symmetric $=21$; and under $SO(3)$, $21=1\oplus1\oplus5\oplus5\oplus9$ (dimensions $1+1+5+5+9$). The two $1$'s are the two isotropic moduli, the two $5$'s are the traceless symmetric quadrupole objects of the corpus, the $9$ is the traceless symmetric pair of rank four. **The count is the corpus's spin reading of the tensor, not a new parametrisation: the decomposition is the rotation-group decomposition and the numbers are invariant.**

**The Voigt matrix of the worked medium.** Transversely isotropic with $C_{11}=C_{22}=30$, $C_{33}=20$, $C_{13}=8$, $C_{44}=C_{55}=6$, $C_{66}=9$ GPa and $C_{12}=C_{11}-2C_{66}=12$ GPa, density $\rho=2.5\ \mathrm{g\,cm^{-3}}$. The Voigt matrix is symmetric; its trace is $30+30+20+6+6+9=101$ GPa. The isotropic part of the same medium would have $C_{11}=C_{33}=\digamma_{\mathrm{lam}}+2\digamma_{\mathrm{she}}=24$ GPa (with $\digamma_{\mathrm{lam}}=12$, $\digamma_{\mathrm{she}}=6$, bulk modulus $K=\digamma_{\mathrm{lam}}+\tfrac23\digamma_{\mathrm{she}}=16$ GPa): the actual $C_{11}=30$ and $C_{33}=20$ straddle the isotropic value — the anisotropy $\digamma_{\mathrm{ani}}=(v_P(90^\circ)^2-v_P(0)^2)/v_P(0)^2=0.5$ and $\gamma=(v_S(90^\circ)^2-v_S(0)^2)/v_S(0)^2=0.5$, with $\delta=0$ (the $(C_{13}+C_{44})^2-(C_{33}-C_{44})^2=14^2-14^2=0$ identity).

## The Christoffel Matrix and the Three Speeds

**Definition.** $\Gamma_{\imath k}(\vec u_{\mathrm{dir}})=C_{\imath\jmath k l}\vec u_{\mathrm{dir}}_\jmath\vec u_{\mathrm{dir}}_l$; for $\vec u_{\mathrm{dir}}=(\sin\theta,0,\cos\theta)$ in the symmetry plane of a VTI medium,

$$
\Gamma_{11}=C_{11}\sin^2\theta+C_{44}\cos^2\theta,\quad
\Gamma_{22}=C_{66}\sin^2\theta+C_{44}\cos^2\theta,\quad
\Gamma_{33}=C_{44}\sin^2\theta+C_{33}\cos^2\theta,\quad
\Gamma_{13}=(C_{13}+C_{44})\sin\theta\cos\theta ,
$$

$\Gamma_{12}=\Gamma_{23}=0$. The three speeds are $v_\imath=\sqrt{\eta_i/\rho}$ with $\eta_i$ the eigenvalues of $\Gamma$; the SH mode has $\eta_{\mathrm{SH}}=\Gamma_{22}$ and the qP/qSV pair is the $2\times2$ block in $(1,3)$, with $\eta_\pm=\tfrac12[\Gamma_{11}+\Gamma_{33}\pm\sqrt{(\Gamma_{11}-\Gamma_{33})^2+4\Gamma_{13}^2}]$.

**The numbers.** With the medium above ($C$ in GPa, $\rho=2.5$):

| $\theta$ | $\eta_1$ | $\eta_2$ | $\eta_3$ | $v$ (km/s) |
|---|---|---|---|---|
| $0^\circ$ | $6.000$ | $6.000$ | $20.000$ | $2.8284$, $1.5492$, $1.5492$ |
| $30^\circ$ | $6.750$ | $7.784$ | $20.716$ | $2.8786$, $1.7645$, $1.6432$ |
| $45^\circ$ | $7.500$ | $8.067$ | $22.933$ | $3.0287$, $1.7963$, $1.7321$ |
| $60^\circ$ | $7.300$ | $8.250$ | $26.201$ | $3.2373$, $1.8166$, $1.7087$ |
| $90^\circ$ | $6.000$ | $9.000$ | $30.000$ | $3.4641$, $1.8974$, $1.5492$ |

At $\theta=0$ the two shears coincide ($v_S=1.5492$); at $\theta=90^\circ$ they do not ($1.8974$ against $1.5492$): **the shear splitting is the anisotropy the isotropic article cannot see.** At $\theta=45^\circ$ the qP polarisation (eigenvector of the top eigenvalue) is $(-0.8174,0,-0.576)$, lying $54.83^\circ$ from the axis — $9.83^\circ$ off the wave normal — and the qSV polarisation is $(-0.576,0,0.8174)$, perpendicular to it ($-0.8174\cdot(-0.576)+(-0.576)\cdot0.8174=0$); the SH polarisation is horizontal, $(0,-1,0)$.

## The Ray, Not the Normal

**Proposition (the ray direction).** For a homogeneous medium $\omega(k)=|k|\,v(\vec u_{\mathrm{dir}})$ with $\vec u_{\mathrm{dir}}=k/|k|$; the group (ray) velocity is $v_{g,\imath}=\partial\omega/\partial k_\imath$, and along a symmetry axis it is parallel to $\vec u_{\mathrm{dir}}$ while at a general $\theta$ it is not.

**The numbers at $45^\circ$** (finite-difference derivative of $\omega$ at $k$ along $\vec u_{\mathrm{dir}}$): qP: $v_g=(2.6735,0,1.6098)$, $|v_g|=3.1207$ and ray angle $58.95^\circ$ from the axis against the wave-normal angle $45^\circ$ (an aside of $13.95^\circ$); qSV: $v_g=(1.4697,0,0.9798)$, $|v_g|=1.7664$, ray angle $56.31^\circ$; SH: $v_g=(1.1607,0,1.3797)$, $|v_g|=1.8030$, ray angle $40.07^\circ$. **The ray angle differs from the wave-normal angle by up to $13.95^\circ$ for the qP: the seismic image is built from travel times along the ray, so the speed model must be read along $\theta$, not along the ray.**

## The Imaging Step

**The step.** Migration takes travel times $t(x,z)$ from a source to the image point and sums the recorded amplitude along the moveout $t=\int ds/v(\theta)$ (the ray integral). In a VTI medium the speed $v$ is the phase speed at the wave-normal angle $\theta$, while the travel-time integral runs along the ray; the two angles are related by the ray angle of the section above: the ray angle exceeds the wave normal by $13.95^\circ$ at $\theta=45^\circ$ for the qP of the worked medium.

**What the algebra contributes.** Nothing to the imaging itself: the step is a travel-time integral and a sum; the speeds are the three Christoffel eigenvalues. The algebra contributes the reading of the polarisation triad (pure quaternions) and the tensor split, and states the guard: the elasticity tensor is not inverted in any hypercomplex form; where a reduced-biquaternion display of the moduli is used, the idempotent coordinates $\breve Q_\pm$ must both be nonzero; the zero-divisor set is the two punctured idempotent lines ($\breve Q_+=0$ or $\breve Q_-=0$), and the reduced norm $xy^*$ is indefinite, not a norm.

## The Arithmetic

Per direction: the six entries of $\Gamma$ are six quadratic forms in the three components of $\vec u_{\mathrm{dir}}$; computing the six products $\vec u_{\mathrm{dir}}_\imath\vec u_{\mathrm{dir}}_\jmath$ once costs $6$ multiplications, then the six entries cost $36$ multiplications and $30$ additions; the eigenvalues of a $3\times3$ symmetric matrix come from the cubic $\det(\Gamma-\eta\mathrm I)=0$. In the quaternion form $\vec u_{\mathrm{dir}}$ is a pure quaternion ($\vec u_{\mathrm{dir}}^2=-1$ for a unit direction) and the operator is the pure-quaternion action; the counts are the same, and the storage is the $21$ coefficients against the $9$ entries of an assembled $\Gamma$. **The algebra buys the polarisation reading and the invariant split $1\oplus1\oplus5\oplus5\oplus9$; it does not buy arithmetic.**

## What the Article Does Not Claim

It does not claim a speedup, or that the ray is parallel to the wave normal, or that the corpus's quadrupole ($5$) is the whole elasticity tensor, or that the $1\oplus1\oplus5\oplus5\oplus9$ split is a new result (it is the rotation-group decomposition), or that the reduced biquaternion carrier can carry the polarisation triad (it is commutative; the triad is the adjoint of the rotation group), or that the numbers are measured (they are the worked medium's).

## Summary

The elasticity tensor has $21$ components ($21=1\oplus1\oplus5\oplus5\oplus9$ under $SO(3)$); a VTI medium with $C_{11}=30$, $C_{33}=20$, $C_{13}=8$, $C_{44}=6$, $C_{66}=9$ GPa and $\rho=2.5$ has the three body-wave speeds $2.8284$, $1.5492$, $1.5492$ km/s at $\theta=0^\circ$ and $3.4641$, $1.8974$, $1.5492$ at $\theta=90^\circ$ (anisotropy $\digamma_{\mathrm{ani}}=\gamma=0.5$, $\delta=0$); the Christoffel eigenvalues at $45^\circ$ are $7.500$, $8.067$, $22.933$ GPa giving $3.0287$, $1.7963$, $1.7321$; the qP polarisation at $45^\circ$ is $54.83^\circ$ from the axis ($9.83^\circ$ off the normal) and the qP ray is at $58.95^\circ$ ($13.95^\circ$ off the normal); the shear splitting ($1.8974$ against $1.5492$ at $90^\circ$) is the anisotropy the isotropic reading cannot see.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $C_{\imath\jmath k l}$ | The elasticity tensor (21 independent components) |
| $\Gamma_{\imath k}(\vec u_{\mathrm{dir}})$ | The Christoffel matrix |
| $\eta_i$ | Its eigenvalues ($\rho c^2$) |
| $\rho$ | Density |
| $\theta$ | Angle of the wave normal from the symmetry axis |
| $v_g$ | Group (ray) velocity |

## Further Reading

- The standard anisotropic-elasticity and seismic-migration literature (the Kelvin/Clifford decomposition, the Christoffel matrix, the ray velocity).
- *The Elastic Displacement Field in a Classical Solid: Three Polarizations at Two Speeds*; *Symmetric Tensors and Spherical Harmonics*; *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms* (this corpus).
