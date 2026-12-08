# __The Daviau Map and the Space Clifford Formulation of the Dirac Equation (simplified)__

----> <a href="the-daviau-map-and-the-space-clifford-formulation-of-the-dirac-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Daviau's space Clifford formulation is one equation for a general element $\tilde\Xi$ of $\mathbb B$, $\mathfrak D\tilde\Xi(-\vec e_x)=2\pi\nu_m\overline{\tilde\Xi}+q\tilde A_\Phi\tilde\Xi$, and its translation into the corpus is exact and forced: the source's three space vectors are the Hermitian units $i\vec e_x,i\vec e_y,i\vec e_z$, its pseudoscalar is the central $i$, its eight real functions are the eight real coordinates of $\tilde\Xi$, and its star is the corpus's complex conjugation — a third packaging of the Dirac equation, equivalent to the spacetime-algebra form and carrying no new physics.

**Symbols:** $\mathbb B$ the biquaternion algebra with $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_\imath^{2}=-e_t$, $i$ central with $i^{2}=-1$; $\tilde\Xi$ a general element; $\mathfrak D=e_t\frac{\partial}{\partial R_t}+i\vec e_y\frac{\partial}{\partial R_x}+i\vec e_z\frac{\partial}{\partial R_y}+i\vec e_x\frac{\partial}{\partial R_z}$ the cyclically permuted gradient, $\tilde A_\Phi=A_te_t+A_xi\vec e_y+A_yi\vec e_z+A_zi\vec e_x$ the potential, $q$ the coupling; $\nu_m=m$ the mass wave number, $m$ the mass, $h$ the action quantum; $\overline{\cdot}$ the complex conjugation, ${}^{*}$ the Hermitian conjugation; $a,b,c_{\mathrm{D}},d,e,f,g,h$ the eight real functions with $u=a+ih$, $v=f+ib$, $w=c_{\mathrm{D}}+ig$, $t=d+ie$ and $\xi_1=u+w$, $\xi_3=t-v$, $\xi_2=t+v$, $\xi_4=u-w$; $R_t,R_x,R_y,R_z$ the coordinates, $r_t^{\prime}$ the material time with $Q_t=iq_t^{\prime}$ on the material sector; $\mathcal N$ Kravchenko's operator, $D_3=\sum_\imath\vec e_\imath\frac{\partial}{\partial R_\imath}$.

## The Load-Bearing Ideas

### 1. The three space vectors, the pseudoscalar and the dictionary

The source's three vectors satisfy $(i\vec e_j)(i\vec e_\imath)+(i\vec e_\imath)(i\vec e_j)=2\delta_{j\imath}e_t$: each Hermitian unit squares to $+e_t$, since $(i\vec e_\imath)^{2}=i^{2}\vec e_\imath^{2}=(-1)(-e_t)=e_t$, and two distinct ones anticommute. Their product is the central imaginary, $(i\vec e_x)(i\vec e_y)(i\vec e_z)=i^{3}\vec e_x\vec e_y\vec e_z=i^{3}(-e_t)=(-i)(-e_t)=i$, central with square $-e_t$, so the source's pseudoscalar is the corpus's $i$. The eight units $e_t$, $i\vec e_x,i\vec e_y,i\vec e_z$, $\vec e_x,\vec e_y,\vec e_z$, $i$ are a real basis of $\mathbb B$ — the first four square to $+e_t$, the last four to $-e_t$ — and the dictionary is:

| the formulation | the corpus's element | square |
| --- | --- | --- |
| the identity | $e_t$ | $+e_t$ |
| the three space vectors | $i\vec e_x$, $i\vec e_y$, $i\vec e_z$ | $+e_t$ |
| the three products of two space vectors | $-\vec e_x$, $-\vec e_y$, $-\vec e_z$ | $-e_t$ |
| the pseudoscalar | $i$ | $-e_t$ |

The products of two are minus a quaternion unit, $(i\vec e_x)(i\vec e_y)=-\vec e_z$, $(i\vec e_y)(i\vec e_z)=-\vec e_x$, $(i\vec e_z)(i\vec e_x)=-\vec e_y$, each also $i$ times a space vector, $i(i\vec e_\imath)=-\vec e_\imath$; the dictionary is a reading that carries one algebra into two spellings and compares no two algebras.

### 2. The Daviau map, exact and without free choice

The source's field has four complex combinations $u=a+ih$, $v=f+ib$, $w=c_{\mathrm{D}}+ig$, $t=d+ie$ and four array entries $\xi_1=u+w$, $\xi_3=t-v$, $\xi_2=t+v$, $\xi_4=u-w$; read through the corpus's matrix model they give $\tilde\Xi=ae_t+di\vec e_x+bi\vec e_y+ci\vec e_z-e\vec e_x+f\vec e_y-g\vec e_z+hi$, with the coefficients $(a,d,b,c_{\mathrm{D}},-e,f,-g,h)$ on the units $(e_t,i\vec e_x,i\vec e_y,i\vec e_z,\vec e_x,\vec e_y,\vec e_z,i)$. The map is a reading, not a change of object: the eight real functions are the same eight in both spellings, the coefficients range freely over all of $\mathbb B$, and the assignment of unit to coefficient carries no free choice.

### 3. The star is the complex conjugation, not the Hermitian conjugation

The star of the source, written here $\overline{\cdot}$, is real-linear, involutive and multiplicative, and it reverses the phase.

| unit | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ | $i$ | $i\vec e_x$ | $i\vec e_y$ | $i\vec e_z$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| the star | $+1$ | $+1$ | $+1$ | $+1$ | $-1$ | $-1$ | $-1$ | $-1$ |

A real-linear map is determined by its values on a real basis, and these are exactly the values of the corpus's complex conjugation, which fixes each $e_\imath$ and negates each $ie_\imath$; it is not the Hermitian conjugation ${}^{*}$, which negates the three vector units and fixes their $i$-multiples, the two doing the opposite on those six units. The star is outer — it sends the central $i$ to $-i$, and an inner automorphism fixes the centre, the complex line of $e_t$ — and no multiplication by a fixed element implements it, because left or right multiplication is complex-linear and sends $i\tilde\Xi$ to $i$ times the image.

### 4. The equation and its three places

Daviau's equation is $\mathfrak D\tilde\Xi(-\vec e_x)=2\pi\nu_m\overline{\tilde\Xi}+q\tilde A_\Phi\tilde\Xi$: the gradient multiplies on the left, the fixed bivector $-\vec e_x$ on the right — the same value for every element — and the mass term is the complex conjugation of the field, conjugate-linear and central in its action. It is a Dirac equation: the field carries the eight real functions, the mass term is linear in the field, real and central, and the right factor is the pseudoscalar times the first space vector, $i(i\vec e_x)=-\vec e_x$, even in both parities of the dictionary. It is two-sided but not the corpus's two-sided equation: Kravchenko's is $\mathcal NF=(i\frac{\partial}{\partial r_t^{\prime}}+D_3)F-2\pi\nu_mi\overline{F}\vec e_z=0$, whose right factor is the fixed direction $\vec e_z$ and whose mass is a conjugation followed by a right factor, whereas Daviau's right factor is a bivector and his mass is the bare conjugation; and it is not the one-sided chiral pair either, since chirality there is the split into the two values, which a single general element carries both of.

### 5. Equivalence with the spacetime-algebra formulation, and the right action

Fauser's comparison equation $\frac{\partial}{\partial R_t}\tilde\Xi(i\vec e_z)+\sum_\imath\vec e_\imath\frac{\partial}{\partial R_\imath}\tilde\Xi(i\vec e_z)=-2\pi\nu_m\overline{\tilde\Xi}+q(A_t+\sum_\imath A_\imath\vec e_\imath)\tilde\Xi$ has the same shape, and the relabelling $z(\vec e_x)=\vec e_z$, $z(\vec e_z)=\vec e_y$, $z(\vec e_y)=\vec e_x$ with $z(e_t)=e_t$ and $z(i)=i$ extends to an automorphism of $\mathbb B$ permuting the three vector units cyclically and carrying one equation into the other; the time derivative carrying no space vector in either formulation is what puts them in the same shape. So the space formulation is not a different theory but the same theory in the smaller algebra, and the equivalence is nontrivial precisely because the transcribing map is the star: were the star the identity, the two equations would be the same by inspection. The equation multiplies on the left through the gradient and the coupling and on the right through the fixed bivector at the same time, and the two multiplications commute; the left-versus-right question is therefore not, at the algebraic level, a choice. Not claimed: no empirical contact is asserted, the formulation being an equivalent rewriting. Open: whether the right multiplication by $-\vec e_x$ composed with the conjugation agrees with the pair's chirality; which of Parra's four inequivalent real forms this one is; and how the star relates to the corpus's other antilinear structure $\flat=-{}^{*}$.

## Five-Sentence Summary

1. The source's three space vectors are the Hermitian units $i\vec e_\imath$, their product is the central $i$, and the eight units form a real basis of $\mathbb B$ with a four-row dictionary.
2. The eight real functions of the source's field are exactly the eight real coordinates of a general element $\tilde\Xi$, with $(a,d,b,c_{\mathrm{D}},-e,f,-g,h)$ on $(e_t,i\vec e_x,i\vec e_y,i\vec e_z,\vec e_x,\vec e_y,\vec e_z,i)$, and no free choice.
3. The star is the corpus's complex conjugation — fixing $e_t$ and the $\vec e_\imath$, negating $i$ and the $i\vec e_\imath$ — not the Hermitian conjugation, and no multiplication implements it.
4. The equation $\mathfrak D\tilde\Xi(-\vec e_x)=2\pi\nu_m\overline{\tilde\Xi}+q\tilde A_\Phi\tilde\Xi$ is two-sided with a fixed right bivector and a conjugate-linear mass, distinct from both the chiral pair and Kravchenko's equation.
5. A cyclic relabelling of the three vector units makes it equivalent to Fauser's spacetime-algebra form, so it is the same theory in the smaller algebra, with no new physics.

## One-Sentence Version

Daviau's space Clifford equation becomes, in biquaternions, $\mathfrak D\tilde\Xi(-\vec e_x)=2\pi\nu_m\overline{\tilde\Xi}+q\tilde A_\Phi\tilde\Xi$ — the source's space vectors being the Hermitian units $i\vec e_\imath$, its pseudoscalar the central $i$, its star the complex conjugation — an equivalent rewriting of the Dirac equation whose value is the exact dictionary and the three places it assigns.

## What This Simplification Omits

- The proof of the expansion and its symbolic verification, the parity discussion of the eight units, the remaining open questions, the legacy Pauli gamma section, the notation table and the further-reading list.

Kept: the claim; the symbol list; the anticommutation and pseudoscalar computations with the dictionary table; the map with all eight coefficients; the star's table and the arguments that it is outer and not multiplicative; the equation with its three places; and the equivalence relabelling with the role of the star.
