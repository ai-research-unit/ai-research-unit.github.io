# __The Free Bosonic Layer: Maxwell, Proca and Klein–Gordon__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-free-bosonic-layer-maxwell-proca-and-klein-gordon_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The free bosonic layer is the zero-coupling boundary of the bosonic electroweak model: four vector fields with kinetic and mass terms, one real scalar with kinetic and mass terms, and all vertices deleted. The photon is a free Maxwell field; $W_{\pm}$ and $Z$ are free Proca fields; the physical Higgs is a free real Klein–Gordon field. The layer is consistent, exactly solvable and has three mass parameters.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{free}}
=-\frac14F_{\imath\jmath}F_{\imath\jmath}
-\frac12W_{+,\imath\jmath}W_{-,\imath\jmath}
-\frac14Z_{\imath\jmath}Z_{\imath\jmath}
+M_W^2W_{+,\imath} W_{-,\imath}
+\frac12M_Z^2Z_{\imath} Z_{\imath}
+\frac12\partial_{\imath} h\,\partial_{\imath} h-\frac12m_h^2h^2 .\;}
$$

There are no gauge couplings, no gauge vertices, no scalar potential and no ghosts. The two vector masses $M_W,M_Z$ are independent because the symmetry relations are vertices that have been deleted.

## Field Content and Equations

| Field | Type | Mass | Equation |
|---|---|---|---|
| $A_{\imath}$ | Maxwell | $0$ | $\partial_{\imath} F_{\imath\jmath}=0$ |
| $W_{\pm,\imath}$ | Proca | $M_W$ | $\partial_{\imath} W_{\pm,\imath\jmath}+M_W^2W_{\pm,\jmath}=0$ |
| $Z_{\imath}$ | Proca | $M_Z$ | $\partial_{\imath} Z_{\imath\jmath}+M_Z^2Z_{\jmath}=0$ |
| $h$ | Klein–Gordon | $m_h$ | $(\Box+m_h^2)h=0$ |

The photon has two transverse polarisations and a residual free gauge redundancy $A_{\imath}\to A_{\imath}+\partial_{\imath}\chi$ with no ghost needed for the free field. Each Proca field has three polarisations, with the constraint $\partial_{\imath} W_{\imath}=0$ (and likewise for $Z$) following from the divergence of the Proca equation; the longitudinal mode propagates with the numerator $q_{\imath} q_{\jmath}/M^2$ but in the free theory there is no interaction to grow an amplitude. The scalar has one real degree of freedom.

The free propagators are

$$
D_{AA,\imath\jmath}(q)=\frac{-i}{q^2+i\varepsilon}\left(\delta_{\imath\jmath}-\frac{q_{\imath} q_{\jmath}}{q^2}\right),
\qquad
D_{WW,\imath\jmath}(q)=\frac{-i}{q^2-M_W^2+i\varepsilon}\left(\delta_{\imath\jmath}-\frac{q_{\imath} q_{\jmath}}{M_W^2}\right),
$$

and the analogous $Z$ and scalar propagators $i/(q^2-m_h^2+i\varepsilon)$. The total physical count is $2+3+3+3+1=12$ states, matching the broken-phase count of the full bosonic model.

## Parameters and Consistency

The parameters are the three masses $M_W,M_Z,m_h$; the photon is massless. There are no couplings $g,g_{\mathrm Y},e,\theta_W$ and no quartic $\lambda$: the amplitudes of the free layer do not measure them. The masses are independent; the tree-level relation $M_W=M_Z\cos\theta_W$ belongs to the interacting model and is not a relation among free masses.

The theory is free, hence unitary, exactly solvable and trivially renormalisable: there are no loops with vertices, no divergences beyond the free normalisation and no anomalies. There are no Goldstones, no spin-half fields and no colour fields. The global symmetry of the free massive vectors includes charge rotations of $W_{\pm}$ and phase rotations of the real scalar (trivial); the photon remains a massless gauge field.

## How the Layer Is Reached

The layer is obtained from the bosonic electroweak model by deleting every vertex:

- set $g=g_{\mathrm Y}=0$ (or delete the gauge interactions and the scalar coupling);
- delete the Higgs cubic and quartic terms;
- keep only the mass terms $M_W^2W_{+}W_{-}+\frac12M_Z^2Z^2$, the Maxwell term, and the Klein–Gordon term for $h$;
- delete the Goldstone fields (or fix them to zero); they have no kinetic mixing without the gauge vertices.

The result is the direct sum of free Maxwell, free Proca and free Klein–Gordon. It is the boundary used in the approximation articles when a loop or interaction is switched off.

## The Free Lagrangian and the Equations of Motion

The free layer is the quadratic part of the bosonic electroweak density after all interactions and all mass-generating vertices have been removed. Its Lagrangian is

$$
\mathcal L_{\mathrm{free}}
=-\frac14F_{\imath\jmath}F_{\imath\jmath}
-\frac12W_{+,\imath\jmath}W_{-,\imath\jmath}
-\frac14Z_{\imath\jmath}Z_{\imath\jmath}
+M_W^2W_{+,\imath} W_{-,\imath}
+\frac12M_Z^2Z_{\imath} Z_{\imath}
+\frac12\partial_{\imath} h\,\partial_{\imath} h-\frac12m_h^2h^2.
$$

The equations of motion are:

| Field | Equation | Constraint |
|---|---|---|
| $A_{\imath}$ | $\partial_{\imath} F_{\imath\jmath}=0$ | gauge redundancy $A_{\imath}\to A_{\imath}+\partial_{\imath}\chi$ |
| $W_{\pm,\imath}$ | $\partial_{\imath} W_{\pm,\imath\jmath}+M_W^2W_{\pm,\jmath}=0$ | $\partial_{\imath} W_{\pm,\imath}=0$ |
| $Z_{\imath}$ | $\partial_{\imath} Z_{\imath\jmath}+M_Z^2Z_{\jmath}=0$ | $\partial_{\imath} Z_{\imath}=0$ |
| $h$ | $(\Box+m_h^2)h=0$ | none |

The Proca constraint follows by taking the divergence of the Proca equation: $\partial_{\jmath}\partial_{\imath} W_{\imath\jmath}=0$ identically because $W_{\imath\jmath}$ is antisymmetric, so $M_W^2\partial_{\jmath} W_{\jmath}=0$. The constraint removes the would-be scalar mode and leaves three polarisations. The photon has the Maxwell gauge redundancy; in the free theory one may fix the gauge without ghosts, because the abelian ghost decouples. The scalar is a single real Klein–Gordon field with one degree of freedom.

## The Propagators and the Physical Spectrum

In momentum space the free propagators are

$$
D_{AA,\imath\jmath}(q)=-\frac{i}{q^2+i\varepsilon}
\left(\delta_{\imath\jmath}-\frac{q_{\imath} q_{\jmath}}{q^2}\right),
\qquad
D_{WW,\imath\jmath}(q)=-\frac{i}{q^2-M_W^2+i\varepsilon}
\left(\delta_{\imath\jmath}-\frac{q_{\imath} q_{\jmath}}{M_W^2}\right),
$$

and the same form for $Z$ with $M_Z$, and $i/(q^2-m_h^2+i\varepsilon)$ for the scalar. The photon propagator is shown in Landau gauge; in Feynman gauge the numerator is $-i \delta_{\imath\jmath}/(q^2+i\varepsilon)$. The Proca numerator has the longitudinal term $q_{\imath} q_{\jmath}/M_W^2$, which in a free theory is harmless because there is no vertex to attach to a growing amplitude; in the interacting theory this term is the source of the longitudinal unitarity problem and is cancelled by the Goldstone/Higgs sector.

The physical spectrum is:

| State | Count | Mass |
|---|---:|---:|
| photon | $2$ | $0$ |
| $W_{+}$ | $3$ | $M_W$ |
| $W_{-}$ | $3$ | $M_W$ |
| $Z$ | $3$ | $M_Z$ |
| Higgs | $1$ | $m_h$ |
| total | $12$ | |

The count matches the broken-phase count of the interacting bosonic electroweak model. The photon's two polarisations are transverse, the massive vectors have three each and the scalar has one. There are no Goldstones and no ghosts in the physical spectrum.

## Parameters, Independence and Symmetries

The parameters of the free layer are the three masses $M_W,M_Z,m_h$; the photon mass is zero. The gauge couplings $g,g_{\mathrm Y}$ and $e$, the angle $\theta_W$ and the quartic $\lambda$ are absent because the corresponding vertices have been deleted. The relation $M_W=M_Z\cos\theta_W$ belongs to the interacting theory and is not a relation among the three free masses; in the free layer $M_W$ and $M_Z$ are independent. The relation $M_Z\ge M_W$ need not hold in the free parameter space.

The free theory has the global symmetry group generated by the phase rotation of $W_{\pm}$ (electric charge), the real shift/phase of $h$ only in the quadratic approximation (the mass term is even in $h$ and the kinetic term is shift invariant, so the free scalar has an accidental $\mathbb Z_2$ $h\to-h$), and the Poincaré group. The photon is a free abelian gauge field with its local $\mathrm{U}(1)$ gauge redundancy. There is no non-abelian gauge symmetry in the free massive sector because the gauge couplings that would make it local have been set to zero; the massive vectors are simply free Proca fields with a global charge rotation for $W_{\pm}$.

The free theory is unitary, exactly solvable and trivially renormalisable: there are no interaction vertices, so there are no loop diagrams with vertices, no ultraviolet divergences beyond the free field normalisation and no anomalies. It serves as the boundary condition for perturbation theory at zero coupling and as the free limit used in the approximation articles. It is obtained from the bosonic electroweak model by setting the gauge couplings and the scalar self-coupling to zero, deleting the Goldstone fields and keeping only the quadratic terms; the masses remain as independent parameters of the free Lagrangian.

## Checks on the Free Layer

First, the four vector fields consist of a massless photon and massive $W_{\pm}$ and $Z$, plus one real scalar; the photon is massless. Second, the parameters are $M_W,M_Z,m_h$ and the photon mass is zero. Third, the equations are Maxwell, Proca and Klein–Gordon and the propagators are as displayed. Fourth, the physical state count is $2+3+3+3+1=12$. Fifth, there are no vertices, gauge couplings, scalar potential, Goldstones, ghosts, spin-half fields or colour fields. Sixth, the free theory is unitary and exactly solvable, with independent $M_W$ and $M_Z$. These checks confirm that the free layer is the consistent zero-coupling boundary of the bosonic electroweak model.

## Additional Structural Notes

## Canonical Quantisation and Counting

The free layer can be quantised mode by mode. The photon field has the standard mode expansion with two transverse creation operators per momentum and a residual gauge redundancy that is removed by a gauge choice; the Proca field has three independent creation operators per momentum, with the constraint $\partial_{\imath} W_{\imath}=0$ eliminating the fourth component, and the real scalar has one creation operator per momentum. The Hamiltonian is a sum of free harmonic oscillators with frequencies $\omega_A(|\mathbf p|)=|\mathbf p|$, $\omega_W(|\mathbf p|)=\sqrt{\mathbf p^2+M_W^2}$, $\omega_Z(|\mathbf p|)=\sqrt{\mathbf p^2+M_Z^2}$ and $\omega_h(|\mathbf p|)=\sqrt{\mathbf p^2+m_h^2}$. The total number of physical polarisations is therefore $2+3+3+3+1=12$, matching the broken-phase count of the interacting bosonic electroweak model, and there are no ghosts or negative-norm states in the physical Hilbert space. The free theory has no interactions, so its S-matrix is the identity on the free Fock space; the only nonzero amplitudes are free propagation and the free two-point functions. The masses $M_W,M_Z,m_h$ are independent parameters because the relations $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ involve the gauge couplings and the vacuum expectation value, which are absent in the free layer. The photon mass is protected to be zero by the residual abelian gauge redundancy. There are no Goldstones, no ghosts in the physical spectrum, no spin-half fields and no colour fields; the layer is the direct sum of Maxwell, Proca and Klein–Gordon theories and is the zero-coupling boundary used throughout the approximation articles.

## Standing

The layer is the third particular case of [The Particular Cases of the Bosonic Electroweak Model](the-particular-cases-of-the-bosonic-electroweak-model-charged-proca-the-higgs-sector-and-the-free-bosonic-layer.html). The parent free layer is [The Electroweak Free Layer](the-electroweak-free-layer-four-vectors-twelve-species-and-one-scalar-without-vertices.html). The interacting density is [The Complete Lagrangian Density of the Bosonic Electroweak Model](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html).

## Checks

1. Four vectors: massless photon and massive $W_{\pm},Z$; one real scalar.
2. Parameters: $M_W,M_Z,m_h$; photon mass zero.
3. Maxwell, Proca and Klein–Gordon equations; propagators as stated.
4. Physical states $2+3+3+3+1=12$.
5. No vertices, gauge couplings, scalar potential, Goldstones, ghosts, spin-half fields or colour.
6. Free theory: unitary, exactly solvable, no anomalies; $M_W,M_Z$ independent.

## Summary

The free bosonic layer keeps free Maxwell, Proca ($W_{\pm},Z$) and Klein–Gordon ($h$) fields with all interactions deleted. Its parameters are the three masses $M_W,M_Z,m_h$, and the photon is massless.

The layer is a consistent free theory with twelve physical states and no vertices, Goldstones, spin-half fields or colour. The vector masses are independent because the interacting relations were vertices that have been removed.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $F_{\imath\jmath}$ | Photon field strength |
| $W_{\pm,\imath\jmath},Z_{\imath\jmath}$ | Proca field strengths |
| $M_W,M_Z$ | Vector masses |
| $m_h$ | Scalar mass |
| $h$ | Real Klein–Gordon field |

## Further Reading

- [The Particular Cases of the Bosonic Electroweak Model](the-particular-cases-of-the-bosonic-electroweak-model-charged-proca-the-higgs-sector-and-the-free-bosonic-layer.html). The three cases.
- [The Electroweak Free Layer](the-electroweak-free-layer-four-vectors-twelve-species-and-one-scalar-without-vertices.html). The parent free layer with spin-half species.
- [The Higgs Sector: One Real Scalar Without Gauge Fields](the-higgs-sector-one-real-scalar-without-gauge-fields.html). The scalar part.
