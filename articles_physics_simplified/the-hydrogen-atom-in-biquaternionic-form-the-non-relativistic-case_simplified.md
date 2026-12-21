# __The Hydrogen Atom in Biquaternionic Form: The Non-Relativistic Case (simplified)__

----> <a href="../articles_physics/the-hydrogen-atom-in-biquaternionic-form-the-non-relativistic-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The non-relativistic Coulomb Hamiltonian $H=[-\frac{1}{8\pi^2 m}\Delta_\Phi-\frac{\kappa}{r}]e_t=h_te_t$ is a central scalar with vanishing vector part, so the spin is a spectator and the biquaternion equation reduces componentwise to two identical copies of the standard Coulomb Schrödinger equation — the spectrum $E_n=-\frac{m\kappa^{2}}{2\frac{1}{4\pi^{2}}n^{2}}$ is transcribed exactly and nothing beyond it is predicted.

**Symbols:** $m$ the mass; $\kappa=\frac{Ze^{2}}{4\pi}$ the Coulomb strength; $r$ the radius; $\nu_m=m$ the mass wave number; $\tilde p=-i\frac{1}{2\pi}\vec\nabla_\Phi$ the Hermitian momentum; $h_t$ the scalar part; $L_{\mathrm{orb},k}$ the orbital operators; $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_{\imath}$ the spin operators; $\xi_{s_z}$ the spinor; $a_0=\frac{1}{4\pi^2m\kappa}$ the Bohr radius; $n$, $l$, $l_z$, $s_z$ the quantum numbers.

## The Load-Bearing Ideas

### 1. The kinetic term carries a mandatory minus sign

$\tilde p=\sum_{\imath}\vec e_{\imath} p_{\imath}$ with $p_{\imath}=-i\frac{1}{2\pi}\partial/\partial R_{\imath}$ is Hermitian and lies in $\mathbb{B}_\Psi$; since the $p_j$ commute, $\tilde p^{2}=-\sum_{\imath} p_{\imath}^{2}e_t=-p^{2}e_t$, because $\vec e_{\imath}\vec e_{\jmath}+\vec e_{\jmath}\vec e_{\imath}=0$ for $\imath\ne\jmath$. With $\tilde p^{\natural}=-\tilde p$, the two transcriptions agree and the kinetic energy is $T=-\frac{1}{2m}\tilde p^{2}=\frac{1}{2m}\tilde p\tilde p^{\natural}=\frac{p^{2}}{2m}e_t$. The explicit minus is not decoration: the quaternion square of a pure vector is minus its Euclidean square, so writing $\tilde p^{2}/(2m)$ without the sign would reverse the kinetic term, leaving a Hamiltonian unbounded below and no bound states at all.

### 2. The Hamiltonian is central, and the potential is put in by hand

Adding the central scalar potential $\tilde V=V(r)e_t$ with $V(r)=-\frac{\kappa}{r}$ gives $H=T+\tilde V=[-\frac{1}{8\pi^2 m}\Delta_\Phi-\frac{\kappa}{r}]e_t=h_te_t$: Hermitian, in $\mathbb{B}_\Psi$, with $\vec h_\Psi=0$, therefore central and commuting with everything. The generator $-2\pi iH=i(\frac{1}{4\pi m}\Delta_\Phi+\frac{2\pi\kappa}{r})e_t$ lies in $\mathbb{B}_\Phi$ along the timelike direction $ie_t$, as a time-translation generator must. Two honest remarks: the $1/r$ form is inserted, not derived from a deeper principle, and the framework neither originates nor modifies it.

### 3. Spin is a spectator, and orbital and spin operators commute

Because $H$ is central, $[H,L_{\mathrm{orb},k}]=[H,\tilde S_{\Psi,k}]=[H,L^{2}]=[H,\tilde S_\Psi^{2}]=0$, with $\tilde S_\Psi^{2}=\frac{3}{16\pi^{2}}e_t$; so $l$, $l_z$ and $s_z$ are all good quantum numbers, and the total angular momentum and its spin–orbit coupling play no role here — unlike the relativistic case. The orbital operators are central scalar multiples of $e_t$, the spin operators are vector-slot elements, and $[L_{\mathrm{orb},i},\tilde S_{\Psi,j}]=0$ is the framework's reason for the separability. The spin eigenstates are the idempotents $\tilde Q_{\mathrm{id}}(\pm\vec u)=\frac12(e_t\pm i\vec u)$, with $\sum_{\imath}\vec u_{\imath}\tilde S_{\Psi,k}\tilde Q_{\mathrm{id}}(\pm\vec u)=\pm\frac{1}{4\pi}\tilde Q_{\mathrm{id}}(\pm\vec u)$; for $\vec u=\vec e_z$ they are the spin-up and spin-down states. The Born rule is the pairing $2\mathrm{Sc}(\tilde Q_{\mathrm{id}}(\vec u)\tilde S_{\Psi,k})=\frac{1}{4\pi}\vec u_\Phi$, the standard spin-$\frac12$ expectation.

### 4. The separation is the standard one

The ansatz $\tilde\Xi_{nll_zs_z}=R_{nl}(r)Y_{l,l_z}(\theta,\theta_{\mathrm{azm}})\xi_{s_z}$ with $\xi_{s_z}$ constant, substituted into $i\frac{1}{2\pi}\partial_{t'}\tilde\Xi=H\tilde\Xi$ and using $-\frac{1}{4\pi^{2}}\Delta_\Phi=\frac{L^{2}}{r^{2}}-\frac{1}{4\pi^2r^{2}}\partial_r(r^{2}\partial_r)$, reduces it to the radial equation for $u_{nl}=rR_{nl}$: $-\frac{1}{8\pi^2m}\frac{\mathrm{d}^{2}u}{\mathrm{d}r^{2}}+[\frac{l(l+1)}{8\pi^2mr^{2}}-\frac{\kappa}{r}]u=Eu$. That is the standard radial Coulomb equation, and the framework's contribution at this step is only the identification of the coupling: the whole angular problem enters through the single eigenvalue $\frac{1}{4\pi^{2}}l(l+1)$. The spectrum follows: $E_n=-\frac{m\kappa^{2}}{2\frac{1}{4\pi^{2}}n^{2}}=-\frac{\kappa}{2a_0n^{2}}$ with $n=1,2,3,\ldots$ and $a_0=\frac{1}{4\pi^2m\kappa}$; for hydrogen $a_0=1.306\times10^{24}$ and $E_1=-4.44\times10^{-28}$. The quantum numbers are $n=n_r+l+1$, $l=0,\ldots,n-1$, $l_z=-l,\ldots,+l$, $s_z=\pm\frac12$, giving $n^{2}$ orbital states and degeneracy $2n^{2}$ — the factor of two being the one algebraic part, since the module is two-dimensional. The radial functions are the ordinary Laguerre ones, $R_{10}=2e^{-r}$, $R_{20}=\frac{1}{\sqrt2}(1-\frac{r}{2})e^{-r/2}$, $R_{21}=\frac{1}{\sqrt{24}}re^{-r/2}$ in units $a_0=1$, and the ground state is $N_{100}e^{-r/a_0}\xi_{s_z}$ with $N_{100}^{2}=1/(\pi a_0^{3})$.

### 5. What the framework does not supply

The bound-state space is not a module over $\mathbb{B}$: the algebra is finite-dimensional with one irreducible module carrying spin-$\frac12$, while the bound states span $L^{2}(\mathbb{R}^{3})\otimes\mathbb{C}^{2}$. There is no position–momentum pair in $\mathbb{B}_\Psi$, since the canonical commutator has no solution there. The $n^{2}$ degeneracy across $l$ has no algebraic account: it is the $SO(4)$ symmetry of the Runge–Lenz vector, recorded elsewhere as an open question. The potential is inserted and no deviation is predicted: the non-relativistic spectrum agrees with the standard one term by term. And the biquaternion special-functions' Laguerre polynomials $L_n(\tilde Q)$ are not the functions used here, because the radial variable is a real scalar $\rho=2r/(na_0)$.

### 6. The relativistic spectrum is the same closed form

The same three steps, with $\kappa=\pm(j+\tfrac12)$ replacing $\ell$: radial reduction, Laguerre closed form, and the **Sommerfeld–Dirac** spectrum, which reproduces Balmer at $(2\pi Z\alpha_u)^{2}$ and adds the **fine structure** at $(2\pi Z\alpha_u)^{4}$. The correction is to the **energy**, not to the method.

## Five-Sentence Summary

1. The kinetic term needs an explicit minus sign because the quaternion square of a pure vector is minus the Euclidean square.
2. The Coulomb Hamiltonian is a central scalar, so the spin is a spectator and the equation splits into two identical copies.
3. Orbital and spin operators occupy complementary slots and commute, which is why the problem separates.
4. The radial equation, spectrum, eigenfunctions and $2n^{2}$ degeneracy are the standard ones, with $a_0=1.306\times10^{24}$ and $E_1=-4.44\times10^{-28}$.
5. The framework supplies structural readings but not the bound-state module, the position–momentum pair, or the $SO(4)$ degeneracy.

## One-Sentence Version

The non-relativistic hydrogen atom in biquaternionic form is the standard Coulomb problem transcribed into a central scalar slot, with the spin a spectator and no prediction beyond the standard spectrum.

## What This Simplification Omits

- The correspondence table in full; the detailed spinor-field extension remarks; the comparison with the relativistic case including the Sommerfeld/Dirac spectrum and fine structure; the Dirac–Coulomb operator $K_{\mathrm{dc}}$ and the derivation of $\kappa_{\mathrm{dc}}$ as its eigenvalue; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the kinetic sign with its consequence; the centrality and the inserted potential; the commutation and idempotent spin states; the separation, the spectrum and hydrogen's two numerical values, the degeneracy and the radial functions; and the four gaps.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
