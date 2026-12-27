# __A Brief History of Biquaternions in Physics (simplified)__

----> <a href="../articles_physics/a-brief-history-of-biquaternions-in-physics.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ (the complexification of Hamilton's quaternions) is older than special relativity and older by three quarters of a century than the quantum physics of spin, and it is the algebra in which the Pauli matrices, the two-component spinors and the double cover of the Lorentz group are written — but the history shows only that the algebra was old, rich and structurally sufficient, not that it is nature's, nor that the biquaternion tradition anticipated the physics that later used it.

Two qualifications belong at the start. Most nineteenth-century physics that used "quaternions" used the real quaternions $\mathbb{H}$, not the biquaternions; the quaternion formulation of Maxwell's equations, the quaternionists' campaign and the vector revolt all concern real quaternions, and the biquaternion thread is narrower — the complexified algebra, whose principal physical use before 1950 is the formulation of the Lorentz group and of special relativity. And $\mathbb{B}$ *contains* $M_2(\mathbb{C})$ and therefore, as a matter of algebra, contains the objects quantum physics later used: that is a structural fact, not a historical one, and the word "near-miss" is a retrospective description.

**The chain is quoted and not derived.** Where this history reports the idempotent frame, the passage from one declared direction to the oriented orthonormal basis and the basis of the two projectors is stated once in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); the history cites it and adds no reading of its own.

## The Load-Bearing Ideas

### 1. The algebra, and why it was complexified

$\mathbb{B}$ is four-dimensional over $\mathbb{C}$ and eight-dimensional over $\mathbb{R}$. Its four conjugations have fixed-point sets: the complex scalars (the centre of $\mathbb{B}$), the real quaternions $\mathbb{B}_{H}$, the Hermitian subspace $\mathbb{B}_{\Psi}$ (real scalar part, imaginary vector part — the informational sector) and the anti-Hermitian subspace $\mathbb{B}_{\Phi}$ (imaginary scalar part, real vector part — the material sector). The quadratic form is the biquaternion norm $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=\sum_{\imath}Q_{\imath}^{2}$, with $\imath$ running over $t,x,y,z$, whose indefinite signs on $\mathbb{B}_{\Phi}$ arise algebraically from $i^{2}=-1$ in the imaginary temporal coordinate $i r'_t$ ($r'_t$ the temporal coordinate). The N-null elements are the zero divisors, and on $\mathbb{B}_{\Phi}$ they are the light cone.

The motive for the complexification was algebraic, not physical: in $\mathbb{H}$ a quadratic equation has no quadratic formula, its solution set need not be finite, and its resolution can call for a scalar square root of $-1$ — that is, for complex coefficients. Hamilton introduced and named the biquaternions and treated them at length in his *Lectures on Quaternions* (1853).

### 2. The single structural fact that organizes the history

$$
\mathbb{B}\cong M_{2}(\mathbb{C}),
$$

realised by sending the quaternion units $\vec e_{\imath}$ to $-i$ times the Pauli matrices $\sigma_{\imath}$. Equivalently $\mathbb{B}$ is the real Clifford algebra $Cl_{3,0}(\mathbb{R})$ — the Pauli algebra — and the even subalgebra of the spacetime algebra $Cl_{1,3}$. Under this isomorphism the biquaternion norm is the determinant, and the unit-norm elements $SL(2,\mathbb{C})=\{\tilde U:\tilde U\tilde U^{\natural}=e_t\}$ are the double cover of the proper orthochronous Lorentz group $SO_{+}(1,3)$, acting on $\mathbb{B}_{\Phi}$ by the rotor conjugation $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$. The idempotents $\tilde Q_{\mathrm{id}}=\tfrac12(e_t\pm i\vec u)$ in $\mathbb{B}_{\Psi}$ are the pure states of a two-state system. None of these identifications was known to Hamilton.

### 3. Rotors, lines and screws

Hamilton's vectors have magnitude and direction but no position: $AB$ equals $CD$ whenever the two are equal, parallel and in the same sense. Many quantities of mechanics are not of this kind — the rotational velocity of a rigid body is about a definite axis, and a force has a definite line of action — so the statics and kinematics of solids call for the theory of the linear complex, the involution of lines in space. Clifford's rotors, built on the quaternion units in 1873 in elliptic space, gave the word "rotor" to the vocabulary.

### 4. Electromagnetism, the vector revolt, and the mechanical origin of the field equations

Maxwell's *A Treatise on Electricity and Magnetism* (1873) employed quaternion notation for some vector operations, and in the decades after his death the quaternion calculus became a standard language: the quaternion product cuts the dot and cross products from a single operation, and the operator $\vec\nabla_{\Phi}$ carried gradient, divergence and curl together. P. G. Tait published an *Elementary Treatise on Quaternions* in 1867 (written with Hamilton's advice, published after Hamilton's death) and an *Introduction to Quaternions* with Philip Kelland in 1873. From the mid-1880s vector analysis, developed by Gibbs and Heaviside, displaced the quaternions: Heaviside's *Electromagnetic Theory* (1893) taught the field in vector form and Gibbs's lectures, published as *Vector Analysis* by E. B. Wilson (1901), gave the notation its textbook. The reasons were practical — notational cleanliness, separated products, the needs of electrical engineering — and the outcome was not close. The quaternionists organised in a Quaternion Association (Alexander Macfarlane its secretary from 1896 and president in 1909) and argued for years; Michael J. Crowe's *A History of Vector Analysis* (1967) is the standard account. This part concerns real quaternions almost entirely.

A second and older strand runs from mechanics into the *content* of the field equations. Maxwell's *On Physical Lines of Force* (1861) was built on a mechanical model of incompressible "molecular vortices"; Helmholtz had written the equations of vorticity in fluids in 1858, and Kelvin's dictum states the standard — the test of whether a point of physics is understood is whether a mechanical model of it can be made. Two cautions: the model is not a derivation of the equations, and the correspondence was not maintained as the theory matured.

### 5. The group before the physics, and the biquaternion formulation of relativity

The Lorentz group had a history of more than half a century before it took Lorentz's name, and it is geometry. Transformations equivalent to the Lorentz transformations were studied in the theory of quadratic forms, hyperbolic geometry, Möbius geometry and sphere geometry: the group of motions of hyperbolic space, the Möbius group $\mathrm{PSL}(2,\mathbb{C})$ and the Laguerre group are, up to finite covers, the Lorentz group. Bateman (1910–12) and Cunningham alluded to the identity between the Laguerre inversion and the Lorentz transformation; the general isomorphism was pointed out by Élie Cartan (1912, again in 1915) and Poincaré (1912); Herglotz (1909–10) classified the one-parameter Lorentz transformations as loxodromic, hyperbolic, parabolic and elliptic — the four types of Möbius transformation.

The group also had a notation before it had a name, in the hyperbolic versor: $\cosh t+r\sinh t$ with $r^{2}=+1$, the exponential of a boost generator. It appeared in Cockle's tessarines (1848), was used with quaternion multiplication by Cox (1882), became Macfarlane's hyperbolic quaternions (1891) — whose difficulties, by his own account, put the subject on the road to the biquaternions after 1900 — and its parameter was identified with the change of frame by Robb (1911), whose *Optical Geometry of Motion* names the rapidity.

Special relativity is where the biquaternions came closest to becoming a standard physical language. A four-vector is an element of $\mathbb{B}_{\Phi}$, a Lorentz transformation is an invertible biquaternion, and the invariance of the interval is the invariance of the biquaternion norm. The German route came first: Fritz Noether, in an appendix to Klein and Sommerfeld's *Über die Theorie des Kreisels* (1910), wrote the hyperbolic rotations with biquaternions whose imaginary unit $\omega$ obeys $\omega^{2}=-1$, tied that unit to the speed of light, and called the construction the principal ingredient of a rational representation of the Lorentz group; Klein himself published quaternion substitutions forming the group in August 1910 and again in March 1911. That is a year before the priority exchange between Conway (February 1911) and Silberstein (November 1911), and it shows the algebra entering relativity from geometry and group theory rather than from electromagnetism. Silberstein's *The Theory of Relativity* (1914) gave the fullest account. The formulation was published, and it lost a competition of notations to Minkowski's tensor formalism.

### 6. The return

The algebra returned in the mid-twentieth century along several routes:

- Wave equations. Lanczos's 1929 papers write the spin-$\tfrac12$ equation as the coupled system $\tilde\nabla_{\Phi}\tilde Q_1=m\tilde Q_2$, $\tilde\nabla_{\Phi}\tilde Q_2=m\tilde Q_1$, and the doubling of the solution was later read as isospin: Gürsey's London thesis (1950) reviewed the quaternionic theory, and his papers of 1957–58 gave the neutron as the second idempotent superposition of the pair — equal mass, different charge. Einstein and Mayer (1933) promoted the mass to a biquaternion and treated the wave equations of different spins as semivectors of one system; Petiau (1958, 1965) closed the system by giving the mass field its own equation, at the price of nonlinearity. Weiss (1941) used the quaternion spinor decomposition of the four-velocity to derive the Lorentz–Dirac equation, plausibly the first significant use of spinors in classical physics.
- Quantum theory. Finkelstein, Jauch, Schiminovich and Speiser gave "Foundations of Quaternion Quantum Mechanics" in 1962; Hestenes's *Space-Time Algebra* (1966) developed $Cl_{1,3}$ as the natural language of relativistic physics; Adler's *Quaternionic Quantum Mechanics and Quantum Fields* (1995) collected that programme.
- Modern field theory. Silberstein's complex-vector Maxwell theory, Kassandrov's algebrodynamics, and the review work of Gsponer and Hurni continue to use the algebra directly. Gsponer and Hurni's rationale is methodological — the physics is in the mathematical structure, not in the formalism: biquaternions are whole symbols, expressive, suggestive and unifying — and the corpus records that rationale as the commentators', not as evidence that the algebra is nature's. Their 1994 four-page centenary contribution, presenting the Lanczos quaternionic equation as a replacement for Dirac's, is filed in the corpus's lowest evidential tier: claims reported, derivations not available in this source.

## A Short Chronology

| Date | Event |
|---|---|
| 1843 | Hamilton's quaternions |
| 1848 | Cockle's tessarines; the hyperbolic versor appears |
| 1853 | Hamilton's *Lectures on Quaternions* names the biquaternions |
| 1861 | Maxwell's mechanical *On Physical Lines of Force* |
| 1867, 1873 | Tait's *Elementary Treatise*; Tait and Kelland's *Introduction* |
| 1873 | Maxwell's *Treatise*; Clifford's rotors |
| mid-1880s | Gibbs and Heaviside displace the quaternions |
| 1891 | Macfarlane's hyperbolic quaternions |
| 1909–10 | Herglotz's classification; Noether's biquaternion Lorentz transformations |
| 1910 | Noether and Klein on the Lorentz group |
| 1911 | Conway and Silberstein on relativity; Robb's rapidity |
| 1914 | Silberstein's *The Theory of Relativity* |
| 1929 | Lanczos's coupled spin-$\tfrac12$ system |
| 1933 | Einstein and Mayer's semivectors |
| 1957–58 | Gürsey's proton–neutron doublet |
| 1962 | Finkelstein–Jauch–Schiminovich–Speiser |
| 1966, 1995 | Hestenes's *Space-Time Algebra*; Adler's monograph |

## What the History Does and Does Not Show

The record shows that the algebra was Hamilton's and was named by him; that its structural identifications with the Pauli algebra, the Lorentz double cover and the qubit operator algebra are theorems about $\mathbb{B}$; that the geometry of lines and screws was built on the quaternion units in 1873 and gave the word "rotor"; that the group it generates was studied in hyperbolic, Möbius and Laguerre geometry before it had any physics; that biquaternions were applied to that group in 1910 and to special relativity in 1911 and then displaced by tensor and vector notation; and that the algebra returned through quaternionic quantum physics and geometric algebra.

The record does not show that the biquaternion algebra is nature's, that any near-miss would have changed the physics, or that the tradition anticipated quantum physics. The needed structures were in the algebra; no documented path runs from Hamilton's or Conway's work to Pauli's or Dirac's, and the connection is a structural identity recognised in retrospect. Nor does the record support the corpus's material/informational interpretation, which is a proposal placed on an old algebra. The distinction is between an algebra containing a structure and a person using it: containment is a theorem of the 1840s, use is an event of the 1910s or the 1920s.

## Object and Reading

The old objects can be read in the framework's terms: Hamilton's bivectors of square zero are the null directions of the biquaternion norm, that is, the zero-divisor cone read as light; Clifford's rotors are the two-sided action, the isometries of the four forms; and the split-biquaternion algebra is the two-sector structure $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$. One further reading can be named: the displacement of the quaternions by the vector calculus can be read as the loss of the imaginary part of the complex coefficient — the vector calculus kept the real vector part and dropped the $i$ that the biquaternion coefficient carries, which is why the relativistic and the quantum interpretations of one algebra later appeared as two separate theories. That reading is historical and does not claim that the vector calculus is wrong, only that the algebra it kept is one real slice.

## Five-Sentence Summary

1. The biquaternions are the complex quaternions, introduced and named by Hamilton in 1853 to supply the quadratic formula and the complex coefficients that $\mathbb{H}$ lacks.
2. As an algebra they are $M_2(\mathbb{C})$, the Pauli algebra, with unit-norm elements $SL(2,\mathbb{C})$ acting on the material sector $\mathbb{B}_{\Phi}$ as the Lorentz group.
3. Real quaternions entered physics through Maxwell and Tait and were displaced by Gibbs and Heaviside; biquaternions were applied to the Lorentz group by Noether and Klein in 1910 and to relativity by Conway and Silberstein in 1911, then displaced by the tensor calculus.
4. The group itself had a longer geometric history in hyperbolic, Möbius and Laguerre geometry and a notation in the hyperbolic versors, and the algebra returned in the mid-twentieth century through quaternionic quantum mechanics, geometric algebra and direct transcriptions of the relativistic wave equations.
5. The history shows that the algebra was old, rich and structurally sufficient for relativity and for the qubit; it does not show that the algebra is nature's or that anyone anticipated the physics that later used it.

## One-Sentence Version

The biquaternion algebra, named by Hamilton in 1853, contains the Pauli algebra and the Lorentz double cover as theorems, was displaced from physics by vectors and tensors after brief use in relativity, and returned in the mid-twentieth century — a history that establishes the algebra's richness, not its necessity or anyone's anticipation of quantum physics.

## What This Simplification Omits

- The detail of Hamilton's complexification argument and the algebra of his bivectors.
- The full account of Clifford's line geometry, the link-polygon, the linear complex and screw theory.
- The nineteenth-century geometrical prehistory in quadratic forms, Cayley–Klein metrics and Lie sphere geometry.
- The itemised Gsponer–Hurni bibliography, the citation hazard of the duplicated arXiv identifier, and the Dublin names (minquat, nullquat).
- The physical readings beyond the lost-imaginary interpretation, the Summary of Notation and the Further Reading.

Dates, attributions and the caution about near-misses are kept above. What the reader does not get is the full antiquarian record and the bibliographic apparatus.
