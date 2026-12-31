# __The Dirac Equation in Biquaternionic Polar Variables__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics_simplified/the-dirac-equation-in-biquaternionic-polar-variables_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The names.** In the potency vocabulary of *The Potencies of the Four Strata*, the lightlike solutions are the elements of $\Sigma_{01}$, the scaled idempotents at $\kappa=2Q_t$, and of $\Sigma_{00}$, the nilpotents.

This article writes the biquaternionic Dirac equation in the polar variables. The word keeps all four factors: the boost and the rotor are both non-trivial, and the equation does not close to two equations. The logarithmic derivative separates into four coupled brackets — scale, phase, boost connection, rotor connection — which the equation constrains and does not close. Those four brackets are the spin-half-fluid equations — continuity, guidance, velocity transport, spin transport — and they are the biquaternionic form of the spin-half fluid of Takabayasi and Holland, not the two-equation Madelung fluid of the scalar case. What the word settles exactly is the plane-wave case: the momentum is the phase gradient, $\tilde\Upsilon_{\Phi}=\tilde\nabla_\Phi\theta_{\mathrm{pha}}$; the velocity is the boost, $\tilde V_{\Phi}=i\tilde U_{\Psi,\mathrm b}^{-2}$; the mass term is the four-vector factor, $\tilde\Xi_{0,L}=-\mathcal B_{\Psi}\tilde\Xi_{0,R}$ with $\mathcal B_{\Psi}=\tilde U_{\Psi,\mathrm b}^{-2}$; and the mass shell is the frame's unitarity, $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2}$. The current is $\rho_{\mathrm{num}}\tilde V_{\Phi}$ and the spin is $\rho_{\mathrm{num}}(\frac{1}{2\pi 2})i\vec u_s$ with $\vec u_s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$: the current reads the scale and the boost, the spin reads the scale and the rotor, and neither reads the phase. The general solution in free space is the Fourier superposition of plane-wave modes, and the word re-reads each mode. What the word fails on is the N-Null ($N=0$) set, which is strictly larger than the nodal set. The sign $\varepsilon=\mathrm{Sc}\,\tilde\Xi/(\varrho\,e^{i\theta_{\mathrm{pha}}})$ is computed from the two angles and not chosen, and it equals $\pm1$ exactly on the Non-Radial stratum $\Sigma_{10}$, where the rigidity constraint $\cosh(\theta_{\mathrm{rap}}/2)\cos(\theta_{\mathrm{rot}}/2)=\varepsilon$ ties them.

The Dirac equation of this corpus is one element of $\mathbb{B}$ acting on another by left multiplication. *The Free Dirac Equation in Biquaternionic Form* writes it as the chiral pair  **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

$$
\tilde\nabla_\Phi\tilde\Xi_{R}=2\pi\nu_m\,\tilde\Xi_{L},
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L}=2\pi\nu_m\,\tilde\Xi_{R},
$$

and the same article states what the pair does not need: no second-order equation. The subscript `sp` is the corpus's caret for the spinor role, beside `scl` for the scalar role and `fop` for the field operator, as the caret table of *Algebra and Element Conventions* fixes it.

This article substitutes a parametrisation of that one element into that one equation and reads what comes out. The parametrisation is the complete polar decomposition (*The Complete Polar Decomposition of an N-Regular Biquaternion*), in the exponential form it takes in *The Complete Polar Decomposition of an N-Regular Biquaternion*:

$$
\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},
\qquad
\tilde U_{\Psi,\mathrm b}=\exp\Bigl(i\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}\Bigr),
\qquad
\tilde u_{\mathrm r}=\exp\Bigl(\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}\Bigr),
$$

Here $\theta_{\mathrm{pha}}$ is the word's angle: a real angle in $(-\pi/2,\pi/2]$, the argument of the central factor $e^{i\theta_{\mathrm{pha}}}$, with $\theta_{\mathrm{rap}}\ge0$ the rapidity of the boost and $\theta_{\mathrm{rot}}\in[0,2\pi]$ the angle of the rotor.

The four factors are a positive real scale, a central angle, a Hermitian positive boost and a real rotor.

**The boost factor is not a phase, and the evaluation shows why.** With $\vec u_{\mathrm b}^2=-e_t$ the argument squares to $\bigl(i\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}\bigr)^2=+\tfrac{\theta_{\mathrm{rap}}^2}{4}\,e_t$, positive, so the series sums to the hyperbolic pair

$$
\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}\,e_t+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b} .
$$

The scalar part is real and at least one, so the factor grows instead of turning; only the bivector part carries the $i$. The rotor is the opposite case: no $i$ stands in front of it, $\vec u_{\mathrm r}^2=-e_t$ makes the argument square negative, and $\tilde u_{\mathrm r}=\cos\tfrac{\theta_{\mathrm{rot}}}{2}\,e_t+\sin\tfrac{\theta_{\mathrm{rot}}}{2}\,\vec u_{\mathrm r}$ has modulus one. Reading $\exp(i\theta_{\mathrm{rot}}\vec u)$ as an imaginary quantity is the error the two signs separate.

The word has eight real parameters against the element's eight real components, and on its domain it is a bijection: it drops no datum.

**The domain is the whole of the first qualification of this article.** In the corpus's vocabulary, an element is N-Regular when $N\neq0$ and N-Null when $N=0$, and $N$ is the determinant (*The Meaning of Regularity and Non-Regularity*). The word is a parametrisation of the group of invertibles, so

$$
\boxed{\;\text{the complete polar decomposition of }\tilde\Xi\text{ exists}\iff N(\tilde\Xi)\neq0\iff\tilde\Xi\text{ is }N\text{-regular},\;}
$$

and it fails on every N-Null element. There is no third case and no extension of the word to $N=0$. Every statement of this article is therefore a statement about the N-Regular ($N=\langle\tilde Q\rangle_{\natural}\neq0$) field, and a field that reaches the zero-divisor cone has no polar form at all. §*Where the Word Ends* says which fields those are and what survives there.

Two points of discipline come first, because both are ways of losing the alignment.

**The word is not a split of the field.** It is a re-coordinatisation of the element. Every factor is read from the element and the product is the element. Nothing is put into a slot.

What the article establishes is short, and each item is one sentence:

- the momentum is the gradient of the word's angle;
- the velocity is the word's boost;
- the mass is not a number in the word but the four-vector factor the boost supplies;
- the mass shell is the statement that the boost is a boost;
- the current reads the scale and the boost, the spin reads the scale and the rotor, and neither reads the angle;
- the word fails exactly on the zero divisors, and the zero divisors that matter physically are the one-sided fields;
- the coupling is one central addition per component, it lands in the momentum and velocity brackets, and the boost it names is the kinetic one.

The last item repays care, and it is stated in §*Where the Word Ends*.

## The Field and Its Word

### One Element, Two Parts

The field is one element $\tilde\Xi=\tilde\Xi_{L}+\tilde\Xi_{R}$ of $\mathbb{B}$. It carries four complex coefficients, that is eight real numbers. The two subscripts name two parts of that one element.

They do not name two values. The value is a letter returned by one multiplication, $\tilde X\vec e_z=-i\tilde X$ for $L$ and $\tilde X\vec e_z=+i\tilde X$ for $R$, and the parent article fixes that the letters of the pair name the two **factors** of the factorisation $\tilde\Xi_{L}=\frac{i}{2\pi\nu_m}\tilde\Upsilon_{\Phi}\tilde\Xi_{R}$ and not the two values. The polar form gives that ruling a second reason, and the reason is one of domain.

*Proposition.* Let $\tilde X\neq0$ carry a definite value, that is $\tilde X\vec e_z=-i\tilde X$ or $\tilde X\vec e_z=+i\tilde X$. Then $N(\tilde X)=0$.

*Proof.* The central $i$ passes through the element, so $\tilde X\vec e_z=-i\tilde X$ may be written $\tilde X\vec e_z+i\tilde X=\tilde X(\vec e_z+ie_t)=0$, and the other value gives $\tilde X(\vec e_z-ie_t)=0$. The element $\vec e_z\pm ie_t$ is not zero, so $\tilde X$ is a zero divisor. A zero divisor has $N=0$, because the invertibles are exactly the elements of nonzero norm.

**What the proposition settles.** The word's domain is $N\neq0$. A part of definite value is a zero divisor, so it lies outside the domain and has no word at all. The letters therefore cannot name the two values: a split of the field into two definite-value parts would be a split into two objects on which the word is undefined. The word is stated once, for the whole element, and the two letters name its two parts.

That is the whole of the alignment, and it is one line of algebra. Nothing in it needs a subspace, an idempotent, a projector or a basis.

The value is not operator chirality. Operator chirality is the side on which an operator multiplies — a property of the gradient, of the mass coefficient, of any operator — and it is developed in *Operator Chirality on the Biquaternion Algebra*. The value is a letter returned by one multiplication applied to the element. The two are linked, and the link is one line of associativity: a left multiplier keeps the value, $(\tilde a\tilde X)\vec e_z=\tilde a(\tilde X\vec e_z)$, so the gradient keeps the value of whatever it multiplies, and this is why no term of the pair moves a value across. Right multiplication by $\vec e_z$ keeps the value too, so the right multiplier of the two-sided mass term is not what exchanges the two parts; the exchange there is carried by the coefficient conjugation, and the right multiplication by $\vec e_z$ carries a direction. The two-sided mass term, and the right multiplication and conjugation that carry a value across, are stated in *The Free Dirac Equation in Biquaternionic Form*, §*The Value Is a Rule*, and compared with the pair in *The Minimal Coupling in Biquaternionic Form*, §*The Mass Term and the Axial Symmetry*.

### The Word

The four factors and their types are those of *The Complete Polar Decomposition of an N-Regular Biquaternion*, and this article repeats none of their theory.

| # | factor | range | type |
| --- | --- | --- | --- |
| 1 | $\varrho$ | $\varrho>0$ | real central scale |
| 2 | $e^{i\theta_{\mathrm{pha}}}$ | $\theta_{\mathrm{pha}}\in(-\tfrac{\pi}{2},\tfrac{\pi}{2}]$ | central phase |
| 3 | $\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ | $\theta_{\mathrm{rap}}\ge0$, $\vec u_{\mathrm b}$ a real unit vector | Hermitian positive, $N=1$ |
| 4 | $\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}e_t+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ | $\theta_{\mathrm{rot}}\in[0,2\pi]$, $\vec u_{\mathrm r}$ a real unit vector | real unit quaternion, $N=1$ |

The count closes. The scale is one real number, the angle one, the boost a rapidity and a unit axis, three, and the rotor an angle and a unit axis, three. That is $1+1+3+3=8$ against four complex coefficients.

**The modulus is the density and the phase, and nothing else.** The scale and the phase are one modulus, $\varrho\,e^{i\theta_{\mathrm{pha}}}$, and $\varrho\,e^{i\theta_{\mathrm{pha}}}$ is the principal square root of the quaternionic norm $N(\tilde\Xi)=\langle\tilde\Xi\rangle_{\natural}$, the root with non-negative real part and, on the imaginary axis, non-negative imaginary part. The boost and the rotor are invertible, $\tilde U_{\Psi,\mathrm b}^{\natural}=\tilde U_{\Psi,\mathrm b}^{-1}$ and $\tilde u_{\mathrm r}^{\natural}=\tilde u_{\mathrm r}^{-1}$, so both cancel in the norm and

$$
N(\tilde\Xi)=\varrho^{2}e^{2i\theta_{\mathrm{pha}}},
\qquad
\varrho\,e^{i\theta_{\mathrm{pha}}}.
$$

**The sign is computed and not chosen.** With $\Xi_t=\mathrm{Sc}\,\tilde\Xi$ and the product $\vec u_{\mathrm b}\vec u_{\mathrm r}=-\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}+\vec u_{\mathrm b}\times\vec u_{\mathrm r}$, the cross product is a vector and cannot reach the scalar part, so only the dot product survives beside the two cosines:

$$
\varepsilon:=\frac{\Xi_t}{\varrho\,e^{i\theta_{\mathrm{pha}}}}
=\cosh\frac{\theta_{\mathrm{rap}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}
-i\,\kappa\,\sinh\frac{\theta_{\mathrm{rap}}}{2}\sin\frac{\theta_{\mathrm{rot}}}{2},
\qquad \kappa=\vec u_{\mathrm b}\cdot\vec u_{\mathrm r}.
$$

**It is complex unless the axes are orthogonal.** The second term vanishes on the locus $\kappa=0$, and also at $\theta_{\mathrm{rap}}=0$ and at $\theta_{\mathrm{rot}}\in\{0,2\pi\}$, where one of its factors vanishes for another reason. Off those loci $\varepsilon$ is not real, and $\Xi_t/(\varrho\,e^{i\theta_{\mathrm{pha}}})$ is a complex number rather than a sign. **Either way it adds no parameter to the word.** The eight parameters are $\varrho$, $\theta_{\mathrm{pha}}$, the boost's three and the rotor's three; $\varepsilon$ is a function of four of them and is not independent data.

**On the scaled unipotent stratum $\Sigma_{10}$ it is $\pm1$, and the converse needs the orthogonal branch.** With $\kappa=0$ the condition $\lvert\varepsilon\rvert=1$ is $\cos^{2}(\theta_{\mathrm{rot}}/2)=\mathrm{sech}^{2}(\theta_{\mathrm{rap}}/2)$, which is $\sin^{2}(\theta_{\mathrm{rot}}/2)=\tanh^{2}(\theta_{\mathrm{rap}}/2)$, which is $B^{2}=0$. So on the stratum $\varepsilon=\pm1$ and the sign is exact.

**The converse fails when the axes are not orthogonal, and this is the one place where the two conditions separate.** $\lvert\varepsilon\rvert=1$ is one real equation on the three parameters $\theta_{\mathrm{rap}}$, $\theta_{\mathrm{rot}}$ and $\kappa$, and it has solutions with $\kappa\neq0$. At $\theta_{\mathrm{rap}}=2$, $\kappa=\tfrac12$ and $\theta_{\mathrm{rot}}=1.9356$ the display gives $\lvert\varepsilon\rvert=1.000$ together with $B^{2}/(\varrho^{2}e^{2i\theta_{\mathrm{pha}}})=0.468+0.847i$. So $\lvert\varepsilon\rvert=1$ does not identify the sector. The sector is identified by $B^{2}=0$, and $\varepsilon$ is $\pm1$ there and not elsewhere on the surface $\lvert\varepsilon\rvert=1$.

**The sector forces the orthogonal branch, and the constraint is its definition.** The imaginary part of $B^{2}$ is $2\sinh\frac{\theta_{\mathrm{rap}}}{2}\cosh\frac{\theta_{\mathrm{rap}}}{2}\,\kappa\,\sin\frac{\theta_{\mathrm{rot}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}$, so $B^{2}=0$ requires $\kappa=0$ or $\theta_{\mathrm{rot}}\in\{0,\pi,2\pi\}$. The last three branches have a non-zero real part unless $\theta_{\mathrm{rap}}=0$ with $\theta_{\mathrm{rot}}\in\{0,2\pi\}$, and that corner is the central element. So on $\Sigma_{10}$ away from the centre the axes are orthogonal, and the sign ties the two angles by the rigidity constraint

$$
\boxed{\;\cosh\frac{\theta_{\mathrm{rap}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}=\varepsilon\;}
$$

with $\varepsilon=\pm1$ on that sector and not off it. In fluid language the constraint is a locking of velocity and spin: on $\Sigma_{10}$ the rapidity of the frame and the angle of the rotor cannot be chosen independently, so the velocity and the spin direction of the fluid are tied to one another. The general spin-fluid literature treats the two as independent variables, and this locking is a feature of the degenerate stratum that has no counterpart there. The constraint is specific to $\Sigma_{10}$ and does not hold on the general N-Regular element: it says that on that sector the boost and the rotor cannot be chosen independently, and that the word of a degenerate-spectrum field is a two-angle family and not a four-angle one.

**The boost is the square root of the frame.** Squaring it gives

$$
\tilde U_{\Psi,\mathrm b}^{2}=\cosh\theta_{\mathrm{rap}}\,e_t+i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm b}
=\mathcal B_{\Psi}^{-1},
$$

so the exponent inside the boost is half the rapidity of the frame it produces. The rapidity $\theta_{\mathrm{rap}}$ is the kinematic one throughout: $\gamma=\cosh\theta_{\mathrm{rap}}$ and $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ are read from $\tilde U_{\Psi,\mathrm b}^{2}$ and never from $\tilde U_{\Psi,\mathrm b}$ itself. Every factor of two in this article comes from that square and from nowhere else.

Two factors have norm one and two are central, and that sentence carries the whole of the next section. The two norms of the word are not a property of the four factors taken together: they are the statement that two of them are invertible and two are central, and the split of the four into those two pairs is where the two norms come from.

### The Two Norms

*Proposition.* For $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ with the factors as above,

$$
\langle\tilde\Xi\rangle_{\natural}=\rho_{\mathrm{num}}\,e^{2i\theta_{\mathrm{pha}}},
\qquad
\tilde\Xi\tilde\Xi^{*}=\rho_{\mathrm{num}}\,\tilde U_{\Psi,\mathrm b}^{2},
\qquad
\langle\tilde\Xi\rangle_{*}=\gamma\rho_{\mathrm{num}},
\qquad
\rho_{\mathrm{num}}=\varrho^{2},\quad \gamma=\cosh\theta_{\mathrm{rap}}.
$$

*Proof.* The quaternion conjugation $\natural$ acts on the $\mathbb{H}$ factor, so it leaves the central $i$ alone, inverts the real rotor and inverts the Hermitian boost. The rotor and the boost cancel against their own inverses, the central part squares, and $\langle\tilde\Xi\rangle_{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$. The star conjugation is the coefficient conjugation composed with $\natural$; it fixes a Hermitian factor, conjugates the central $i$ and inverts the rotor, so the phases cancel, the rotors cancel, and $\tilde\Xi\tilde\Xi^{*}=\varrho^{2}\tilde U_{\Psi,\mathrm b}^{2}$. Squaring the boost gives $\cosh\theta_{\mathrm{rap}}\,e_t+i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm b}$, whose scalar part is $\cosh\theta_{\mathrm{rap}}$.

The two norms read different things, and the whole of the physics of the density is in which one is used.

| quantity | value | real? | what it reads |
| --- | --- | --- | --- |
| $\rho_{\mathrm{num}}$ | $\varrho^{2}$ | real, positive | the density |
| $\langle\tilde\Xi\rangle_{\natural}$ | $\rho_{\mathrm{num}}\,e^{2i\theta_{\mathrm{pha}}}$ | complex | the density and twice the angle |
| $\tilde\Xi\tilde\Xi^{*}$ | $\rho_{\mathrm{num}}\,\tilde U_{\Psi,\mathrm b}^{2}$ | neither | the density and the boost |
| $\langle\tilde\Xi\rangle_{*}$ | $\gamma\rho_{\mathrm{num}}$ | real | the density of a boosted state |

**The density is the modulus of the quaternionic norm and not the square root of the Hermitian one.** The Hermitian norm is $\gamma$ times the density, so it is the density with the motion's time dilation applied. Under a Lorentz transformation, that is $\tilde\Xi\mapsto\tilde M\tilde\Xi$ with $\tilde M$ an invertible element, the quaternionic norm is carried into itself, because it is central, while the Hermitian norm of the transformed field is $\operatorname{Sc}(\tilde M\tilde\Xi\tilde\Xi^{*}\tilde M^{*})$, which is not the original. That is the standard situation of a field of this type: the Hermitian square is the time component of a four-vector, and only the quaternionic norm is a scalar. The word says which of the two is the scalar, and the answer is $\rho_{\mathrm{num}}$, the modulus of the quaternionic norm.

**The factor of two in the angle is not decoration.** The field carries $e^{i\theta_{\mathrm{pha}}}$ and the norm carries $e^{2i\theta_{\mathrm{pha}}}$, so every bilinear built from the norm runs at twice the rate of the field's own phase. Two consequences follow and both are used below: the density is insensitive to the sign of $\theta_{\mathrm{pha}}$, and a superposition of two branches beats at twice the difference of their angles.

## The Equation in Polar Variables

### The Pair

The equation is the chiral pair of the introduction. For a plane wave the field is $\tilde\Xi=\tilde\Xi_{0}\exp(i\theta_{\mathrm{pha}})$ with $\theta_{\mathrm{pha}}=2\pi\vec\nu_\Phi\cdot\vec r-2\pi\nu_t^{\prime}r'_t$, the gradient acts as left multiplication by $2\pi i\tilde\Upsilon_{\Phi}$ and its conjugate as left multiplication by $2\pi i\tilde\Upsilon_{\Phi}^{\natural}$, and the pair becomes the momentum-space system

$$
2\pi i\tilde\Upsilon_{\Phi}\tilde\Xi_{0,R}=2\pi\nu_m\tilde\Xi_{0,L},
\qquad
2\pi i\tilde\Upsilon_{\Phi}^{\natural}\tilde\Xi_{0,L}=2\pi\nu_m\tilde\Xi_{0,R},
\qquad
\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2},
$$

which the parent derives. Nothing in this section is new: the three relations are the parent's, and the polar form says only what the quantities in them are.

### The Logarithmic Derivative

Substituting the word into a first-order equation means differentiating it, and the derivative separates into four terms with no remainder.

*Proposition.* For $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$,

$$
\frac{\partial\tilde\Xi}{\partial R_{\imath}}
=\tilde\Xi\left[\frac{1}{2}\frac{\partial\ln\rho_{\mathrm{num}}}{\partial R_{\imath}}
+i\frac{\partial\theta_{\mathrm{pha}}}{\partial R_{\imath}}
+\tilde u_{\mathrm r}^{-1}\Bigl(\tilde U_{\Psi,\mathrm b}^{-1}\frac{\partial\tilde U_{\Psi,\mathrm b}}{\partial R_{\imath}}\Bigr)\tilde u_{\mathrm r}
+\tilde u_{\mathrm r}^{-1}\frac{\partial\tilde u_{\mathrm r}}{\partial R_{\imath}}\right].
$$

*Proof.* Differentiate the product and divide by it. The two central factors give the first two brackets. The derivative of the boost is $\tilde U_{\Psi,\mathrm b}(\tilde U_{\Psi,\mathrm b}^{-1}\partial\tilde U_{\Psi,\mathrm b})$ and the derivative of the rotor is $\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}(\tilde u_{\mathrm r}^{-1}\partial\tilde u_{\mathrm r})$; the boost cancels against itself in the first and passes the rotor in the second, which gives the two frame terms as written.

The four brackets are of four different types, and that is the content of the display.

| term | type | zero when |
| --- | --- | --- |
| $\tfrac12\partial_{\imath}\ln \varrho^{2}$ | real central scalar | the density is constant |
| $i\partial_{\imath}\theta_{\mathrm{pha}}$ | central imaginary | the angle is constant |
| $\tilde u_{\mathrm r}^{-1}(\tilde U_{\Psi,\mathrm b}^{-1}\partial_{\imath}\tilde U_{\Psi,\mathrm b})\tilde u_{\mathrm r}$ | Hermitian | the boost is constant |
| $\tilde u_{\mathrm r}^{-1}\partial_{\imath}\tilde u_{\mathrm r}$ | real vector part | the rotor is constant |

**The four brackets are the spin-half-fluid equations.** In the fluid reading each bracket is one transport law: the scale bracket is the continuity equation for $\rho_{\mathrm{num}}$, the phase bracket is the guidance equation, $\vec p=\frac{1}{2\pi}\nabla\theta_{\mathrm{pha}}$, the boost connection is the transport of the velocity, and the rotor connection is the transport of the spin direction $\vec u_s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$. That is the structure of the spin-half fluid of Takabayasi and Holland, written in the algebra's letters: continuity, guidance, velocity transport and spin transport. It is not the Madelung fluid, which has the first two and no spin, and which closes because there the equation is second order in one central function. Here the four are coupled and the equation constrains them without closing them.

A plane wave is the case in which the last three vanish: the frame is constant and the density is constant, so the derivative is the phase term alone. Then $\partial_{\imath}\tilde\Xi=i(\partial_{\imath}\theta_{\mathrm{pha}})\tilde\Xi$, and the equation becomes algebraic in the frame. That is why a plane wave can be solved exactly and why the general case cannot be read off it.

Note what the first bracket is not. The scale enters the derivative only through $\ln\rho_{\mathrm{num}}$, so a constant density contributes nothing and a field of uniform density carries no scale term at all. The scale is a multiplier, not a source.

### The Phase Gradient Is the Four-Momentum

The second bracket is the momentum, and the algebra states it without a rule. Since $\partial/\partial R_t=-i\,\partial/\partial r'_t$ and $\partial/\partial R_{\imath}=\partial/\partial r_{\imath}$ on the material sector,

$$
\tilde\nabla_\Phi\theta_{\mathrm{pha}}
=e_t\frac{\partial\theta_{\mathrm{pha}}}{\partial R_t}+\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\frac{\partial\theta_{\mathrm{pha}}}{\partial R_{\imath}}
=-i\frac{\partial\theta_{\mathrm{pha}}}{\partial r'_t}e_t+\vec\nabla_\Phi\theta_{\mathrm{pha}}
=iE\,e_t+\vec p_\Phi
=\tilde\Upsilon_{\Phi},
$$

with $\vec p=\frac{1}{2\pi}\nabla\theta_{\mathrm{pha}}$ and $E=-\frac{1}{2\pi}\partial\theta_{\mathrm{pha}}/\partial r'_t$. The temporal slot of the gradient is $-i\partial\theta_{\mathrm{pha}}/\partial r'_t$ and the temporal slot of the wavevector is $2\pi iE$, so the two match slot by slot and no factor is inserted by hand. No factor is inserted by hand: in these units an energy is a rate, and a derivative in $r'_t$ is that rate over a length with the unit speed equal to one.

The reading is exact for a plane wave, where the angle is linear and the gradient is the wavevector. For a general field it is the eikonal reading, and it defines the momentum at each event. The proof uses only that the angle is real and that the gradient is the algebra's derivative, so it applies to a general field unchanged.

### The Boost Is the Four-Velocity

The third factor is the velocity.

*Proposition.* With $\tilde U_{\Psi,\mathrm b}$ the word's boost,

$$
\tilde V_{\Phi}=i\,\tilde U_{\Psi,\mathrm b}^{-2}=\gamma\bigl(i\,e_t+\vec v\bigr),
\qquad
\tilde P_{\Phi}=im\,\tilde U_{\Psi,\mathrm b}^{-2},
\qquad
\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}},
\qquad
\gamma=\cosh\theta_{\mathrm{rap}}.
$$

*Proof.* Squaring the boost gives $\cosh\theta_{\mathrm{rap}}\,e_t+i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, so its inverse is $\cosh\theta_{\mathrm{rap}}\,e_t-i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$. Multiplying by $i$ gives $i\cosh\theta_{\mathrm{rap}}+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, which is $\gamma(i\,e_t+\vec v)$ with the two identifications written.

The inverse square is not decoration. The velocity of this field is bilinear in the field, so the frame appears in it twice: once in the boost the word deposits, and once again when the four-vector is formed. The conventions name that factor $\mathcal B_{\Psi}=\tilde U_{\Psi,\mathrm b}^{-2}$ and record the factor of two as the commonest error in the corpus (*Norm and Pairing Conventions*, §*The Four Objects Called a Boost*). A reader who takes the frame for the velocity finds a four-velocity of half the rapidity.

The norm of the velocity is minus the unit of the algebra, in one line,

$$
\langle\tilde V_{\Phi}\rangle_{\natural}=i^{2}\,\tilde U_{\Psi,\mathrm b}^{-2}\tilde U_{\Psi,\mathrm b}^{2}=-1,
$$

because the natural conjugation inverts an invertible element. The four-velocity of the word is therefore a unit timelike element for every field, not only for a plane wave: the boost is invertible by construction and the density is a separate factor.

### The Mass Term Is the Four-Vector Factor

The mass term of the pair pairs the parts, and in polar variables the operator that relates the parts is not a number. Substituting $\tilde\Upsilon_{\Phi}=i\nu_m\tilde U_{\Psi,\mathrm b}^{-2}$ into the first line of the momentum-space system gives

$$
\boxed{\;\tilde\Xi_{0,L}=-\mathcal B_{\Psi}\,\tilde\Xi_{0,R},
\qquad \mathcal B_{\Psi}=\tilde U_{\Psi,\mathrm b}^{-2}\;}
$$

and the second line is then satisfied identically, since $2\pi i\tilde\Upsilon_{\Phi}^{\natural}\tilde\Xi_{0,L}=i\,2\pi i\nu_m\tilde U_{\Psi,\mathrm b}^{2}(-\mathcal B_{\Psi}\tilde\Xi_{0,R})=2\pi\nu_m\tilde\Xi_{0,R}$, the natural conjugation leaving the central $i$ alone and inverting an invertible element.

**What the display says.** The relation between the two parts carries no $\nu_m$. The scalar cancels against the momentum it multiplies, and what is left is the frame factor, $\tilde\Xi_{0,L}=-\mathcal B_{\Psi}\tilde\Xi_{0,R}$. In this chart the mass term is an operator on the parts and not a number written in front of them, and the operator is the four-vector factor that the velocity also carries.

**The scale is not lost with it.** It sits in the momentum, $\tilde\Upsilon_{\Phi}=i\nu_m\mathcal B_{\Psi}$, and $\mathcal B_{\Psi}$ has unit natural norm, so $\nu_m$ is exactly the norm of $\tilde\Upsilon_{\Phi}$ and nothing besides. The two readings are one identity: the coefficient and the frame factor are interchangeable because the frame factor carries no amplitude.

**The standard reading, and what this adds.** In the standard Dirac theory the mass is a scalar coupling the two chiral parts, and the coupling is the same in every frame because the scalar is invariant. Nothing here denies that. What the chart adds is where the scalar goes in a moving frame: the rest-frame sign is carried along by the boost, and the momentum already carries the same boost, so the pair relation divides it out. The sentence that the mass **is** a frame factor is a statement about the chart and not a claim that the mass depends on the frame. The strongest objection is exactly that one, that a frame factor would make an invariant frame-dependent, and the answer is the norm: $\mathcal B_{\Psi}$ contributes no scale, and the scale is $\nu_m$, which no boost touches.

**At rest the factor is the identity.** With $\theta_{\mathrm{rap}}=0$ the boost is $e_t$, the factor is $e_t$, and the relation reduces to the plain sign $\tilde\Xi_{0,L}=-\tilde\Xi_{0,R}$. The whole of the mass term's structure is then the sign, and the whole of its motion dependence is the boost.

**Why the four-vector factor and not the frame.** The word's frame factor is the boost $\tilde U_{\Psi,\mathrm b}$ and the mass term needs $\tilde U_{\Psi,\mathrm b}^{-2}$. The reason is the one given with the word. The boost $\tilde U_{\Psi,\mathrm b}$ is the square root of $\mathcal B_{\Psi}$, and $\mathcal B_{\Psi}$ is the element that carries the time axis to the four-velocity, $\tilde V_{\Phi}=\mathcal B_{\Psi}\,(i\,e_t)$. A four-vector is bilinear in the field and so carries $\mathcal B_{\Psi}$ and not its square root; the mass relates two parts of the field and carries the same $\mathcal B_{\Psi}$ as the velocity.

### The Mass Shell, Read as the Frame's Unitarity

The third relation of the momentum-space system is the dispersion relation, and in the word it is not an independent equation.

*Proposition.* Let $\tilde\Upsilon_{\Phi}=i\nu_m\tilde M$ with $N(\tilde M)=1$. Then $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2}$. Conversely, every $\tilde\Upsilon_{\Phi}$ with $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2}$ is of that form, with $\tilde M=\tilde\Upsilon_{\Phi}/(2\pi i\nu_m)$.

*Proof.* For the first part, $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=i^{2}\nu_m^{2}\tilde M\tilde M^{\natural}=-\nu_m^{2}$, the natural conjugation leaving the central $i$ alone. For the second, $N\bigl(\tilde\Upsilon_{\Phi}/(i\nu_m)\bigr)=\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}/(-\nu_m^{2})=e_t$.

**What the proposition says.** The mass shell is the statement that the four-wavevector divided by $\nu_m$ is a unit element, that is, the image of the time axis under a Lorentz transformation. In the word, with $\tilde\Upsilon_{\Phi}=i\nu_m\tilde U_{\Psi,\mathrm b}^{-2}$, it holds identically.

**The strongest objection.** The proposition is a restatement and not a result. Its hypothesis defines $\tilde\Upsilon_{\Phi}$ as $ik_m$ times an invertible element, so the two halves of the hypothesis are the same half, and the conclusion repeats the definition. The objection is correct, and the article claims no more than the identity: what the proposition fixes is the direction of the reading, since the same line can be read from the momentum to the frame or from the frame to the momentum.

**What is standard in it.** The geometric content is the textbook one. The normalized four-momentum $\tilde P_{\Phi}/m$ is a point of the unit hyperboloid, that hyperboloid is the Lorentz orbit of the time axis, and in the spinor language the orbit is the space of boosts. The corpus names a point of that orbit by an element of the algebra. The naming is its own and the orbit is not.

That is why the plane-wave system closes. The relation $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2}$ looks like a fourth equation on the same data and is not one; it is the statement that the boost in the word is a boost. A reader who counts four relations against three frame parameters has found the identity just written.

### What the General Field Leaves Open

The four brackets of the logarithmic derivative are fixed in a plane wave and free in a general field, and the polar form does not close the general case by itself.

The reason is structural. The pair relates two parts by a central coefficient, and the word is one word for the whole element. Substituting it produces a coupled system for the four brackets, with no canonical rule that fixes one bracket from another. The absence of closure is not a defect of the algebra: it is the underdetermination of the spin-half-fluid formulation, where the Dirac equation does not single out a spin-transport equation and different choices of that equation give different minimal systems. The biquaternionic form fixes one arrangement of that family, the one in which the spin is carried by the rotor and the velocity by the boost, and it is the arrangement the factors make natural rather than a choice imposed from outside. What the polar form settles is therefore the plane-wave case exactly and the general case partially. Exactly: the momentum is the phase gradient, the velocity is the boost, the mass is the four-vector factor, the mass shell is the frame's unitarity. Partially: the density and the two frame directions are what the equation constrains, and the connection terms are what a general solution supplies.

A second-order equation in one central function closes: it separates into two real equations. This equation is first order in an element, and the separation into four brackets is the closest the algebra comes to a closed system.

## Situation in Case of a Chosen Axis

**This section is conditional.** The direction is the article's own: it is named above, supplied by nothing in the algebra, and this section reads that same direction and introduces no second axis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. Here the polar word is a rewriting of the same element, and the display is an independent reading of it.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the equation above is an operator array and the mass is the off-diagonal entry that couples the two values. The polar variables are functions on the algebra and need no frame; the coordinates print the same solution.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field for a chosen axis](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## The Current and the Spin

### The Current Is the Density Times the Velocity

The current of the field is the density times the four-velocity of the word,

$$
\boxed{\;\tilde J_{\Phi}=\rho_{\mathrm{num}}\,\tilde V_{\Phi}=i\gamma\rho_{\mathrm{num}}\,e_t+\rho_{\mathrm{num}}\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}\;}
$$

and the display contains four of the eight parameters. The density multiplies and the boost supplies the rapidity and the direction. The angle is absent, and the rotor is absent as well.

The temporal slot is the charge density and the spatial part is the current density. The current is therefore not an independent object: the word already carries the velocity, and the current is the density times it.

### The Bilinear That Is Not the Current

The obvious candidate for the current is the algebra's own bilinear $i\tilde\Xi\tilde\Xi^{*}$, which is invariant under the central phase. The word evaluates it in one line. By the norm proposition $\tilde\Xi\tilde\Xi^{*}=\rho_{\mathrm{num}}\tilde U_{\Psi,\mathrm b}^{2}$, so

$$
i\tilde\Xi\tilde\Xi^{*}=i\rho_{\mathrm{num}}\bigl(\cosh\theta_{\mathrm{rap}}\,e_t+i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}\bigr)
=\rho_{\mathrm{num}}\bigl(i\cosh\theta_{\mathrm{rap}}\,e_t-\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}\bigr).
$$

Compare the two displays term by term. The temporal slots agree in sign. The spatial parts are opposite. The bilinear is the current of the mirror image of the motion, up to the factor of the unit speed that the four-velocity carries and the product of the field does not.

**Why the sign is reversed, in one line.** The star conjugation fixes the boost and inverts the rotor, so applied to the field it leaves the boost in place and cancels the rotor; the bilinear therefore carries the velocity twice and the spin not at all. The outer factor $i$ then reverses the spatial part, because a real spatial vector times $i$ is imaginary while the temporal slot is already imaginary.

**The current is the natural conjugate of the mirror bilinear.** $\natural$ keeps the temporal slot and reverses the spatial part, so conjugating the bilinear restores the sign: by the identity of [The Current Algebra](the-current-algebra.html), on the N-regular set

$$
\tilde J_{\Phi}=i\bigl(\tilde\Xi\tilde\Xi^{*}\bigr)^{\natural}=i\,\bar{\tilde\Xi}\,\tilde\Xi^{\natural} .
$$

The current is therefore an element the algebra builds from the field and its two conjugations; no direction is added from outside. The object is settled; conservation is settled on the plane-wave sectors and open on the cone: the divergence test of *The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism* reads the temporal slot and the divergence of the spatial part, the natural conjugation keeps the first and reverses the second, and on the lightlike exact solution exhibited there the two tests coincide at $-2\,e^{-2Q_t}$, which does not vanish; that solution lies on the cone, where the word does not exist. The Hermitian current of [The Current Algebra](the-current-algebra.html), §*The Conserved Hermitian Current of the Pair*, is conserved on the one-sided massless solution, and its two-part form on the pair; off the plane-wave sectors conservation remains open, as that article records.

Nothing here denies that the standard theory has a conserved current. The object is settled and it is the algebra's: $\tilde J_{\Phi}=i(\tilde\Xi\tilde\Xi^{*})^{\natural}$, the natural conjugate of the mirror bilinear, on the N-regular set. Conservation is not settled: the minimal-coupling article's divergence test fails on the lightlike solution it exhibits, which lies on the cone.

### The Spin Is the Density Times the Rotor

The spin is carried by the rotor, in the same way that the current is carried by the boost:

$$
\tilde S_{\Psi}=\rho_{\mathrm{num}}\,\frac{1}{4\pi}\,i\,\vec u_s,
\qquad
\vec u_s=\tilde u_{\mathrm r}\,\vec e_z\,\tilde u_{\mathrm r}^{\natural},
\qquad
\vec u_s^{2}=-e_t.
$$

The direction is the image of the declared axis under the rotor, and $\vec u_s$ is a real unit vector because the rotor is real and unitary: $\vec u_s^{2}=\tilde u_{\mathrm r}\vec e_z^{2}\tilde u_{\mathrm r}^{-1}=-e_t$. The magnitude is the one spin of the field, the density multiplies, and the central $i$ puts the element in the Hermitian sector.

**The axis is not a new choice.** The direction $\vec e_z$ is the frame's third direction and it is already declared: it is the direction the value test uses, $\tilde X\vec e_z=\pm i\tilde X$. The spin therefore costs no declaration the equation did not already make, and this is the honest answer to the objection that a spin axis singles out a direction the physics does not contain. The algebra declares one direction in order to read the value; the spin is the image of that same direction under the field's own rotor. What is physical is $\vec u_s$, and $\vec u_s$ is not $\vec e_z$: it is where the field has carried it.

**The spin is a direction and not a plane.** The element is a multiple of one real unit vector. A reader who expects the word to carry the spin plane will not find it there: the plane is what the algebra supplies once the vector is named, and it is the same plane for every field. What the word carries is which direction in that plane is the field's.

### What the Frame Separates

Three absences are exact and they are the point of the section. The angle $\theta_{\mathrm{pha}}$ is absent from the current and from the spin. The boost is absent from the spin, because a boost does not change a direction transverse to itself in the rest frame, and the word respects that by putting the spin in the factor the boost leaves alone. The rotor is absent from the current, because a rotation does not change a velocity.

So the frame separates the eight parameters into two triples with a shared scale:

| observable | reads | does not read |
| --- | --- | --- |
| $\tilde J_{\Phi}$ | $\rho_{\mathrm{num}}$, $\theta_{\mathrm{rap}}$, $\vec u_{\mathrm{rap}}$ | $\theta_{\mathrm{pha}}$, $\theta_{\mathrm{rot}}$, $\vec u_{\mathrm r}$ |
| $\tilde S_{\Psi}$ | $\rho_{\mathrm{num}}$, $\theta_{\mathrm{rot}}$, $\vec u_{\mathrm r}$ | $\theta_{\mathrm{pha}}$, $\theta_{\mathrm{rap}}$, $\vec u_{\mathrm{rap}}$ |
| $\langle\tilde\Xi\rangle_{\natural}$ | $\rho_{\mathrm{num}}$, $2\theta_{\mathrm{pha}}$ | the two frames |

The angle therefore lives in exactly one place, the argument of the quaternionic norm. Nothing in the current and nothing in the spin reads it, which is why the angle can be moved between the factors of the word without consequence. That is the precise sense in which the field carries an angle no bilinear of the algebra sees.

## Where the Word Ends

### The Cone

The word exists where $\langle\tilde\Xi\rangle_{\natural}\neq0$ and nowhere else; in the qualified vocabulary of the corpus, that is the N-Regular set and nothing else. The condition is one complex equation on eight real components, so its zero set has real dimension six: the word's domain is the complement of a real hypersurface of codimension two, and the excluded set is the whole of the N-Null stratum.

On that set every factor fails together. $\rho_{\mathrm{num}}=0$, so there is no scale; the boost and the rotor are read by dividing by $\rho_{\mathrm{num}}$, so there is neither; and the angle is the argument of zero, so there is no angle. The failure is not one parameter running out. It is the chart ceasing to apply.

### The One-Sided Fields

The N-Null set would be a curiosity if nothing physical lay on it. Two families do, and both take one line. They are the Dirac fields for which the polar form does not exist.

**A part of definite value.** By the proposition of §*One Element, Two Parts*, an element with $\tilde X\vec e_z=\pm i\tilde X$ is a zero divisor and has $N=0$. A definite-value part therefore lies on the cone at every amplitude and at every point of space and time.

**A plane-wave part.** A one-sided plane wave satisfies $\tilde\Upsilon_{\Phi}\tilde\Xi_{0}=0$ with $\tilde\Upsilon_{\Phi}$ null, and then $\tilde\Xi_{0}$ is a zero divisor, so $N(\tilde\Xi_{0})=0$. The argument is the same line: a nonzero element annihilated by a nonzero element is a zero divisor, and the zero divisors are the elements of vanishing norm.

**Why this is not the nodal set.** For a central field the two sets coincide: with $B^{2}=0$ identically, $\langle\tilde\Xi\rangle_{\natural}=A^{2}e^{2i\theta_{\mathrm{pha}}}$ and the norm vanishes exactly where the amplitude does. Here they separate, and the separation is the whole difference between the scalar companion and this article. A one-sided plane wave is nowhere zero and has $N=0$ everywhere, so the word fails on a field of uniform, nonzero density. The failure is a failure of the chart's range and not of the field's size.

### What the Failure Does Not Mean

Three statements are worth separating, because they are easily run together.

**The field is not zero.** $N=0$ says nothing about the density. Measured on the cone, the Hermitian norm $\operatorname{Sc}(\tilde\Xi\tilde\Xi^{*})$ is positive and of order one. What vanishes is the quaternionic norm, and with it the scale of the word.

**Masslessness does not put the field on the cone.** The pieces of a massless field are one-sided, and each piece is a zero divisor. The sum generally is not: with the two pieces taken from the two kernels of the gradient, the sum is invertible and the cross term is what carries the nonzero norm. A massless field with both parts therefore has a polar word, and a one-sided field has none. The word's failure tracks the parts of the field and not its mass. This is the same cross term that *The Hamilton Pairing* records in the mass of a sum, seen from the side of the domain.

**The equation does not stop.** What fails is the parametrisation and not the physics. The pair, the current and the spin are equations on the element and need no word. What is lost is the reading of the element in eight named coordinates.

### What Survives on the Cone

A two-factor decomposition survives, and it is worth a paragraph because it is often mistaken for the word's failure.

Every element factors as $\tilde\Xi=\tilde\Xi_{H}\tilde\Xi_{0}$ with $\tilde\Xi_{H}$ Hermitian positive semidefinite and $\tilde\Xi_{0}$ a partial isometry; off the cone the second factor is unitary and on the cone it is not. The Hermitian factor loses rank and the isometry loses unitarity, and the two statements are one statement. This is the matrix polar decomposition, and it is defined on every element (*The Complete Polar Decomposition of an N-Null Biquaternion*).

So the contrast is not that the word exists off the cone and nothing exists on it. It is that the two-factor decomposition is available always and the four-factor word only on the units, because the word is a parametrisation of the group of invertibles. The two answer different questions — *what is this element, as a positive factor times an isometry* against *which unit is this* — and only the second needs an invertible element.

### The Boundary Value

The word has boundary values on the cone. A family with $\varrho=Re^{-Ξ_{\mathrm{wfn}}/2}$ and boost rapidity $\theta_{\mathrm{rap}}=Ξ_{\mathrm{wfn}}$ has a limit as $Ξ_{\mathrm{wfn}}\to\infty$, and the limit is nonzero: the collapsing scale and the diverging boost cancel, leaving the direction $e_t+i\vec u_{\mathrm b}$ of the boost. The stratum the limit reaches is decided by the rotor: the idempotent stratum where the scalar part of the limit is nonzero, the nilpotent stratum where it vanishes (*The Massless Limit as a Boundary Value of the Polar Word*).

Two things follow, and the second is the important one. The element has a limit, so the cone is reachable and the degenerate case is a boundary of the same theory and not a different one. The generator has no limit, and the limit is path-dependent, so the boundary value is not a value of the word: it is what the word does when its domain is exhausted.

## The Coupled Word

The equation this article has read in the word is the free one. The coupled equation adds a single term, and because that term is central per component it adds one number to a slot and multiplies no factor. The element-form statement of the coupling, its covariance, and the obstruction to transferring it to the two-sided form are *The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism*'s; nothing in this section re-derives them. What the chart adds is the location of the term among the four brackets, and the two consequences that follow from the location.

### The Logarithmic Derivative, Coupled

Differentiate the word and divide by it, and add the connection. Because $\tilde A_\Phi$ is central per component, the two operations commute with the split, and the coupled bracket is the free bracket plus one central number:

$$
\tilde\Xi^{-1}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi
=\frac{1}{2}\frac{\partial\ln\varrho^{2}}{\partial R_{\imath}}
+i\frac{\partial\theta_{\mathrm{pha}}}{\partial R_{\imath}}+2\pi i\,qA_{\imath}
+\tilde u_{\mathrm r}^{-1}\Bigl(\tilde U_{\Psi,\mathrm b}^{-1}\frac{\partial\tilde U_{\Psi,\mathrm b}}{\partial R_{\imath}}\Bigr)\tilde u_{\mathrm r}
+\tilde u_{\mathrm r}^{-1}\frac{\partial\tilde u_{\mathrm r}}{\partial R_{\imath}} .
$$

The four parent brackets are unchanged in form; the connection contributes the single added number. That is the whole of the coupling in this chart.

### What the Connection Adds, Slot by Slot

The added term is central, so it does not factor the word: the coupled bracket is the free bracket plus one element, not the free bracket times a factor. In the Maxwell letters, $\tilde A_\Phi=i\,a_te_t+\vec A$ with $a_t$ and $\vec A$ real, the shift is one number per slot,

$$
q\tilde A_\Phi=iqa_t+q\vec A ,
$$

a central imaginary temporal part and a real vector spatial part — the same two types as the temporal and the spatial parts of $\tilde\Upsilon_\Phi=i\pi_te_t+\vec\pi$. The energy is shifted by $qa_t$, the momentum by $q\vec A$, and no bracket gains a factor: the scale and the rotor are multiplied by nothing.

**What that buys, stated sharply.** The density is not rescaled and the spin direction is not rotated by the coupling, because a term that is added to a bracket cannot multiply the bracket's share; the density and the spin change only through the frame, and the frame changes only because the boost is the kinetic one (§*The Boost Is the Kinetic One* below). The distinction is of type and not of size, which is why no choice of the potential's strength can turn a coupling to the density into a coupling to the spin or the other way round.

**The reparameterisation, in the chart.** A pure gradient potential is absorbed by a shift of the angle,
$\theta_{\mathrm{pha}}\mapsto\theta_{\mathrm{pha}}+2\pi q\Lambda$ with $\tilde A_\Phi\mapsto\tilde A_\Phi-\tilde\nabla_\Phi\Lambda$,
and $\varrho$, $\tilde U_{\Psi,\mathrm b}$, $\tilde u_{\mathrm r}$ are fixed. The covariant wavevector
$\tilde\Upsilon_{\Phi,\mathrm{gco}}=\tilde\Upsilon_\Phi+q\tilde A_\Phi$ is invariant, and so is the curvature
$\tilde F$ of *Maxwell's Equations in the Biquaternionic Formulation*. The angle is a coordinate; the frame factors are the invariant part of the word, and a **gauge** reparameterisation does not touch them. The physical effect of the coupling is a different statement and it is not a gauge one: the frame the equation names becomes the kinetic one, which is the next subsection's subject.

### The Boost Is the Kinetic One

The mass-shell proposition applies to whichever wavevector the equation names, so with the coupling it applies to the covariant one:

$$
\tilde\Upsilon_{\Phi,\mathrm{gco}}=i\nu_m\,\tilde U_{\Psi,\mathrm{b}}^{-2},
\qquad
\tilde V_\Phi=i\,\tilde U_{\Psi,\mathrm{b}}^{-2},
\qquad
\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}},
\qquad
\gamma=\cosh\theta_{\mathrm{rap}} .
$$

**The boost in the word is therefore the kinetic one**, and the canonical wavevector is the covariant one less the potential's share:

$$
\tilde\Upsilon_\Phi=\tilde\Upsilon_{\Phi,\mathrm{gco}}-q\tilde A_\Phi .
$$

In one sentence: the velocity is built from the wavevector the background leaves, and the potential sits entirely in the canonical wavevector. This is the classical $\vec p_{\mathrm{kin}}=\vec p_{\mathrm{can}}-q\vec A$ stated as a property of which wavevector names the boost. Writing $q=-q$ for the ordinary electric charge, the spatial slot is $\vec p-q\vec A$ in the usual letters.

**The radius does not move.** The added term is central per component and of first degree in the field: it cannot rescale $\varrho$, and it cannot change the rapidity by itself, because the rapidity is read from the shifted wavevector by the same identity. The invariant is

$$
\tilde\Upsilon_{\Phi,\mathrm{gco}}\tilde\Upsilon_{\Phi,\mathrm{gco}}^{\natural}=-\nu_m^{2},
\qquad
\bigl(\pi_t+qa_t\bigr)^{2}-\bigl\lvert\vec\pi+q\vec A\bigr\rvert^{2}=\nu_m^{2},
$$

with $\tilde\Upsilon_\Phi=i\pi_te_t+\vec\pi$ the canonical wavevector and $\tilde A_\Phi=i\,a_te_t+\vec A$ the material-sector potential of *The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism*, $a_t$ and $\vec A$ real, so that $\pi_t+qa_t$ is the kinetic energy in these letters. The hyperboloid is the free one translated — the same surface with a new origin — so a constant potential shifts every level and opens no gap, for the reason the element form gives: a shift of a variable cannot change a radius. That reading is worked out in full, with the charges that go with it, in *The Coupled Dirac Equation in a Constant Potential*.

**The objection, and the answer.** The objection is that the chart has renamed: the covariant wavevector is defined as the canonical one plus the potential, so "the boost is carried by the covariant wavevector" is a definition. The objection is correct as far as it goes, and the answer is the one the mass shell already gives: what the identity fixes is the direction of the reading. Read from the potential to the frame, the coupling changes the boost and hence the velocity; read from the frame to the potential, the velocity is what survives when the potential is removed. The naming is the corpus's convention and not a consequence of the algebra, and the chart says so rather than claiming a derivation.

### The Spin Is Not Turned

The connection is central per component, and a central multiplication acts on the word as a whole; it cannot reach inside the product $e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ to change one factor and not the others. The fourth bracket is untouched, and the type table above is the reason rather than the observation.

**In this chart the magnetic moment is not a rotor rotation.** The coupling enters the momentum bracket and the boost bracket, the spin's own transport is the free one, and the precession an experiment sees is the composition of the rotor's rate with the transport of the frame that carries it — Thomas precession, with the biquaternionic expansion in *The Classical Origin of $g=2$ in Biquaternionic Form*. A reader who expects the chart to write Larmor precession as a rotor equation will not find it, and the absence is structural.

**Both readings come from one frame.** The velocity and the magnetic moment are read from the same boost: $\tilde V_\Phi=i\tilde U_{\Psi,\mathrm b}^{-2}$ is one reading and $\vec u_s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$ the other, and the minimal substitution adds one central element that neither reading can distinguish. That is why the coupling moves the two together, and why the ratio between the convective coefficient and the spin's is the algebra's and not the coupling's. The value of that ratio — the factor two, and the reason a convection alone gives one — is *The Classical Origin of $g=2$ in Biquaternionic Form*'s subject, and this section does not re-derive it.

## The Non-Relativistic Limit

### The Rest Phase

A slow state is one whose boost is small and whose angle is dominated by the rest phase. Write

$$
\theta_{\mathrm{pha}}=-2\pi\nu_m r'_t+\sigma,
\qquad
2\pi\nu_m r'_t=m\,t,
$$

so that the field's own phase advances at $2\pi\,\nu_m$ and the norm's angle at $2\pi\,2m$. The angle is a number of radians and not an energy; $\frac{1}{2\pi}$ is what makes it so, and the same $\frac{1}{2\pi}$ makes $\sigma$ dimensionless.

**The factor of two is the whole of zitterbewegung.** The trembling of a state of this kind is a bilinear effect: the density and the current oscillate, and every bilinear is built from the norm, whose angle is twice the field's. The field's phase advances at the rest rate $2\pi\,\nu_m$, so its square advances at $2\pi\,2m$, and that is the trembling frequency; the doubling is one line of algebra, $\langle\tilde\Xi\rangle_{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$, and not a property of the flow. The numbers are the standard ones: $2.098\times10^{-22}$ for the rest frequency and $4.7663\times10^{21}$ for half of one radian of the mass phase.

What the polar form adds is the location. The frame is untouched by the trembling: a single branch has a constant boost and a constant rotor, and the oscillation appears only when two branches are superposed. A reader who expects the frame to rotate at the trembling frequency will not find it rotating there.

### The Frame Loses Its Boost

At small rapidity the boost departs from the identity at first order,

$$
\tilde U_{\Psi,\mathrm b}=e_t+\frac{\theta_{\mathrm{rap}}}{2}\,i\vec u_{\mathrm b}+\cdots,
\qquad
\tilde V_{\Phi}=i\,e_t+\vec v+\cdots,
$$

so the word becomes $\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde u_{\mathrm r}$: a scale, a phase and a rotor. That is the non-relativistic word, and it is the whole polar content of the two-component description.

The velocity's first correction is second order, since $\cosh\theta_{\mathrm{rap}}=1+\theta_{\mathrm{rap}}^{2}/2$ and $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}=\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$; the temporal slot therefore departs from $i$ at order $\theta_{\mathrm{rap}}^{2}/2$, which is the kinetic energy over $m$. The boost is the relativistic correction and the rotor is the part that survives at every speed.

The mass term follows the same pattern. In the word its factor is $\mathcal B_{\Psi}=\tilde U_{\Psi,\mathrm b}^{-2}$, and at small rapidity $\mathcal B_{\Psi}=e_t-i\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}+\cdots$, so the relation becomes $\tilde\Xi_{0,L}=-\tilde\Xi_{0,R}$ at leading order and the corrections are the boost. The limit keeps its leading term.

### The Rotor Precesses

The rotor is the spin frame, so the spin's motion is the rotor's motion. In a magnetic field the rotor's angle advances at the Larmor rate, and the rate carries $g=2$, because the same frame factor that carries the velocity also carries the magnetic coupling. The identification is that of *The Classical Origin of $g=2$ in Biquaternionic Form*, and the eikonal and transport equations that accompany it are those of *Relativistic Mechanics from the Dirac Wave*, where the spin term is located at order one and not at order zero.

The polar form states the same ordering in one sentence. The current is the scale and the boost, the spin is the scale and the rotor, and the eikonal is the phase, which is central. A central element commutes with the spin frame, so the leading order cannot act on the spin: the spin cannot enter at leading order for the reason that the leading order is central.

## What the Polar Word Does and Does Not Add

The objection has to be stated before it is answered. The decomposition is not new. It is the Yvon–Takabayasi–Hestenes decomposition of a field of this type into a density, an angle and a Lorentz frame, and the split of the frame into a boost and a rotation is the polar decomposition of a Lorentz transformation. No solution is added and no number changes.

Four things are nevertheless not a relabelling.

**The two norms are separated and the density is identified.** $\langle\tilde\Xi\rangle_{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ and $\langle\tilde\Xi\rangle_{*}=\gamma\rho_{\mathrm{num}}$ are two different objects, and for a central field they coincide. The identification of $\rho_{\mathrm{num}}$ as the modulus of the quaternionic norm, and of the Hermitian norm as its time-dilated image, is a statement about which quantity a density is built from.

**The count closes.** Eight slots against eight components, with a bijection and no spare parameter. A decomposition whose parameters can vary is a description of the field; one whose parameters cannot is a description of a subspace.

**The equation's content is named.** The momentum is the phase gradient, the velocity is the boost, the mass term is the four-vector factor with its scale in $\nu_m$, and the mass shell is the frame's unitarity. The last is the sharpest: the solvability condition on the momentum is the statement that the boost is a boost. Each of the four is a reading of the chart and not a new equation, and the chart's domain is the Regular field.

**The failing bilinear is explained in one line.** The algebra's $i\tilde\Xi\tilde\Xi^{*}$ is the current with its direction reversed, because the star conjugation fixes the boost and cancels the rotor. That is a fact about the two conjugations; the natural conjugation of that bilinear, $i(\tilde\Xi\tilde\Xi^{*})^{\natural}$, restores the sign and is the current. Conservation is settled on the plane-wave sectors and open on the cone; [The Current Algebra](the-current-algebra.html), §*The Conserved Hermitian Current of the Pair*, proves that the Hermitian current $(\langle\tilde\Xi\rangle_*,-i\langle\tilde\Xi,e_{\imath}\tilde\Xi\rangle_*)$ is conserved on the massless one-sided solution and that its two-part form is conserved on the pair, and that $\tilde J_\Phi$ of the sum is not.

The equation is exactly the parent's equation. The only thing the polar form adds is a qualification, and the qualification is one condition: every statement of this article holds for the Regular field and for no other.

**The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach.** The conserved current gives the pair $(\rho_{P},\vec j)$ at this rung, with $\rho_{P}=\lvert\rho_{\mathrm{chg}}\rvert=\gamma\rho_{\mathrm{num}}=\langle\tilde\Xi\rangle_{*}$ and the four-velocity $\tilde V_{\Phi}=\tilde J_{\Phi}/\rho_{\mathrm{num}}$, and the flow line of $\vec v=\vec j/\rho_{P}$ is the beable of the pilot-wave reading. Both are optional approaches, and there is nothing wrong with an optional approach. The current is single, so the pair and the guidance are single; the non-closure of the four brackets belongs to the spin-half fluid and not to the pair. Continuity carries $\rho_{P}$ along the flow, and the frequency statement is the empirical bridge the guidance does not use. The reading is exact off the cone, of measure zero, and no slicing enters: the four-velocity is built from the boost. The spin direction is the rotor's, and the reading chooses no axis: where a measurement declares one, it is the declared-context axis. The form of the reading is [The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html), §*The Probability Fluid and the Pilot Wave*.

## Open Questions

1. **The conserved current.** The current the word supplies is $\rho_{\mathrm{num}}\tilde V_{\Phi}$, the algebra's own bilinear $i\tilde\Xi\tilde\Xi^{*}$ is its mirror image, and the natural conjugation of that bilinear is the current itself: $\tilde J_{\Phi}=i(\tilde\Xi\tilde\Xi^{*})^{\natural}=i\bar{\tilde\Xi}\,\tilde\Xi^{\natural}$, by the identity of [The Current Algebra](the-current-algebra.html). So the object is an element of the algebra and the reading needs no posit for it. Conservation is settled on the plane-wave sectors and open on the cone: on the lightlike exact solution of the minimal-coupling article the current and the mirror have the same divergence, $-2\,e^{-2Q_t}$, and the solution lies on the cone. The object is settled, and so is conservation on the plane-wave sectors; the rest of the N-regular set is open.

2. **The angle's status.** The angle is read by no bilinear, and it is a connection angle under the central phase symmetry. Whether it is observable through an interference of two branches, where the norm's argument enters the beat, is not settled here.

3. **The connection terms.** The logarithmic derivative carries a boost connection and a rotor connection. Whether their combination has a geometric reading — a connection on the frame bundle of the algebra, with the mass term as curvature — is not attempted here.

4. **The two-sided form.** The parent writes a second form of the equation in which the mass acts on the right, $\tilde\Xi_{R}\mapsto\tilde\Xi_{R}\,i\vec v$, and the letters then name the two values. What the polar form is in that display is not written. There the two parts are on the cone by the proposition of §*One Element, Two Parts*, so the word would be stated for the sum and not for the parts, and the reading of the frame in that display is open.

5. **The general field.** The four brackets are constrained by the pair but not closed by it. Whether a second structure — a transport equation for the rotor, of the kind the classical-spin literature carries — closes them is not settled, and the spin-fluid literature leaves the same freedom: the choice of that equation is not unique, which is why the non-closure here is a property of the formulation and not of the algebra.

## Summary

The polar form of the Dirac field of this corpus is $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ with $\varrho>0$ the scale, $\theta_{\mathrm{pha}}$ the central angle, $\tilde U_{\Psi,\mathrm b}$ a Hermitian positive boost and $\tilde u_{\mathrm r}$ a real rotor. The parameters are eight and the components are eight, so the word is a bijection, and its domain is the N-Regular set: the polar form exists exactly where $N\neq0$ and fails on every Non-Regular field.

The field is one element and the two letters of the pair name its two parts. They are not two values, and the polar form gives the reason: an element of definite value satisfies $\tilde X(\vec e_z\pm ie_t)=0$, so it is a zero divisor and has $N=0$, which places it outside the word's domain. A split into definite-value parts would be a split into two objects on which the word is undefined.

The two norms separate. The quaternionic norm is $\langle\tilde\Xi\rangle_{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ and the Hermitian norm is $\langle\tilde\Xi\rangle_{*}=\gamma\rho_{\mathrm{num}}$, the difference being that the star conjugation fixes the Hermitian boost while the natural conjugation inverts it and leaves the central $i$ alone. The density is the modulus of the first and it is the Lorentz scalar; the Hermitian norm is its time-dilated image. The norm's argument is twice the word's angle, and the doubling is the factor of two behind zitterbewegung.

The derivative of the word separates into four brackets: a scale term, a phase term, a boost connection and a rotor connection. Read as fluid laws they are continuity, guidance, velocity transport and spin transport: a spin fluid, not a Madelung fluid. The variational companion substitutes the decomposition into the action and finds the kinetic term in closed form, $\frac{1}{2\pi}\varrho^{2}(\cosh\theta_{\mathrm{rap}}\dot\theta_{\mathrm{pha}}-\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rot}}\cdot\vec\omega_{\mathrm r})$ with $\vec\omega_{\mathrm r}=\tilde u_{\mathrm r}^{-1}\dot{\tilde u}_{\mathrm r}$ the rotor's body angular velocity and $\vec u_{\mathrm{rot}}$ the boost axis carried into the body frame. The momentum conjugate to the spin there is $-\frac{1}{2\pi}\varrho^{2}\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rot}}$, so the spin is canonical only for a moving frame, and it carries no momentum at rest. The phase term is the four-momentum, $\tilde\nabla_\Phi\theta_{\mathrm{pha}}=\tilde\Upsilon_{\Phi}$; the boost is the four-velocity, $\tilde V_{\Phi}=i\tilde U_{\Psi,\mathrm b}^{-2}=\gamma(i\,e_t+\vec v)$ with $\vec v=\tanh\theta_{\mathrm{rap}}\vec u_{\mathrm b}$ and $\gamma=\cosh\theta_{\mathrm{rap}}$. The inverse square appears because a four-vector is bilinear in the field. Its natural norm is $-1$, so the word's velocity is a unit timelike element for every field.

The mass term is a frame factor, and its scale is the scalar $\nu_m$. In polar variables the pair reads $\tilde\Xi_{0,L}=-\mathcal B_{\Psi}\tilde\Xi_{0,R}$ with $\mathcal B_{\Psi}=\tilde U_{\Psi,\mathrm b}^{-2}$, because $\nu_m$ cancels against the momentum it multiplies; at rest the factor is the identity and the relation is the plain sign. The factor has unit norm, so the scalar reappears in the mass shell, $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2}$, which is the frame's unitarity and not a fourth equation. Both sentences are readings of the chart, and the invariant is $\nu_m$.

The current is $\tilde J_{\Phi}=\rho_{\mathrm{num}}\tilde V_{\Phi}$ and the spin is $\tilde S_{\Psi}=\rho_{\mathrm{num}}\tfrac{h}{4\pi}i\vec u_s$ with $\vec u_s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$, where $\vec e_z$ is the frame's third direction, already declared by the value test and not a new choice. The current reads the scale and the boost, the spin reads the scale and the rotor, and neither reads the angle.

The coupling adds one central number per component, and the type of each bracket decides where it lands: on the phase bracket and the boost bracket, never on the scale and never on the rotor. The boost the word names is therefore the kinetic one, $\tilde\Upsilon_{\Phi}=\tilde\Upsilon_{\Phi,\mathrm{gco}}-q\tilde A_\Phi$, the covariant wavevector is the invariant, and the mass shell is the free hyperboloid at the shifted origin. The spin is not turned by the coupling, and the ratio two follows from one boost carrying both the velocity and the magnetic moment.

The word fails on the zero divisors and nowhere else, that is on the N-Null elements and on no others. Two families lie there: the parts of definite value, and the one-sided plane waves, each by the one line that a nonzero element annihilated by, or annihilating, a nonzero element is a zero divisor. This is not the nodal set: a one-sided plane wave is nowhere zero and has $N=0$ everywhere. Masslessness does not put the field on the cone, because the sum of two one-sided parts is generally an invertible element and the cross term carries the norm. What survives on the cone is the two-factor decomposition, not the four-factor word.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\ \vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^{2}=-e_t$; $\vec e_z$ is the frame's third direction |
| $i$ | Central scalar imaginary, $i^{2}=-e_t$ |
| $\tilde\Xi=\tilde\Xi_{L}+\tilde\Xi_{R}$ | The field, one element of $\mathbb{B}$; the letters name the two parts |
| $\tilde\nabla_\Phi,\ (\tilde\nabla_\Phi)^{\natural}$ | Biquaternionic gradient and its quaternion conjugate, $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\Box_\Phi$ |
| $\tilde R_\Phi=i r'_te_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$ | Four-position |
| $r'_t=t^{\prime}$ | Material time, a length |
| $\nu_m=m$ | Mass wave number; the reciprocal of the Compton wavelength |
| $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ | The polar word |
| $\varrho>0$, $\rho_{\mathrm{num}}=\varrho^{2}$ | Scale and density; real and central |
| $\theta_{\mathrm{pha}}\in(-\tfrac{\pi}{2},\tfrac{\pi}{2}]$ | The word's angle; the norm's argument is $2\theta_{\mathrm{pha}}$ |
| $\Xi_t=\mathrm{Sc}\,\tilde\Xi$ | Scalar coefficient of the field; the single complex number of the central case |
| $\varrho\,e^{i\theta_{\mathrm{pha}}}$, $\varepsilon=\Xi_t/(\varrho\,e^{i\theta_{\mathrm{pha}}})$ | Modulus of the norm (principal square root of $\langle\tilde\Xi\rangle_{\natural}$) and its branch; $\varepsilon=\pm1$ exactly on $\Sigma_{10}$, where $\cosh(\theta_{\mathrm{rap}}/2)\cos(\theta_{\mathrm{rot}}/2)=\varepsilon$ |
| $\tilde U_{\Psi,\mathrm b}=\exp(i\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b})$ | Boost; Hermitian positive, $N=1$; rapidity $\theta_{\mathrm{rap}}\ge0$, unit axis $\vec u_{\mathrm b}$; $\tilde U_{\Psi,\mathrm b}^{2}=\mathcal B_{\Psi}^{-1}$ |
| $\tilde u_{\mathrm r}$ | Rotor; real unit quaternion, $N=1$; angle $\theta_{\mathrm{rot}}$, unit axis $\vec u_{\mathrm r}$ |
| $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}$ | Quaternionic norm; on the field $\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ |
| $\langle\tilde Q\rangle_{*}=\operatorname{Sc}(\tilde Q\tilde Q^{*})$ | Hermitian norm; on the field $\gamma\rho_{\mathrm{num}}$ |
| $\gamma=\cosh\theta_{\mathrm{rap}}$ | Lorentz factor of the frame |
| $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ | Velocity of the frame |
| $\mathcal B_{\Psi}=\tilde U_{\Psi,\mathrm b}^{-2}$ | Four-vector factor; $\cosh\theta_{\mathrm{rap}}\,e_t-i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm b}$ |
| $\tilde V_{\Phi}=i\,\mathcal B_{\Psi}$ | Four-velocity of the word; $\langle\tilde V_{\Phi}\rangle_{\natural}=-1$ |
| $\tilde P_{\Phi}=im\,\mathcal B_{\Psi}$, $\tilde\Upsilon_{\Phi}=\tilde P_{\Phi}=\tilde\nabla_\Phi\theta_{\mathrm{pha}}$ | Four-momentum and four-wavevector; $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2}$ |
| $\vec u_s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$, $\vec u_s^{2}=-e_t$ | Spin direction |
| $\tilde J_{\Phi}=\rho_{\mathrm{num}}\tilde V_{\Phi}$ | Current |
| $\tilde S_{\Psi}=\rho_{\mathrm{num}}\tfrac{h}{4\pi}i\vec u_s$ | Spin element |
| $i\tilde\Xi\tilde\Xi^{*}=\rho_{\mathrm{num}}(i\cosh\theta_{\mathrm{rap}}e_t-\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}})$ | The bilinear that is the mirror of the current |
| $N(\tilde Q)=\langle\tilde Q\rangle_{\natural}$ | Norm; zero exactly on the zero divisors |

## Further Reading

- Takehiko Takabayasi, "Relativistic hydrodynamics of the Dirac matter," *Progress of Theoretical Physics Supplement* **4** (1957) 1–80, for the eight-parameter polar variables of the spin-$\tfrac12$ field, which this article reads as the word of the algebra. The scalar companion's pair is the spin-$0$ case of the same programme.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966; second edition Birkhäuser, 2015), for the decomposition of the field into density, angle and rotor, and for the reading of the Dirac equation as a condition on that rotor.
- Jacques Yvon, "Équations matricielles du champ spinoriel," *Journal de Physique et le Radium* **1** (1940) 18–26, for the bilinears whose argument is the angle this article writes $2\theta_{\mathrm{pha}}$.
- Peter R. Holland, *The Quantum Theory of Motion* (Cambridge University Press, 1993), especially §9, for the relativistic spin fluid, the spin-transport equation it must carry, and the difficulties recorded in §*Open Questions*.
- David Bohm and Basil J. Hiley, *The Undivided Universe* (Routledge, 1993), for the Bohmian reading of the guidance equation, which is the phase bracket here.
- Luca Fabbri, *Dirac Theory in Hydrodynamic Form* (2023), for the non-uniqueness of the spin-half-fluid system: the Dirac equation admits no single closed set of fluid equations, so the non-closure recorded in §*What the General Field Leaves Open* is a property of the formulation and not of the algebra.
- Walter Greiner, *Relativistic Quantum Mechanics: Wave Equations* (Springer, 1990), for the Dirac equation, its current and the structure the pair reproduces.
- Claude Daviau, "Équations de Dirac et de Maxwell en algèbre de Clifford," *Annales de la Fondation Louis de Broglie* **39** (2014), for a field read as an element with eight real parameters, which is the count this article uses.

- The companion articles: [The Schrödinger Equation in Biquaternionic Polar Variables](the-schrodinger-equation-in-biquaternionic-polar-variables.html), for the same word applied to the non-relativistic equation; *The Klein–Gordon Equation in Biquaternionic Polar Variables*, for the same word applied to the scalar relativistic equation; [The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism](the-minimal-coupling-of-the-biquaternion-dirac-field-to-electromagnetism.html), for the coupled equation this article reads in §*The Coupled Word*; [The Coupled Dirac Equation in a Constant Potential](the-coupled-dirac-equation-in-a-constant-potential.html), for the shifted hyperboloid and its charges; [The Complete Polar Decomposition of an N-Regular Biquaternion](../articles_maths/the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the word; [The Complete Polar Decomposition of an N-Regular Biquaternion](../articles_maths/the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the exponential form, the sign $\varepsilon$ and the rigidity constraint of $\Sigma_{10}$; and [Introduction to the Four Strata of N-Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-n-regularity-and-radiality.html), for $N$, the invertibles and the cone.
