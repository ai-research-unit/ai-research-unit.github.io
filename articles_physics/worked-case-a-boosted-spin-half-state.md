# __Worked Case: A Boosted Spin-Half State__

## Introduction

This worked case takes one concrete problem, a spin-$\frac12$ particle at rest that is boosted along its axis of polarisation, and solves it four times: with the mainstream Dirac column and its four gamma arrays, with the corpus's free equation on the element $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$, in the oriented orthonormal basis $e_t,i\vec e_z,i\vec e_x,i\vec e_y$, and in the coefficient basis $e_t,\vec e_x,\vec e_y,\vec e_z$ with complex coordinates. The numbers are chosen so that every square root is exact:

$$
m=\frac85,\qquad p=\frac65,\qquad E=\frac{10}{5}=2,\qquad
\cosh\omega=\frac{E}{m}=\frac54,\qquad \sinh\omega=\frac{p}{m}=\frac34,\qquad \omega=\ln 2 .
$$

The last line is the point of the worked case. A boost of rapidity $\ln 2$ multiplies the value-$R$ amplitude by $\sqrt2$ and the value-$L$ amplitude by $1/\sqrt2$, so the two values of one element differ by a factor of $2$ after the boost. Every question below is answered by that one number.

**The physical situation.** An electron of mass $m=\frac85$ is at rest. Its spin is prepared along $+\vec e_z$, by a Stern–Gerlach magnet or by any other polariser. It is then accelerated along the same axis until it carries momentum $p=\frac65$, which leaves it with energy $E=2$ and speed $v=\tanh\omega=\frac{p}{E}=\frac35=0.6$: it moves at sixty per cent of the speed of light, and the boost and the spin are collinear. Nothing in the problem is oblique — no transverse momentum, no second boost, no rotation — and that is deliberate, because the collinear boost is the simplest transformation that is not the identity. Every question below is sharpened by that simplicity rather than obscured by it.

Three of the numbers above fix the whole problem — $\cosh\omega=1.25$, $\sinh\omega=0.75$ and $e^{\omega}=\sqrt{(E+p)/(E-p)}=2$ — and the third is the one to remember, because every answer below is a function of it; the first two enter only through it.

**What a measurement would ask.** Operationally the four questions are: (i) what are the four complex numbers that replace the input state; (ii) if the boosted particle is now sent through a Stern–Gerlach magnet, first along $\vec e_z$ and then along $\vec e_x$, what does each magnet read; (iii) if the beam is counted, how does the count rate change with the momentum of the beam; (iv) if the particle decays by a parity-violating interaction — the weak interaction is the standard such analyser — what fraction of the decays emits a right-handed and what fraction a left-handed lepton. Each of the four corresponds to one number computed below, and none of them is a matter of convention.

**Four calculations, one physics.** The article computes all four numbers four times: with the four-component Dirac column and its gamma arrays, with the single element $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$, then with that element in the oriented orthonormal basis of §*The Solution in the Oriented Orthonormal Basis*, and with it again in the coefficient basis of §*The Solution in the Coefficient Basis*, which is the least adapted of the four and therefore the sharpest test. These are not four theories. They are four notations for one transformation — the dictionary of §*The Element and the Dictionary* is an isomorphism, checked to machine precision at a generic momentum, and the changes to the oriented and the coefficient coordinates are invertible matrices, of determinants $4i$ and $-\tfrac14$ — so a boost is a boost in any of the four. The four columns of §*The Four Answers, Side by Side* must therefore contain the same four numbers, and the point of computing four times is that a disagreement would be a detectable error rather than a matter of taste. The physics is one set of numbers; the four formalisms are four ways of reading it off, and each makes a different feature visible.

**What is asked.** A particle of mass $m$ at rest, polarised along $\vec e_z$. It is boosted to momentum $\vec p=p\,\vec e_z$. Four questions:

1. What is the four-component column after the boost?
2. Is the state still polarised along $\vec e_z$?
3. Does the norm of the column change, and if so by how much?
4. How much of the state is right-handed and how much left-handed after the boost?

The answers are $(\sqrt{E-p}\,,0\,,\sqrt{E+p}\,,0)$ in the chiral basis, no for the transverse polarisation (it is reduced by $m/E$), yes by the factor $E/m$, and $P_R=0.8$, $P_L=0.2$.

**The conventions.** The algebra is that of *Algebra and Element Conventions*, the frame and the metric those of *Frame and Metric Conventions*, the arrays those of *Matrix Representations Conventions*, and the gradient and the plane-wave symbol those of *Operator and Calculus Conventions*. The metric is $\eta=\mathrm{diag}(+1,-1,-1,-1)$, the gammas obey $\{\gamma_{\mu},\gamma_{\nu}\}=2(\eta^{-1})_{\mu\nu}I_4$, $\gamma_5=i\gamma_{0}\gamma_{1}\gamma_{2}\gamma_{3}$, and the chiral basis is

$$
\gamma_{0}=\begin{pmatrix}0&I_2\\I_2&0\end{pmatrix},
\qquad
\gamma_{\imath}=\begin{pmatrix}0&\sigma_{\imath}\\-\sigma_{\imath}&0\end{pmatrix},
\qquad
\gamma_{0}\gamma_{3}=\begin{pmatrix}-\sigma_3&0\\0&\sigma_3\end{pmatrix}=\mathrm{diag}(-1,+1,+1,-1).
$$

A column is written in the order $(\xi_\uparrow,\xi_\downarrow,\chi_\uparrow,\chi_\downarrow)$, so the upper block $\xi$ is the left-handed part, $P_L\psi=(I_4-\gamma_5)\psi/2=(\xi,0)$, and the lower block $\chi$ is the right-handed part.

## The Problem

**The state before the boost.** At rest there is no direction of motion, so the spin axis is the only axis in the problem. Take the spin along $+\vec e_z$ and the normalisation $\bar uu=2m$:

$$
u(0)=\sqrt m\begin{pmatrix}1\\0\\1\\0\end{pmatrix},
\qquad
u^\dagger u=2m=\frac{16}{5},\qquad
\bar uu=2m=\frac{16}{5}.
$$

The two blocks are equal at rest, which is the statement that a state at rest is half of each value. Nothing distinguishes them: a boost is the only operation in the problem that can.

**Why the boost is what breaks the symmetry.** The value is the eigenvalue of $\gamma_5$, and for a massive particle it is not conserved: the mass term couples the two chiral blocks, and a state at rest is an equal mixture of them. The boost is the first operation in the problem that can tell them apart, and it does so with opposite signs, because its generator in the chiral basis is $\gamma_{0}\gamma_{3}=\mathrm{diag}(-\sigma_3,\sigma_3)$: it carries $+\sigma_3$ in the right-handed block and $-\sigma_3$ in the left-handed one. On a spin-up state it therefore multiplies the right-handed amplitude by $e^{+\omega/2}$ and the left-handed amplitude by $e^{-\omega/2}$. The spin-down entries stay zero throughout, since $[\Sigma_3,\gamma_{0}\gamma_{3}]=0$: the boost cannot rotate the spin off its own axis.

**The boost.** Rapidity $\omega$ along $\vec e_z$, so that the material momentum element is
$\tilde P_{\Phi}=iEe_t+p\vec e_z$ with $E=m\cosh\omega$ and $p=m\sinh\omega$. For the numbers above,
$E=2$ and $p=1.2$, and $\langle\tilde P_{\Phi}\rangle_{\natural}=-E^2+p^2=-4+1.44=-2.56=-m^2$ exactly.

**The four questions, restated as arithmetic.** (i) the four entries of $u(p)$; (ii) the expectation of $\Sigma_3=\mathrm{diag}(\sigma_3,\sigma_3)$ and of $\Sigma_1$; (iii) the ratio $u^\dagger u/2m$; (iv) the two numbers $\|P_Ru\|^2/\|u\|^2$ and $\|P_Lu\|^2/\|u\|^2$.

## The Mainstream Solution

### The Boost Matrix

**The generator.** In this matrix comparison the spinor representation of the Lorentz group has the antisymmetric generators $S_{\mu\nu}=\frac{i}{4}[\gamma_{\mu},\gamma_{\nu}]$ (these are representation matrices, not a spin four-vector), and a boost along $\vec e_z$ is generated by $S_{03}=\frac{i}{2}\gamma_{0}\gamma_{3}$. Writing $\sigma_{03}=\frac{i}{2}[\gamma_{0},\gamma_{3}]=i\gamma_{0}\gamma_{3}$ for the spin matrix of the boost, the finite transformation is

$$
S(\omega)=\exp\!\left(-\tfrac{i}{2}\omega\,\sigma_{03}\right)
=\exp\!\left(\tfrac{\omega}{2}\gamma_{0}\gamma_{3}\right)
=\cosh\frac{\omega}{2}\,I_4+\sinh\frac{\omega}{2}\,\gamma_{0}\gamma_{3} ,
$$

where $(\gamma_{0}\gamma_{3})^2=+I_4$ is what turns the exponential into $\cosh$ and $\sinh$. The $\cosh$ and not a $\cos$ is the whole difference between a boost and a rotation, and it follows from the metric: the product of one timelike and one spacelike gamma squares to $+1$, while the product of two spacelike gammas squares to $-1$. The rotation about $\vec e_z$ has $\gamma_{1}\gamma_{2}$ in place of $\gamma_{0}\gamma_{3}$ and therefore a $\cos$ and a $\sin$.

**The array.** In the chiral basis $\gamma_{0}\gamma_{3}=\mathrm{diag}(-\sigma_3,\sigma_3)=\mathrm{diag}(-1,+1,+1,-1)$, so

$$
S(\omega)=\mathrm{diag}\!\left(e^{-\omega/2},\ e^{+\omega/2},\ e^{+\omega/2},\ e^{-\omega/2}\right)
=\mathrm{diag}\!\left(\frac{1}{\sqrt2},\ \sqrt2,\ \sqrt2,\ \frac{1}{\sqrt2}\right)
$$

at $\omega=\ln2$, where the four entries are $e^{\mp\omega/2}=\sqrt{m/(E+p)}$ and $\sqrt{(E+p)/m}$. Two numbers, $\sqrt2$ and $1/\sqrt2$, and the array is one line.

**It is not unitary, and it is not meant to be.** The entries are real and unequal, so $S^\dagger S\ne I_4$; in fact $S^\dagger S=\mathrm{diag}(\tfrac12,2,2,\tfrac12)$. What a Lorentz transformation of a spinor preserves is not the Hilbert norm but the Dirac adjoint, and the two statements are one line apart:

$$
S^\dagger\gamma_{0}S=\gamma_{0}\qquad(\text{checked},\ 2.2\times10^{-16}),
\qquad
S^\dagger S\ne I_4 .
$$

So $\bar\psi\psi$ is invariant and $\psi^\dagger\psi$ is not. The boost changes the density and leaves the scalar alone.

**It is the right transformation.** The defining property is that it carries the gammas into the Lorentz-transformed gammas,

$$
S^{-1}\gamma_{0}S=\cosh\omega\,\gamma_{0}+\sinh\omega\,\gamma_{3},
\qquad
S^{-1}\gamma_{3}S=\sinh\omega\,\gamma_{0}+\cosh\omega\,\gamma_{3},
\qquad
S^{-1}\gamma_{1,2}S=\gamma_{1,2},
$$

which is $\Lambda_{\mu}{}_\nu\gamma_{\nu}$ for the boost $(t,z)\mapsto(t\cosh\omega+z\sinh\omega,\ t\sinh\omega+z\cosh\omega)$. Both lines hold to $4.4\times10^{-16}$ in the check. This is what makes $S\psi$ a solution when $\psi$ is: the component equation $(\gamma_{\mu} p_\mu-m)\psi=0$, with $p_\mu$ the coefficients of $\tilde P_{\Phi}$, is carried into $(\gamma_{\mu} p'_\mu-m)S\psi=0$ because $S^{-1}\gamma_{\mu} S$ is the transformed gamma and $p'=\Lambda p$.

### The Column and the Four Numbers

**The column.** Applying the array to the rest column,

$$
u(p)=\sqrt m\,S(\omega)\begin{pmatrix}1\\0\\1\\0\end{pmatrix}
=\sqrt m\begin{pmatrix}e^{-\omega/2}\\0\\e^{+\omega/2}\\0\end{pmatrix}
=\begin{pmatrix}\sqrt{E-p}\\0\\\sqrt{E+p}\\0\end{pmatrix}
=\begin{pmatrix}0.894427\\0\\1.788854\\0\end{pmatrix},
$$

using $\sqrt m\,e^{-\omega/2}=\sqrt{m^2/(E+p)}=\sqrt{E-p}$ and $\sqrt m\,e^{+\omega/2}=\sqrt{E+p}$. The residual of $(\not p-m)u(p)$ is $4.6\times10^{-17}$: the column solves the equation at the new momentum, which the covariance identity guarantees and the numbers confirm.

**The entries are the two amplitudes of the corpus.** $\sqrt{E-p}=0.894427$ and $\sqrt{E+p}=1.788854$; their ratio is $2=e^{\omega}$, and their product is $m=1.6$. Those two facts — the amplitude ratio and the product — are the ones the biquaternionic solution reproduces below.

**What the four numbers mean, physically.** The upper entry is the left-handed amplitude and the lower the right-handed one. At rest both were $\sqrt m=1.264911$; after the boost the left-handed entry has shrunk to $0.894427=\sqrt m\,e^{-\omega/2}$ and the right-handed one has grown to $1.788854=\sqrt m\,e^{+\omega/2}$. Nothing else has changed: the spin-down entries are still zero, so the spin still points along $+\vec e_z$. This is the physical content of Question 1, and it is one sentence: a boost along the spin axis does not move the spin, it moves the chiral balance. The right-handed chirality is the one aligned with the helicity of a positive-helicity particle, so it is the one that survives in the ultra-relativistic limit; at $E/m=1.25$ the particle is only moderately relativistic and the ratio is $2$, not infinity.

**The norm.** $\|u(p)\|^2=(E-p)+(E+p)=2E=4$, against $2m=3.2$ at rest: the density is multiplied by $E/m=1.25$. The scalar $\bar uu=2m=3.2$ is unchanged, because $\bar uu=u^\dagger\gamma_{0}u$ and $\gamma_{0}$ swaps the two blocks, so the cross term $2\sqrt{(E-p)(E+p)}=2m$ is the only survivor. The two statements together are the standard one: density transforms as the time component of a four-vector, the scalar does not transform.

**The polarisation.** Two cases, both from the same array.

*Longitudinal.* The state is an eigenstate of $\Sigma_3$ at rest, and $[\Sigma_3,S]=0$ because $\Sigma_3=\mathrm{diag}(\sigma_3,\sigma_3)$ commutes with $\gamma_{0}\gamma_{3}=\mathrm{diag}(-\sigma_3,\sigma_3)$ entry by entry. Hence $\langle\Sigma_3\rangle=1$ before and after: the spin along the boost axis is untouched.

*Transverse.* Take the rest state polarised along $\vec e_x$,

$$
u_x(0)=\frac{\sqrt m}{\sqrt2}\begin{pmatrix}1\\1\\1\\1\end{pmatrix},
\qquad
\langle\Sigma_1\rangle=1 .
$$

After the boost the four entries are $\frac{\sqrt m}{\sqrt2}(e^{-\omega/2},e^{+\omega/2},e^{+\omega/2},e^{-\omega/2})$. Writing $a=e^{-\omega/2}$ and $b=e^{+\omega/2}$, the two interfering pairs contribute $ab$ each, so

$$
\langle\Sigma_1\rangle
=\frac{2\,(ab+ab)}{(a^2+b^2)+(a^2+b^2)}
=\frac{2ab}{a^2+b^2}
=\frac{2}{e^{\omega}+e^{-\omega}}
=\frac{1}{\cosh\omega}=\frac{m}{E}=0.8 .
$$

The transverse spin is diluted by $m/E$ and the longitudinal spin is not diluted at all. A boost along $\vec e_z$ is a rotation of the $t$-$z$ plane, and the spin components transverse to that plane are the ones the rotation shortens. This is the arithmetic content of the statement that spin is not a four-vector: there is no four-vector whose spatial part reduces to $\langle\vec\Sigma\rangle$, because the three components do not transform together.

The dilution is not a convention of the chiral basis. The transverse expectation $\langle\Sigma_1\rangle$ is the interference of the two chiral blocks, and the boost has changed their relative weight, so their interference is no longer maximal: it is reduced by exactly the ratio $2ab/(a^2+b^2)=1/\cosh\omega$. The same mismatch of the two blocks, composed over *two non-collinear* boosts, is what produces the Thomas–Wigner rotation; here, with a single boost, it appears as a pure loss of transverse polarisation while the longitudinal component is untouched.

**The chirality content, read as the value.** The two projectors $P_{L,R}=\frac12(I_4\mp\gamma_5)$ act on the chiral basis as the two blocks, so the weights are the squared norms of the blocks:

$$
\frac{\|P_Ru\|^2}{\|u\|^2}=\frac{E+p}{2E}=\frac{3.2}{4}=0.8,
\qquad
\frac{\|P_Lu\|^2}{\|u\|^2}=\frac{E-p}{2E}=\frac{0.8}{4}=0.2 .
$$

At rest the two were $\frac12$ and $\frac12$. The boost has moved $30\%$ of the norm from left to right, and the mass is what allows it: the ratio $\|P_R\|^2/\|P_L\|^2=(E+p)/(E-p)=4=e^{2\omega}$ is a function of $m$ through $E^2-p^2=m^2$. At $m=0$ the ratio is infinite, which is the statement that the chirality of a massless particle is a definite value and that of a massive one is not.

## The Equation in the Algebra

**The field is one element.** The corpus field is $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R\in\mathbb B$, and the two values are read by the frame's third direction: $\tilde X\vec e_z=-i\tilde X$ is value $L$, $\tilde X\vec e_z=+i\tilde X$ is value $R$ (*The Free Dirac Equation in Biquaternionic Form*, §*The Value Is a Rule*). A four-component column and a four-coefficient element carry the same four complex numbers; what differs is that one is a list a matrix multiplies and the other is an element the algebra multiplies.

**The equation.** The free equation is $\mathcal D(\tilde{\mathcal P})\tilde\Xi=m\tilde\Xi$, and every object in it is a multiplication by an element of the algebra: the derivative terms are left and right multiplications by units, and the mass is a left multiplication by a central scalar. No basis, no axis and no idempotent enters the equation; a basis enters when a solution is printed.

**The boost.** The mainstream array is $S=\cosh\frac{\omega}{2}\,\mathrm{id}+\sinh\frac{\omega}{2}\,\gamma_{0}\gamma_{3}$. In the corpus each gamma is a basis operator of the algebra, and the product is the two-sided multiplication by the axis unit, so the boost is the element-valued operator

$$
\boxed{\;\mathcal B_\omega=\cosh\frac{\omega}{2}\,\mathrm{id}+\sinh\frac{\omega}{2}\,L_{\vec e_z}R_{\vec e_z},
\qquad
\mathcal B_\omega\tilde X=\cosh\frac{\omega}{2}\,\tilde X+\sinh\frac{\omega}{2}\,\vec e_z\tilde X\vec e_z\;}
$$

**Why no one-sided multiplication can do it.** A left multiplication scales the two values by one and the same scalar; a right multiplication reverses the value; the boost scales the two values oppositely. So the boost is neither a left nor a right multiplication, and the two-sided operator above is the least object that does the job. This is the letter law: a left multiplication keeps the letter of its argument and never reads which value it acts on.

**The two values scale oppositely.** On a value-$L$ element the right factor $\vec e_z$ acts as $-i$ and on a value-$R$ element as $+i$, so

$$
\mathcal B_\omega\tilde X_L=e^{-\omega/2}\tilde X_L,
\qquad
\mathcal B_\omega\tilde X_R=e^{+\omega/2}\tilde X_R,
$$

which is the amplitude ratio $e^{\omega}$ the corpus writes, and the two weights $0.2$ and $0.8$ are the two squares.

**One formula, one substitution.** The mainstream array was $S=\cosh\frac{\omega}{2}+\sinh\frac{\omega}{2}\gamma_{0}\gamma_{3}$. In the corpus each gamma is a basis operator of the algebra (*The Dirac Transition: From the Gamma Matrices to the Free Biquaternionic Equation*, §*The Gammas as Basis Operators*), and the product $\gamma_{0}\gamma_{3}$ is a single basis operator too:

$$
\gamma_{0}\gamma_{3}
=\left(iL_{e_t}R_{\vec e_x}\right)\left(iL_{\vec e_z}R_{\vec e_y}\right)
=-\,L_{e_t\vec e_z}\,R_{\vec e_y\vec e_x}
=-\,L_{\vec e_z}\left(-R_{\vec e_z}\right)
=+L_{\vec e_z}R_{\vec e_z},
$$

where the two signs are the two standard facts of the regular representation: $e_t\vec e_z=\vec e_z$, and the right multiplications compose in the reverse order, $R_aR_b=R_{ba}$, because $(M\vec e_y)\vec e_x=M(\vec e_y\vec e_x)$ and $\vec e_y\vec e_x=-\vec e_z$ (*Matrix Representations Conventions*, §*The Right Family*). As an action on an element,

**The frame is a double cover.** The element is carried by $\mathrm{SL}(2,\mathbb C)$ and not by $\mathrm{SO}(1,3)$: a rotation by $2\pi$ is $U(2\pi)=-e_t$, which acts as $-1$ in the left slot, $+1$ in the right slot and $+1$ by conjugation. That sign is what makes the field spinorial, and no change of basis removes it.

## The Solution in the Oriented Orthonormal Basis

**The basis.** At this axis $\vec u_{\mathrm r}=\vec e_z$, $\vec u_2=\vec e_x$, $\vec u_3=\vec e_y$, and the basis is $\bigl(e_t,\,i\vec e_z,\,i\vec e_x,\,i\vec e_y\bigr)$: four Hermitian elements, orthonormal for the scalar form, $\mathrm{Gram}=\mathrm{diag}(1,1,1,1)$. The element is

$$
\tilde\Xi=a\,e_t+b\,i\vec e_z+c\,i\vec e_x+d\,i\vec e_y .
$$

**The change of coordinates.** With the column of §*The Column and the Four Numbers* written $(a_P,c_P,b_P,d_P)$,

$$
\begin{pmatrix}a_P\\ c_P\\ b_P\\ d_P\end{pmatrix}
=\begin{pmatrix}1&1&0&0\\0&0&1&i\\0&0&1&-i\\1&-1&0&0\end{pmatrix}
\begin{pmatrix}a\\ b\\ c\\ d\end{pmatrix},
\qquad
\det=4i,
$$

with inverse $a=\tfrac12(a_P+d_P)$, $b=\tfrac12(a_P-d_P)$, $c=\tfrac12(c_P+b_P)$, $d=\tfrac i2(b_P-c_P)$. The four coordinates are the same four numbers of §*The Column and the Four Numbers*, read in this basis.

**The two states.** The rest element is $(a,b,c,d)=\frac{\sqrt{10}}{5}(1,\,1,\,1,\,i)$ and the boosted one is

| state | $a$ | $b$ | $c$ | $d$ |
|---|---|---|---|---|
| at rest | $0.632456$ | $0.632456$ | $0.632456$ | $0.632456\,i$ |
| boosted | $0.447214$ | $0.447214$ | $0.894427$ | $0.894427\,i$ |

with the closed forms $a=b=\frac{\sqrt5}{5}$, $c=\frac{2\sqrt5}{5}$, $d=\frac{2\sqrt5}{5}i$ after the boost.

**The equation, in this basis.** With $\mathcal{D}=iE\,R_{\vec u_2}-ip\,L_{\vec e_z}R_{\vec u_3}$, the residual of $(\mathcal{D}-m\,\mathrm{id})\tilde\Xi$ on the boosted row is $0$ — exactly, every entry, because only integers and the two square roots enter.

**The boost, read as two sums.** The inverse above turns the four coordinates into the two amplitudes of the case:

$$
a+b=\sqrt{E-p}=\frac{2}{\sqrt5}=0.894427,\qquad
c-id=\sqrt{E+p}=\frac{4}{\sqrt5}=1.788854,
$$

so at rest both sums equal $\sqrt m=1.264911$ and after the boost the first has fallen to $\sqrt{E-p}$ and the second has risen to $\sqrt{E+p}$, a ratio of $e^{\omega}=2$. The two amplitudes of the corpus are the two sums of this basis, and the rapidity is the logarithm of their ratio.

**The values, and what the boost does to them.** The value is the axis condition $-iR_{\vec u}\tilde\Xi=\pm\tilde\Xi$, which in the basis $\bigl(e_t,\,i\vec e_z,\,i\vec e_x,\,i\vec e_y\bigr)$ reads $b=a$, $d=-ic$ for $V_+$ and $b=-a$, $d=ic$ for $V_-$; **neither holds on either row**: both states have $d=+ic$, so both lie in no value at all, which is what $\{\mathcal{D},C\}=0$ with $m\ne0$ requires. What both rows do satisfy is $b=a$ together with $d=+ic$, that is $\vec u_{\mathrm r}\tilde\Xi=-i\tilde\Xi$: the spin condition, a statement about *left* multiplication by the axis, and left multiplication is what a boost along that axis leaves alone. The boost therefore keeps the spin along $\vec u_{\mathrm r}$ and moves the weight between the two values, which is the amplitude ratio in one sentence. The two chiral weights are

$$
|a_+|^2+|c_+|^2=\bigl|\tfrac{a+b}{2}\bigr|^2+\bigl|\tfrac{c+id}{2}\bigr|^2=0.2,
\qquad
|a_-|^2+|c_-|^2=\bigl|\tfrac{a-b}{2}\bigr|^2+\bigl|\tfrac{c-id}{2}\bigr|^2=0.8,
$$

which are $\|P_Lu\|^2/\|u\|^2$ and $\|P_Ru\|^2/\|u\|^2$ of the column.

**The bilinears, from this basis.** In this basis every element has $|B_k|^2=2$, so the density carries the Gram factor and reads $j_0=\sum_k|B_k|^2|a_k|^2=2\sum_k|a_k|^2$; the current is diagonal as well,

$$
j_0=2\sum_k|a_k|^2=2\bigl(0.2+0.2+0.8+0.8\bigr)=4,\qquad
j_3=2\bigl(-|a|^2-|b|^2+|c|^2+|d|^2\bigr)=2\bigl(1.2\bigr)=2.4,
$$

so $j_3/j_0=p/E=0.6$ and $j_0=2E=4$, and the scalar is $\bar uu=j_0\,m/E=3.2$: the density and the invariant differ by exactly the factor $E/m$, and both are read off the same four squares.

### The Solution in the Coefficient Basis

**Why this basis is the test.** The coefficient basis is $e_t,\vec e_x,\vec e_y,\vec e_z$ with complex coordinates — the basis the article has used all along to *print* elements, and which this section uses to *solve* the problem. It is the least adapted of the four on every count a basis can be adapted on: no element of it is Hermitian, so a Hermitian state has one real and three imaginary coordinates; the symmetric form $\mathrm{Sc}(AB)$ is indefinite on it, with signature $(1,3)$; its real coordinates span the quaternion subalgebra $\mathbb{H}$ and not the Hermitian sector; and it holds the axis element $\vec e_z$ itself, in the fourth slot, rather than a Hermitian unit built from it in the second. If the boost solves here, with the same four numbers, then nothing in the problem depends on the basis being Hermitian, on its slots being ordered for the axis, or on its real form — which is the precise sense in which the problem can be solved in any orthonormal basis with complex coordinates (*The Dirac Equation in an Oriented Orthonormal Basis*, §*Any Oriented Orthonormal Basis, and Why the Coordinates Are Complex*).

**The coordinates.** With the column of §*The Column and the Four Numbers* written $(a_P,c_P,b_P,d_P)$,

$$
\begin{pmatrix}a\\ b\\ c\\ d\end{pmatrix}
=\begin{pmatrix}\tfrac12&0&0&\tfrac12\\[2pt] 0&\tfrac i2&\tfrac i2&0\\[2pt] 0&\tfrac12&-\tfrac12&0\\[2pt] \tfrac i2&0&0&-\tfrac i2\end{pmatrix}
\begin{pmatrix}a_P\\ c_P\\ b_P\\ d_P\end{pmatrix},
\qquad
a_P=a-id,\quad c_P=c-ib,\quad b_P=-c-ib,\quad d_P=a+id,
$$

with $\det=-\tfrac14$ — real, where the passage to the oriented basis had $\det=4i$. The coordinates are the column of §*The Column and the Four Numbers* pushed through this matrix, and the element is $\tilde\Xi=a\,e_t+b\,\vec e_x+c\,\vec e_y+d\,\vec e_z$.

**The two states.** The rest element is $\frac{\sqrt{10}}{5}(1,\,i,\,-1,\,i)$ and the boosted one is

| state | $a$ | $b$ | $c$ | $d$ |
|---|---|---|---|---|
| at rest | $\frac{\sqrt{10}}{5}=0.632456$ | $\frac{\sqrt{10}}{5}i=0.632456\,i$ | $-\frac{\sqrt{10}}{5}=-0.632456$ | $\frac{\sqrt{10}}{5}i=0.632456\,i$ |
| boosted | $\frac{\sqrt{E-p}}{2}=0.447214$ | $\frac{i\sqrt{E+p}}{2}=0.894427\,i$ | $-\frac{\sqrt{E+p}}{2}=-0.894427$ | $\frac{i\sqrt{E-p}}{2}=0.447214\,i$ |

**The equation, in this basis.** With $\mathcal{D}=iE\,R_{\vec e_x}-ip\,L_{\vec e_z}R_{\vec e_y}$ unchanged — the operator is not a property of the basis — the residual of $(\mathcal{D}-m\,\mathrm{id})\tilde\Xi$ on the boosted row is $2.2\times10^{-16}$, zero to machine precision and nothing else, since only integers and the two square roots enter the arithmetic.

**The boost, and its array.** The operator is still $\mathcal B_\omega=\cosh\frac{\omega}{2}\,\mathrm{id}+\sinh\frac{\omega}{2}\,L_{\vec e_z}R_{\vec e_z}$, and here its second term is diagonal and its signs are readable: $\vec e_z$ commutes with $e_t$ and with $\vec e_z$ and anticommutes with $\vec e_x$ and $\vec e_y$, so

$$
L_{\vec e_z}R_{\vec e_z}=\mathrm{diag}(-1,\,+1,\,+1,\,-1),
\qquad
\mathcal B_\omega=\mathrm{diag}\!\left(e^{-\omega/2},\,e^{+\omega/2},\,e^{+\omega/2},\,e^{-\omega/2}\right)
=\mathrm{diag}\!\left(\tfrac{1}{\sqrt2},\,\sqrt2,\,\sqrt2,\,\tfrac{1}{\sqrt2}\right).
$$

That array is $S(\omega)$ of the chiral column *entry for entry*, not a permutation of it: the coefficient basis contains $\vec e_z$ itself, and the operator multiplies by $\vec e_z$ on both sides, so the four basis elements are its eigenvectors with signs $(-,+,+,-)$, which is $\mathrm{diag}(-\sigma_3,\sigma_3)$ read on the four coordinate slots. The coincidence of the two arrays does not identify the two notations — the coordinates of the state are not the entries of the column, they are the column pushed through the matrix of determinant $-\tfrac14$.

**The spin condition, and the two values, as two pair relations.** The condition $\vec e_z\tilde\Xi=-i\tilde\Xi$ and the two values $\tilde\Xi\vec e_z=\mp i\tilde\Xi$ read in this basis are statements about the two coordinate pairs $(a,d)$ and $(b,c)$:

| condition | pair $(a,d)$ | pair $(b,c)$ |
|---|---|---|
| spin along $\vec e_z$, $\vec e_z\tilde\Xi=-i\tilde\Xi$ | $d=ia$ | $c=ib$ |
| value $L$, $\tilde\Xi\vec e_z=-i\tilde\Xi$ | $d=ia$ | $c=-ib$ |
| value $R$, $\tilde\Xi\vec e_z=+i\tilde\Xi$ | $d=-ia$ | $c=+ib$ |

Both states of the two-state table satisfy the first line and neither of the other two: the $t$–$z$ pair carries $+i$ and so does the $x$–$y$ pair, which is what the spin condition asks and what neither value permits. The spin condition has a second consequence worth naming: it makes the two members of each pair equal in modulus, so the four complex coordinates carry only two real numbers, and those two are the amplitudes.

**The amplitudes are twice the moduli of the pairs.** $2|a|=2|d|=\sqrt{E-p}=0.894427$ and $2|b|=2|c|=\sqrt{E+p}=1.788854$, both equal to $\sqrt m$ at rest. The boost multiplies one pair by $e^{-\omega/2}$ and the other by $e^{+\omega/2}$, so the two amplitudes move by $1/\sqrt2$ and $\sqrt2$ and their ratio is $e^{\omega}=2$: the rapidity is still the logarithm of a ratio of amplitudes, and the amplitudes are still $\sqrt{E\mp p}$, read here as twice the modulus of a coordinate.

**The bilinears, as a pair balance.** In this basis

$$
j_0=2\sum_k|a_k|^2=4,\qquad
j_3=2\bigl(-|a|^2+|b|^2+|c|^2-|d|^2\bigr)=2\bigl(-0.2+0.8+0.8-0.2\bigr)=2.4,
$$

so $j_3/j_0=p/E=0.6$ and $j_0=2E=4$. The pattern of signs is $(-,+,+,-)$: the current is the *spatial* pair $(b,c)$ against the *time-axis* pair $(a,d)$, which is what a current along $\vec e_z$ is, and the density is the sum of the four squares. The scalar follows from the ratio, $\bar uu=j_0\,m/E=3.2$, and the chiral weights from the same ratio, $P_R=\tfrac12(1+j_3/j_0)=0.8$ and $P_L=0.2$.

**What this reading adds.** It is the test, and it passes: the four answers of §*The Problem* come out here in a basis that shares no structural feature with the problem. What the coefficient basis does buy is the plainest of the four readings — the density is four squares, the current is a difference of two pair-norms with the signs of the axis, and the state is two amplitudes — at the price of the zeros: the values read here as the relations $c=\mp ib$, and no coordinate of a free state vanishes. That trade is the honest content of the claim that the physics is basis-free: each basis makes one thing trivial and another thing opaque, and the four numbers are the same in all of them.

## The Solution in the Peirce Bispinor Basis

This section is a reading of the results above in the older coordinates; it is an example of a basis, it is not part of the argument, and nothing above it depends on the choice.

### The Element and the Dictionary

**The dictionary used below.** Expand the element in the Peirce frame of the declared axis,

$$
\tilde\Pi_{\mathrm{id},++}=\frac{e_t+ i\vec e_z}{2},
\qquad
\vec\Pi_{\mathrm{nil},-+}=\frac{i\vec e_x+\vec e_y}{2}\in S_+,
\qquad
\vec\Pi_{\mathrm{nil},+-}=\frac{i\vec e_x-\vec e_y}{2}\in S_-,
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\frac{e_t- i\vec e_z}{2},
\qquad
\vec\Pi_{\mathrm{nil},-+}=\frac{i\vec e_x+\vec e_y}{2}\in S_+,
\qquad
\vec\Pi_{\mathrm{nil},+-}=\frac{i\vec e_x-\vec e_y}{2}\in S_-,
$$

with $\tilde\Xi_L=a\tilde\Pi_{\mathrm{id},++}+c\vec\Pi_{\mathrm{nil},-+}$ and $\tilde\Xi_R=b\vec\Pi_{\mathrm{nil},+-}+d\tilde\Pi_{\mathrm{id},--}$. Then

$$
(a,\,c,\,b,\,d)\;=\;(\xi_1,\,\xi_2,\,\chi_1,\,\chi_2),
$$

the four Peirce coordinates are the four entries of the chiral column. This is not a convention chosen here: it is a computation, and it is checked in §*Checks* on a random element at a momentum with all three components nonzero, where the two sides agree to $1.4\times10^{-15}$. The same check shows that the action $\mathcal D(\tilde{\mathcal P})$ of *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit* reproduces $\not p$ entry by entry in that dictionary, at the same residual. The dictionary is therefore an isomorphism of the two equations and not only of the two lists of four numbers.

**The rest element.** The rest column $\sqrt m(1,0,1,0)$ is

$$
\tilde\Xi_0=\sqrt m\left(\tilde\Pi_{\mathrm{id},++}+\vec\Pi_{\mathrm{nil},+-}\right)
=\sqrt m\left(0.5,\ 0.5i,\ -0.5,\ 0.5i\right)
=\left(0.632456,\ 0.632456i,\ -0.632456,\ 0.632456i\right)
$$

in the coefficient basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$. The element mixes one basis element of each value, which is what a massive spinor must do; the two values are the two values, and at rest their weights are equal.

### The Boost as a Basis Operator

**One substitution.** The mainstream array was $S=\cosh\frac{\omega}{2}+\sinh\frac{\omega}{2}\gamma_{0}\gamma_{3}$, and the identity $\gamma_{0}\gamma_{3}=+L_{\vec e_z}R_{\vec e_z}$ is stated in §*The Equation in the Algebra*; here it is used and not derived.

$$
\left(L_{\vec e_z}R_{\vec e_z}\right)\tilde X=\vec e_z\,\tilde X\,\vec e_z ,
$$

**As an action on an element,** $L_{\vec e_z}R_{\vec e_z}$ is a left and a right multiplication by the axis unit. Its Peirce array, printed in §*Checks*, is $\mathrm{diag}(-1,+1,+1,-1)$, which is the array of $\gamma_{0}\gamma_{3}$ in the chiral basis; the operator and the array are the same object in this frame, and the equality is a computation. So the boost operator of the corpus is

$$
\boxed{\;\mathcal B_\omega=\cosh\frac{\omega}{2}\,\mathrm{id}+\sinh\frac{\omega}{2}\,L_{\vec e_z}R_{\vec e_z},
\qquad
\mathcal B_\omega\tilde X=\cosh\frac{\omega}{2}\,\tilde X+\sinh\frac{\omega}{2}\,\vec e_z\tilde X\vec e_z\;}
$$

and it is the mainstream formula with one object replaced: $\gamma_{0}\gamma_{3}$ becomes the two-sided multiplication by $\vec e_z$ on both sides. Nothing else changes.

**Two pure tensors.** The identity is $L_{e_t}R_{e_t}$, so $\mathcal B_\omega=\cosh\frac{\omega}{2}L_{e_t}R_{e_t}+\sinh\frac{\omega}{2}L_{\vec e_z}R_{\vec e_z}$ is a sum of two pure tensors: one left factor and one right factor in each term, and two terms. This is the same shape as the momentum contraction $\mathcal D(\tilde{\mathcal P})$, which is also a sum of pure tensors, and it is not the shape of a single multiplication by an element. That difference is the content of the next paragraph.

**Why no one-sided multiplication can do it.** On the four Peirce coordinates the boost acts as the array $\mathrm{diag}(a,b,b,a)$ with $a=e^{-\omega/2}$ and $b=e^{+\omega/2}$. A left multiplication by an element scales the two *rows* of the array, so it acts as $\mathrm{diag}(a,a,b,b)$; a right multiplication scales the two *columns*, so it acts as $\mathrm{diag}(a,b,a,b)$. The two patterns coincide with $\mathrm{diag}(a,b,b,a)$ only when $a=b$, that is only for the identity. Hence the boost is not a multiplication by an element on either side, and the element-valued operator $\mathcal B_\omega$ above is the least object that does the job.

**What the corpus writes instead.** The boost is stored in the amplitudes. A positive-frequency solution of momentum $p$ is $\tilde w_+=a_+\tilde\zeta_{R+}+b_+\tilde\zeta_{L+}$ with $a_+^2=E+p$ and $b_+^2=E-p$, so $a_+/b_+=e^{\omega}=\sqrt{(E+p)/(E-p)}$: the rapidity is the logarithm of the amplitude ratio, $\omega=\ln(a_+/b_+)$. Because no one-sided multiplication can change that ratio while keeping each amplitude in its own value, the ratio is the only place the boost can be read, and that is why the corpus writes a boost as a ratio of amplitudes rather than as a transformation of the field.

### The Numbers

**The rest element, boosted.** Applying $\mathcal B_\omega$ to $\tilde\Xi_0$ with $\cosh\frac{\omega}{2}=1.060660$ and $\sinh\frac{\omega}{2}=0.353553$:

$$
\mathcal B_\omega\tilde\Xi_0
=1.060660\,\tilde\Xi_0+0.353553\,\vec e_z\tilde\Xi_0\vec e_z
=\left(0.447214,\ 0.894427i,\ -0.894427,\ 0.447214i\right).
$$

The residual against the element built directly from the column $\sqrt m\,S\psi_0$ is $4.4\times10^{-16}$. In Peirce coordinates the result is $(0.894427,\,0,\,1.788854,\,0)$, which is the column of §*The Column and the Four Numbers*.

**The array of the operator.** Applied to the four Peirce basis elements, $\mathcal B_\omega$ returns

$$
\mathrm{diag}\!\left(\frac{1}{\sqrt2},\ \sqrt2,\ \sqrt2,\ \frac{1}{\sqrt2}\right)
=\mathrm{diag}\!\left(e^{-\omega/2},\ e^{+\omega/2},\ e^{+\omega/2},\ e^{-\omega/2}\right),
$$

which is $S(\omega)$ entry by entry, at $2.2\times10^{-16}$. So the corpus operator and the mainstream array are the same four numbers, and the equality is a computation and not an identification by hand.

**The group.** $\mathcal B_{\omega_1}\mathcal B_{\omega_2}=\mathcal B_{\omega_1+\omega_2}$ exactly, because $\cosh$ and $\sinh$ add and $(L_{\vec e_z}R_{\vec e_z})^2=\mathrm{id}$: the square is $(-\vec e_z\vec e_z)(-\vec e_z\vec e_z)$ in each factor, and each factor is $+1$ on the element. The check is exact to the last bit, because no square root enters. In particular $\mathcal B_\omega^{-1}=\mathcal B_{-\omega}$, so the boost is invertible and the inverse is the boost of the opposite rapidity.

**The two values.** On a value-$L$ element the right factor $\vec e_z$ acts as $-i$ and on a value-$R$ element as $+i$, so

$$
\mathcal B_\omega\tilde X_L=e^{-\omega/2}\tilde X_L,
\qquad
\mathcal B_\omega\tilde X_R=e^{+\omega/2}\tilde X_R .
$$

The boost scales the two values oppositely, which is the amplitude ratio $e^{\omega}$ of the corpus, and the two weights of the column, $0.2$ and $0.8$, are the two squares. A left multiplication would scale both values by the same scalar; only the two-sided operator can do this.

**The pairing.** The Dirac pairing of the corpus is invariant:

$$
\langle\tilde\Xi_0,\tilde\Xi_0\rangle_{\mathrm D}=3.2=2m,
\qquad
\langle\mathcal B_\omega\tilde\Xi_0,\mathcal B_\omega\tilde\Xi_0\rangle_{\mathrm D}=3.2,
$$

and the equality is exact. The Hermitian product $2\,\mathrm{Sc}(\tilde\Xi^*\tilde\Xi)$ is not invariant: it is $2m=3.2$ at rest and $2E=4.0$ after the boost, the factor $E/m$ of the column. The corpus carries both quantities, and they are the two the mainstream calls $\bar uu$ and $u^\dagger u$.

## The Four Answers, Side by Side

**The same numbers, four times.** The column is $(\sqrt{E-p},0,\sqrt{E+p},0)$; the element is $\mathcal B_\omega\tilde\Xi_0$, whose Peirce coordinates are those same four numbers; the same element in the oriented basis of §*The Solution in the Oriented Orthonormal Basis* is $(0.447214,\ 0.447214,\ 0.894427,\ 0.894427\,i)$, whose two sums $a+b=0.894427$ and $c-id=1.788854$ are $\sqrt{E-p}$ and $\sqrt{E+p}$ again; and in the coefficient basis of §*The Solution in the Coefficient Basis* it is $(0.447214,\ 0.894427\,i,\ -0.894427,\ 0.447214\,i)$, whose pair moduli $2|a|$ and $2|b|$ are the same two amplitudes. The agreement is not an accident: the dictionary of §*The Element and the Dictionary* is an isomorphism of the equations, checked at a generic momentum, the Peirce array of the boost operator is the boost array $S(\omega)$ entry by entry, the oriented-basis array is the same array with its two halves permuted, and the coefficient-basis array is the same array with nothing permuted at all. The four computations are the same linear map written in four bases.

| quantity | Dirac column | element $\tilde\Xi$, Peirce | oriented basis | coefficient basis | physical meaning |
|---|---|---|---|---|---|
| spinor after the boost | $(\sqrt{E-p},0,\sqrt{E+p},0)$ | $\mathcal B_\omega\tilde\Xi_0$, Peirce $(0.894427,\,0,\,1.788854,\,0)$ | $(0.447214,\ 0.447214,\ 0.894427,\ 0.894427\,i)$ | $(0.447214,\ 0.894427\,i,\ -0.894427,\ 0.447214\,i)$ | the four amplitudes; only the chiral balance changed |
| longitudinal spin $\langle\Sigma_3\rangle$ | $1$ | $1$ | $1$, from $b=a$: the pair weights are $0.4$ and $1.6$ | $1$, from $d=ia$ and $c=ib$: the two pairs are equal in modulus | a collinear boost cannot rotate the spin off its axis |
| transverse spin $\langle\Sigma_1\rangle$ | $m/E=0.8$ | $m/E=0.8$ | $0.8=2\sqrt{0.2\cdot0.8}$, the interference of the two value amplitudes | $0.8=2\lvert a\rvert\lvert b\rvert/(\lvert a\rvert^2+\lvert b\rvert^2)$, the interference of the two pairs | spin is not a four-vector; the transverse part is diluted |
| density $u^\dagger u$ | $2E=4$ | $2\,\mathrm{Sc}(\tilde\Xi^*\tilde\Xi)=4$ | $2\sum_k\lvert a_k\rvert^2=4$ | $2\sum_k\lvert a_k\rvert^2=4$ | a density is the time component of a four-current |
| scalar $\bar uu$ | $2m=3.2$ | Dirac pairing $=3.2$ | $j_0\,m/E=3.2$ | $2\,\mathrm{Sc}(\tilde\Xi^*\tilde\Xi\,i\vec e_x)=3.2$ | the Lorentz-invariant mass term |
| right-handed weight | $(E+p)/2E=0.8$ | $a_+^2/(a_+^2+b_+^2)=0.8$ | $\lvert a_-\rvert^2+\lvert c_-\rvert^2=0.8$ | $\tfrac12(1+j_3/j_0)=0.8$ | the value is frame-dependent when $m\ne0$ |
| left-handed weight | $(E-p)/2E=0.2$ | $b_+^2/(a_+^2+b_+^2)=0.2$ | $\lvert a_+\rvert^2+\lvert c_+\rvert^2=0.2$ | $\tfrac12(1-j_3/j_0)=0.2$ | the complement of the row above |
| amplitude ratio | $e^{\omega}=2$ | $a_+/b_+=2$ | $(c-id)/(a+b)=2$ | $2\lvert b\rvert/2\lvert a\rvert=2$ | the rapidity is the logarithm of this ratio |
| boost array | $S(\omega)$ | $\mathrm{diag}(e^{-\omega/2},\,e^{+\omega/2},\,e^{+\omega/2},\,e^{-\omega/2})$ | $\mathrm{diag}(e^{-\omega/2},\,e^{-\omega/2},\,e^{+\omega/2},\,e^{+\omega/2})$ | $\mathrm{diag}(e^{-\omega/2},\,e^{+\omega/2},\,e^{+\omega/2},\,e^{-\omega/2})=S(\omega)$ | one operator, four displays |

with $a_\pm=\tfrac12(a\pm b)$ and $c_\pm=\tfrac12(c\pm id)$ the two values in the oriented coordinates, and $a,b,c,d$ in the last column the coefficient-basis coordinates of §*The Solution in the Coefficient Basis* — the same letters for a different basis, which is why every entry there is a statement about pairs and moduli rather than about slots.

**Why the four must agree.** The column and the element carry the same four complex numbers, and the dictionaries between the four notations are linear and invertible: the Peirce coordinates of an element are the entries of the column, the action $\mathcal D(\tilde{\mathcal P})$ is $\not p$ entry by entry, the two-sided operator $\mathcal B_\omega$ has the array $S(\omega)$, and the change matrices are $\det=4i$ to the oriented coordinates and $\det=-\tfrac14$ to the coefficient ones. A boost is a linear map, and a linear map is the same map in any faithful representation. If any row of the table above differed, the difference would be an error of implementation — a wrong dictionary, a misplaced sign in one of the Peirce products, a missing factor of $\tfrac12$ in the $\cosh$, an exchanged $\vec e_x$ and $\vec e_y$ in the third basis, a factor $i$ dropped between the pairs in the fourth — and not a physical effect. That is what makes the other three computations worth doing: each exercises a different piece of machinery and returns the same four numbers to the last printed digit.

**What each form makes easy.** The column makes the covariance transparent: one identity, $S^{-1}\gamma_{\mu} S=\Lambda_{\mu}{}_{\nu}\gamma_{\nu}$, and every question about the boost is a question about that identity. The element makes the *structure* transparent: the boost is a two-sided operator, it scales the two values oppositely, and there is no one-sided multiplication that could do it, which is a statement about the algebra and not about any array. The oriented basis makes the *bookkeeping* transparent: the boost is diagonal, $\mathrm{diag}(e^{-\omega/2},e^{-\omega/2},e^{+\omega/2},e^{+\omega/2})$, the density is a sum of four squares, and the current is the same sum with the sign of the first pair reversed, so the two quantities of the problem are read from the four coordinates without an array at all. The coefficient basis makes the *current* transparent: it is the spatial pair minus the time-axis pair, $\lvert b\rvert^2+\lvert c\rvert^2-\lvert a\rvert^2-\lvert d\rvert^2$, which is what a current along $\vec e_z$ is; and it is the one of the four whose array is $S(\omega)$ while its coordinates are *not* the column's entries, which is the cleanest display of the fact that the array and the four numbers are different objects.

## Checks

All numbers were recomputed in the coefficient basis over $\mathbb C$, with the units represented by $2\times2$ matrices and left and right multiplication built as $4\times4$ matrices. Residuals are Euclidean maxima; "exact" means the difference is zero in double precision because only integers and half-integers enter.

| statement | residual |
|---|---|
| $S^{-1}\gamma_{0}S=\cosh\omega\,\gamma_{0}+\sinh\omega\,\gamma_{3}$ | $4.4\times10^{-16}$ |
| $S^{-1}\gamma_{3}S=\sinh\omega\,\gamma_{0}+\cosh\omega\,\gamma_{3}$ | $4.4\times10^{-16}$ |
| $S^{-1}\gamma_{1,2}S=\gamma_{1,2}$ | $2.2\times10^{-16}$ |
| $S^{-1}S=I_4$ | $2.2\times10^{-16}$ |
| $S^\dagger\gamma_{0}S=\gamma_{0}$ | $2.2\times10^{-16}$ |
| $[\Sigma_3,S]=0$ | $0$ |
| $(\not p-m)u(p)=0$, $u(p)=\sqrt m\,S\psi_0$ | $4.6\times10^{-17}$ |
| $(\not p+m)v(p)=0$, $v(p)=\sqrt m\,S\psi_{-,0}$ | $4.4\times10^{-16}$ |
| $\mathcal B_\omega\tilde\Xi_0$ equals the element of the column | $4.4\times10^{-16}$ |
| Peirce array of $\mathcal B_\omega$ equals $S(\omega)$ | $2.2\times10^{-16}$ |
| Peirce array of $L_{\vec e_z}R_{\vec e_z}$ equals $\gamma_{0}\gamma_{3}$ | $0$ |
| $\mathcal B_{\omega_1}\mathcal B_{\omega_2}=\mathcal B_{\omega_1+\omega_2}$ | $0$ |
| $\langle\mathcal B\tilde\Xi_0,\mathcal B\tilde\Xi_0\rangle_{\mathrm D}=\langle\tilde\Xi_0,\tilde\Xi_0\rangle_{\mathrm D}$ | $4\times10^{-16}$ |
| Peirce coordinates equal the chiral column, generic $\vec p$ | $1.4\times10^{-15}$ |
| $\mathrm{col}(\mathcal D\tilde X)=\not p\,\mathrm{col}(\tilde X)$, generic $\vec p$ | $1.4\times10^{-15}$ |
| coefficient coordinates equal the Peirce column through the change of $\det=-\tfrac14$ | $0$ |
| $(\mathcal D-m\,\mathrm{id})\tilde\Xi=0$ in the coefficient basis, boosted row | $2.2\times10^{-16}$ |
| coefficient array of $\mathcal B_\omega$ equals $S(\omega)$ entry for entry | $2.2\times10^{-16}$ |
| spin condition $d=ia$, $c=ib$ in the coefficient basis, both rows | $0$ |
| $2\lvert a\rvert=\sqrt{E-p}$ and $2\lvert b\rvert=\sqrt{E+p}$ after the boost | $2.2\times10^{-16}$ |
| $j_3/j_0=p/E$ in the coefficient basis | $0$ |
| transverse spin $2\lvert a\rvert\lvert b\rvert/(\lvert a\rvert^2+\lvert b\rvert^2)=m/E$ | $2.2\times10^{-16}$ |

## Summary

A spin-$\frac12$ particle of mass $m=\frac85$ at rest, polarised along $+\vec e_z$, is boosted along that axis to momentum $p=\frac65$, energy $E=2$ and rapidity $\omega=\ln2$. The problem is solved four times — the four-component column, the corpus's element $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$, the oriented orthonormal basis and the coefficient basis — with one set of numbers: the column $(\sqrt{E-p},0,\sqrt{E+p},0)$, longitudinal spin $1$, transverse spin $m/E=\frac45$, density $2E=4$, scalar $\bar uu=2m=3.2$, chiral fractions $P_R=0.8$ and $P_L=0.2$, and the amplitude ratio $e^{\omega}=2$. The boost is the two-sided operator $\mathcal B_\omega=\cosh\frac{\omega}{2}\,\mathrm{id}+\sinh\frac{\omega}{2}\,L_{\vec e_z}R_{\vec e_z}$, whose array is $S(\omega)$: it scales the two values oppositely, and no one-sided multiplication does so. The spin stays on the axis under a collinear boost; only the transverse part is diluted, to $m/E$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\omega$ | rapidity, $\cosh\omega=E/m$, $\sinh\omega=p/m$ |
| $S(\omega)$ | $\exp(\frac{\omega}{2}\gamma_{0}\gamma_{3})=\cosh\frac{\omega}{2}+\sinh\frac{\omega}{2}\gamma_{0}\gamma_{3}$ |
| $\Sigma_k$ | $\mathrm{diag}(\sigma_k,\sigma_k)$; $\Sigma_3=i\gamma_{1}\gamma_{2}$ |
| $P_{L,R}$ | $\frac12(I_4\mp\gamma_5)$; the two blocks of the chiral column |
| $\tilde\Xi_0$ | the rest element, $\sqrt m(\tilde\Pi_{\mathrm{id},++}+\vec\Pi_{\mathrm{nil},+-})$ |
| $\mathcal B_\omega$ | $\cosh\frac{\omega}{2}\,\mathrm{id}+\sinh\frac{\omega}{2}L_{\vec e_z}R_{\vec e_z}$ |
| $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$, $\vec\Pi_{\mathrm{nil},+-},\quad \vec\Pi_{\mathrm{nil},-+}$ | the Peirce frame of the declared axis |
| $\langle\,,\rangle_{\mathrm D}$ | $2\,\mathrm{Sc}(\tilde X^*\tilde Y\,i\vec e_x)$, the Dirac pairing |

## Further Reading

- [The Dirac Equation in an Oriented Orthonormal Basis](the-dirac-equation-in-an-oriented-orthonormal-basis.html), for the naming of the oriented orthonormal basis, its four Hermitian units, its Gram matrix and the change of coordinates used in §*The Solution in the Oriented Orthonormal Basis*.

*Matrix Representations Conventions* for the chiral basis, the gammas and the Peirce frame; *Algebra and Element Conventions* for the units and the conjugations; *Frame and Metric Conventions* for the metric and the declared axis; *Operator and Calculus Conventions* for the plane-wave symbol.

*The Free Dirac Equation in Biquaternionic Form* for the value test and the chiral pair; *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit* for the plane-wave amplitudes $a_\pm^2=E\pm|\vec p|$ and the pairing; *The Dirac Transition: From the Gamma Matrices to the Free Biquaternionic Equation* for the gammas as basis operators and for $\mathcal D(\tilde{\mathcal P})$.

*Worked Case: The Two Components, the Two Ideals and the Norm* for the Peirce coordinates of the two values; *Boosts and Rotations Commute on Collinear Axes* for the composition of two collinear boosts and the rapidity addition this article's group law reproduces.

*A Fermion at a Potential Step* and *The Velocity of a Dirac Electron* for the other two one-parameter problems, solved in the same four notations and with the same dictionary.
