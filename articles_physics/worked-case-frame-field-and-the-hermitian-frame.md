# __Worked Case: The Frame Field and the Hermitian Frame__

## Introduction

This is the tenth worked case in the series that reads one pair of elements — one material and one informational — and uses both sides as working objects. The pair is the frame field and its Hermitian reading:

$$
\tilde E_{\Phi,\imath}\in\mathbb{B}_\Phi,
\qquad
\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_\natural=g_{\imath\jmath},
\qquad
\tilde E_{\Psi,\imath}\equiv i\tilde E_{\Phi,\imath}\in\mathbb{B}_\Psi .
$$

The material side is the frame field: four $\mathbb{B}_\Phi$-valued legs whose Gram matrix is the metric of the manifold, the dual frame, the local Lorentz group acting by rotor conjugation, the curvature that must be carried by the frame because the copy of the algebra at a point has a constant norm, and the curved Dirac operator built from the dual frame. The informational side is the Hermitian frame: the same four legs multiplied by $i$, all four Hermitian, with the matrix image $-I_2$ and the three Pauli matrices — an operator basis of the two-component spinor. Its flat contraction with the derivative is the Dirac operator (or $i$ times it, for the informational frame), the spinor values carry the flat Dirac spectrum and current, and the four frame basis operators satisfy the Clifford relations whose square is the Lichnerowicz operator.

**A qualified case.** The informational reading is used here as an operator basis and as the Dirac calculus of the spinor: the matrix image, the plane-wave spectrum, the spinor normalization, the spinor current and the Clifford relations. It is not used as a state or a Born weight on a curved slice. The corpus states that the informational sector has no constructed curved-space treatment — the trace carries no volume element and the Born weight has no curved analogue — and the case claims none. The material side is curved; the quantum use of the reading is the operator: the Dirac equation, its two-branch spectrum and its spinor current, flat and on an inserted background frame.

The conventions are those of *The Switch Between the Material Elements and Their Informational Reading* and *Correspondences between the Common Elements of the Material and the Informational Sectors*. The frame route, the Gram metric and the connection are those of *Curved Spacetime and the Biquaternion Framework* and *The Gram Matrix as the Only Metric*. The curved Dirac operator, its flat limit, the basis operators and the Lichnerowicz square are those of *The Curved Dirac Operator and Its Square*. The flat Dirac equation, the plane-wave solutions and the spinor current are those of *The Free Dirac Equation in Biquaternionic Form* and *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit*; the spin state and the Hermitian pairing are those of [Worked Case: The State, Purity and the Null Pure-State Four-Vector](worked-case-state-purity-and-the-null-pure-state-four-vector.html).

## The Pair and Its Two Forms

**The material element.** The frame field is a set of four fields in $\mathbb{B}_\Phi$, indexed by the spacetime labels $\imath\in\{t,x,y,z\}$,

$$
\tilde E_{\Phi,\imath}\in\mathbb{B}_\Phi,
\qquad
g_{\imath\jmath}=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_\natural
=\mathrm{Sc}\bigl(\tilde E_{\Phi,\imath}\tilde E_{\Phi,\jmath}^{\natural}\bigr),
$$

where $\langle\cdot,\cdot\rangle_\natural$ is the polar form of the biquaternion norm, real on $\mathbb{B}_\Phi$. The rigid flat frame is

$$
\tilde E_{\Phi,0}=i e_t,
\qquad
\tilde E_{\Phi,k}=\vec e_k\quad(k\in\{x,y,z\}),
$$

with Gram matrix

$$
g_{\imath\jmath}=\mathrm{diag}(-1,1,1,1),
$$

since $\langle i e_t,i e_t\rangle_\natural=-1$ and $\langle\vec e_k,\vec e_l\rangle_\natural=\delta_{kl}$. The dual frame is

$$
\tilde F_{\imath}=g_{\imath\jmath}\tilde E_{\Phi,\jmath},
\qquad
\langle\tilde F_{\imath},\tilde E_{\Phi,\jmath}\rangle_\natural=\delta_{\imath\jmath},
$$

and on the rigid frame it is

$$
\tilde F_0=-i e_t,
\qquad
\tilde F_k=\vec e_k .
$$

**The reading.** Multiplication by $i$ gives the Hermitian frame

$$
\tilde E_{\Psi,\imath}\equiv i\tilde E_{\Phi,\imath}\in\mathbb{B}_\Psi .
$$

On the rigid frame

$$
\tilde E_{\Psi,0}=i(ie_t)=-e_t,
\qquad
\tilde E_{\Psi,x}=i\vec e_x,\quad \tilde E_{\Psi,y}=i\vec e_y,\quad \tilde E_{\Psi,z}=i\vec e_z,
$$

and in the matrix image, with $\mathsf M_2(e_t)=I_2$ and $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$,

$$
\mathsf M_2(\tilde E_{\Psi,0})=-I_2,
\qquad
\mathsf M_2(\tilde E_{\Psi,k})=i(-i\sigma_k)=\sigma_k .
$$

The four legs are Hermitian and form a real basis of $\mathbb{B}_\Psi$. Since the switch reverses the quaternionic norm, $N(i\tilde Q_\Phi)=-N(\tilde Q_\Phi)$, and $N(\tilde E_{\Phi,\imath})=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\imath}\rangle_\natural=g_{\imath\imath}$, the reading obeys

$$
N\bigl(\tilde E_{\Psi,\imath}\bigr)=-g_{\imath\imath}:
$$

$N(-e_t)=+1=-g_{00}$ and $N(i\vec e_k)=-1=-g_{kk}$.

**The informational frame is the dual's reading.** The corpus's informational frame used in the operator transcription is built from $e_{\mathrm{inf},0}=e_t$ and $\vec e_{\mathrm{inf},k}=i\vec e_k$. These are the readings of the dual frame:

$$
i\tilde F_0=i(-ie_t)=e_t,
\qquad
i\tilde F_k=i\vec e_k,
$$

so $F_{\mathrm{inf},\imath}=i\tilde F_{\imath}$. The reading of the frame itself has the time leg $-e_t$; the reading of the dual has the time leg $+e_t$. The two frames differ by the sign of the time leg, and the case names which is in use at every display.

**Two forms.** On the time leg $\tilde E_{\Psi,0}=-e_t$: $H=1$, $N=1$, eigenvalues $-1,-1$, determinant $1$, trace $-2$. On each spatial leg $\tilde E_{\Psi,k}=i\vec e_k$: $H=1$, $N=-1$, eigenvalues $\pm1$, determinant $-1$, trace $0$. The reading is not an effect: $2\,\mathrm{Sc}(\tilde E_{\Psi,0})=-2$ lies outside $[0,2]$, and each spatial leg carries a negative eigenvalue.

## The Material Side: Frame Field, Metric and Connection

**The Gram matrix is the metric.** Four $\mathbb{B}_\Phi$-valued fields are sixteen functions. Where they are linearly independent the Gram matrix is nondegenerate, and by Sylvester's law it has inertia $(3,1)$: the output is a Lorentzian metric. Conversely, every Lorentzian metric can be written this way locally — choose a $g$-orthonormal frame, map it into $\mathbb{B}_\Phi$ by a linear isometry of quadratic spaces, and read off the components. The framework can carry any curved metric; the algebra supplies the local copy at each point, and the frame field carries the curvature.

**Local Lorentz.** A position-dependent rotor $\tilde U(x)$ of norm one acts by conjugation,

$$
\tilde E_{\Phi,\imath}\longmapsto\tilde U\,\tilde E_{\Phi,\imath}\,\tilde U^{*},
$$

and leaves $g_{\imath\jmath}$ unchanged at every point, because rotor conjugation preserves the bilinear form. The local symmetry group is a copy of $SL(2,\mathbb C)$ at each point. The sixteen frame functions with the six local rotor parameters leave $16-6=10$ components, the ten of $g_{\imath\jmath}$.

**Curvature is carried by the frame.** The copy of the algebra at a point has a constant norm; a linear change of basis maps a flat form to a flat form; no coefficient in $\mathbb B$ can be modulated by a field. Curvature can therefore be carried only by the frame field that identifies each tangent space with $\mathbb B_\Phi$. A pure rotor field $\tilde E_{\Phi,\imath}=\tilde U(x)u_{\imath}\tilde U(x)^{*}$ gives a constant Gram matrix and is flat; curvature in this route is exactly that part of the frame which is not of this pure-gradient form.

**The dual frame, the connection and the curved Dirac operator.** The dual frame $\tilde F_{\imath}=g_{\imath\jmath}\tilde E_{\Phi,\jmath}$ contracts with the connection $\vec\Gamma_{\imath}$, an element of the six-dimensional scalar-free Lie subspace of $\mathbb B$, to give the curved Dirac operator $\tilde F_{\imath}D_{\imath}$. The derivative is one-sided on the Dirac field,

$$
D_{\imath}\tilde\Xi=\partial_{\imath}\tilde\Xi+\vec\Gamma_{\imath}\tilde\Xi,
$$

because the field transforms by left multiplication, $\tilde\Xi\mapsto\tilde U\tilde\Xi$; it is two-sided on a vector,

$$
D_{\imath}\tilde Q=\partial_{\imath}\tilde Q+\vec\Gamma_{\imath}\tilde Q+\tilde Q\vec\Gamma_{\imath}^{*},
$$

because the frame transforms by conjugation. On the rigid frame with $\vec\Gamma_{\imath}=0$,

$$
\tilde F_{\imath}D_{\imath}=-i e_t\,\partial/\partial r'_t+\sum_{k\in\{x,y,z\}}\vec e_k\,\partial/\partial x_k
=e_t\,\partial/\partial R_t+\sum_{k\in\{x,y,z\}}\vec e_k\,\partial/\partial R_k
=\tilde\nabla_\Phi ,
$$

using $\partial/\partial r'_t=i\,\partial/\partial R_t$: the flat limit is the biquaternion gradient exactly. The massless equation is $\tilde F_{\imath}D_{\imath}\tilde\Xi=0$; the massive equation is the chiral pair

$$
\tilde F_{\imath}D_{\imath}\tilde\Xi_R=2\pi\nu_m\,\tilde\Xi_L,
\qquad
\bigl(\tilde F_{\imath}D_{\imath}\bigr)^{\natural}\tilde\Xi_L=2\pi\nu_m\,\tilde\Xi_R ,
$$

which reduces to the flat pair when the frame is rigid and the connection vanishes.

## The Informational Side: The Hermitian Frame and the Dirac Operator

**The operator basis.** $\{e_t,i\vec e_x,i\vec e_y,i\vec e_z\}$ is a real basis of $\mathbb B_\Psi$ and a complex basis of $\mathbb B$. The flat Hermitian frame is $(-e_t,i\vec e_x,i\vec e_y,i\vec e_z)$: the time leg is $e_t$ up to sign and the spatial legs are the three $i\vec e_k$. In the matrix image they are $-I_2$ and $\sigma_x,\sigma_y,\sigma_z$, a complex basis of $M_2(\mathbb C)$. All four legs square to the identity of the algebra,

$$
\tilde E_{\Psi,\imath}^2=e_t
\qquad
\bigl((-e_t)^2=e_t,\quad (i\vec e_k)^2=i^2\vec e_k^2=(-1)(-e_t)=e_t\bigr),
$$

and their squares sum to $4e_t$; in the matrix image $(-I_2)^2+\sum_k\sigma_k^2=4I_2$. The products are the Pauli algebra, $\sigma_j\sigma_k=\delta_{jk}I_2+i\epsilon_{jkl}\sigma_l$.

**The spinor and the spin state.** The carrier of a spin-half value is a value space of $\mathbb B$, two complex dimensions; the spin state is the idempotent

$$
\tilde\rho=\tfrac12\bigl(e_t+i\vec u\bigr),
\qquad
\tilde\rho^2=\tilde\rho,
\qquad
2\,\mathrm{Sc}\,\tilde\rho=1,
$$

with $\vec u$ a unit vector, and its matrix image is $\mathsf M_2(\tilde\rho)=\tfrac12(I_2+\vec u\cdot\boldsymbol\sigma)$. A mixed state is $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ with $\lvert\vec s_\Psi\rvert<1$, and the pure states are the boundary $\lvert\vec s_\Psi\rvert=1$ (see [Worked Case: The State, Purity and the Null Pure-State Four-Vector](worked-case-state-purity-and-the-null-pure-state-four-vector.html)); the spin observable is the reading of the rotation generator ([Worked Case: The Spin Observable and the Rotation Generator](worked-case-spin-observable-and-rotation-generator.html)).

**The flat Dirac calculus.** The Dirac field $\tilde\Xi\in\mathbb B$ obeys the chiral pair written above; each part obeys the Klein–Gordon equation

$$
\bigl(\Box_\Phi-4\pi^2\nu_m^2\bigr)\tilde\Xi_{L,R}=0 .
$$

For a plane wave the gradient is $2\pi i\tilde\Upsilon_\Phi$ and the mass shell is $\nu_t'^2-\lvert\vec\nu\rvert^2=\nu_m^2$; at fixed momentum the two frequencies are

$$
E=\pm\sqrt{\vec p^{\,2}+\nu_m^2},
$$

the positive- and negative-frequency branches of *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit*. At fixed momentum the solution space is four-dimensional over $\mathbb C$: two positive-frequency spin solutions $\tilde w_\pm$ and two negative-frequency ones $\tilde v_\pm$, normalized by

$$
2\,\mathrm{Sc}\bigl(\tilde w_\pm^{*}\tilde w_{\pm'}\bigr)=2E\,\delta_{\pm\pm'},
\qquad
2\,\mathrm{Sc}\bigl(\tilde v_\pm^{*}\tilde v_{\pm'}\bigr)=2E\,\delta_{\pm\pm'} .
$$

On a normalized positive-frequency solution the spinor current is

$$
j_0=2\,\mathrm{Sc}\bigl(\tilde\Xi^{*}\tilde\Xi\bigr)=2E,
\qquad
j_k=2\,\mathrm{Sc}\bigl(\tilde\Xi^{*}\tilde E_{\Phi,k}\tilde\Xi\,\vec e_z\bigr)=2p_k,
$$

the spatial components being read between the spatial frame legs $\tilde E_{\Phi,k}=\vec e_k$ and the frame's third axis $\vec e_z$; the four components assemble into the material four-vector $\tilde J_\Phi=i j_0 e_t+\vec j\in\mathbb B_\Phi$ of the four-current case. The spin of a solution is the state $\tilde\rho=\tfrac12(e_t+i\vec u)$.

**The informational frame and the operator transcription.** On the same rigid frame the informational frame $F_{\mathrm{inf},\imath}=i\tilde F_{\imath}$ has the legs $e_t$ and $i\vec e_k$, and

$$
F_{\mathrm{inf},\imath}\partial_{\imath}
=e_t\,\partial/\partial r'_t+i\sum_{k\in\{x,y,z\}}\vec e_k\,\partial/\partial x_k
=i\tilde\nabla_\Phi .
$$

The two flat limits differ by the factor $i$: the contraction of the dual frame is $\tilde\nabla_\Phi$, and the contraction of the informational frame is $i\tilde\nabla_\Phi$. The curved operator of the frame route uses the dual frame; the transcription of the source's differential operator uses the informational frame. Both are read in the same rigid frame, whose legs are $i e_t,\vec e_k$ and whose reading is $-e_t,i\vec e_k$.

**Clifford relations and the Lichnerowicz square.** The information the frame carries into the operator is the set of four frame basis operators

$$
\mathbf g_a=iL_{e_a}R_{\vec e_{\mathrm{spt}(a)}},
$$

the left-regular representation on $\mathbb B$ read as a four-dimensional complex vector space. They satisfy

$$
\mathbf g_a\mathbf g_b+\mathbf g_b\mathbf g_a=2\varepsilon_a\delta_{ab}I_4,
\qquad
\varepsilon=(1,-1,-1,-1),
$$

the Clifford relations of a Dirac spinor: the basis operator of the time leg squares to $+I_4$ and each spatial one to $-I_4$. On this representative the square of the Dirac operator is the Lichnerowicz identity

$$
\bigl(\tilde F_{\imath}D_{\imath}\bigr)^2=-\Box_{g,\Phi}+\tfrac14\mathrm{Ric},
$$

with $\mathrm{Ric}$ the scalar curvature of the Gram metric and $\Box_{g,\Phi}$ the Laplace–Beltrami operator. The coefficient is the contraction of the basis operators against the curvature,

$$
\tfrac12\sum_{a,b}\mathbf g_a\mathbf g_b R_{ab}
=\tfrac18\sum_{a,b,c,d}R_{abcd}\,\mathbf g_a\mathbf g_b\mathbf g_c\mathbf g_d
=\tfrac18\cdot 2\,\mathrm{Ric}
=\tfrac14\,\mathrm{Ric},
$$

with $S_{cd}=\tfrac14[\mathbf g_c,\mathbf g_d]$ the spin generators. The identity holds for the basis operator and not for the algebra element: the square of the element carries the vector cross term. With minimal coupling the square acquires the Pauli term $\sum_{\imath,\jmath}F_{\imath\jmath}S_{\imath\jmath}$, with $S_{\imath\jmath}$ the spin basis operator; the quarter is again the same quarter.

## The Two Sides in One Table

| object | material | informational |
|---|---|---|
| frame | $\tilde E_{\Phi,\imath}\in\mathbb B_\Phi$; flat $i e_t,\ \vec e_k$ | $\tilde E_{\Psi,\imath}=i\tilde E_{\Phi,\imath}\in\mathbb B_\Psi$; flat $-e_t,\ i\vec e_k$; matrix image $-I_2,\ \sigma_k$ |
| dual frame | $\tilde F_\imath=g_{\imath\jmath}\tilde E_{\Phi,\jmath}$; flat $-ie_t,\ \vec e_k$ | $F_{\mathrm{inf},\imath}=i\tilde F_\imath$; flat $e_t,\ i\vec e_k$ |
| metric | $g_{\imath\jmath}=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_\natural$ | $N(\tilde E_{\Psi,\imath})=-g_{\imath\imath}$ |
| derivative | $\tilde F_\imath D_\imath\to\tilde\nabla_\Phi$ (flat limit) | $F_{\mathrm{inf},\imath}\partial_\imath\to i\tilde\nabla_\Phi$ (flat limit) |
| square | Laplacian $-\Box_{g,\Phi}$ | $(\tilde F_\imath D_\imath)^2=-\Box_{g,\Phi}+\tfrac14\mathrm{Ric}$ on the basis operator |
| spinor | — | $\tilde\Xi$, mass shell $E^2-\vec p^{\,2}=\nu_m^2$, current $j_0=2E$, $j_k=2p_k$ |

## Checks

1. **Gram matrix of the rigid frame.** $\langle i e_t,i e_t\rangle_\natural=\mathrm{Sc}\bigl((ie_t)(ie_t)\bigr)=\mathrm{Sc}(-e_t)=-1$; $\langle\vec e_k,\vec e_l\rangle_\natural=\delta_{kl}$; the mixed entries vanish: $g=\mathrm{diag}(-1,1,1,1)$.
2. **Dual frame.** $\langle\tilde F_0,\tilde E_{\Phi,0}\rangle_\natural=\mathrm{Sc}\bigl((-ie_t)(ie_t)^{\natural}\bigr)=\mathrm{Sc}\bigl((-ie_t)(ie_t)\bigr)=+1$; $\langle\tilde F_k,\tilde E_{\Phi,l}\rangle_\natural=\delta_{kl}$; $\langle\tilde F_\imath,\tilde E_{\Phi,\jmath}\rangle_\natural=\delta_{\imath\jmath}$.
3. **Reading and matrix image.** $\tilde E_{\Psi,0}=-e_t$ and $\tilde E_{\Psi,k}=i\vec e_k$; $\mathsf M_2(\tilde E_{\Psi,0})=-I_2$ and $\mathsf M_2(\tilde E_{\Psi,k})=\sigma_k$; all four Hermitian.
4. **Norm and causal type.** $N(-e_t)=1=-g_{00}$; $N(i\vec e_k)=-1=-g_{kk}$; $N(i\tilde Q_\Phi)=-N(\tilde Q_\Phi)$.
5. **Squares and sums.** $\tilde E_{\Psi,\imath}^2=e_t$ for all four legs; $\sum_{\imath}\tilde E_{\Psi,\imath}^2=4e_t$; in the matrix image $(-I_2)^2+\sigma_x^2+\sigma_y^2+\sigma_z^2=4I_2$.
6. **Eigenvalues and determinants.** Time leg: eigenvalues $-1,-1$, determinant $+1$, trace $-2$; spatial legs: eigenvalues $\pm1$, determinant $-1$, trace $0$. The time leg is not an effect, $2\,\mathrm{Sc}=-2<0$.
7. **Flat limits.** $\tilde F_\imath\partial_\imath=\tilde\nabla_\Phi$; $F_{\mathrm{inf},\imath}\partial_\imath=i\tilde\nabla_\Phi$; the reading of the frame itself contracted with the derivative is $-e_t\partial/\partial r'_t+i\vec e_k\partial/\partial x_k$, which is not $i\tilde\nabla_\Phi$: the sign of the time leg is the whole difference.
8. **Informational frame is the dual's reading.** $i\tilde F_0=e_t=e_{\mathrm{inf},0}$ and $i\tilde F_k=i\vec e_k=\vec e_{\mathrm{inf},k}$; $F_{\mathrm{inf},\imath}=i\tilde F_\imath$.
9. **Clifford relations.** $\mathbf g_a\mathbf g_b+\mathbf g_b\mathbf g_a=2\varepsilon_a\delta_{ab}I_4$ with $\varepsilon=(1,-1,-1,-1)$; the coefficient of the curvature term is $\tfrac18\times2=\tfrac14$.
10. **Numerical instance.** For $m=3$, $\vec p=4\vec e_x$ (the $3$-$4$-$5$ instance), $E=5$: the positive-frequency normalization is $2\,\mathrm{Sc}(\tilde w^*\tilde w)=2E=10$; the current is $j_0=10$, $j_x=8$, $j_y=j_z=0$, so $\tilde J_\Phi=10i e_t+8\vec e_x$; its norm is $N(\tilde J_\Phi)=-100+64=-36=-4m^2$. At $m=0$ and $E=\lvert\vec p\rvert$ the two branches join and the solution of one value carries one helicity.

## What the Case Does Not Say

The frame is not determined by the algebra. Nothing in the algebra, the metric definition or the Dirac operator fixes the frame field or the connection, selects the Levi-Civita lift over a torsionful one, or supplies an action; the Einstein equation is absent, and the curved Dirac operator is an equation on a background inserted by hand. The case does not claim that the frame route derives general relativity.

The informational side is pointwise and flat-state. The trace in the Hermitian pairing is the $2\times2$ matrix trace at a point: it carries no volume element and no integration, so the expectation value survives at a point and the global one has nowhere to live. The Born weight has no curved analogue in the corpus, and the spinor normalization, spectrum and current quoted here are the flat-space statements of the Dirac solutions article, not a curved-space state calculus. The case claims only the operator content: the operator basis, the flat and curved Dirac operator, its spectrum and its current.

The legs signs are fixed by the corpus and not by the case. The reading of the frame has time leg $-e_t$; the informational frame of the operator transcription is the reading of the dual frame and has time leg $e_t$; the two flat limits differ by $i$. No new frame convention is introduced, and no common-element row is changed: the frame field and its reading are the dictionary row.

## Summary

The frame field $\tilde E_{\Phi,\imath}\in\mathbb B_\Phi$ is four material legs whose Gram matrix is the metric, $g_{\imath\jmath}=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_\natural$. It carries any Lorentzian metric, its local symmetry is rotor conjugation by a copy of $SL(2,\mathbb C)$, its curvature is the part of the frame that is not a pure rotor field, and its dual frame $\tilde F_\imath=g_{\imath\jmath}\tilde E_{\Phi,\jmath}$ contracts with the connection to the curved Dirac operator $\tilde F_\imath D_\imath$, whose flat limit is $\tilde\nabla_\Phi$. The reading $\tilde E_{\Psi,\imath}=i\tilde E_{\Phi,\imath}$ is the Hermitian frame, flat $-e_t,i\vec e_k$, with matrix image $-I_2,\sigma_x,\sigma_y,\sigma_z$; the reading of the dual frame is the informational frame $F_{\mathrm{inf},\imath}$, flat $e_t,i\vec e_k$, whose contraction is $i\tilde\nabla_\Phi$. The four legs square to $e_t$, the spinor values carry the flat Dirac spectrum $E=\pm\sqrt{\vec p^{\,2}+\nu_m^2}$ and the current $j_0=2E$, $j_k=2p_k$, and the frame basis operators satisfy the Clifford relations whose representative square is the Lichnerowicz operator $(\tilde F_\imath D_\imath)^2=-\Box_{g,\Phi}+\tfrac14\mathrm{Ric}$. The material sector carries the frame, the metric, the connection and the curvature; the informational sector carries the operator basis, the Dirac operator, its spectrum and its current; the curved-space state and Born weight remain absent.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde E_{\Phi,\imath}\in\mathbb B_\Phi$ | frame field; $g_{\imath\jmath}=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_\natural$; flat $ie_t,\ \vec e_k$ |
| $\tilde F_\imath=g_{\imath\jmath}\tilde E_{\Phi,\jmath}$ | dual frame; $\langle\tilde F_\imath,\tilde E_{\Phi,\jmath}\rangle_\natural=\delta_{\imath\jmath}$; flat $-ie_t,\ \vec e_k$ |
| $\tilde E_{\Psi,\imath}=i\tilde E_{\Phi,\imath}$ | Hermitian reading; flat $-e_t,\ i\vec e_k$; matrix image $-I_2,\ \sigma_k$; $N=-g_{\imath\imath}$ |
| $F_{\mathrm{inf},\imath}=i\tilde F_\imath$ | informational frame; flat $e_t,\ i\vec e_k$; flat contraction $i\tilde\nabla_\Phi$ |
| $\tilde U$ | local Lorentz rotor; $\tilde E_{\Phi,\imath}\mapsto\tilde U\tilde E_{\Phi,\imath}\tilde U^{*}$; $g$ invariant; $16-6=10$ |
| $\vec\Gamma_\imath$ | connection in the six-dimensional scalar-free Lie subspace |
| $D_\imath\tilde\Xi=\partial_\imath\tilde\Xi+\vec\Gamma_\imath\tilde\Xi$ | one-sided covariant derivative of the Dirac field |
| $D_\imath\tilde Q=\partial_\imath\tilde Q+\vec\Gamma_\imath\tilde Q+\tilde Q\vec\Gamma_\imath^{*}$ | two-sided covariant derivative of a vector |
| $\tilde F_\imath D_\imath$ | curved Dirac operator; flat limit $\tilde\nabla_\Phi$ |
| $\tilde F_\imath D_\imath\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde F_\imath D_\imath)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$ | massive chiral pair |
| $\mathbf g_a=iL_{e_a}R_{\vec e_{\mathrm{spt}(a)}}$ | frame basis operators; $\{\mathbf g_a,\mathbf g_b\}=2\varepsilon_a\delta_{ab}I_4$, $\varepsilon=(1,-1,-1,-1)$ |
| $S_{\imath\jmath}=\tfrac14[\mathbf g_\imath,\mathbf g_\jmath]$ | spin basis operator |
| $(\tilde F_\imath D_\imath)^2=-\Box_{g,\Phi}+\tfrac14\mathrm{Ric}$ | Lichnerowicz square of the basis operator |
| $\tilde\Xi$, $\tilde\Xi_{L,R}$ | Dirac field and its two values |
| $\nu_m$, $E=\pm\sqrt{\vec p^{\,2}+\nu_m^2}$ | mass wave number; the two frequency branches |
| $j_0=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)=2E$, $j_k=2\,\mathrm{Sc}(\tilde\Xi^{*}\vec e_k\tilde\Xi\vec e_z)=2p_k$ | spinor current; $\tilde J_\Phi=i j_0 e_t+\vec j\in\mathbb B_\Phi$ |
| $\tilde\rho=\tfrac12(e_t+i\vec u)$ | pure spin state; $\mathsf M_2(\tilde\rho)=\tfrac12(I_2+\vec u\cdot\boldsymbol\sigma)$ |

## Further Reading

In *Biquaternion Universe Informational-Material Relations*. [The Switch Between the Material Elements and Their Informational Reading](the-switch-between-the-material-elements-and-their-informational-reading.html) fixes the reading and its sign; [Correspondences between the Common Elements of the Material and the Informational Sectors](correspondences-between-the-common-elements-of-the-material-and-the-informational-sectors.html) places the frame field and the Hermitian frame in the two lists; [Worked Case: The State, Purity and the Null Pure-State Four-Vector](worked-case-state-purity-and-the-null-pure-state-four-vector.html) gives the spin state and its purity; [Worked Case: The Spin Observable and the Rotation Generator](worked-case-spin-observable-and-rotation-generator.html) gives the spin observable.

In *Biquaternion Universe Gravity and Cosmology*. *Curved Spacetime and the Biquaternion Framework* derives the frame route, the Gram metric, the local Lorentz action and the connection; *The Gram Matrix as the Only Metric* proves the metric statement used here; *The Curved Dirac Operator and Its Square* derives the curved Dirac operator, its flat limit, the basis operators and the Lichnerowicz square; *The Two-Sided Derivative and the Star Eigenvalue* contrasts the vector and field derivatives; *Linearized Gravity in Biquaternionic Form* is the linearized companion.

In *Biquaternion Universe Standard Model Force-Free*. *The Free Dirac Equation in Biquaternionic Form* states the chiral pair and the mass shell; *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit* constructs the plane-wave solutions, the two frequency branches, the spinors and the current. In *Biquaternion Universe Algebra*. *The Spin-Half Spaces* identifies the carrier and its two values.
