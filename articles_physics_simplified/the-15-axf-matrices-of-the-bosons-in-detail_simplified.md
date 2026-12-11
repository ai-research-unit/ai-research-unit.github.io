# __The Fifteen AXF Matrices of the Bosons in Detail: Every Matrix, Every Boson, Its Entries, Its Spectrum and Its Fate (simplified)__

----> <a href="../articles_physics/the-15-axf-matrices-of-the-bosons-in-detail.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Each of the fifteen generators is one $4\times4$ array — twelve plane arrays $A_{jk}$ and $iS_{jk}$ plus three frame directions $iM_j$ — and each section recites only the same three facts about it: the cells it moves, the spectrum $0,0,\pm i$ of its exponential, and the mass the vacuum gives it, which above $M_{\mathrm{VR}}$ is nothing for all fifteen.

The frame, not restated: the quartet is ordered $(t,x,y,z)$, the array of an operator is read by columns, $E_{jk}$ is the matrix unit, and the multiplication is $\vec e_x\vec e_y=\vec e_z$ cyclically. No array below is a Pauli array, a gamma array or a Gell-Mann array, and none is chosen: each is one of the three operations applied to the six.

The naming rule and its one convention: the array $A_{jk}$ carries the boson named in cell $(j,k)$ of the $4\times4$ grid, and the array $iS_{jk}$ of the same plane carries the other amplitude of that pair — so $A_{tx}$ carries $\bar X_r$ and $iS_{tx}$ carries $X_r$; which amplitude takes which name is a convention and no number depends on it.

The corner is the sum of the diagonal, not a sixteenth array:

$$
iD=i\sum_j M_j=i\operatorname{diag}(-3,1,1,1).
$$

A basis containing $iD$ is legitimate, and it is the one in which the broken phase names its bosons — $iD$ together with $d_2=\tfrac i2(M_y-M_x)$ and $d_3=\tfrac i2(M_z-M_y)$ spans the same three dimensions — but it is not the declared basis, and the difference shows in one place: in the frame each leptoquark plane closes with a single diagonal array, $[A_{tj},iS_{tj}]=-2iM_j$, while in the broken-phase basis it closes with a combination. Every other number — entries, spectra, trace norms, masses — is identical in the two bases, because the two differ by an invertible integer rotation of a three-dimensional space.

## The Load-Bearing Ideas

### 1. The fifteen, indexed

| boson | kind | array | cells moved | $m^2$ above $M_{\mathrm{VR}}$ |
| --- | --- | --- | --- | --- |
| $B'$ | the corner direction, the sum of the three diagonal arrays | $iD=i(M_x+M_y+M_z)$ | the four diagonal cells | $0$ |
| $\bar X_r$ | red leptoquark, charge $-\tfrac23$ | $A_{tx}$ | $(t,x)$ and $(x,t)$ | $0$ |
| $X_r$ | red leptoquark, charge $+\tfrac23$ | $iS_{tx}$ | $(t,x)$ and $(x,t)$ | $0$ |
| $\bar X_g$ | green leptoquark, charge $-\tfrac23$ | $A_{ty}$ | $(t,y)$ and $(y,t)$ | $0$ |
| $X_g$ | green leptoquark, charge $+\tfrac23$ | $iS_{ty}$ | $(t,y)$ and $(y,t)$ | $0$ |
| $\bar X_b$ | blue leptoquark, charge $-\tfrac23$ | $A_{tz}$ | $(t,z)$ and $(z,t)$ | $0$ |
| $X_b$ | blue leptoquark, charge $+\tfrac23$ | $iS_{tz}$ | $(t,z)$ and $(z,t)$ | $0$ |
| $g_1$ | red–green plane, real array | $A_{xy}$ | $(x,y)$ and $(y,x)$ | $0$ |
| $g_2$ | red–green plane, imaginary array | $iS_{xy}$ | $(x,y)$ and $(y,x)$ | $0$ |
| $g_4$ | red–blue plane, real array | $A_{xz}$ | $(x,z)$ and $(z,x)$ | $0$ |
| $g_5$ | red–blue plane, imaginary array | $iS_{xz}$ | $(x,z)$ and $(z,x)$ | $0$ |
| $g_6$ | green–blue plane, real array | $A_{yz}$ | $(y,z)$ and $(z,y)$ | $0$ |
| $g_7$ | green–blue plane, imaginary array | $iS_{yz}$ | $(y,z)$ and $(z,y)$ | $0$ |
| $iM_x$ | the frame direction weighting red against the lepton line | $iM_x$ | $(t,t)$ and $(x,x)$ | $0$ |
| $iM_y$ | the frame direction weighting green against the lepton line | $iM_y$ | $(t,t)$ and $(y,y)$ | $0$ |
| $iM_z$ | the frame direction weighting blue against the lepton line | $iM_z$ | $(t,t)$ and $(z,z)$ | $0$ |

One array per boson, fifteen arrays, fifteen generators, and the ledger is a bijection: the fifteen sections are the twelve planes and the three $iM_j$, with $B'$ above them because it is their sum and not a member. There is no name in the fifteen that is a combination of other names, and no direction of the algebra is missing from them. The mass column is the spectrum above $M_{\mathrm{VR}}$, and above $M_{\mathrm{VR}}$ it is zero on all sixteen rows; below $M_{\mathrm{VR}}$ it takes two values.

### 2. The six arrays that are not bosons here

Six matrices printed in the construction article are absent here, and the absence is a statement: $T_{L,a}=\tfrac12L_{\mathrm{axf}}(\vec e_a)$ and $T_{R,a}=\tfrac12R_{\mathrm{axf}}(\vec e_a)$ for $a=x,y,z$, each half a sum or a difference of two planes, $T_{L,a}=-\tfrac12(A_{ta}+A_{bc})$ and $T_{R,a}=-\tfrac12(A_{ta}-A_{bc})$ with $(a,b,c)$ cyclic. They span $\mathfrak{so}(4)$, six real dimensions inside the fifteen, and they are not independent directions of the algebra.

Why no subsection: a subsection states four things — the entries, the spectrum, the plane the array turns, and the boson it is — and the first three hold for the six and are the first three of the plane arrays they are made of, while the fourth fails. Above $M_{\mathrm{VR}}$ the reason is a count: $T_{L,a}=-\tfrac12(A_{ta}+A_{bc})$ is a sum of two of the fifteen, so it spans no direction the fifteen do not already span; a sixteenth row would name a combination, and a combination is not a boson. Below $M_{\mathrm{VR}}$ a second reason appears and it is spectral:

$$
m^2\bigl(T_{L,a}\bigr)=\tfrac12\bigl(32v^2\bigr)+\tfrac12\bigl(0\bigr)=16v^2,
$$

and $16v^2$ is not a mass, because no diagonal entry of the mass matrix takes that value. What the six do carry is the real $\mathfrak{so}(4)$ of the quartet: $T_L$ closes with $+\epsilon_{abc}$, $T_R$ with $-\epsilon_{abc}$, and the two triples commute — a true statement about a subalgebra, and not a particle content.

### 3. The corner direction, before the fifteen

$$
iD=i\bigl(W_{xx}+W_{yy}+W_{zz}\bigr)=\begin{pmatrix}-3i & 0 & 0 & 0 \\ 0 & i & 0 & 0 \\ 0 & 0 & i & 0 \\ 0 & 0 & 0 & i\end{pmatrix}
$$

The entries: four diagonal cells, and the only entry of modulus $\ne1$ in the whole fifteen, $-3i$ at the corner. The display is the sum of the three frame arrays, so its entries are sums of $\pm i$ and its norm is the norm of a sum, not of a member: trace zero because $-3+1+1+1=0$, norm $12$ because $9+1+1+1=12$, spectrum $-3i,i,i,i$. The corner cell carries minus the sum of the other three, and that is the only way a diagonal with three equal entries can be traceless; the same equation read as charges is $3\cdot(+1)+(-3)=0$, and the $-3$ is the count of spatial lines, the same number that appears as $N-1$ in the charge quantum $e/(N-1)$. The number is not "the trace removed": removing the trace is deleting the word $W_{tt}$ from the sixteen to reach fifteen, a count of arrays, while $-3$ is an eigenvalue of the sum of three of the fifteen.

The exponential — four phases and no rotation:

$$
\exp(\theta\, iD)=\operatorname{diag}\bigl(e^{-3i\theta},\,e^{i\theta},\,e^{i\theta},\,e^{i\theta}\bigr).
$$

At $\theta=0.4$ the lepton phase is $0.3624-0.9320i$ and each strong phase is $0.9211+0.3894i$; the array moves no index and turns no plane, it multiplies the four lines by four phases. With the $i$ removed, $D=\operatorname{diag}(-3,1,1,1)$ is the Hermitian direction of the breaking, $\Xi_0=vD$, and $B-L=\tfrac13D$ on the $\mathbf4$: the charge is this array divided by three, which in charges reads $(-1,\tfrac13,\tfrac13,\tfrac13)$ with the lepton first.

What the vacuum does not see: $[iD,\Xi_0]=0$, so this array is invisible to the first breaking — and it is not alone, nine directions commuting with $D$, the eight of the spatial block and $B'$ itself. The unique statement is narrower: of the nine arrays that involve the $t$ line, six move it and three weight it, and $B'$ is the one combination of the three that is blind to which spatial line it weights — the three weights are equal, and that equality is what makes the corner entry $-3$.

Its mass depends on which vacuum is assumed, and the two descriptions differ: if the first breaking is by a direction that commutes with it, an adjoint-type vev along the lepton line, $B'$ stays massless down to $v$; on the minimal content of the corpus, one breaking at $v_C$ carrying the line and a right doublet, it does not — it gets a diagonal entry $\tfrac38g^2v_C^2$ and a share $\tfrac35$ of the $Z_R$, whose mass is $\tfrac58g^2v_C^2$. So "massless until the weak breaking" is true in the first description and false in the second, and the corpus uses the second. Downstream, after a mixing this model does not contain, it is one of the three ingredients of $\gamma$, $Z$ and $Z_R$, with the share $\tfrac16$ that $Q$ gives it in the basis where $Q=T_3+\tfrac16D$, and it supplies the hypercharge coupling $g_{\mathrm{Y}}$. The address: the corner weighs the three spatial lines equally, so no letter is singled out and the address is the three rows at once.

### 4. The fifteen, one array at a time

Every plane array has the same shape: two cells, $+1$ and $-1$ for the real $A_{jk}=E_{jk}-E_{kj}$, both $+i$ for the imaginary $iS_{jk}=i(E_{jk}+E_{kj})$; real antisymmetric or imaginary symmetric, anti-Hermitian, trace zero, norm $2$, spectrum $0,0,\pm i$.

Leptoquarks, on the three mixed planes. The real array is a rotation of the lepton–spatial plane by the full angle,

$$
\exp(\theta A_{tx})e_t=\cos\theta\,e_t-\sin\theta\,\vec e_x,\qquad \exp(\theta A_{tx})\vec e_y=\vec e_y,\qquad \exp(\theta A_{tx})\vec e_z=\vec e_z,
$$

at $\theta=0.4$ sending $e_t$ to $(0.9211,-0.3894,0,0)$ — real and orthogonal, so a rotation of the quartet and not a boost, no exponential of the fifteen being a boost. The imaginary array is a complex rotation of the same plane,

$$
\exp(\theta\, iS_{tx})e_t=\cos\theta\,e_t+i\sin\theta\,\vec e_x,
$$

$(0.9211,0.3894i,0,0)$ at $\theta=0.4$ — unitary and not orthogonal, since the image of a real unit vector has an imaginary component, so this exponential does not act on the real quartet at all; that is the $6+9$ split read on one plane.

The boson reading: $\bar X_r$ moves the lepton line into the red line and back — the definition of a leptoquark, and the reason cell $(t,x)$ sits in the mixed band — with charge $-\tfrac23$, $B-L=-\tfrac43$, the red line; $X_r$ is the other amplitude of the same complex field, charge $+\tfrac23$, $B-L=+\tfrac43$. The pair is one complex field and the two arrays are its real and imaginary parts — calling the real array the particle and the imaginary one the antiparticle is the $i$ convention and not a physical distinction — while what is not a convention is that both arrays are supported on the same two cells. Mass $0$ above $M_{\mathrm{VR}}$, as for all fifteen, since no condensate exists there; below $M_{\mathrm{VR}}$ it takes $32v^2=2v^2(1-(-3))^2$, twice the square of the lepton-minus-spatial difference of $D$. And the bracket with its partner is exact, $[A_{tx},iS_{tx}]=2i(E_{tt}-E_{xx})=-2iM_x$, so the plane's two arrays and one frame direction close into an $\mathfrak{su}(2)$ with no combination needed. The star carries $A_{tx}$ to the spatial plane, $\star A_{tx}=+A_{yz}$, which is why the self-dual combination $A_{tx}+A_{yz}=-2T_{L,x}$ is a half.

Gluons, on the three spatial planes. $A_{xy}=E_{xy}-E_{yx}$ rotates the red–green plane and fixes the lepton and blue lines,

$$
\exp(\theta A_{xy})\vec e_x=\cos\theta\,\vec e_x-\sin\theta\,\vec e_y,\qquad \exp(\theta A_{xy})e_t=e_t,\qquad \exp(\theta A_{xy})\vec e_z=\vec e_z,
$$

at $\theta=0.4$ sending $\vec e_x$ to $(0,0.9211,-0.3894,0)$: a rotation of the quartet that leaves the lepton line alone, which is the geometric content of the statement that the strong group is a stabiliser, and one of the three that turn space. $iS_{xy}$ is the conjugate complex rotation, $\exp(\theta\, iS_{xy})\vec e_x=\cos\theta\,\vec e_x+i\sin\theta\,\vec e_y$, giving $(0,0.9211,0.3894i,0)$ at $\theta=0.4$ — unitary and not orthogonal. Above $M_{\mathrm{VR}}$ a cell of a spatial plane is a direction and not a particle, since no $\mathrm{SU}(3)$ is local there, so *gluon* is a name held on deposit; its mass is zero at every step of the chain exactly, because $D$ is a multiple of the identity on the three spatial lines, the plane's two eigenvalues of $D$ being equal — the same computation in the array language is one line, $[A_{xy},D]=0$. The pair $\{g_1,g_2\}$ is one complex strong field, the two arrays being conjugates under transpose-and-$i$, so a spatial plane contributes one real strong field and not two independent phases, which is why the octet is real. And the star pairs planes: $\star A_{xy}=+A_{tz}$, so the red–green spatial plane and the blue leptoquark plane are one pair, which is why the six planes split into three spatial and three mixed. The address is $r\bar g$ on one cell and $g\bar r$ on the other — the two writings are the two signs of one entry, a pair of rows and not an ordered pair.

The frame directions. $iM_x=i(E_{xx}-E_{tt})$, $iM_y=i(E_{yy}-E_{tt})$, $iM_z=i(E_{zz}-E_{tt})$ weight each spatial line against the lepton line, moving $(t,t)$ and the one spatial cell; their exponentials are pure phases,

$$
\exp(\theta\, iM_x)=\operatorname{diag}\bigl(e^{-\theta i},\,e^{\theta i},\,1,\,1\bigr),
$$

and the green and blue versions place the $e^{\theta i}$ on their own lines. They move no index into another line and turn no plane: they multiply two lines by opposite phases and leave the rest alone.

## Five-Sentence Summary

1. Fifteen generators are fifteen $4\times4$ arrays — twelve planes $A_{jk}$ and $iS_{jk}$, three frame directions $iM_j$ — and $B'$ is the sum $iD=i(M_x+M_y+M_z)$ with entry $-3i$ and norm $12$.
2. Every plane array is anti-Hermitian and traceless with norm $2$ and spectrum $0,0,\pm i$; the real array rotates its plane, the imaginary one phases it, and only the real one acts on the real quartet.
3. Every array has mass $0$ above $M_{\mathrm{VR}}$, because no condensate exists, and the leptoquark planes take $32v^2=2v^2(1-(-3))^2$ below it.
4. The six $\mathfrak{so}(4)$ arrays get no section: they are sums of two of the fifteen, and $16v^2$ is not a mass since no diagonal entry of the mass matrix takes that value.
5. $B'$ is blind to which spatial line it weights, which is why the corner entry is $-3$ and why $B-L=\tfrac13D$ reads as $(-1,\tfrac13,\tfrac13,\tfrac13)$.

## One-Sentence Version

Each of the fifteen generators is one array whose entries say which cells it moves, whose spectrum is $0,0,\pm i$, and whose mass is zero above $M_{\mathrm{VR}}$ and either zero or $32v^2$ below it.

## What This Simplification Omits

- The per-array displays for the remaining ten arrays — the green and blue leptoquark planes, the four remaining gluon planes, $iM_y$ and $iM_z$ — which repeat the pattern of the two examples given; the checks table with its nineteen recomputations; the summary, the notation table, the "three letters and the colour word" section and further reading.

Kept: the frame statement; the no-Pauli/no-gamma/no-Gell-Mann caveat; the naming rule and its convention; the $iD$ display and the two-basis remark with $d_2$, $d_3$ and $[A_{tj},iS_{tj}]=-2iM_j$; the sixteen-row index table with charges and cells; the bijection statement; the six $\mathfrak{so}(4)$ arrays with $T_{L,a}$, $T_{R,a}$, the count argument and $16v^2=\tfrac12(32v^2)+\tfrac12(0)$; the $\epsilon_{abc}$ closure; the corner display with modulus three, trace zero, norm $12$, spectrum $-3i,i,i,i$ and the $3\cdot(+1)+(-3)=0$ reading with $N-1$; the phase display with $0.3624-0.9320i$ and $0.9211+0.3894i$; $\Xi_0=vD$ and $B-L=\tfrac13D$ with $(-1,\tfrac13,\tfrac13,\tfrac13)$; the nine-commuting-directions and blind-combination statements; both $B'$ mass descriptions with $\tfrac38g^2v_C^2$, $\tfrac35$ and $\tfrac58g^2v_C^2$, and the $\tfrac16$ hypercharge share with $g_{\mathrm{Y}}$; the plane-array shape and spectrum; both rotation formulas with $(0.9211,-0.3894,0,0)$ and the unitary-not-orthogonal point; the leptoquark charges and $B-L$ values; the $32v^2=2v^2(1-(-3))^2$; the $-2iM_x$ bracket; the star pairings $+A_{yz}$ and $+A_{tz}$; the gluon deposit-name and $[A_{xy},D]=0$; the complex-pair remark; the frame-phase display; and the two address remarks.
