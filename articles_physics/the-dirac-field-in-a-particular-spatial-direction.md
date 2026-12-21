# __The Dirac Field in a Particular Spatial Direction: The Oriented Orthonormal Basis and the Peirce Basis__

----> <a href="../articles_physics_simplified/the-dirac-field-in-a-particular-spatial-direction_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**Claim.** The Dirac equation in the biquaternion algebra is one element acting on one element by left multiplication, and it is written before any frame is chosen. What a particular spatial direction adds is not the equation: it is a way of reading the equation, first in the four Hermitian coordinates of the direction, and then in the four elements that the direction and one orientation bit fix. This article states the equation basis-free, then states what the declared direction adds, and keeps the two apart.

**Why one article for the two readings.** The two readings are not independent displays, and the second is built **from** the first. A reader who meets them in separate sections is invited to think they cost two choices. They cost one direction and one orientation bit, and they are the same datum read twice.

**The boundary.** The equation above the banner names no frame, no projector and no nilpotent. The banner introduces them, and nothing above it depends on them. No gamma matrix is printed anywhere in this article; the gamma display is retired, and its record is *Audit Peirce: Retiring the Peirce Basis, the Ideals, the Spinors, the Gamma Matrices and the 2+2 from the Physics and Internal Articles*. What replaces it are two elements of the algebra, printed in the banner, and not an array of operators.

**The algebra aspect.** The axis, the completion, the four Hermitian units, the four elements they fix and their table are stated for their own sake in *The Particular Spatial Direction: From One Axis to the Oriented Orthonormal Basis and the Peirce Basis*. This article cites it and does not repeat its proofs.

## The Equation in the Algebra

**The operator.** The gradient $\tilde\nabla_\Phi$ is the Dirac operator of the algebra: first order, left-multiplying, with quaternion conjugate $(\tilde\nabla_\Phi)^{\natural}$ and scalar square $\Box_\Phi=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi$. It is the object of *Operator and Calculus Conventions*, and it names no frame.

**The equation.** The field is one element $\tilde\Xi\in\mathbb{B}$. The free equation is the chiral pair

$$
\tilde\nabla_\Phi\tilde\Xi_{R}=2\pi\nu_m\,\tilde\Xi_{L},\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L}=2\pi\nu_m\,\tilde\Xi_{R},
$$

with $\nu_m=m$ the reciprocal of the Compton wavelength. Each line applies the gradient to one part and equates it to a multiple of the other; the mass coefficient is the only thing on the right, and it is central. No matrix, no column and no array enters either line.

**The second-order consequence.** Applying the conjugate to the first line and substituting the second,

$$
(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\,\tilde\Xi_{R}=\Box_\Phi\tilde\Xi_{R}=4\pi^{2}\nu_m^{2}\tilde\Xi_{R},
$$

and the same for $\tilde\Xi_{L}$: each part obeys the Klein–Gordon equation with the same mass, and no matrix square is taken anywhere.

**The two values, and the one direction they cost.** The parts $\tilde\Xi_{L}$ and $\tilde\Xi_{R}$ are read by a rule and not by a space: at one declared real unit pure element $\vec u$, a part is the eigenspace of the right multiplier,

$$
-iR_{\vec u}\,\tilde X=+\tilde X\ \text{(one value)},\qquad
-iR_{\vec u}\,\tilde X=-\tilde X\ \text{(the other)},
$$

which is the test of *The Value Is a Rule*. **This is the only direction the equation itself needs**, and it is declared for the reading and selected by nothing in the algebra. It is not yet the particular spatial direction of the banner: it is the minimum a value costs, and the banner spends one more bit on the completion.

**The mass term.** The mass is the entry that couples the two values: in the pair above, the coefficient $2\pi\nu_m$ carries one value into the other and back. Written as one equation it is $\tilde\nabla_\Phi\tilde\Xi=\nu_m\,(\text{the other value of }\tilde\Xi)$ up to the $2\pi$, and the coupling is what makes the two lines one equation rather than two.

**Nothing above is a display.** No element of the display vocabulary occurs in this section, and no five-operator array. Every result of the article is settled here, and the residual of any display below is the residual of these three identities.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The section prints the equation of §*The Equation in the Algebra* twice: once in four coordinates, once in the two projectors and two nilpotents that the direction fixes. It states no new physics. **This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

### The Oriented Orthonormal Basis

**The datum.** A particular spatial direction is one declared real unit pure element $\vec u_{\mathrm r}$, completed by an ordered orthonormal pair $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ with $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. The axis is the direction; the ordered pair is one orientation bit, and reversing it is the only discrete freedom.

**The four units.** In these coordinates the frame is $e_t,\,i\vec u_{\mathrm r},\,i\vec u_{\mathrm r1},\,i\vec u_{\mathrm r2}$. The four are Hermitian, mutually orthogonal, and simultaneously a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; the construction, and the proof that any oriented orthonormal basis does the same work, is *The Dirac Equation in an Oriented Orthonormal Basis*.

**The equation in coordinates.** Every element becomes a complex four-column $\tilde\Xi\mapsto(\xi_t,\xi_1,\xi_2,\xi_3)$, and the gradient becomes a $4\times4$ operator array. The free pair of §*The Equation in the Algebra* is then the operator array with the mass as the off-diagonal entry coupling the two values, and the plane waves it admits carry the dispersion relation

$$
E^{2}=p^{2}+\nu_m^{2},
$$

the algebra's own mass shell read in the four coordinates. The array is a way of printing the equation; the equation is the one stated above, and a different oriented basis prints the same equation with a different array.

**What the coordinates add and what they do not.** They add the dispersion relation, the explicit four-column of a solution, and the rotation law of the column under a change of frame. They add nothing to the field, to the operator or to the mass. **A result that changes when the completion is rotated is a statement about coordinates and not about the field.**

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.** The projectors, the ideals and the nilpotents are printed here because the physics of a declared direction is stated in them, and because they, and not the gammas, are the objects that create and annihilate.

**The two projectors, from the axis alone.**

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(e_t+ i\vec u_{\mathrm r}\bigr),\qquad
\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\qquad
\tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--},\qquad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t .
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(e_t- i\vec u_{\mathrm r}\bigr),\qquad
\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\qquad
\tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--},\qquad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t .
$$

The two values of §*The Equation in the Algebra* are the images of $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ under right multiplication: $\tilde X\tilde\Pi_{\mathrm{id},++}$ is one value and $\tilde X\tilde\Pi_{\mathrm{id},--}$ the other. The projectors cost the axis and not the orientation bit.

**The two nilpotents, from the completion.**

$$
\vec\Pi_{\mathrm{nil},+-}=\tfrac12\bigl(\vec u_{\mathrm r1}+i\vec u_{\mathrm r2}\bigr),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12\bigl(-\vec u_{\mathrm r1}+i\vec u_{\mathrm r2}\bigr),
$$

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

$$
\vec\Pi_{\mathrm{nil},+-}^{2}=\vec\Pi_{\mathrm{nil},-+}^{2}=0,\qquad
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},\qquad
\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t .
$$

These are the four entries of *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*, §*The Basis at an Axis*, and the anticommutator is their sum, $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$; no display is reprinted and none is checked on a matrix.

**The ideals, the $2+2$ and the two spaces.** Right multiplication by the projectors cuts the two minimal left ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ of real dimension $4$, and $\mathbb{B}=S_+\oplus S_-$ is the split the corpus calls the $2+2$: the two values are the two summands. The plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space of one value, and the whole algebra as a pair of ideals is the bispinor space. The $2+2$ is a reading of the declared axis in the complex coordinates, not a new structure: the invariant four-corner decomposition, and the diagonal-against-transverse grouping of the corners, are what the axis fixes.

**Creation and annihilation.** On the two-dimensional ideal $S_+=\mathbb{C}\{\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+}\}$ the pair is the raising and lowering operators of a single mode,

$$
\vec\Pi_{\mathrm{nil},-+}\,v_0=v_1,\qquad
\vec\Pi_{\mathrm{nil},+-}\,v_1=v_0,\qquad
\vec\Pi_{\mathrm{nil},+-}\,v_0=\vec\Pi_{\mathrm{nil},-+}\,v_1=0,
$$

with $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}$ the projector onto the filled state and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}$ the projector onto the empty one. The cap at one particle is the nilpotence: no state is doubly filled, and no relabelling extends the ladder inside $\mathbb{B}$. The algebra of the module, with its verification, is §*The Consequences* of *The Particular Spatial Direction*; the physics of the occupied mode is *The Vacuum and the Nilpotent Ladder* and *Fock Space and Creation/Annihilation Operators in Biquaternionic Form*.

**What this subsection does not print.** No gamma matrix, no Clifford algebra element and no array of operators. The nilpotents are elements of $\mathbb{B}$, the ladder is their product, and the reading needs no second display.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## What the Direction Does Not Change

**The equation is the same equation.** The residual of the Klein–Gordon identity, the mass shell and the two values are settled in §*The Equation in the Algebra*, before a direction is declared. The banner prints them; it does not derive them, and a discrepancy between the banner and the algebra is an error in the banner.

**The mass is not supplied by the direction.** The direction fixes the two values and the projectors that cut them; the coefficient $2\pi\nu_m$ that couples the two values is a property of the field and not of the direction. A change of direction changes the basis in which the coupling is written, not the coupling.

**The isotropy statement stands.** Physical space has no particular spatial direction, and that is a statement about the laws. This article is one place where a direction supplied by the problem is named once, in a conditional section, so that the reading is explicit. The two statements are compatible because the section is conditional.

## Summary

The Dirac equation in $\mathbb{B}$ is the chiral pair $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$, with the field an element of the algebra, the operator a left multiplier, and the mass the coefficient that couples the two values. A particular spatial direction is one declared axis plus one orientation bit. At the axis the four Hermitian units give the coordinates and the dispersion relation $E^{2}=p^{2}+\nu_m^{2}$; at the axis and the completion the two projectors and two nilpotents give the ideals, the $2+2$, the spinor and bispinor spaces, and the creation/annihilation pair, with the five identities at residual $0$. No gamma matrix is printed, and nothing above the conditional section depends on the direction.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde\Xi$ | The Dirac field, an element of $\mathbb{B}$ |
| $\tilde\nabla_\Phi$ | The gradient, the Dirac operator, left-multiplying |
| $\nu_m=m$ | The mass wave number, the reciprocal of the Compton wavelength |
| $\vec u$ | The axis that fixes the two values, declared once |
| $\vec u_{\mathrm r}$ | The particular spatial direction of the conditional section |
| $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ | The ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$ |
| $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ | The two projectors of the axis |
| $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ | The two nilpotents: annihilation and creation |

## Further Reading

- [The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences](../articles_maths/the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html), for the algebra of the chain, the two-state module and the cap at two.
- [The Free Dirac Equation in Biquaternionic Form](the-free-dirac-equation-in-biquaternionic-form.html), the pilot article, for the equation derived in detail.
- *The Dirac Equation in an Oriented Orthonormal Basis* (internal), for the basis and its invariance.
- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for the occupied mode.
- [Fock Space and Creation/Annihilation Operators in Biquaternionic Form](fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html), for the mode algebra.
- [The Particular Null Direction: One Declared Axis, Its Idempotent and the Light Ray It Names](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html), for the two future rays the projectors name, which is the null reading of the declared direction used here.
