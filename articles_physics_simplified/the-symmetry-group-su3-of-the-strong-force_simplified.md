# __The Symmetry Group SU(3) of the Strong Force (simplified)__

----> <a href="../articles_physics/the-symmetry-group-su3-of-the-strong-force.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The strong rung carries $\mathrm{Sym}=\mathrm{SU}(3)$, of dimension $8$ and rank $2$ — the stabiliser of a chosen line inside the rung above, $\mathrm{SU}(3)=\mathrm{Stab}_{\mathrm{SU}(4)}(\mathbb{C}e_t)$, reached on a formal copy of the carrier and not inside the algebra $\mathbb{B}$.

$$
\mathrm{Sym}=\mathrm{SU}(3),\qquad \dim\mathfrak{su}(3)=8,\qquad \operatorname{rank}=2.
$$

Eight generators: six that carry one colour line into another and two Cartan, the two Cartan being the two differences of the three diagonal frame. One group, and it is a *stabiliser* — not a new group added to the series, but the part of the rung above that leaves a chosen line alone.

The placement on the ladder: a force is a gauged generator, and the ladder is nested with counts $0,3,8,15$, so this rung is the third.

$$
\mathrm{SU}(1)\subset\mathrm{SU}(2)\subset\mathrm{SU}(3)\subset\mathrm{SU}(4),
$$

and the passage from fifteen to eight is the removal of the seven directions that move a line — six that carry it elsewhere and one that is its phase — while the passage from eight to three is the removal of the five that distinguish a line from the two it leaves.

## The Load-Bearing Ideas

### 1. The eight, and where they come from

The category's group is the internal group whose generators its connection carries,

$$
\tilde A=\sum_a\tilde A_aT_a,\qquad [T_a,T_b]=i\sum_c f_{abc}T_c,\qquad a=1,\dots,8,
$$

with $g_3$ the coupling and $f_{abc}$ the structure constants.

The count is eight, and it is two Cartan plus six roots: a basis of $\mathfrak{su}(3)$ is the six off-diagonal unit matrices $e_{ij}$ with $i\ne j$ plus the two traceless diagonal combinations — there are $3\cdot2=6$ ordered pairs and $3-1=2$ traceless diagonal directions, so $6+2=8=3^2-1$. The two diagonal generators are a maximal torus, hence rank two.

The octet is the stabiliser of a line: the eight are the directions of $\mathrm{SU}(4)$ that leave a chosen line fixed, $\mathrm{SU}(3)=\mathrm{Stab}_{\mathrm{SU}(4)}(\mathbb{C}e_t)$ of dimension $15-7=8$, the seven removed being the six that move the fixed line into one of the other three plus the phase of the line, and the eight that remain being exactly the root-and-Cartan system of $\mathfrak{su}(3)$ acting on the three lines orthogonal to the fixed one.

The eight is a degeneration, not a piece. $\mathfrak{su}(4)$ is simple — every one of its fifteen generators closes under brackets to all fifteen — so the adjoint has no proper ideal, no invariant subspace and no factor, and the passage from fifteen to eight is not a decomposition of the algebra. It is the algebra of a line that has been fixed. On the diagonal frame this shows as a rank drop: take a traceless diagonal $v=(v_t,\alpha,\beta,\beta)$ with $v_t+\alpha+2\beta=0$, whose $S_3$ orbit has inner product $\langle v_x,v_y\rangle=(v_t-3\beta)(v_t+\beta)$; the three orbit vectors are independent except at $v_t=0$, where they become dependent, their sum vanishes, and the rank of the triple drops from three to two. Set $v_t=0$ and the seven arrays that touch $t$ have nowhere to live: the eight is the residue of deleting a line. Under the spatial $S_3$ the multiplicities of the trivial representation differ, $\mathbf{15}=4\cdot\mathbf{1}\oplus\mathbf{1}'\oplus5\cdot\mathbf{2}$ against $\mathbf{8}=\mathbf{1}\oplus\mathbf{1}'\oplus3\cdot\mathbf{2}$ — four invariant directions against one — so a frame permuted by $S_3$ cannot be carried by the eight, which has no fourth line to absorb the trace. Above $M_{\mathrm{VR}}$ there is no line to delete and no eight; below it the vacuum picks the degenerate value.

### 2. The wall

No generator of this group is an element of $\mathbb{B}$ (the biquaternion algebra), and none can act $\mathbb{B}$-linearly on a $\mathbb{B}$-module: $\mathrm{SU}(3)$ is reached on a formal copy of the carrier, where its generators are endomorphisms of $\mathbb{B}$ and not elements of it — each of the eight is a sum of two or three Conway words $e_{\imath}[\,]e_{\jmath}$, none of them a single product. So the group has an address, and the algebra is not entered; *contained* means contained in the endomorphism algebra on the copy, not contained in $\mathbb{B}$.

Two lines of the claim, both true in different layers: layer A, no strong generator is an element of $\mathbb{B}$; layer B, each generator is a sum of two or three Conway words and so is an endomorphism of $\mathbb{B}$ on the formal copy. A reader who keeps one meaning of *reached* will find *the strong group is a residual* contradictory when it is not.

And why eight equals eight is a coincidence of counting: both $\mathbb{B}$ and $\mathfrak{su}(3)$ are eight real dimensional, and the equality is not an embedding — $\mathbb{B}$'s compact part is $\mathrm{U}(2)$, of dimension four, and its natural module is two-dimensional, whereas $\mathfrak{su}(3)$ needs a complex three-dimensional fundamental.

### 3. What the group acts on

The quarks sit in the complex three-dimensional fundamental $\mathbf{3}$ and the gluons in the eight-dimensional adjoint; the three colour lines are a coordinate label on the eight and not a charge — a sentence that names a line is physics only if it survives a relabelling of the three.

The ninth slot: what the breaking of the rung above supplies is $\mathfrak{u}(3)$ and not $\mathfrak{su}(3)$, so the strong sector arrives with one abelian direction beside it, $B-L$. The kernel of the adjoint action of the vacuum on the fifteen is $\mathfrak{u}(3)=\mathfrak{su}(3)\oplus\mathfrak{u}(1)$, of dimension nine; the extra direction is the sum of the three frame diagonals, and that is why the rank does not move from the rung above, $3\to3$, the same maximal torus — the strong group is the traceless part, and the abelian part is the $B-L$ direction of the same breaking.

The group and the count are not the same object: eight is the count of generators, nine the count of directions the kernel supplies, three the count of colour lines, and the hadron spectrum's counts are different again — an article that mixes these registers is wrong even when every individual number is right.

### 4. What the category does not supply

Supplied: the group and its count, the octet as a stabiliser of a line, the rank-two torus and its two differences, the triplet and the adjoint, the ninth direction that arrives with the breaking, and the two-layer statement of where the group lives.

Not supplied — five boundaries, stated as boundaries:

| boundary | what is missing |
| --- | --- |
| the group from the algebra alone | three colour lines, the beta coefficient and the parton densities are data; nothing in the series derives the dimension three, the group $\mathrm{SU}(3)$, or why the factor should exist |
| confinement | the mechanism is not derived; confinement is read as a loss of partonic information, and no confinement mechanism is available on the present construction — above $M_{\mathrm{VR}}$ there is no confinement at all |
| asymptotic freedom | the beta coefficient is imported as data, not computed from the framework; the one-loop coefficients are transcribed |
| a value | no strong coupling value and no $\Lambda_{\mathrm{QCD}}$: the article fixes the group and its count and no number |
| a different stage | the kinematic group is the same at every rung; this category supplies the strong rung and not a new spacetime |

## Five-Sentence Summary

1. The strong rung carries $\mathrm{SU}(3)$, dimension $8$ and rank $2$, as the stabiliser of a line inside $\mathrm{SU}(4)$: $15-7=8$, six moving directions and one phase removed, the eight being a degeneration of the diagonal frame and not a piece of the simple adjoint.
2. The eight split as six off-diagonal unit matrices and two traceless diagonals, $6+2=8=3^2-1$, forming a rank-two maximal torus.
3. Its generators are not elements of $\mathbb{B}$ but endomorphisms on a formal copy, each a sum of two or three Conway words $e_{\imath}[\,]e_{\jmath}$, and the equality of dimensions with $\mathbb{B}$ is a coincidence, since the compact part is $\mathrm{U}(2)$ of dimension four.
4. The breaking supplies $\mathfrak{u}(3)$ of dimension nine, the ninth direction being the sum of the three frame diagonals, which is why the rank reads $3\to3$.
5. What is not supplied is the group from the algebra, confinement, asymptotic freedom, any value, and any new stage.

## One-Sentence Version

The strong force's group is $\mathrm{SU}(3)$ of dimension $8$ and rank $2$, the stabiliser of a line in the rung above, living on a formal copy of the carrier outside $\mathbb{B}$, with $\mathfrak{u}(3)$'s ninth direction arriving beside it and every number and mechanism imported.

## What This Simplification Omits

- The summary, the notation table, further reading and the companion-article list; the alternative proofs of the dimension and stabiliser propositions; and the detail of matching the surviving directions to the $3\times3$ block.

Kept: the boxed group data; the eight-generator description with the two differences of the frame; the stabiliser-versus-new-group remark; the degeneration argument — simplicity, the $v_t=0$ rank drop of the diagonal frame, the deleted line and the $S_3$ multiplicities — showing that the eight is not a piece of the fifteen; the ladder with counts $0,3,8,15$ and the nesting; the $15\to8$ and $8\to3$ removal counts; the connection display with $f_{abc}$ and $g_3$; the $6+2=8=3^2-1$ count; the stabiliser display with $15-7=8$; the wall statement with Conway words $e_{\imath}[\,]e_{\jmath}$ and the copy; the two-layer distinction; the $8$-equals-$8$ coincidence with $\mathrm{U}(2)$ of dimension four; the $\mathbf{3}$ and adjoint; the colour-lines-as-label remark; the ninth-slot argument with $\mathfrak{u}(3)$ of dimension nine and $3\to3$; the registers 8, 9, 3; and all five unsupplied boundaries with the $\Lambda_{\mathrm{QCD}}$ and confinement qualifications.
