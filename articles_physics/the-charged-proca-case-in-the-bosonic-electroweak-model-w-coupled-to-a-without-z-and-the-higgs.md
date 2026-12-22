# __The Charged Proca Case in the Bosonic Electroweak Model: $W_{\pm}$ Coupled to $A$ Without $Z$ and the Higgs__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-charged-proca-case-in-the-bosonic-electroweak-model-w-coupled-to-a-without-z-and-the-higgs_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The charged Proca case keeps the charged massive vector pair $W_{\pm}$ coupled to the electromagnetic field $A$ and deletes the neutral $Z$, the scalar doublet and the Higgs. The result is the Proca mass term plus minimal electromagnetic coupling; it is not a renormalisable gauge theory because the mass term breaks gauge invariance, the longitudinal mode has no Goldstone or Higgs partner, and unitarity fails above $M_W$. It contains no spin-half field and no colour field.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{Proca}}
=-\frac14F_{\imath\jmath}F_{\imath\jmath}
-\frac12W_{+,\imath\jmath}W_{-,\imath\jmath}
+M_W^2W_{+,\imath} W_{-,\imath}
+ieA_{\imath}\bigl(W_{+,\jmath} W_{-,\jmath\imath}-W_{-,\jmath} W_{+,\jmath\imath}\bigr)
+\text{quartic}+\cdots
\;}
$$

with $W_{\pm,\imath\jmath}=\partial_{\imath} W_{\pm,\jmath}-\partial_{\jmath} W_{\pm,\imath}$ and the ellipsis containing the $AAWW$ contact term required by minimal coupling. The parameters are $e$ and $M_W$.

## What Is Kept and What Is Deleted

The case keeps the photon $A$ and the charged vector pair $W_{\pm}$, with electric charge $\pm e$ and mass $M_W$. It deletes:

- the neutral massive vector $Z$ and its mixing with $B$;
- the scalar doublet, hence the physical Higgs and the three Goldstones;
- the gauge group structure $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ as a broken symmetry; only $\mathrm{U}(1)_{\mathrm{em}}$ remains as an exact gauge symmetry of the massless part;
- all spin-half fields, Yukawa couplings, mixing and colour terms.

The electromagnetic interactions of the charged vectors follow from minimal coupling: the $W_{\pm}$ carry charge $\pm e$, so the photon couples to the charged-vector current with the $AWW$ vertex, and the $AAWW$ contact term is required by gauge invariance of the massless part.

## The Proca Obstruction

A massive vector has three polarisations. The longitudinal polarisation has a propagator numerator $q_{\imath} q_{\jmath}/M_W^2$ that grows with energy. In the bosonic electroweak model this growth is cancelled by the Goldstone/Higgs sector through the equivalence theorem; deleting the Higgs and the Goldstones removes the cancellation.

In the charged Proca case the tree-level amplitude for longitudinal $W$ scattering grows as powers of $E/M_W$; the longitudinal mode behaves as a scalar with derivative coupling at energies above $M_W$, and unitarity is violated at a scale $\Lambda\lesssim M_W$. The Proca mass term also breaks the gauge invariance of the $AWW$ vertex, so the Ward identity $q_{\imath}\mathcal M_{\imath}=0$ fails for photon amplitudes; restoring it would require the gauge-fixing/Goldstone structure that the case deletes. The theory therefore needs a cutoff and an infinite tower of higher-dimensional counterterms; it is an effective theory, not a complete quantum field theory.

The photon remains massless and the conserved electromagnetic current is the only exact gauge current. The charged vector current is conserved only in the massless limit; at $M_W\neq0$ its ordinary divergence vanishes but the longitudinal amplitude is not protected.

## Quantised Content and Checks

The physical states are the photon (two transverse polarisations) and $W_{\pm}$ (three polarisations each): $2+6=8$ states. There is no $Z$, no Higgs, no Goldstone, no spin-half state and no colour state.

| Check | Result |
|---|---|
| Kept fields | $W_{\pm}$ and $A$ |
| Deleted fields | $Z$, scalar doublet, Higgs, Goldstones |
| Parameters | $e$ and $M_W$ |
| $AWW$ vertex | present from minimal coupling |
| $AAWW$ vertex | present |
| Longitudinal unitarity | violated above $M_W$ |
| Renormalisable gauge theory? | no |
| Colour terms | none |
| Spin-half fields | none |

## The Density and the Minimal Coupling

The charged Proca case keeps the photon $A_{\imath}$ and the charged massive vector pair $W_{\pm,\imath}$. The electromagnetic coupling is introduced by the covariant derivative

$$
D_{\imath} W_{\pm,\jmath}=\partial_{\imath} W_{\pm,\jmath}\mp ieA_{\imath} W_{\pm,\jmath},
$$

and the kinetic term is

$$
-\frac12(D_{\imath} W_{+,\jmath}-D_{\jmath} W_{+,\imath})^\dagger(D_{\imath} W_{-,\jmath}-D_{\jmath} W_{-,\imath}).
$$

Expanding the covariant derivative gives the massless $W$ kinetic term, the $AWW$ triple vertex and the $AAWW$ quartic contact term. The mass term is

$$
M_W^2W_{+,\imath} W_{-,\imath},
$$

added by hand after the symmetry breaking that the case deletes. The full density is therefore

$$
\mathcal L_{\mathrm{Proca}}
=-\frac14F_{\imath\jmath}F_{\imath\jmath}
-\frac12W_{+,\imath\jmath}W_{-,\imath\jmath}
+M_W^2W_{+,\imath} W_{-,\imath}
+ieA_{\imath}\left(W_{+,\jmath} W_{-,\jmath\imath}-W_{-,\jmath} W_{+,\jmath\imath}\right)
+e^2\left(A_{\imath} A_{\imath} W_{+,\jmath} W_{-,\jmath}-A_{\imath} A_{\jmath} W_{+,\imath}W_{-,\jmath}\right).
$$

The signs and charge conventions are chosen so that $W_{+}$ has charge $+e$ and $W_{-}$ has charge $-e$; the photon is neutral. The independent parameters are $e$ and $M_W$; the triple and quartic vertices are fixed by $e$ and the mass by $M_W$. There are no other couplings, no neutral $Z$, no scalar doublet, no Higgs, no Goldstones, no spin-half fields and no colour fields.

## Gauge Invariance and the Proca Obstruction

The kinetic and minimal-coupling terms are invariant under the local $\mathrm{U}(1)_{\mathrm{em}}$ transformation

$$
A_{\imath}\to A_{\imath}+\frac{1}{e}\partial_{\imath}\alpha,\qquad
W_{\pm,\imath}\to e^{\pm i\alpha}W_{\pm,\imath},
$$

but the mass term $M_W^2W_{+,\imath} W_{-,\imath}$ is not invariant under this transformation: it transforms by a phase $e^{\pm2i\alpha}$ unless $\alpha$ is constant. The mass term therefore breaks the local gauge invariance explicitly to a global $\mathrm{U}(1)_{\mathrm{em}}$. The would-be Ward identity $q_{\imath}\mathcal M_{\imath}=0$ for the longitudinal part of the $AWW$ vertex is spoiled by the mass term; the longitudinal polarization vector of a massive vector behaves as $q_{\imath}/M_W$ at high energy, and without a Goldstone or Higgs partner the amplitude for longitudinal $W$ scattering grows as a power of $E/M_W$.

Concretely, the longitudinal polarization of a massive vector can be written

$$
\varepsilon_{L,\imath}(p)=\frac{p_{\imath}}{M_W}+\mathcal O\left(\frac{M_W}{E}\right),
$$

so the contraction of a longitudinal polarization with a vertex grows with the energy. In a gauge theory with a Higgs mechanism, the Goldstone equivalence theorem reorganizes these growing terms into amplitudes with external Goldstones, and the Higgs exchange cancels the growth in $W_{+}W_{-}\to W_{+}W_{-}$. In the charged Proca case the Goldstone and Higgs are deleted, so the cancellation is absent. The tree-level amplitude for longitudinal $W_{+}W_{-}\to W_{+}W_{-}$ grows as $E^2/M_W^2$ and violates unitarity at a scale of order $M_W$. Restoring unitarity requires either the Higgs sector or a tower of higher-dimensional operators with a cutoff; the charged Proca case is therefore an effective theory valid only below a cutoff $\Lambda\lesssim M_W$ (up to order-one factors).

The photon remains massless and its two transverse polarisations are the only exactly massless states. The global $\mathrm{U}(1)_{\mathrm{em}}$ charge is conserved; the charged vector current is conserved ordinarily because the mass term is quadratic in $W$ and commutes with the global phase, but the longitudinal amplitude is not protected.

## Quantised Content and Effective-Field-Theory Status

The physical states of the charged Proca case are the photon (two transverse polarisations) and the $W_{\pm}$ (three polarisations each), for a total of $2+6=8$ states. There is no $Z$, no Higgs, no Goldstone, no ghost and no spin-half or colour state. In a covariant gauge fixing of the massless part one would introduce a photon ghost and a gauge-fixing parameter, but the mass term makes the gauge fixing non-standard; in a unitary description one uses the Proca propagator

$$
D_{W,\imath\jmath}(p)=\frac{-i}{p^2-M_W^2+i\varepsilon}
\left(\delta_{\imath\jmath}-\frac{p_{\imath} p_{\jmath}}{M_W^2}\right),
$$

which has the three physical polarisations and no ghost. The photon propagator is the standard massless $i \delta_{\imath\jmath}/p^2$ in Feynman gauge or the transverse form in Landau gauge.

As an effective theory the charged Proca case can be organized by the power counting $E/M_W$; the leading operators are the renormalizable-looking ones displayed above, and the unitarity-violating longitudinal amplitude is the signal that higher-dimensional operators or a Higgs sector are needed. The theory has no renormalisable UV completion within its own field content; the only complete UV completion in this corpus is the bosonic electroweak model with the scalar doublet (or the Standard Model with fermions). The Proca case is nevertheless useful as the limit in which the Higgs mass is taken large and the scalar is integrated out; in that limit the higher-dimensional operators generated by the Higgs exchange reproduce the unitarity restoration at energies below the cutoff, and the cutoff is the Higgs mass scale.

## Checks on the Charged Proca Case

First, the kept fields are $W_{\pm}$ and $A$; the deleted fields are $Z$, the scalar doublet, the Higgs and the Goldstones. Second, the parameters are $e$ and $M_W$; the triple and quartic vertices are fixed by $e$. Third, the $AWW$ vertex is present from minimal coupling and the $AAWW$ vertex is present as the contact term. Fourth, the longitudinal unitarity is violated above $M_W$, and the theory is not a renormalisable gauge theory. Fifth, there are no colour terms and no spin-half fields. Sixth, the physical states are $2+6=8$. These checks confirm that the charged Proca case is a consistent effective description below its cutoff and that its obstruction is precisely the absence of the Goldstone/Higgs sector that the bosonic electroweak model supplies.

## Additional Structural Notes

## Quantisation and the Proca Propagator

In the unitary description of the charged Proca case the propagator of the massive vector is

$$
D_{W,\imath\jmath}(p)=\frac{-i}{p^2-M_W^2+i\varepsilon}
\left(\delta_{\imath\jmath}-\frac{p_{\imath} p_{\jmath}}{M_W^2}\right),
$$

which propagates the three physical polarisations and has no ghost. The photon propagator in Feynman gauge is $D_{AA,\imath\jmath}=-i\delta_{\imath\jmath}/(p^2+i\varepsilon)$; in Landau gauge the numerator is transverse. The $AWW$ vertex is

$$
\Gamma_{\alpha\imath\jmath,AWW}(k,p,q)=i\hat e \left[(p-q)_{\alpha} \delta_{\imath\jmath}+(q-k)_{\imath} (g^{-1})_{\jmath\alpha}+(k-p)_{\jmath} (g^{-1})_{\alpha\imath}\right],
$$

with all momenta incoming and $k+p+q=0$, and the $AAWW$ contact vertex follows from the minimal-coupling quartic term. These vertices are exactly those of the Yang–Mills kinetic term with the $Z$ and scalar deleted. The Ward identity that would relate the longitudinal part of these vertices to the Goldstone amplitude is broken by the mass term; the divergence of the $AWW$ vertex is not zero when contracted with a longitudinal polarization, and the missing Goldstone/Higgs exchange is precisely what would restore the identity. The tree-level longitudinal scattering amplitude therefore grows with energy and the theory is unitary only below the cutoff of order $M_W$, as stated. The physical spectrum contains the photon (two polarisations) and $W_{\pm}$ (three each), total eight states; no ghost, scalar or neutral massive vector is present.

## Standing

The case is the charged-Proca particular case of [The Particular Cases of the Bosonic Electroweak Model](the-particular-cases-of-the-bosonic-electroweak-model-charged-proca-the-higgs-sector-and-the-free-bosonic-layer.html). The parent Proca article is [The Charged Proca Case](the-charged-proca-case-w-coupled-to-a-without-z-and-the-higgs.html). The full bosonic density is [The Complete Lagrangian Density of the Bosonic Electroweak Model](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html).

## Summary

The charged Proca case keeps $W_{\pm}$ coupled to the photon and deletes the $Z$, the scalar doublet and the Higgs. It has two parameters, $e$ and $M_W$, and a Proca mass term that breaks gauge invariance.

The longitudinal vector mode has no Higgs or Goldstone partner, so unitarity fails above $M_W$ and a cutoff is required. The case has no spin-half or colour content and is not a complete quantum theory.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $W_{\pm,\imath}$ | Charged massive vector |
| $A_{\imath}$ | Photon |
| $e$ | Electromagnetic coupling |
| $M_W$ | Vector mass |
| $F_{\imath\jmath}$ | Photon field strength |

## Further Reading

- [The Particular Cases of the Bosonic Electroweak Model](the-particular-cases-of-the-bosonic-electroweak-model-charged-proca-the-higgs-sector-and-the-free-bosonic-layer.html). The three cases together.
- [The Charged Proca Case](the-charged-proca-case-w-coupled-to-a-without-z-and-the-higgs.html). The parent statement.
- [The Free Bosonic Layer](the-free-bosonic-layer-maxwell-proca-and-klein-gordon.html). The free limit of this case.
