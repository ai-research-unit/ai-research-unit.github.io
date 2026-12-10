# __The Dirac Pair, Rewritten with No Dots__

## Introduction

The second line of the Dirac pair can be written without the conjugate gradient and without a dot:

$$
\boxed{\;\tilde{Ξ}_{\mathrm{sp},L}^{\natural}\tilde\nabla=2\pi\nu_m\,\tilde{Ξ}_{\mathrm{sp},R}^{\natural}\;}
$$

The line is equivalent to the one *The Dirac Equation in Biquaternionic Form* prints, on the same two fields. The warrant is one operator identity, applied once.

**The pair, as the corpus writes it.** The dynamics of a fermion of mass $m$ is the chiral pair

$$
\tilde\nabla\tilde{Ξ}_{\mathrm{sp},R}=2\pi\nu_m\,\tilde{Ξ}_{\mathrm{sp},L},
\qquad
\tilde\nabla^{\natural}\tilde{Ξ}_{\mathrm{sp},L}=2\pi\nu_m\,\tilde{Ξ}_{\mathrm{sp},R}.
$$

The first line applies the gradient on the left. The second applies the conjugate gradient on the left. Both lines are left multiplications, and the two operators differ. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

**What a dot is, and what the title removes.** A dot on a field is a placeholder for a conjugation. The corpus writes it $\tilde{Ξ}^{\bullet}$ and defines $\bullet$ as one of the four involutions ${}^{\natural}$, $\bar{\cdot}$, ${}^{*}$ and $\flat$ (*Antilinear Structure and the Two Kinds of Mass in Biquaternionic Form*, §*Why a Mass Is a Pairing with a Conjugate*). A dotted field therefore names a conjugation and does not say which. This article writes no dot: the conjugation is $\natural$ at every occurrence, and the object it acts on is named.

**What the title does not remove.** The tilde is part of the glyph of an element. It marks an element read with its scalar part, and it is not a dot. The tilde stays, on $\tilde\nabla$ and on $\tilde{Ξ}_{\mathrm{sp}}$. A draft that writes the gradient $\nabla$ names the same element; the displays keep the corpus's glyph.

**What the article claims, and what it does not.** It claims that the second line is equivalent to the rewritten line on the same two fields. It does not claim that the pair becomes a single equation. It does not claim that the conjugate gradient disappears from the algebra. It does not claim that the two sides become equal. The rewrite trades the conjugation of the operator for a conjugation of each field and a reversal of one side. Nothing else changes.

**The organisation.** §*The Two Equations* fixes the objects and their units. §*The Conjugate Gradient* defines $\tilde\nabla^{\natural}$ as the conjugate of $\tilde\nabla$. §*Reading the Second Equation* states what the line says as an operator equation. §*What the Conjugation Does to the Two Operators* proves the two identities and names the identity that is false. §*The Transposition of the Gradient* states the same exchange on the differential operator, where the reading of the gradient is what has to be named. §*The Rewrite, Step by Step* applies one of them. §*The Pair in the New Form* prints the pair in the new writing and states what the rewrite preserves.

## The Two Equations

### The Two Lines and Their Difference

**One operator per line, and the side is the same.** The first line is the left multiplication by $\tilde\nabla$. The second is the left multiplication by $\tilde\nabla^{\natural}$. The difference between the lines is the operator and not the side:

$$
\tilde\nabla\tilde{Ξ}_{\mathrm{sp},R}=L_{\tilde\nabla}\tilde{Ξ}_{\mathrm{sp},R},
\qquad
\tilde\nabla^{\natural}\tilde{Ξ}_{\mathrm{sp},L}=L_{\tilde\nabla^{\natural}}\tilde{Ξ}_{\mathrm{sp},L}.
$$

**What the second line is not.** It is not a right multiplication. The gradient is written before the field, so it differentiates the field and multiplies it on the left. A right multiplication would write the field first, $\tilde{Ξ}_{\mathrm{sp},L}\tilde\nabla$, and would differentiate the field from the other side. The two readings differ by a curl on a general field (*Left and Right Actions of Operators*), and the second line is not the right reading.

**Why the operator is conjugated.** The two lines must be independent, and a single left multiplier cannot distinguish the two components. The conjugation supplies the second operator: $\tilde\nabla^{\natural}$ is the same four derivatives with the three spatial units negated. The mass then couples the two lines. The construction is the one *Objects That Split Left and Right*, §*The Checklist*, records as the Dirac row.

### The Units

**Every derivative carries an inverse length.** The gradient differentiates with respect to the coordinates $R_{\imath}$, so each of its four coefficients carries the unit of an inverse length. The term on the right must carry the same unit, and it does: $2\pi\nu_m$ is an inverse length, where $\nu_m=m$ is the mass wave number

$$
\nu_m=m,
$$

the reciprocal of the Compton wavelength, $1/\nu_m=\lambda_C$ (*The Three Wavenumbers of a Particle*). The mass $m$ alone does not carry an inverse length, and the pair never writes it alone.

**The mass is central.** $2\pi\nu_m$ is a real scalar and multiplies the identity. It commutes with every element, and the conjugation fixes it, $\natural(2\pi\nu_m)=2\pi\nu_m$. Both facts are used below, and neither is an assumption about the dynamics.

### The Massless Limit

At $\nu_m=0$ the pair decouples into two one-sided equations,

$$
\tilde\nabla\tilde{Ξ}_{\mathrm{sp},R}=0,
\qquad
\tilde\nabla^{\natural}\tilde{Ξ}_{\mathrm{sp},L}=0.
$$

Each line then involves one component only. The rewrite below is a statement about the massive line as well as the massless one, because it uses no property of $2\pi\nu_m$ beyond its being central.

## The Conjugate Gradient

### The Definition

**The gradient is the element**

$$
\tilde\nabla=e_t\frac{\partial}{\partial R_t}
+\vec e_x\frac{\partial}{\partial R_x}
+\vec e_y\frac{\partial}{\partial R_y}
+\vec e_z\frac{\partial}{\partial R_z}.
$$

**The conjugation is the map**

$$
\natural:\ e_t\mapsto e_t,\qquad
\vec e_x\mapsto-\vec e_x,\qquad
\vec e_y\mapsto-\vec e_y,\qquad
\vec e_z\mapsto-\vec e_z .
$$

It fixes the scalar unit and negates the three vector units. Applied to the gradient it gives

$$
\boxed{\;
\tilde\nabla^{\natural}
=\natural(\tilde\nabla)
=e_t\frac{\partial}{\partial R_t}
-\vec e_x\frac{\partial}{\partial R_x}
-\vec e_y\frac{\partial}{\partial R_y}
-\vec e_z\frac{\partial}{\partial R_z}\;}
$$

This is the conjugate gradient. It is the same four derivatives with the sign of the vector part flipped.

### The Three Properties

**It is an involution.** $\natural\circ\natural=\mathrm{id}$. Applying the map twice returns every element, and it returns every operator built from an element.

**It is $\mathbb{C}$-linear.** $\natural(z\tilde X)=z\,\natural(\tilde X)$ for every complex number $z$. The central $i$ is fixed, so the conjugation of the algebra is not the complex conjugation of the coefficients.

**It is an anti-automorphism.** $(ab)^{\natural}=b^{\natural}a^{\natural}$ for all $a,b$. The order of a product is reversed. This is the property that exchanges the two sides.

| property | statement | residual over $100$ random pairs |
| --- | --- | --- |
| involutive | $\natural(\natural(\tilde X))-\tilde X$ | $0$ |
| $\mathbb{C}$-linear | $\natural(z\tilde X)-z\,\natural(\tilde X)$ | $0$ |
| anti-automorphism | $(\tilde X\tilde Y)^{\natural}-\tilde Y^{\natural}\tilde X^{\natural}$ | $0$ |
| fixes the scalar unit | $\natural(e_t)-e_t$ | $0$ |

The first two rows are immediate from the definition. The third is the one that carries the whole article, and it is the one the table verifies.

### One Operator, Not Two

**The conjugate gradient is an element.** It is not a new differential operator and not a new calculus. It is the conjugate of the element $\tilde\nabla$, written with the same four derivatives and the three spatial units negated. It acts on the algebra by left multiplication in the same way, and it is written $L_{\tilde\nabla^{\natural}}$ when the side has to be named.

**It is not the right reading of $\tilde\nabla$.** The right reading of the gradient writes the units after the differentiated field,

$$
\tilde X\overleftarrow{\tilde\nabla}=\sum_{\imath}\frac{\partial\tilde X}{\partial R_{\imath}}e_{\imath},
$$

and it differs from the left reading by a curl. The conjugate gradient is a left reading, of a different element. The two notions are different, and §*The Transposition of the Gradient* states the identity that carries one into the other.

## Reading the Second Equation

### As an Operator Equation

The second line is

$$
L_{\tilde\nabla^{\natural}}\tilde{Ξ}_{\mathrm{sp},L}=2\pi\nu_m\,\tilde{Ξ}_{\mathrm{sp},R}.
$$

Read in words: apply the left multiplication by the conjugate gradient to the field $\tilde{Ξ}_{\mathrm{sp},L}$, and the result is $2\pi\nu_m$ times the field $\tilde{Ξ}_{\mathrm{sp},R}$.

**The left side is an operator applied to a field.** The operator is $L_{\tilde\nabla^{\natural}}$. The field is $\tilde{Ξ}_{\mathrm{sp},L}$. The right side is a field multiplied by a scalar.

**The mass relates the two components.** It does not move a component across a side. The gradient is a left multiplier, so it does not carry a value across; the mass is central and does not carry one either. The pair relates the two components by a coefficient, and the coefficient is $2\pi\nu_m$ (*The Dirac Equation in Biquaternionic Form*, §*The Equation in the Algebra*).

### The Strongest Objection

**The objection.** If the second line can be written with the plain gradient on the right, why does the pair need the conjugate gradient at all?

**The answer.** The rewritten line is on the conjugated fields. On the same fields and the same side, the operator is $\tilde\nabla^{\natural}$, and no identity removes it. The rewrite trades a conjugation on the operator for a conjugation on both fields and a reversal of one side. The algebra keeps the conjugate gradient, and the pair keeps its two left multiplications when it is read on the original fields.

**The second objection.** Does the rewrite change the solutions?

**The answer.** It does not. The rewritten line is equivalent to the original line for the same $\tilde{Ξ}_{\mathrm{sp},L}$ and $\tilde{Ξ}_{\mathrm{sp},R}$, because $\natural$ is a bijection and $\natural^2=\mathrm{id}$. The pair is the same pair on the same fields.

## What the Conjugation Does to the Two Operators

### The Two Families

**Every element generates two operators.** For $\tilde Q\in\mathbb{B}$ and a field $\tilde X$,

$$
L_{\tilde Q}\tilde X=\tilde Q\tilde X,
\qquad
R_{\tilde Q}\tilde X=\tilde X\tilde Q .
$$

The first multiplies on the left and the second on the right. The letter names the element, and the side is the position (*Operator and Calculus Conventions*, §*The Operators*).

**The conjugation exchanges the families.** The exchange costs one application of $\natural$ on the operator and one on the field. The next subsection states the exchange twice, once from each side.

### The Two Identities

For every element $\tilde Q$,

$$
\boxed{\;
L_{\tilde Q}=\natural\,R_{\natural(\tilde Q)}\,\natural,
\qquad
R_{\tilde Q}=\natural\,L_{\natural(\tilde Q)}\,\natural\;}
$$

The two are one statement, written once from each side: exchange $L$ with $R$ and you get the other.

**In the notation of the corpus.** With $\natural(\tilde Q)=\tilde Q^{\natural}$, the same two lines read

$$
L_{\tilde Q}=\natural\,R_{\tilde Q^{\natural}}\,\natural,
\qquad
R_{\tilde Q}=\natural\,L_{\tilde Q^{\natural}}\,\natural,
$$

and the two are the two lines that *Operator and Calculus Conventions*, §*The Two Sides and the Renaming Theorem*, prints as $R_D=\natural\circ L_{D^{\natural}}\circ\natural$ and $L_D=\natural\circ R_{D^{\natural}}\circ\natural$.

### The Proof

**The first identity, in one line.** Apply $\natural L_{\tilde Q}\natural$ to a field $\tilde X$:

$$
\natural\bigl(L_{\tilde Q}(\natural\tilde X)\bigr)
=\natural\bigl(\tilde Q\,\natural\tilde X\bigr)
=(\natural\tilde X)^{\natural}\tilde Q^{\natural}
=\tilde X\tilde Q^{\natural}
=R_{\tilde Q^{\natural}}\tilde X .
$$

The second equality is the anti-automorphism, and the third is $\natural^2=\mathrm{id}$. Since $\tilde X$ is arbitrary, the operators agree.

**The second identity, in one line.** Apply $\natural R_{\tilde Q}\natural$ to $\tilde X$:

$$
\natural\bigl(R_{\tilde Q}(\natural\tilde X)\bigr)
=\natural\bigl((\natural\tilde X)\tilde Q\bigr)
=\tilde Q^{\natural}(\natural\tilde X)^{\natural}
=\tilde Q^{\natural}\tilde X
=L_{\tilde Q^{\natural}}\tilde X .
$$

**The step that is used below.** Multiply the first identity by $\natural$ on both sides and use $\natural^2=\mathrm{id}$:

$$
L_{\tilde Q}=\natural\,R_{\tilde Q^{\natural}}\,\natural .
$$

This is the form in which the identity enters the rewrite. The operator on the left is a left multiplication; the operator on the right is a right multiplication, conjugated on both sides.

### The Identity That Is False

**The claim to reject.** It is tempting to write

$$
R_{\tilde Q}=\natural\,L_{\tilde Q}\,\natural
$$

with the same $\tilde Q$ on both sides. The identity above has $\tilde Q^{\natural}$ in the middle, not $\tilde Q$. The tempting form is false off the centre.

**The proof.** The identity gives $\natural L_{\tilde Q}\natural=R_{\tilde Q^{\natural}}$. The tempting form therefore asserts $R_{\tilde Q}=R_{\tilde Q^{\natural}}$. The right multiplication is faithful, so this holds exactly when $\tilde Q=\tilde Q^{\natural}$, that is, when the vector part of $\tilde Q$ vanishes. That is the centre of the algebra, the complex scalars.

**A witness.** Take $\tilde Q=3\vec e_x$ and $\tilde X=\vec e_y$. Then

$$
R_{\tilde Q}\tilde X=3\vec e_y\vec e_x=-3\vec e_z,
\qquad
\natural L_{\tilde Q}\natural\tilde X
=\natural\bigl(3\vec e_x(-\vec e_y)\bigr)
=\natural(-3\vec e_z)
=+3\vec e_z .
$$

The two differ by $6\vec e_z$. Take $\tilde Q=\lambda e_t$ with $\lambda$ scalar and the two agree, because $\natural$ fixes $\lambda e_t$.

**The check.** On $100$ random elements the residual of $\natural L_{\tilde Q}\natural-R_{\tilde Q^{\natural}}$ is $0$. On the same elements the residual of $\natural L_{\tilde Q}\natural-R_{\tilde Q}$ is nonzero in every trial when $\tilde Q$ is not central, and $0$ when it is.

### The Table of Residuals

The identities of this section, recomputed on $100$ random complex elements of $\mathbb{B}$:

| identity | residual |
| --- | --- |
| $\natural L_{\tilde Q}\natural-R_{\tilde Q^{\natural}}$ | $0$ |
| $L_{\tilde Q}-\natural R_{\tilde Q^{\natural}}\natural$ | $0$ |
| $\natural R_{\tilde Q}\natural-L_{\tilde Q^{\natural}}$ | $0$ |
| $R_{\tilde Q}-\natural L_{\tilde Q^{\natural}}\natural$ | $0$ |
| $R_{\tilde Q}-\natural L_{\tilde Q}\natural$, non-central $\tilde Q$ | nonzero in all $100$ trials |
| $R_{\tilde Q}-\natural L_{\tilde Q}\natural$, central $\tilde Q$ | $0$ |

The last two rows are the same computation on two families of elements. They are the reason the middle element of the identity must be transported.

## The Transposition of the Gradient

### The Transposed Reading

**The arrow says which factor is differentiated.** A gradient written before a field differentiates that field, $\tilde\nabla\tilde Q_1$. Written after it, the same glyph differentiates what stands on its left, and the long arrow over the glyph marks that reading, $\tilde Q_1\overleftarrow{\tilde\nabla}$. The arrow points back at the factor the operator acts on. The mark belongs to the operator and not to the field, and it is not the short arrow of a pure part, which sits on an element and marks its vector part alone.

**The definition puts the unit after the derivative.**

$$
\tilde Q_1\overleftarrow{\tilde\nabla}
:=\sum_{{\imath}\in\{t,x,y,z\}}\frac{\partial\tilde Q_1}{\partial R_{\imath}}e_{\imath} .
$$

The four derivatives are the same four, in the same four directions, and each unit stands after the derivative it multiplies.

**The integration articles name this object $\nabla^{R}$.** The name is a position: it records which factor the derivative differentiates. It is not a second operator and not a new calculus. It is the gradient with its two factors exchanged, and the exchange is an identity about the order of the units.

### The Identity

For every element-valued field $\tilde Q_1$,

$$
\boxed{\;\bigl(\tilde Q_1\overleftarrow{\tilde\nabla}\bigr)^{\natural}=\tilde\nabla^{\natural}\tilde Q_1^{\natural}\;}
\qquad\Longrightarrow\qquad
\tilde Q_1\overleftarrow{\tilde\nabla}=\bigl(\tilde\nabla^{\natural}\tilde Q_1^{\natural}\bigr)^{\natural}.
$$

The boxed line is the content. The second display is the same line solved for the arrowed reading, and $\natural^2=\mathrm{id}$ licenses the step.

**The proof is one term.** Three facts carry it, and each is visible in the coefficient basis: the involution is linear over $\mathbb{C}$, it acts on a unit and on nothing else, and it leaves $\partial/\partial R_{\imath}$ alone because a coordinate is a complex scalar. Write $\varepsilon_{\imath}$ for the sign it gives the unit $e_{\imath}$. The anti-automorphism reverses the order of the two factors, and the $\mu$-th term on the left is

$$
\Bigl(\frac{\partial\tilde Q_1}{\partial R_{\imath}}e_{\imath}\Bigr)^{\natural}
=\bigl(e_{\imath}\bigr)^{\natural}\Bigl(\frac{\partial\tilde Q_1}{\partial R_{\imath}}\Bigr)^{\natural}
=\varepsilon_{\imath} e_{\imath}\frac{\partial\tilde Q_1^{\natural}}{\partial R_{\imath}},
$$

which is the $\mu$-th term of $\tilde\nabla^{\natural}\tilde Q_1^{\natural}$. The four terms add to the boxed line, and $\natural^2=\mathrm{id}$ returns the arrow.

**Three properties, and nothing else.** Linearity over $\mathbb{C}$, action on the units at fixed coordinate, and commutation with the derivative. No metric, no mass, no frame and no field equation enters. That is why the identity holds of every element rather than of the solutions of anything.

### What the Identity Says

**A right action is the conjugation of a left action.** Conjugate the field, apply the conjugate gradient from the left, conjugate the result. In the notation of §*The Two Identities*,

$$
\boxed{\;R_{\tilde\nabla}=\natural\circ L_{\tilde\nabla^{\natural}}\circ\natural\;}
$$

read on a differential operator rather than on a multiplication. The identity of §*The Two Identities* is stated for multiplication by an element, so the passage to the gradient is the sum over $\mu$ just written, not a substitution.

**It needs no equation.** No mass, no chirality, no pair of fields. The identity holds of an operator applied to any field at all: a solution of the Dirac pair, a field that solves nothing, a product, a constant.

**With a connection nothing changes.** A representative connection enters $\tilde\nabla_{\mathrm{gco}}$ only through one complex coefficient per direction, and $\natural$ fixes every complex scalar. The computation above therefore repeats with no change and gives

$$
\boxed{\;
\bigl(\tilde Q_1\overleftarrow{\tilde\nabla_{\mathrm{gco}}}\bigr)^{\natural}
=\tilde\nabla_{\mathrm{gco}}^{\natural}\,\tilde Q_1^{\natural}\;}
$$

at the same residual. The identity is a statement about the order of the basis units, and a connection brings no unit of its own to reorder.

### The Chiral Instance

**The chiral pair is the case usually quoted.** Transposing the second line with $\tilde Q_1=\tilde{Ξ}_{\mathrm{sp},L}^{\natural}$ and using $\natural(2\pi\nu_m)=2\pi\nu_m$,

$$
\boxed{\;
\tilde\nabla^{\natural}\tilde{Ξ}_{\mathrm{sp},L}=2\pi\nu_m\,\tilde{Ξ}_{\mathrm{sp},R}
\qquad\Longrightarrow\qquad
\tilde{Ξ}_{\mathrm{sp},L}^{\natural}\overleftarrow{\tilde\nabla}=2\pi\nu_m\,\tilde{Ξ}_{\mathrm{sp},R}^{\natural}\;}
$$

one line, with the derivative written to the right of $\tilde{Ξ}_{\mathrm{sp},L}^{\natural}$ and the same mass in place. This is the line of §*The Rewrite, Step by Step*, with the arrow written.

**Read alone, the pair suggests that the right action is a property of the Dirac equation.** It is not. The two lines hold of the first equation as well, of a massless field, and of any equation in which one field stands to the right of a derivative. Only the right-hand side comes from the Dirac pair; the identity is indifferent to it.

### Why the Name $\nabla^{R}$ Is Still Written

**The identity holds for a field, and a product of fields is a field.** What it does not do is move the derivative off one factor of a product while the other stays. On $\tilde Q_1\tilde Q_2$ the Leibniz rule puts the unit after the whole bracket,

$$
(\tilde Q_1\tilde Q_2)\overleftarrow{\tilde\nabla}
=\sum_{\imath}\Bigl(\frac{\partial\tilde Q_1}{\partial R_{\imath}}\tilde Q_2
+\tilde Q_1\frac{\partial\tilde Q_2}{\partial R_{\imath}}\Bigr)e_{\imath} ,
$$

and the unit does not pass to the left of $\tilde Q_2$. Moving it there takes a commutation with the basis, and a commutation is available only for a central $\tilde Q_2$.

**The witness.** With $\tilde Q_1=R_x\vec e_x$ and $\tilde Q_2=\vec e_y$ the rule that puts the unit in the middle returns $-\vec e_y$, and the product rule returns $+\vec e_y$. The difference is $2\vec e_y$, and it comes from the one derivative that does not vanish. The unit stands on the wrong side of a factor. That defect is why the name $\nabla^{R}$ is written with the arrow: the superscript fixes the factor, and the arrow alone cannot, once a product stands under it.

### The Rest of the Statement

**The arrays, the slots and the adjoint are computed elsewhere.** The congruence $N\,L(a^{\natural})\,N=R(a)$ on the basis operator algebra, the entry-by-entry identity $N\,L^{\mathrm{axf}}(\tilde\nabla)\,N=R^{\mathrm{axf}}(\tilde\nabla^{\natural})$, the comparison with the dagger, and the residuals of each line are in *Left and Right Actions of Operators*, §*The Transposition Through the Conjugation*, and in *Operator and Calculus Conventions*, §*The Two Sides and the Renaming Theorem*. This article needs one line of that section, the boxed identity, and uses it once.

## The Rewrite, Step by Step

### Step One: Replace the Operator

The second equation is

$$
L_{\tilde\nabla^{\natural}}\tilde{Ξ}_{\mathrm{sp},L}=2\pi\nu_m\,\tilde{Ξ}_{\mathrm{sp},R}.
$$

Apply the identity $L_{\tilde Q}=\natural R_{\natural(\tilde Q)}\natural$ with $\tilde Q=\tilde\nabla^{\natural}$:

$$
L_{\tilde\nabla^{\natural}}
=\natural\,R_{\natural(\tilde\nabla^{\natural})}\,\natural
=\natural\,R_{\tilde\nabla}\,\natural .
$$

The last equality is $\natural(\tilde\nabla^{\natural})=\tilde\nabla$, which is $\natural^2=\mathrm{id}$ applied to $\tilde\nabla$.

Substitute:

$$
\natural\,R_{\tilde\nabla}\,\natural\,\tilde{Ξ}_{\mathrm{sp},L}
=2\pi\nu_m\,\tilde{Ξ}_{\mathrm{sp},R}.
$$

### Step Two: Apply the Right Action

**By definition,** $R_{\tilde\nabla}\tilde X=\tilde X\tilde\nabla$. With $\tilde X=\natural\tilde{Ξ}_{\mathrm{sp},L}$,

$$
R_{\tilde\nabla}\bigl(\natural\tilde{Ξ}_{\mathrm{sp},L}\bigr)
=\bigl(\natural\tilde{Ξ}_{\mathrm{sp},L}\bigr)\tilde\nabla
=\tilde{Ξ}_{\mathrm{sp},L}^{\natural}\tilde\nabla .
$$

This is the product of the element $\tilde{Ξ}_{\mathrm{sp},L}^{\natural}$ with the operator $\tilde\nabla$ on its right. The gradient differentiates the field, and the unit of each term follows the derivative. The corpus writes this reading with the long arrow, $\tilde{Ξ}_{\mathrm{sp},L}^{\natural}\overleftarrow{\tilde\nabla}$, and names it $\nabla^{R}$ (*Left and Right Actions of Operators*). The displays below write the product plainly, because the right factor is the operator and the reading is unambiguous; §*The Transposition of the Gradient* uses the arrow, where the reading is the subject.

### Step Three: Keep the Outer Conjugation

Substitute the previous display into the equation of Step One:

$$
\natural\bigl(\tilde{Ξ}_{\mathrm{sp},L}^{\natural}\tilde\nabla\bigr)
=2\pi\nu_m\,\tilde{Ξ}_{\mathrm{sp},R}.
$$

This is the right-multiplied form of the second line, with the field conjugated and the outer conjugation kept. The left side is a conjugation of a right action. The right side is the mass times the unconjugated field.

### Step Four: Remove the Outer Conjugation

Apply $\natural$ to both sides:

$$
\natural\Bigl(\natural\bigl(\tilde{Ξ}_{\mathrm{sp},L}^{\natural}\tilde\nabla\bigr)\Bigr)
=\natural\bigl(2\pi\nu_m\,\tilde{Ξ}_{\mathrm{sp},R}\bigr).
$$

On the left, $\natural^2=\mathrm{id}$. On the right, $\natural(2\pi\nu_m)=2\pi\nu_m$ because the mass is central, and $\natural(\tilde{Ξ}_{\mathrm{sp},R})=\tilde{Ξ}_{\mathrm{sp},R}^{\natural}$. Hence

$$
\tilde{Ξ}_{\mathrm{sp},L}^{\natural}\tilde\nabla
=2\pi\nu_m\,\tilde{Ξ}_{\mathrm{sp},R}^{\natural}.
$$

This is the right-multiplied form with the outer conjugation removed. It is the line of the Introduction. It carries no conjugate operator and no dot.

### The Check

The chain was recomputed on $20$ random polynomial fields with six monomials each, with analytic derivatives, and on $100$ random element pairs. The Euclidean residual of $\natural(\tilde{Ξ}_{\mathrm{sp},L}^{\natural}\tilde\nabla)-2\pi\nu_m\tilde{Ξ}_{\mathrm{sp},R}$ with $\tilde{Ξ}_{\mathrm{sp},R}$ defined by the original second line is $1.1\times10^{-15}$ at worst. The residual of $\tilde{Ξ}_{\mathrm{sp},L}^{\natural}\tilde\nabla-2\pi\nu_m\tilde{Ξ}_{\mathrm{sp},R}^{\natural}$ is the same. A conjugate was taken at every step, and the two sides were compared term by term in the coefficient basis.

## The Pair in the New Form

### The Mixed Form

With the second line rewritten and the first left as it stands, the pair reads

$$
\boxed{\;
\tilde\nabla\tilde{Ξ}_{\mathrm{sp},R}=2\pi\nu_m\,\tilde{Ξ}_{\mathrm{sp},L},
\qquad
\tilde{Ξ}_{\mathrm{sp},L}^{\natural}\tilde\nabla=2\pi\nu_m\,\tilde{Ξ}_{\mathrm{sp},R}^{\natural}\;}
$$

**One line on each side.** The first line is a left action of the gradient. The second is a right action of the same gradient, on the conjugate of the other field. Neither line carries a conjugate operator.

**The same fields.** The two lines of this pair are the two lines of the original pair, on the same $\tilde{Ξ}_{\mathrm{sp},L}$ and $\tilde{Ξ}_{\mathrm{sp},R}$. The second line was rewritten by an identity, not by a change of variable. The solution set is unchanged.

**The cost.** The conjugation moved from the operator to the two fields, and the second line moved from the left to the right. Nothing was gained for free, and nothing was lost.

### The Two Right-Reading Lines

The first line can be put on the right as well, by conjugating it. Since $\natural$ is an anti-automorphism,

$$
\bigl(\tilde\nabla\tilde{Ξ}_{\mathrm{sp},R}\bigr)^{\natural}
=\tilde{Ξ}_{\mathrm{sp},R}^{\natural}\tilde\nabla^{\natural}
=2\pi\nu_m\,\tilde{Ξ}_{\mathrm{sp},L}^{\natural}.
$$

The pair then reads

$$
\tilde{Ξ}_{\mathrm{sp},R}^{\natural}\tilde\nabla^{\natural}=2\pi\nu_m\,\tilde{Ξ}_{\mathrm{sp},L}^{\natural},
\qquad
\tilde{Ξ}_{\mathrm{sp},L}^{\natural}\tilde\nabla=2\pi\nu_m\,\tilde{Ξ}_{\mathrm{sp},R}^{\natural}.
$$

**Both lines are right actions.** Both fields are conjugated, and the two operators are $\tilde\nabla^{\natural}$ and $\tilde\nabla$.

**The two writings are exchanged by the conjugation.** Conjugate either line of this pair and you get the corresponding line of the original pair. Conjugate either line of the original pair and you get the corresponding line of this pair. The two pairs are the same two equations, read on opposite sides.

**What this form is not.** It is not an equation on the original fields. The fields of this pair are $\tilde{Ξ}_{\mathrm{sp},L}^{\natural}$ and $\tilde{Ξ}_{\mathrm{sp},R}^{\natural}$, the conjugates of the original fields. The map $(\tilde{Ξ}_{\mathrm{sp},L},\tilde{Ξ}_{\mathrm{sp},R})\mapsto(\tilde{Ξ}_{\mathrm{sp},L}^{\natural},\tilde{Ξ}_{\mathrm{sp},R}^{\natural})$ is a bijection of solution sets, not the identity (*Operator and Calculus Conventions*, §*The Two Sides and the Renaming Theorem*). The two right-reading lines are the image of the pair, and the mixed form is the pair itself.

### What the Rewrite Preserves

**The solutions.** The mixed form has the same solution set as the original pair, field by field, because each line is equivalent to the line it replaces.

**The mass.** The coefficient $2\pi\nu_m$ is untouched. It stays on the right, central and real. The rewrite uses $\natural(2\pi\nu_m)=2\pi\nu_m$ and no other property of the mass.

**The components.** The two lines still name the same two components of the same field. The conjugation is applied to a component and does not rename it: the symbol $\tilde{Ξ}_{\mathrm{sp},L}^{\natural}$ names the conjugate of the $L$ component, not the $R$ component.

**The algebra.** The conjugate gradient remains in the algebra. It is the operator of the second line in the original writing, and it is the operator of the first line of the all-right pair.

### What the Rewrite Does Not Do

**It does not make the two operators equal.** $R_{\tilde Q}$ and $\natural L_{\tilde Q}\natural$ differ off the centre, and the rewrite never asserts their equality. The identity it uses transports the parameter to $\tilde Q^{\natural}$.

**It does not put both lines on the same side without conjugating the fields.** The mixed form has one line on each side. The all-right form conjugates both fields. There is no writing with both lines on the right and the original fields.

**It does not remove the conjugation from the algebra.** The operator loses its conjugation and each field gains one. The count rises from one to two, and the side of one line changes.

**It does not change the physical content.** The pair describes the same fermion, the same mass and the same two components. The rewriting is a change of side and a transport of the involution, and it is invertible at every step.

## Summary

The second line of the Dirac pair, $\tilde\nabla^{\natural}\tilde{Ξ}_{\mathrm{sp},L}=2\pi\nu_m\tilde{Ξ}_{\mathrm{sp},R}$, is equivalent to $\tilde{Ξ}_{\mathrm{sp},L}^{\natural}\tilde\nabla=2\pi\nu_m\tilde{Ξ}_{\mathrm{sp},R}^{\natural}$. The conjugate operator is gone from the line, the conjugation is written on the two fields, and the side is reversed.

The step is one identity. For every element $\tilde Q$, $L_{\tilde Q}=\natural R_{\natural(\tilde Q)}\natural$. The identity is the exchange of the two families of multipliers under the quaternion conjugation, and it is exact because $\natural$ is an involution, is $\mathbb{C}$-linear and reverses the order of a product.

The identity that would remove the conjugation without transporting it, $R_{\tilde Q}=\natural L_{\tilde Q}\natural$, is false off the centre. The difference is the vector part of $\tilde Q$, and the witness $3\vec e_x$ against $\vec e_y$ shows it in one line.

The pair in the mixed form has one line on the left and one on the right, both acting by the plain gradient, on the original fields. Conjugating the whole pair puts both lines on the right, at the price of conjugating both fields. The two writings are the same two equations, read on opposite sides.

The same exchange holds on the differential operator itself. For every element-valued field $\tilde Q_1$, $(\tilde Q_1\overleftarrow{\tilde\nabla})^{\natural}=\tilde\nabla^{\natural}\tilde Q_1^{\natural}$, so the right reading of the gradient is the conjugation of its left reading. The identity needs no equation, and the chiral pair is one instance of it rather than its source.

No dot is needed in either writing. The conjugation is $\natural$ at every occurrence, the tilde stays on the glyphs that carry it, and the side is the position of the factor.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb{B}$ | the biquaternion algebra, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$ |
| $\natural$ | the quaternion conjugation, $e_t\mapsto e_t$ and $\vec e_k\mapsto-\vec e_k$; an involutive $\mathbb{C}$-linear anti-automorphism |
| $\tilde\nabla$ | the gradient, $\sum_{\imath} e_{\imath}\partial/\partial R_{\imath}$ |
| $\tilde\nabla^{\natural}$ | the conjugate gradient, $\sum_{\imath}\varepsilon_{\imath} e_{\imath}\partial/\partial R_{\imath}$ with $\varepsilon_{\mathrm{sgn}}=(1,-1,-1,-1)$ |
| $L_{\tilde Q}$, $R_{\tilde Q}$ | left and right multiplication by $\tilde Q$ |
| $\tilde{Ξ}_{\mathrm{sp},L}$, $\tilde{Ξ}_{\mathrm{sp},R}$ | the two components of the Dirac field |
| $2\pi\nu_m$ | the mass coefficient, with $\nu_m=m$ the mass wave number; central and real |
| $\bullet$ | the corpus's placeholder for a conjugation; not used in this article |
| $\tilde X\overleftarrow{\tilde\nabla}$ | the right reading of the gradient, $\sum_{\imath}(\partial\tilde X/\partial R_{\imath})e_{\imath}$; also written $\nabla^{R}$ where the differentiated factor has to be named |
| $\tilde\nabla_{\mathrm{gco}}$ | the locally covariant gradient, $\sum_{\imath} e_{\imath}\tilde\nabla_{\mathrm{gco},{\imath}}$ with central coefficients |
| $N$, $\mathsf C$ | $\operatorname{diag}(1,-1,-1,-1)$, the array of the congruence $\mathsf C\,L(a^{\natural})\,\mathsf C=R(a)$ |

## Further Reading

- [The Dirac Equation in Biquaternionic Form](../articles_physics/the-free-dirac-equation-in-biquaternionic-form.html), for the chiral pair, the two components and the mass as the central coupling.
- [Operator and Calculus Conventions](../articles_physics/operator-and-calculus-conventions.html), §*The Two Sides and the Renaming Theorem*, for the identity $R_D=\natural\circ L_{D^{\natural}}\circ\natural$ and the bijection of solution sets.
- [Algebra and Element Conventions](../articles_physics/algebra-and-element-conventions.html), for the algebra, the coefficient basis and the conjugation $\natural$.
- [Antilinear Structure and the Two Kinds of Mass in Biquaternionic Form](../articles_physics/antilinear-structure-and-the-two-kinds-of-mass-in-biquaternionic-form.html), §*Why a Mass Is a Pairing with a Conjugate*, for the placeholder $\bullet$ and the four involutions it can name.
- [Left and Right Actions of Operators](left-and-right-actions-of-operators.html), §*The Transposition Through the Conjugation*, for the two readings of the gradient, the long arrow, the difference by a curl and the identity of this article's §*The Transposition of the Gradient* proved at greater length.
- [The Hermitian Pair in Components: Left, Right, Two Sides](the-hermitian-pair-in-components-left-right-two-sides.html), for the same exchange written in explicit arrays.
- [The Transposition of the Two Sides in Axis-Free Matrices](the-transposition-of-the-two-sides-in-axis-free-matrices.html), for the transport of the parameter and the matrix form of the congruence.
- [Objects That Split Left and Right](objects-that-split-left-and-right.html), §*The Checklist*, for the Dirac row and the reason a left multiplier cannot cross the two components.
- [The Covariant Derivative and Connection in Biquaternionic Form](../articles_physics/the-covariant-derivative-and-connection-in-biquaternionic-form.html), §*The Covariant Gradient*, for the central coefficients of $\tilde\nabla_{\mathrm{gco}}$.
- [Operator Chirality on the Biquaternion Algebra](../articles_maths/operator-chirality-on-the-biquaternion-algebra.html), §*Conjugation Exchanges the Sides*, for the congruence $\mathsf C\,L(a^{\natural})\,\mathsf C=R(a)$ and the array $N$.
