# __The Free Dirac Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-free-dirac-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the biquaternion algebra the Dirac equation needs no matrices: the field is one element $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$ of $\mathbb{B}$, the operator is the element $\tilde\nabla_\Phi$ multiplying it on the left, and the mass is the single central coefficient tying the two parts together in the chiral pair $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$, $\vec e_{\imath}^2=-e_t$, $i$ central; where a boost appears its parameter is the rapidity $\theta_{\mathrm{rap}}$, $\beta=\tanh\theta_{\mathrm{rap}}$, $\gamma=\cosh\theta_{\mathrm{rap}}$, $\sinh\theta_{\mathrm{rap}}=\sinh\theta_{\mathrm{rap}}$; $\tilde\nabla_\Phi$ the gradient (the Dirac operator), first order and left-multiplying; $\natural$ quaternion conjugation; $\nu_m=m$ the mass wave number, the reciprocal of the Compton wavelength; $\Box_\Phi$ the scalar d'Alembertian; $\vec e_z$ the frame's declared third direction; $L,R$ the two values (letters) a test returns; $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ the frame idempotents; $\flat=-{}^{*}$ the anti-Hermitian conjugation; $\vec v$ a unit vector perpendicular to the declared axis.

## The Load-Bearing Ideas

### 1. The equation is a pair, and each part obeys Klein–Gordon

The pair is $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$ and $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$. The gradient carries the unit of an inverse length, so the coefficient must too: $\nu_m$ carries the inverse length while $m$ alone carries a mass, and $1/(2\pi\nu_m)$ is the Compton wavelength $\frac{1}{m}$.

The pair relates the two letters to each other: each line applies the gradient to one component and equates the result to a multiple of the other, so the mass is what couples them, and the two lines are one exchange written twice. At $\nu_m=0$ the pair decouples into two one-sided equations, $\tilde\nabla_\Phi\tilde\Xi_R=0$ and $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=0$, and a field of a single value obeys one of them.

Applying the conjugate to the first member and substituting the second gives $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\tilde\Xi_R=\Box_\Phi\tilde\Xi_R=\tilde\Xi_R4\pi^2\nu_m^2$, that is $(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi_R=0$, and likewise for $\tilde\Xi_L$: each part obeys the Klein–Gordon equation, with no matrix square and no second metric.

### 2. The value is a rule, not a space

The value of an element is fixed by one multiplication: $\tilde X\vec e_z=-i\tilde X$ means $\tilde X$ carries the value $L$, and $\tilde X\vec e_z=+i\tilde X$ means it carries $R$. Three rules follow: a product takes the value of its right factor, left multiplication keeps the value, and the equation uses nothing else — the gradient multiplies on the left, a central scalar is a left multiplier, and no term of the pair moves a value across.

What the reading does not use: no column, no basis, no frame beyond the declared one, no ideal, no idempotent, no projector and no state space. The letters $L$ and $R$ are not defined by choosing an idempotent; the side is a membership, and multiplication defines the two maps $L(a)(\tilde X)=a\tilde X$ and $R(b)(\tilde X)=\tilde Xb$ with nothing chosen.

### 3. Chirality is a side, and value coincides with helicity only in one frame

A right multiplier supplies the other side, and the basis operator $-iR_{\vec e_z}$ is one such operator; it is an example of the right slot and not the definition of a value. At $m=0$ each part carries one helicity in the frame whose third direction is the momentum's, and the coincidence is derived: on the light cone with $\vec\nu_\Phi\parallel\vec e_z$ and $\nu_t^{\prime}>0$, $\tilde\Upsilon_\Phi=i\nu_t^{\prime}e_t+\nu_t^{\prime}\vec e_z=2i\nu_t^{\prime}\tilde\Pi_{\mathrm{id},--}$ with $\tilde\Pi_{\mathrm{id},--}=\frac12(e_t-i\vec e_z)$, so the wave equation is $\tilde\Pi_{\mathrm{id},--}\tilde\Xi_R=0$, whose annihilator is the right ideal $\tilde\Pi_{\mathrm{id},++}\mathbb{B}$.

The two vocabularies are opposite in this frame, and that is the point: the two parts are exactly the two eigenspaces of the value test, and the letter of the pair is the other value. What the coincidence does not say: a superposition carries modes of different momenta, so no single $\vec e_z$ is aligned with all of them, and the two parts of a general massless field have no definite value — the identification is a statement about one plane wave in one frame.

A limit stated once: left multiplication cannot tell the two components apart, because a left multiplier keeps every value.

### 4. The objects the equation does not need

The objects the equation does not need (the article collects them in its residual block, a reading in the older coordinates that no result above depends on): a column of four numbers (the field is the element itself, and a column is the element read in a basis and multiplied from outside), four anticommuting arrays (the anticommutation is a product of the algebra's units), a separate state space (the algebra acts on itself by left multiplication), a Peirce decomposition (the value is a letter returned by a test), a chiral projector (the test returns the value, and a projector is derived from the basis operator when wanted), a Clifford algebra (the sign is the side on which an operator multiplies), and a second-order equation (it follows from the gradient being an element).

### 5. The mass is not the algebra's real structure

The algebra carries, besides $\natural$ and ${}^{*}$, the antilinear involution $\tilde\Xi^{\flat}=-\tilde\Xi^{*}=-\overline{\tilde\Xi^{\natural}}$, order-reversing with a twist $(\tilde Q_2\tilde Q_1)^{\flat}=-\tilde Q_1^{\flat}\tilde Q_2^{\flat}$, acting by a sign on the two Hermitian sectors: $\tilde\Xi^{\flat}=+\tilde\Xi$ on $\mathbb{B}_\Phi$ and $-\tilde\Xi$ on $\mathbb{B}_\Psi$, so its fixed space is the anti-Hermitian sector $\mathbb{B}_\Phi$.

That $\flat$ is the algebra's real structure, and its shape is that of a charge-conjugation (Majorana) pairing: it relates the field to its own conjugate. It is not the mass term: a coupling built on $\flat$ pairs $\tilde\Xi$ with $\tilde\Xi^{\flat}$ rather than relating the two parts, and the pair's mass is linear and central.

The two-sided display, $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_Li\vec v$ and $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_Ri\vec v$ with $\vec v$ a unit real vector perpendicular to the declared axis, lands each line inside one value on both sides, the mass carrying the exchange, and the square is unchanged because $(i\vec v)^2=+1$.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is the frame's third direction $\vec e_z$, written $\vec u_{\mathrm r}$ when the direction is the subject, with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$.

### The Oriented Orthonormal Basis

The four units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are Hermitian, mutually orthogonal, a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector. In them the equation is a $4\times4$ operator array with the mass as the off-diagonal entry and the dispersion relation $E^{2}=p^{2}+\nu_m^{2}$. The array prints the equation and changes nothing.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Five-Sentence Summary

1. The Dirac equation is the chiral pair on one element of $\mathbb{B}$, with a left-multiplying gradient and a central mass coefficient $\nu_m=m$ that couples the two parts.
2. Each part obeys the Klein–Gordon equation because the gradient's product with its conjugate is the scalar d'Alembertian, with no matrix square.
3. The letters $L$ and $R$ are values returned by the test $\tilde X\vec e_z=\pm i\tilde X$, with products taking the value of the right factor and left multiplication keeping it.
4. The one-sided pair is the definition, and the two-sided form with the direction $i\vec v$ in its mass term is a rewriting of the same pair, not a second equation.
5. The algebra's real structure $\flat$ has the shape of a Majorana pairing but is not the mass, and the equation needs no column, no anticommuting arrays, no state space, no projector and no Clifford algebra.

## One-Sentence Version

The biquaternionic Dirac equation is a chiral pair on one element of the algebra, with a left-multiplying gradient, a central mass coefficient $\nu_m=m$ and values read by a test rather than by idempotents, so no matrices, columns, projectors or Clifford algebra are needed and the algebra's real structure $\flat$ is not the mass.

## What This Simplification Omits

- The relativistic kinematics section, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the chiral pair in full; the unit argument for $\nu_m$ with the Compton wavelength; the massless decoupling; the Klein–Gordon derivation with $4\pi^2\nu_m^2$; the value rule and its three rules; the list of objects the reading does not use; the non-idempotent definition of the letters with $L(a)$ and $R(b)$; the chirality-as-side remark and $-iR_{\vec e_z}$; the helicity derivation with the idempotent and the right ideal; the superposition qualification; the left-multiplication limit; the seven unnecessary objects; the full $\flat$ definition with its twist and sector signs; the not-the-mass statement; and the two-sided display with $(i\vec v)^2=+1$.
