# __Audit: The Generator Displays in the Four Anti-Hermitian-Derivation Articles__

*Status of this file.* **Executed, on the author's instruction: fifteen matrices for $\mathrm{SU}(4)$ and three for $\mathrm{SU}(2)$, each article built from the axis-free matrices, the $M_2(\mathbb{C})$ article also from the Pauli matrices.** §8 is the record of what was written. The two gaps of §1 are closed: the $M_4(\mathbb{C})$ article now prints fifteen anti-Hermitian generators, and the $M_2(\mathbb{C})$ article prints its three twice.

*What this file is for.* The four articles promise their generator matrices and print fewer of them: the $M_4(\mathbb{C})$ article prints six real generators and nine real products where it announces fifteen generators, and the $M_2(\mathbb{C})$ article prints its three in one display only, with neither of the two constructions a reader can compare.

*The reader's contract, in five lines.*

1. **The count is six plus nine.** The fifteen of $\mathfrak{su}(4)$ are $\ell_x,\ell_y,\ell_z$, $r_x,r_y,r_z$, and the nine $iN_{jk}$. Nine of the fifteen are imaginary, and an article that prints $N_{jk}$ prints their real parts only.
2. **The eight are the axis-free matrices.** $\ell_t,\ell_x,\ell_y,\ell_z$ and $r_t,r_x,r_y,r_z$, with $\ell_t=r_t=\mathrm{I}_4$: eight named, seven distinct.
3. **At order two there is no axis-free matrix.** The axis-free frame is the order-four regular representation. The three generators of $\mathfrak{su}(2)$ have two displays: $2\times2$ from the Pauli frame, $4\times4$ from the axis-free frame.
4. **A sigma array in a body section is a violation** of *Matrix Representations and Conventions*, §*The Rule on Pauli and Gamma Matrices*. Two articles carry an exemption, and these are not among them.
5. **The mathematics is not in question.** The fifteen are anti-Hermitian, traceless, of square $-\mathrm{I}_4$, of rank fifteen; verified numerically on the sixteen products.

## 1. The Inventory

| article | what it promises | what it prints | what is missing |
|---|---|---|---|
| *The Anti-Hermitian Derivations of the Biquaternion Algebra as $\mathfrak{su}(2)$* | three generators | $D_x,D_y,D_z$, one display | nothing |
| *The Anti-Hermitian Derivations of $M_2(\mathbb{C})$ as $\mathfrak{su}(2)$* | three generators | $G_1,G_2,G_3$ as $\tfrac12\mathsf{M}_2(\vec e_k)$ | the Pauli display, and the axis-free display |
| *The Anti-Hermitian Derivations of the Operators of the Biquaternion Algebra as $\mathfrak{su}(4)$* | three generators | $D_x,D_y,D_z$ halved | nothing |
| *The Anti-Hermitian Derivations of $M_4(\mathbb{C})$ as $\mathfrak{su}(4)$* | "the fifteen generators out in full" | six real, and the nine $N_{jk}$ without the factor $i$ | the nine generators $iN_{jk}$, and $\ell_t=r_t=\mathrm{I}_4$ |

The fourth row is the defect. Read as written, the nine matrices of that article are symmetric real signed permutations, so they are not anti-Hermitian and not generators. The factor $i$ sits in the definition and never reaches the page.

## 2. What the Eight Are

The eight axis-free matrices, as *Matrix Representations and Conventions* prints them:

$$
\ell_t=\mathrm{I}_4,\quad
\ell_x=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix},\quad
\ell_y=\begin{pmatrix}0&0&-1&0\\0&0&0&1\\1&0&0&0\\0&-1&0&0\end{pmatrix},\quad
\ell_z=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&1&0&0\\1&0&0&0\end{pmatrix},
$$

$$
r_t=\mathrm{I}_4,\quad
r_x=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix},\quad
r_y=\begin{pmatrix}0&0&-1&0\\0&0&0&-1\\1&0&0&0\\0&1&0&0\end{pmatrix},\quad
r_z=\begin{pmatrix}0&0&0&-1\\0&0&1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}.
$$

Seven distinct matrices, because the two scalar ones coincide. The article calls them without printing them, and prints six of the eight.

## 3. The Nine Generators, With the $i$ Written

$$
iN_{xx}=\begin{pmatrix}-i&0&0&0\\0&-i&0&0\\0&0&i&0\\0&0&0&i\end{pmatrix},\quad
iN_{yy}=\begin{pmatrix}-i&0&0&0\\0&i&0&0\\0&0&-i&0\\0&0&0&i\end{pmatrix},\quad
iN_{zz}=\begin{pmatrix}-i&0&0&0\\0&i&0&0\\0&0&i&0\\0&0&0&-i\end{pmatrix},
$$

$$
iN_{xy}=\begin{pmatrix}0&0&0&i\\0&0&-i&0\\0&-i&0&0\\i&0&0&0\end{pmatrix},\quad
iN_{xz}=\begin{pmatrix}0&0&-i&0\\0&0&0&-i\\-i&0&0&0\\0&-i&0&0\end{pmatrix},\quad
iN_{yx}=\begin{pmatrix}0&0&0&-i\\0&0&-i&0\\0&-i&0&0\\-i&0&0&0\end{pmatrix},
$$

$$
iN_{yz}=\begin{pmatrix}0&i&0&0\\i&0&0&0\\0&0&0&-i\\0&0&-i&0\end{pmatrix},\quad
iN_{zx}=\begin{pmatrix}0&0&i&0\\0&0&0&-i\\i&0&0&0\\0&-i&0&0\end{pmatrix},\quad
iN_{zy}=\begin{pmatrix}0&-i&0&0\\-i&0&0&0\\0&0&0&-i\\0&0&-i&0\end{pmatrix}.
$$

## 4. The Three at Order Two, Two Ways

**The Pauli display.** With $\mathsf{M}_2$ the isomorphism of *$M_2(\mathbb{C})$ Pauli Representation*,
$$
\mathsf{M}_2(\vec e_x)=-i\sigma_1,\qquad \mathsf{M}_2(\vec e_y)=-i\sigma_2,\qquad \mathsf{M}_2(\vec e_z)=-i\sigma_3,
$$
so the three generators are
$$
G_1=-\tfrac{i}{2}\sigma_1=\begin{pmatrix}0&-\tfrac{i}{2}\\-\tfrac{i}{2}&0\end{pmatrix},\quad
G_2=-\tfrac{i}{2}\sigma_2=\begin{pmatrix}0&-\tfrac12\\\tfrac12&0\end{pmatrix},\quad
G_3=-\tfrac{i}{2}\sigma_3=\begin{pmatrix}-\tfrac{i}{2}&0\\0&\tfrac{i}{2}\end{pmatrix}.
$$

**The axis-free display.** The same three as the $4\times4$ arrays of the regular representation,
$$
D_k=\tfrac12(\ell_k-r_k),
$$
which is the display the two companion articles print, and which is the array of the derivation in the basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$.

| generator | Pauli, $2\times2$ | axis-free, $4\times4$ | the same array under $\mathsf{M}_2$ |
|---|---|---|---|
| the first | $-\tfrac{i}{2}\sigma_1$ | $D_x$ | yes |
| the second | $-\tfrac{i}{2}\sigma_2$ | $D_y$ | yes |
| the third | $-\tfrac{i}{2}\sigma_3$ | $D_z$ | yes |

The identification is exact because $\mathsf{M}_2(\vec e_t)=\mathrm{I}_2$, so the basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$ maps to $(\mathrm{I}_2,T_1,T_2,T_3)$ and $\ell_k$, $r_k$ become the left and right multiplications by $T_k$ there.

## 5. The Conflict

*Matrix Representations and Conventions*, §*The Rule on Pauli and Gamma Matrices*: the arrays $\sigma_k$ and $\gamma_\mu$ are forbidden in a body section, the exemption belongs to the two Pauli-representation articles, and "a sigma in one is still a violation". The two articles audited here are not exempt. So §4's first display needs the author's explicit override to enter a body section; without it, the compliant sentence is "$G_k=-\tfrac{i}{2}\sigma_k$, with $\sigma_k$ the Pauli frame of *$M_2(\mathbb{C})$ Pauli Representation*", which names the frame and prints no array.

## 6. The Strategy

Three insertions, and nothing else.

**In the $M_4(\mathbb{C})$ article.** Add a subsection *The Eight Axis-Free Matrices* before *The Six Real Generators*, printing $\ell_t=r_t=\mathrm{I}_4$ beside the six, and state the count: eight named, seven distinct, of which six are the generators. Then replace the nine $N_{jk}$ by the nine $iN_{jk}$ of §3, with the sentence that $N_{jk}$ is the real part and the generator is $i$ times it. No row of the bracket table changes: the table already writes its nine as $iN_{jk}$, and the printed display is the only place where the factor $i$ was lost.

**In the $M_2(\mathbb{C})$ article.** Add a subsection *The Three Generators, Two Ways* after the definition, with the two displays of §4 and the table of §4, and one sentence that the second display is the array the two companion articles print.

**In both.** One check afterwards: no $\sigma$ outside the sentence that names the frame, unless the override is given; dollar parity; the eight and the fifteen both present; the table of §1 reread.

## 7. The Two Questions

1. **Does "eight" name the eight axis-free matrices** $\ell_t,\ell_x,\ell_y,\ell_z,r_t,r_x,r_y,r_z$, or does it name the fifteen generators, of which the nine imaginary ones are the missing ones? §6 does both, so the answer only decides the emphasis.
2. **Does the Pauli array enter the body** of the $M_2(\mathbb{C})$ article, overriding §*The Rule on Pauli and Gamma Matrices*, or does the body name the frame and point at *$M_2(\mathbb{C})$ Pauli Representation*, which prints the three arrays?

## 8. The Record

**$M_4(\mathbb{C})$, in *The Anti-Hermitian Derivations of $M_4(\mathbb{C})$ as $\mathfrak{su}(4)$*.** The nine displays carry the factor $i$: `iN_{jk}`, not `N_{jk}`, so the fifteen printed matrices are fifteen generators. A remark states that the product without the factor is real symmetric and is not a generator. The subsection *The Eight Axis-Free Matrices and the Six Generators* opens with $\ell_t=r_t=\mathrm{I}_4$, the count of eight named and seven distinct, and the reason the two identities are excluded. The notation table gains $\ell_t=r_t=\mathrm{I}_4$ and the reading of $N_{jk}$ as the real part of the generator.

**$M_2(\mathbb{C})$, in *The Anti-Hermitian Derivations of $M_2(\mathbb{C})$ as $\mathfrak{su}(2)$*.** The subsection *The Three, From the Pauli Matrices and From the Axis-Free Matrices* prints $\sigma_1,\sigma_2,\sigma_3$ with $\mathsf{M}_2(\vec e_k)=-i\sigma_k$, then $G_k=-\tfrac{i}{2}\sigma_k$, then the six axis-free matrices $\ell_k,r_k$, then the proposition $\mathrm{ad}_{G_k}=\tfrac12(\ell_k-r_k)$. The notation table gains $\sigma_k$ and $\ell_k,r_k$; the summary records the two routes.

**The shape of the display, changed after the first attempt.** The first attempt packed three matrices to a display. That is three wide lines of a four-by-four matrix in one line box, and a line box cannot wrap; a reader scanning the page sees the first two and misses the third. Both articles now print one matrix to a display: fifteen displays in the $M_4(\mathbb{C})$ article, numbered $G_{1}$ to $G_{15}$, and three in the $M_2(\mathbb{C})$ article. Each number is used once, so a later section can point at a single generator.

**The check on the printed text.** The blocks were parsed back out of both files and read as matrices: in the $M_4(\mathbb{C})$ article fifteen blocks, all anti-Hermitian, all traceless, all of square $-\mathrm{I}_4$, of rank fifteen, and the nine equal $i\ell_jr_k$ on all nine pairs. In the $M_2(\mathbb{C})$ article the six axis-free blocks equal the six printed at order four, the three derivation arrays equal $\tfrac12(\ell_k-r_k)$, the three Pauli blocks are Hermitian, unitary and traceless, and $G_k=-\tfrac{i}{2}\sigma_k$ holds. Every link resolves, dollar parity is even on every line, no proof mark survives.

**The rendering check.** Every math span of both files was rendered with KaTeX 0.16.9, the version the template loads: 522 spans in the $M_4(\mathbb{C})$ article and 328 in the $M_2(\mathbb{C})$ article, of which 23 and 19 are displays, and no span fails to render.

**The one deviation from a convention.** The $\sigma$ arrays are printed in a body section of the $M_2(\mathbb{C})$ article, on the author's instruction. §*The Rule on Pauli and Gamma Matrices* of *Matrix Representations and Conventions* confines that display to the two articles whose subject is the Pauli display. The article declares the exception in its own remark, so a later reader sees it. Reverting is one edit: the display becomes the sentence "$G_k=-\tfrac{i}{2}\sigma_k$, with $\sigma_k$ the Pauli frame of *$M_2(\mathbb{C})$ Pauli Representation*".

## 9. The Second Review

An independent review of *The Anti-Hermitian Derivations of $M_4(\mathbb{C})$ as $\mathfrak{su}(4)$* found no error of result and raised seven revisions. Six are applied, and one is answered rather than applied.

**The $N_{jk}$ labels.** The review asked for a worked product so that a reader can check a label without redoing the multiplication. §*One product, worked* now prints $\ell_xr_y$ row by row: the rows of $\ell_x$ are $-e_x^{\mathsf T},e_t^{\mathsf T},-e_z^{\mathsf T},e_y^{\mathsf T}$, so the rows of the product are $\pm$ rows of $r_y$, and they are $(0,0,0,1)$, $(0,0,-1,0)$, $(0,-1,0,0)$, $(1,0,0,0)$, which is $G_8/i$. All nine labels were also recomputed against the printed $\ell_j,r_k$: nine agreements, no exception.

**The Levi-Civita convention.** The two mixed rows of the bracket table are now followed by the convention: $\epsilon_{ajc}=+1$ on the cyclic orders, and the sum over $c$ has one term for each fixed $a,j$. Both rows were recomputed on all $3\cdot3\cdot3$ index triples against that reading.

**The square of $N_{jk}$.** The proof now derives $N_{jk}^{2}=\ell_j^{2}r_k^{2}=\mathrm{I}_4$ from the two factors, and says that this is a fact about the six printed matrices and not about symmetric signed permutations in general.

**The first orbit proposition.** The wording now reads "the same spectrum and the same multiplicities, which with four distinct eigenvalues is the whole isospectral set".

**The $\mathfrak{p}$ summand.** "The open summand" is now "the $\mathfrak{p}$ summand ... the non-compact part".

**"The two conditions are not independent."** The clause is gone, and the counts are stated plainly: the derivation condition removes $482$ of $512$, the anti-Hermitian condition removes $256$, and the two leave $15$. Neither condition implies the other, and the witness is printed: $\mathrm{ad}_K$ for $K=\operatorname{diag}(1,0,0,0)$ is Hermitian and nonzero, so it is a derivation that is not anti-Hermitian. The inclusion-exclusion reading was not used, because with $\dim A=256$ and $\dim D=30$ it is vacuous.

**The cross-reference to the second basis.** §*A second basis of the same fifteen* states that the plane basis $A_{jk},iS_{jk},iD$ of *The Twenty-One Arrays as $4\times4$ Arrays* spans the same space, prints the relations $\ell_x=-A_{tx}-A_{yz}$ and $r_x=-A_{tx}+A_{yz}$ as the change of basis, and links the article. Both relations were recomputed against that article's printed $A_{tx}$ and $A_{yz}$.

**The minor points.** The duplicate Peirce entry is gone from *Further Reading*, and the second-basis article is added there. The bracket identities are now described as exact over $\mathbb{Q}(i)$, with the residuals named as floating-point confirmations. The non-invariance remark now separates the invariant spectrum from the non-invariant real/imaginary split. The $\ell_k$ of this article are the $L_{\mathrm{axf},\vec e_k}$ printed in *Matrix Representations and Conventions*, with no sign change, and the relations above fix the correspondence with the plane basis.

**Rechecked after the edits.** Fifteen matrix blocks, all anti-Hermitian, all traceless, all of square $-\mathrm{I}_4$, of rank fifteen. Every bracket row of the table, exact. All links resolve. Every math span renders in KaTeX 0.16.9.

## 10. The Order-Two Article, Rewritten

The complaint was that the $M_2(\mathbb{C})$ article failed to keep the axis-free four-by-four representation apart from the Pauli two-by-two and four-by-four representations, and failed to display the matrices of the three left and the three right generators. Both were true of the text: the six axis-free matrices were printed in one paragraph under the heading "the same three directions, built from the multiplication", a two-by-two display stood beside them with no statement that the two were in different frames, and the words "left generator" and "right generator" never appeared.

**The new section.** §*Three Representations, Kept Apart* now opens with a table of the three frames: size, basis of the carrier, matrix of left multiplication, the three left generators, the three right generators, and which Lie algebra the matrices lie in. The table says what the old text left to be inferred: only the compressed Pauli row is $\mathfrak{su}(2)$; the Peirce four-by-four and the axis-free four-by-four are the regular representation and lie in $\mathfrak{su}(4)$, and the axis-free six span $\mathfrak{so}(4)$.

**The displays.** Each frame is a subsection, and inside it every generator has its own display. The count is fifteen four-by-four arrays and eighteen two-by-two arrays, in this order: three $\sigma_k$ with three $T_k=\mathsf M_2(\vec e_k)$ and the three $G_k$; the three right generators $G_k^{\mathsf T}$; the three left $\mathrm I_2\otimes G_k$ and three right $G_k^{\mathsf T}\otimes\mathrm I_2$ in the Peirce frame; the three left $\ell_x,\ell_y,\ell_z$ and three right $r_x,r_y,r_z$ in the axis-free frame; and later the three arrays of the derivations, which the text now says are operators and not generators.

**The brackets, frame by frame.** §*The Brackets in Each Frame* gives $[G_1,G_2]=G_3$ in the Pauli frame, the same signs in the Peirce left family and the reversed sign in the Peirce right family, and $[\ell_a,\ell_b]=2\ell_c$, $[r_a,r_b]=-2r_c$, $[\ell_a,r_b]=0$ in the axis-free frame. The reversal of the sign for the right family is one phenomenon in the three frames, and the text says so.

**Verification.** The twenty-seven expected matrices were recomputed and matched against the printed blocks: twenty-seven found, and no numeric block outside the expected set. The Peirce displays were checked against $S^{-1}\ell_kS$ and $S^{-1}r_kS$, with $S$ the Peirce frame in the coefficient basis: the two four-by-four frames are the same six matrices in two bases, entry for entry. The six axis-free matrices are real, antisymmetric, traceless, of determinant one, of square $-\mathrm I_4$, of rank six together. Every bracket line was recomputed: $[\ell_a,\ell_b]=2\ell_c$, $[r_a,r_b]=-2r_c$, $[\ell_a,r_b]=0$, and the halved lines with constant one. Every math span renders in KaTeX 0.16.9, no link is unresolved, no dollar is unpaired, no proof-end mark is present.

## 11. The Words Patch, Applied to the Series

**The statement.** Each article now says the same thing in its own words. A product of one left array with one right array is a **word**, $W_{\mu\nu}:=L_{\mathrm{axf}}(e_\mu)R_{\mathrm{axf}}(e_\nu)$. The sixteen words are orthogonal, $\operatorname{tr}(W_{\mu\nu}^{\mathsf T}W_{\rho\sigma})=4\delta_{\mu\rho}\delta_{\nu\sigma}$, hence a basis of $M_4(\mathbb{R})$; exactly one word, $W_{tt}=\mathrm I_4$, has a nonzero trace, so deleting the trace deletes the pair $(t,t)$ and $16-1=15$ counts the rest. The fifteen are the six $\ell_k,r_k$ with one index $t$ and the nine $N_{jk}$ with none.

**The arithmetic behind the deletion.** The identity is $\operatorname{tr}(L_AR_B)=\operatorname{tr}A\operatorname{tr}B$, and in the four-pair frame $\operatorname{tr}(A^{*}C)\operatorname{tr}(B^{*}D)$ is the inner product of the two words. The check: only $W_{tt}$ of the sixteen has a nonzero trace, and the fifteen traceless words have rank fifteen.

**The twelve.** The two articles that carried the statement already, *$M_4(\mathbb{C})$ Axis-Free Representation: Operators* and *The Two-Sided Operators Method to Build $M_4(\mathbb{C})$*, are unchanged by this pass. The ten that received it are *Matrix Representations and Conventions*, *$M_4(\mathbb{C})$ Axis-Free Representation*, *The $M_4(\mathbb{C})$ Pauli Representation*, *The Two Base Fields: $M_4(\mathbb{R})$ Inside $M_4(\mathbb{C})$*, *The Coefficient Matrix of a Two-Sided Operator*, *The Kronecker Factorisation of $M_4(\mathbb{C})$*, *The Operators of the Peirce Decomposition of $M_4(\mathbb{C})$*, *Operators Acting on Two Sides*, *Introduction to the Operators of $M_n(\mathbb{C})$*, *The Anti-Hermitian Derivations of $M_4(\mathbb{C})$ as $\mathfrak{su}(4)$*, and *Operators Acting on Two Sides in $M_2(\mathbb{C})$*. *The AXF Matrices of the Fifteen Generators* already printed the definition, the proposition and the deletion as its own §*The definition of a word*, and it is unchanged.

**One repair beside the patch.** The $\mathfrak{su}(4)$ article cited *The Twenty-One Arrays as $4\times4$ Arrays*, a title with no file; the two references now name *The AXF Matrices of the Fifteen Generators* and link to it. The six relations $\ell_a=-A_{ta}-A_{bc}$ and $r_a=-A_{ta}+A_{bc}$ were recomputed and hold.

**Verification.** All eleven files render in KaTeX with no failure, no unresolved link, no unpaired dollar, and no proof-end mark. The twelve statements were checked against the recomputed sixteen words: basis, Gram matrix $4I$, trace cell, $10=1+9$ and $15=9+6$.

## 12. The Plane Basis, Added to the $\mathfrak{su}(4)$ Article

**The demand.** The article built its fifteen from the eight arrays with steps 1 and 2 only, so every generator was a single word and touched two planes. Step 3, the resolution of the six pairs, was described in the corpus but not printed in the maths article, which left the reader dependent on a physics article for a fact of $\mathfrak{su}(4)$.

**The addition.** §*Step 3: The Plane Basis* now prints the fifteen as $A_{jk}=E_{jk}-E_{kj}$, $iS_{jk}=i(E_{jk}+E_{kj})$ and $iD,d_2,d_3$, one matrix to a display; proves the pair lemma (a combination is one-plane exactly when the two coefficients are equal or opposite, so the halves are the inverse of the Hadamard matrix); gives the pair table with its orientation signs; and gives the change of basis $\ell_a=-A_{ta}-A_{bc}$, $r_a=-A_{ta}+A_{bc}$, hence $\tfrac12(\ell_a+r_a)=-A_{ta}$ and $D_a=-A_{bc}$. §*The Two Bases Compared* sets the properties of the two side by side.

**The correction of a corpus sentence.** The old paragraph said the six $\ell_k,r_k$ were shared between the two bases. They are not: the plane basis contains no $\ell_k$ and no $r_k$, and the six are the two lines $\ell_a=-A_{ta}-A_{bc}$, $r_a=-A_{ta}+A_{bc}$. The paragraph now gives those two lines.

**What the article keeps.** The words basis stays the basis of the rotors, of the common spectrum $i,i,-i,-i$ and of the derivation spectrum $0^{8},(\pm2i)^{4}$, since those three rest on $K^{2}=-\mathrm{I}_4$, which the plane basis does not satisfy. The article says so in §*Which basis this article uses, and where*.

**The recomputation.** Every display and every identity was checked in exact arithmetic over $\mathbb{Q}(i)$: the fifteen are anti-Hermitian, traceless, of rank fifteen; the pair table and the six relations hold for each cyclic choice; the six outputs of the $\{t,a\}$ pairs are the six real arrays and the six of the $\{b,c\}$ pairs the six imaginary ones; $\beta$ is $32$ on the six $A_{ta},iS_{ta}$ and $0$ on the other nine, with a rank-one block $32\begin{pmatrix}1&1\\1&1\end{pmatrix}$ on each pair in the words basis; $\mathrm{ad}_{iD}$ has image six and kernel nine; the $225$ structure constants are all integers in the words basis and integral in the plane basis except the six brackets of a plane with its own partner, which carry $\pm\tfrac23$ and $\pm\tfrac43$; the spectra of the derivations are $0^{8},(\pm2i)^{4}$ for the words basis, $0^{6},(\pm i)^{4},\pm2i$ for a plane and $0^{10},(\pm4i)^{3}$ for $iD$.

**Verification of the file.** The article renders in KaTeX with no failure, no unpaired dollar, no proof-end mark, and no unresolved link; the display count is $54$ blocks.
