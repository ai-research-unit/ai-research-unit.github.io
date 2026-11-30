# __The Lagrangian and the Electromagnetic Field (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-electromagnetic-field.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Maxwell field is the extremum of one term, $S[\tilde A_\Phi]=\int\mathrm{d}^{4}r\,\frac{\epsilon}{2}\operatorname{Re}\operatorname{Sc}(\tilde F\tilde F)$, in which the potential enters only through the field strength $\tilde F=c\operatorname{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ — so the variation recovers $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$, Gauss's law appears as the scalar part of that equation, the longitudinal part of the potential is not a degree of freedom, and the free field's own symmetry gives a stress and no charge.

**Symbols:** $\mathbb{B}_\Phi$ the anti-Hermitian material sector; $\tilde A_\Phi$ the potential; $\tilde F=i\vec E-c\vec B$ the field strength, with $\vec E$ the electric and $\vec B$ the magnetic field, $c=1/\sqrt{\epsilon\mu}$ the speed of light in the medium, $\epsilon$ the permittivity, $\mu$ the permeability; $\tilde\nabla_\Phi$ the material gradient, $\natural$ quaternion conjugation, $\operatorname{Sc}$ scalar part, $\operatorname{Vect}$ vector part; $\tilde J_\Phi=ic\rho\,e_t+\vec J$ the source with charge density $\rho$ and current $\vec J$; $Z$ the normalisation constant; $\Lambda$ a real scalar gauge function; $\vec D=\epsilon\vec E$ the displacement; $T_{\imath\jmath}$ the stress tensor, $\vec S=\vec E\times\vec H$ the Poynting vector; $W$ the energy density.

## The Load-Bearing Ideas

### 1. One term, and the potential appears only through the field strength

The action is $S=\int\mathrm{d}^{4}r\,\frac{\epsilon}{2}\operatorname{Re}\operatorname{Sc}(\tilde F\tilde F)$, with $\tilde F=i\vec E-c\vec B$ and the quaternion rule $\vec u\vec u=-|\vec u|^{2}$, so $\operatorname{Sc}(\tilde F\tilde F)=-\vec E^{2}-c^{2}\vec B^{2}=-2W/\epsilon$ and $\frac{\epsilon}{2}\operatorname{Re}\operatorname{Sc}(\tilde F\tilde F)=-\frac{\epsilon}{2}(\vec E^{2}+c^{2}\vec B^{2})=-\frac12(\epsilon\vec E^{2}+\vec B^{2}/\mu)$ — the standard Lagrangian up to one overall sign, which is the corpus's and is fixed elsewhere by requiring that the same field term, with a mass term added, give the Proca equation. Three one-line properties:

| property | why |
| --- | --- |
| real | $\tilde F$ is a pure vector and $\operatorname{Sc}(\tilde F\tilde F)$ is a symmetric bilinear of one element, where the central $i$ enter in pairs |
| gauge-invariant | the shift $\tilde A_\Phi\mapsto\tilde A_\Phi+\tilde\nabla_\Phi\Lambda$ leaves $\tilde F$ unchanged, because $\operatorname{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\Lambda)=0$ |
| massless | a term $\frac12m^{2}\operatorname{Re}\operatorname{Sc}(\tilde A_\Phi\tilde A_\Phi)$ would break that invariance, and its absence is the whole difference from the Proca theory |

### 2. The variation recovers the equation rather than assuming it

The variation of the field strength is $\delta\tilde F=c\operatorname{Vect}((\tilde\nabla_\Phi)^{\natural}\delta\tilde A_\Phi)$, and the projection can be dropped inside the pairing because $\tilde F$ is a pure vector and the scalar part of a vector times a scalar vanishes; one integration by parts then gives $\delta S=-\frac1Z\int\mathrm{d}^{4}r\operatorname{Re}\operatorname{Sc}(\tilde\nabla_\Phi\tilde F\,\delta\tilde A_\Phi)$ plus a surface term killed by holding the potential fixed on the boundary. Stationarity for every $\delta\tilde A_\Phi$ forces $\tilde\nabla_\Phi\tilde F=0$, the homogeneous equation, and adding a matter action whose variation is $-Z\tilde J_\Phi$ gives the inhomogeneous one — so $Z$ is not this article's choice. What the variation does not produce is any condition on $\tilde A_\Phi$ alone, because the action depends on the potential only through an invariant combination: the longitudinal part is invisible to it.

### 3. Constraint and orbit are different objects

The scalar part of the field equation is Gauss's law: $\operatorname{Sc}(\tilde\nabla_\Phi\tilde F)=\vec\nabla_\Phi\cdot\vec D$ with $\vec D=\epsilon\vec E$, up to the factor $i$ the time slot carries, so $\vec\nabla_\Phi\cdot\vec D=0$ — a condition on the initial data at every time and not a redundancy. The action is separately invariant under $\tilde A_\Phi\mapsto\tilde A_\Phi+\tilde\nabla_\Phi\Lambda$ for any real scalar $\Lambda$, so two potentials in one orbit are one field configuration — that is the redundancy, and it is the structure the article examines, because it is exact and it makes the count come out right. The count: four real components, one relation from the constraint, one direction in the kernel of the map from potential to field strength, two remaining — the two transverse polarisations. The hand check: for $\tilde A_\Phi=\tilde\nabla_\Phi\Lambda$ alone, $(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi=\Box_\Phi\Lambda$ is central, so its vector part vanishes and $\tilde F=0$; a pure-gradient potential is not a zero-energy configuration but the same configuration as no potential at all. What the claim forbids is an action with a term in $\tilde A_\Phi$ alone: it would see the longitudinal part and break the invariance, which is exactly why the Proca mass term is a different theory.

### 4. The free field has a stress and no charge

Translation invariance gives the energy–momentum tensor, with $T_{00}=\frac12(\epsilon\vec E^{2}+\vec B^{2}/\mu)>0$ and the Poynting vector $\vec S=\vec E\times\vec H$ as the mixed components; the sign is the one that makes the energy bounded below, and it is a statement about the stress and not about the charge. There is no charge because a central phase rotation $\tilde A_\Phi\mapsto e^{i\theta}\tilde A_\Phi$ is not a symmetry: the potential is real on the material sector and multiplying by $i$ moves it out of $\mathbb{B}_\Phi$. The charge and its sign come from the source: once a charged matter action is added, the total action is invariant under the local phase only if the connection shifts, and the current is what the connection multiplies. The stress's conservation, $\partial_\imath T_{\imath\jmath}=0$ on solutions, is the divergence of the field equation contracted with $\tilde F$, the standard identity and not an extra assumption.

### 5. What the principle adds, relabels, and does not reach

It adds two structural things: it exhibits the field strength as the only thing the action sees, so the orbit is a property of the action rather than of a chosen equation, and it places the constraint and the orbit side by side with the count that follows from them. It relabels the Maxwell equations themselves: no new solution, no new prediction and no new constant, since $Z$ is the parent's and the sign of the field term is fixed by the Proca companion. It does not reach the quantised theory: nothing here creates a photon, counts modes in a Fock space, or sums histories.

## Five-Sentence Summary

1. The electromagnetic action is a single gauge-invariant, massless term in the field strength, equal to the standard Lagrangian up to one overall sign.
2. Its variation, with one integration by parts, recovers the homogeneous Maxwell equation and, with a matter action added, the inhomogeneous one.
3. Gauss's law is the scalar part of the equation — a constraint on initial data — while the gauge orbit is the redundancy, and together they leave two transverse polarisations.
4. The free field gives a positive energy density and a Poynting flux but no charge, because a central phase rotation leaves the material sector, so charge comes from the source and its connection.
5. The principle adds the recognition that the action sees only the field strength and relabels Maxwell's equations, and it does not quantise anything.

## One-Sentence Version

The Maxwell field is the extremum of one gauge-invariant term in the field strength alone, from which the field equation, Gauss's law as a constraint, the two-polarisation count and a positive stress without a charge all follow, and nothing else is added.

## What This Simplification Omits

- The conventions section, the index-level manipulations of the variation, the derivation of the stress's conservation identity, and the notation table.

Kept: the claim; the symbol list; the one-term action with its evaluated value and overall sign provenance; the three-property table; the variation with the dropped projection, the boundary term and the role of $Z$; the constraint-versus-orbit distinction with the Gauss law identity, the four-minus-two count and the pure-gradient hand check; the stress with $T_{00}$ and Poynting, the no-charge argument and the source of the charge; and the adds/relabels/does-not-reach division.
