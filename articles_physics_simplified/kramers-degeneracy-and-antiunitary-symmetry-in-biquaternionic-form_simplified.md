# __Kramers Degeneracy and Antiunitary Symmetry in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/kramers-degeneracy-and-antiunitary-symmetry-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Kramers' theorem follows from one word — antiunitary — and in this algebra the sign $\mathcal T^2=-e_t$ is not an independent fact but the $2\pi$ rotor seen on the state space: $\mathcal T=UK$ with $U=n\cdot e$ real and $U^2=-e_t$ gives $\mathcal T^2=UU^*=U^2=-e_t$ for every axis, so Kramers degeneracy and the fermionic $2\pi$ phase are one sign.

**Symbols:** $\mathcal T$ the time-reversal operator; $K$ the module's conjugation; $U=n\cdot e$ the rotation element for angle $\pi$ about unit real direction $n$; $e_t=1$ and $\vec e_x,\vec e_y,\vec e_z$ the quaternion units with $\vec e_{\imath}^2=-e_t$; $*$ Hermitian conjugation; $H$ the Hamiltonian; $J_{\mathrm q}$ the quaternionic structure; $\varepsilon=i\sigma_y$ the invariant antisymmetric form; $s$ the spin; $N$ half the complex dimension.

## The Load-Bearing Ideas

### 1. Antiunitarity is intrinsic; the physical $\mathcal T$ is constructed

A map $\mathcal T$ is antiunitary when $\mathcal T(\alpha u+\beta v)=\alpha^*\mathcal TU+\beta^*\mathcal TV$ and $\langle\mathcal Tu,\mathcal Tv\rangle=\overline{\langle u,v\rangle}$, so $|\langle\mathcal Tu,\mathcal Tv\rangle|=|\langle u,v\rangle|$ and the map is a symmetry of the ray space. Every antiunitary map is $\mathcal T=UK$ with $U$ $*$-unitary and $K$ a fixed antilinear involution; the pair $(U,K)$ is not unique, but the sign of $\mathcal T^2$ is a property of the class.

The discipline is the mass article's: antiunitarity on the algebra and antiunitarity on the module are different statements; $\flat$ is an involution of $\mathbb{B}$, a time-reversal operator is a map of the module.

### 2. The construction on the spinor module, and the sign

The rotation element for angle $\pi$ about $n$ is $U=\exp(\frac{\pi}{2}n\cdot e)=\cos\frac{\pi}{2}+(n\cdot e)\sin\frac{\pi}{2}=n\cdot e$ with $(n\cdot e)^2=n^2e_t^2=-e_t$, so $U^*=U$ and $U^2=-e_t$: the element is real under the algebra's complex conjugation because it is built from quaternion units, which complex conjugation fixes, and not from the central $i$, which it reverses.

With $\mathcal T=UK$, $K^2=\mathrm{id}$ and $KUK=U^*$ for every $U$, so $\mathcal T^2=UKUK=UU^*=U^2=-e_t$ for every choice of axis — the sign does not depend on the axis, only on the dimension of the representation.

This is the $2\pi$ sign: $R(2\pi)=\exp(\pi n\cdot e)=\cos\pi+(n\cdot e)\sin\pi=-e_t$, the covering element the spin–statistics companion identifies as the half-integer mark, and $\mathcal T^2=R(2\pi)$ because $UU^*=U^2$ *is* $R(2\pi)$. So $\mathcal T^2=R(2\pi)=(-1)^{2s}e_t$: $-1$ for half-integer spin, $+1$ for integer spin — not an independent fact here but the same covering sign that fixes the spin–statistics pairing.

The standard representative matches: on two components $\mathcal T=i\sigma_yK$, the rotation element $i\sigma_y$ is a real matrix, and $U^2=-I_2$.

### 3. Kramers' theorem, in two lines

Theorem: for a bounded Hermitian $H$ on a complex Hilbert space with an antiunitary $\mathcal T$ satisfying $[\mathcal T,H]=0$ and $\mathcal T^2=-1$, every eigenvalue has even multiplicity. The partner is degenerate: applying $\mathcal T$ to $Hv=Ev$ and using $[\mathcal T,H]=0$ gives $H(\mathcal Tv)=E^*(\mathcal Tv)=E(\mathcal Tv)$, since $E$ is real. The partner is orthogonal: with $\mathcal T^2v=-v$, $\langle\mathcal Tv,v\rangle=\langle\mathcal Tv,-\mathcal T^2v\rangle=-\langle\mathcal Tv,\mathcal T(\mathcal Tv)\rangle=-\overline{\langle v,\mathcal Tv\rangle}=-\langle\mathcal Tv,v\rangle$, so $\langle\mathcal Tv,v\rangle=0$, and $\mathcal Tv$ is non-zero because $\|\mathcal Tv\|=\|v\|$.

Three ingredients are used: antiunitarity (the definition of the class), $[\mathcal T,H]=0$ (the assumption of symmetry), and $\mathcal T^2=-1$ (the sign, and the framework's contribution). The pair $\{v,\mathcal Tv\}$ is a Kramers doublet; a system with an odd number of electrons has every level at least doubly degenerate.

What the theorem does not say: nothing about the size of the degeneracy beyond its parity, nothing about degeneracies that are not Kramers pairs, and nothing when the symmetry is approximate — and it requires $\mathcal T$ to be a symmetry of the Hamiltonian in question.

### 4. The verification numbers

On $\mathbb{C}^2$ the representative $U=i\sigma_y$ is real (maximum entry-wise imaginary part $0$) and $U^2=-I_2$, and $\mathcal T^2e_b=-e_b$. On $\mathbb{C}^4=\mathbb{C}^2\otimes\mathbb{C}^2$ with $\mathcal T=U\otimes I_2$ and $H=I_2\otimes h$, $h=\begin{pmatrix}1&2\\2&1\end{pmatrix}$, one has $[\mathcal T,H]=0$ exactly and the degeneracy appears as required.

For $\mathcal T^2=+1$ no degeneracy is enforced: a random real symmetric $H$ on $\mathbb{C}^4$ gave the spectrum $\{-3.01553,-1.70328,0.12807,2.44612\}$, four distinct values. The invariant antisymmetric form $\varepsilon=i\sigma_y$ satisfies $U^{\mathsf T}\varepsilon U=\varepsilon$ for five random $SU(2)$ elements with maximum error $1.1\times10^{-16}$, and the Kramers partner is its contraction $\mathcal Tv=\varepsilon v^*$.

The commutant of $\mathcal T$ on $\mathbb{C}^2$ is real four-dimensional, hence two-complex-dimensional — the quaternionic line $\mathbb{H}$. The parameter count: a $\mathcal T$-invariant Hermitian operator on $\mathbb{C}^{2N}$ has the block form $H=\begin{pmatrix}A&B\\-B^*&A^*\end{pmatrix}$ with $A=A^\dagger$ and $B=-B^T$, so its real dimension is $N^2+N(N-1)=N(2N-1)$ against $4N^2$ for a general Hermitian operator; the rank count of the invariance conditions gave $(1,6,15)=N(2N-1)$ for $N=1,2,3$, with constraint rank $N(2N+1)$.

### 5. The quaternionic structure and the three classes

An antiunitary $J_{\mathrm q}$ with $J_{\mathrm q}^2=-1$ is a quaternionic structure: it lets the state space be a vector space over the quaternions. The algebra supplies one intrinsically — its imaginary units are precisely the elements squaring to $-e_t$, and $U=n\cdot e$ is a unit imaginary, so $J_{\mathrm q}=UK$ with $J_{\mathrm q}^2=UU^*=-e_t$.

Two consequences: Kramers degeneracy is the quaternionic dimension, since a quaternionic line has complex dimension two and a state space of $\mathbb{C}$-dimension $2N$ has every level at least doubly degenerate; and the three imaginary units $\vec e_x,\vec e_y,\vec e_z$ are the three candidate axes, whose representatives are the three Pauli directions.

| $\mathcal T^2$ | class | structure on the state space | enforced degeneracy |
|---|---|---|---|
| no antiunitary symmetry | $*$-unitary | complex | none |
| $+e_t$ | orthogonal | real | none |
| $-e_t$ | symplectic | quaternionic | Kramers (even) |

The three rows are the three ways a complex Hilbert space can be given a real structure: none, a conjugation $K$ with $K^2=1$, and a quaternionic structure with $J_{\mathrm q}^2=-1$; only the last enforces a degeneracy, and the algebra contains the invertibles for exactly that third row and the involutions for the second.

What breaks the symmetry: a magnetic field enters as $H_{\text{field}}=-\vec\mu\cdot\vec B$ with $\vec\mu=\gamma\vec S$, and it breaks $\mathcal T$ because the angular momentum is $\mathcal T$-odd while the field is $\mathcal T$-invariant; the perturbation is a term along a chosen axis, one of the algebra's three imaginary directions, and it splits the doublet linearly while an invariant perturbation cannot split it at all.

The standing disclaimer: the algebra names the axis along which the symmetry is lost and does not choose it; magnitudes are empirical, and the explicit rendering of the module conjugation $K$ is not fixed here.

## Five-Sentence Summary

1. Time reversal is antiunitary, and every antiunitary map is $UK$ with the sign of $\mathcal T^2$ a property of the class rather than of the decomposition.
2. On the spinor module $U=n\cdot e$ is real and squares to $-e_t$, so $\mathcal T^2=UU^*=-e_t$ for every axis, the same element as the $2\pi$ rotor.
3. Kramers' theorem then follows in two lines: the partner $\mathcal Tv$ has the same energy and is orthogonal to $v$, so every level is even-degenerate.
4. The verification gives the opposite case's four distinct eigenvalues $\{-3.01553,-1.70328,0.12807,2.44612\}$, the form invariance to $1.1\times10^{-16}$, and the invariant-Hamiltonian count $N(2N-1)$ against $4N^2$.
5. The sign selects the symmetry class — complex, real or quaternionic — and only the quaternionic class forces degeneracy, while the algebra supplies the axes and not their choice.

## One-Sentence Version

Kramers degeneracy is the $\mathcal T^2=-e_t$ sign of the spinor module, which is the algebra's $2\pi$ rotor, and it forces an even spectrum for every invariant Hamiltonian while selecting the quaternionic symmetry class.

## What This Simplification Omits

- The introduction's list of four results, the detailed realizations on two and four components beyond the quoted values, the companion-articles section, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the definition of antiunitary and the $UK$ decomposition; the algebra-versus-module discipline; the rotation element with $U^*=U$ and $U^2=-e_t$; the boxed sign derivation; the $R(2\pi)$ identification with $(-1)^{2s}$; the standard representative; the theorem and its two-line proof; the three ingredients; the doublet consequences; the four things the theorem does not say; the $0$ imaginary part, $\mathcal T^2e_b=-e_b$, the $\mathbb{C}^4$ example, the four distinct eigenvalues, the $1.1\times10^{-16}$ form check, the commutant dimension, the block form and the $N(2N-1)$ count with $(1,6,15)$ and constraint rank $N(2N+1)$; the quaternionic structure; the three-class table; the magnetic-field breaking and linear splitting; and the disclaimer on axes and magnitudes.
