# Negative weights of Q-Kostka polynomials and two-column Macdonald coefficients

Kangsu Kim · KΛRMA Research · ORCID [0009-0003-3133-8151](https://orcid.org/0009-0003-3133-8151) · [KARMA082@proton.me](mailto:KARMA082@proton.me)

29 December 2026 | v1.0.0

## Abstract

The weights $N$ for which a $Q$-Kostka polynomial can have a negative coefficient form the set $\lbrace 35,36\rbrace\cup\lbrace N\in\mathbb{Z}:N\ge44\rbrace$. We compute signed horizontal strips through weight 44 and propagate a single pair above this range. The same recurrence gives a boundary term for first-part stability and a degree-preserving injection for inputs of length three. For the $(1,n)$-Macdonald family we compute a hook determinant and two-column coefficients of a symmetric kernel. Cancellation along a Young diagram determines the last two coefficients of an auxiliary polynomial.

**Source note.** Theorem 2 corrects Proposition 3.7 of Jiang, Jing and Liu [JJL] as stated in arXiv:2304.07439v1, which carries the journal reference Monatsh. Math. 201 (2023), 109–125. A search of arXiv, GitHub, and Zenodo on 29 December 2026 found no prior proof of the exact negative-weight classification $\lbrace 35, 36\rbrace \cup \lbrace N \ge 44\rbrace$ or the Theorem 2 correction.

## 1. The weight problem

### Definition 1

A strict partition has distinct positive parts in decreasing order. For strict $\lambda,\mu$ of weight $N$, write $L_{\lambda\mu}(t)=[Q_\lambda]G_\mu(X;t)$ in the normalization of Tudose and Zabrocki [TZ]. A negative weight is a positive $N$ for which some such polynomial has a negative coefficient.

### Theorem 1. Negative weights

The set of negative weights is $\lbrace 35,36\rbrace\cup\lbrace N\in\mathbb{Z}:N\ge44\rbrace$. There is exactly one ordered pair at 35, two at 36 and one at 44 with a negative coefficient.

Theorem 1 locates every weight at which [TZ, Conjecture 7] fails, disproved by [JL].

Jing and Liu [JL, Theorem B] give a family of weight $r(3r-1)/2$ for $r>2b\ge4$. Their example $(r,b)=(5,2)$ gives the term $-4t^6$ at 35. The next family weight is 51. We determine the full set by combining a finite sign test with common first-part insertion. The proof includes the exact calculation in Appendix A.

The distinction between insertion and increasing an existing part is essential. Jing and Liu [JL, Proposition 4.7] disprove the insertion monotonicity of [TZ, Conjecture 10] at weight 10. Theorem 2 concerns increasing an existing first part, the operation in [JJL, Proposition 3.7]. Insertion of a strictly larger part excludes every signed choice except the first. Increasing a part can remove a contribution of strip size zero. Section 3 identifies its coefficient.

## 2. Signed strips and the finite gap

Write $`B_i`$ for the neutral modes with $`B_iB_j+B_jB_i=2(-1)^i\mathbf 1_{\lbrace i=-j\rbrace}`$, $`B_0 1=1`$ and $`B_{-i}1=0`$ for $`i>0`$. For a sequence $`\gamma`$, put $`Q_\gamma=B_{\gamma_1}\cdots B_{\gamma_s}1`$. In the raising formula of [TZ, JL],

$$
G_\mu=\prod_{i<j}\left(1+2\sum_{k>0}t^k R_{ij}^k\right)Q_\mu ,
$$

all transfers $R_{ij}$ from $j$ to $i$ act on indices before straightening. Let $\nu\prec\xi$ mean $\xi_j\ge\nu_j\ge\xi_{j+1}$ with zero padding, and let $a(\xi/\nu)$ count runs of consecutive occupied columns of the ordinary horizontal strip. A hat denotes deletion.

### Lemma 1

With $L_{\varnothing,\varnothing}=1$ and $\mu=(m,\rho)$ one has

$$
L_{\lambda\mu}=\sum_{\lambda_i\ge m}(-1)^{i-1}t^{\lambda_i-m}
\sum_{\substack{|\xi|=|\rho|\\\lambda^{\hat i}\prec\xi}}
2^{a(\xi/\lambda^{\hat i})}L_{\xi\rho}.
\tag{1}
$$

**Proof of Lemma 1.** Mark total transfer to the first position by $u$. Each later vertex variable $z$ gains $(1+uz)/(1-uz)$, precisely translation of the tail alphabet by one letter in the generating function $\prod_{x\in X}(1+xz)/(1-xz)$. The adjoint of $Q$-Pieri [JJL, (3.8)], with squared norm $2^{\ell(\xi)}$, gives

$$
Q_\xi[X+u]=\sum_{\nu\prec\xi}2^{a(\xi/\nu)}
u^{|\xi|-|\nu|}Q_\nu[X].
$$

A transfer of size $s$ now inserts $B_{m+s}$ and contributes $t^s$. A repeated positive part vanishes. Otherwise insertion at place $i$ costs $i-1$ exchanges. Solving for $s$ gives (1). In particular the strip has size $\lambda_i-m$, as forced by homogeneity. The description below (3.9) of [JJL] v1 specifies $m$ instead. ∎

**Proof of Theorem 1.** Appendix A evaluates (1) for every strict pair through 44. The four negative terms listed there account for all exceptions. For $p>\max(\lambda_1,\mu_1)$ only the inserted part can meet the threshold in (1), and its strip is empty. Thus $L_{(p,\lambda),(p,\mu)}=L_{\lambda\mu}$ as in [TZ, JJL]. The pair at 35 has largest part 9 across both indices. Taking $p=N-35$ works exactly from 45 onward. The two pairs at 36 also require $p\ge10$. Consequently no common-head insertion from a smaller negative pair accounts for 37 through 44. The sign calculation excludes all other possibilities at 37 through 43 and supplies the separate witness at 44. ∎

## 3. The boundary of stability

### Theorem 2. First-part correction

Let $\lambda,\mu$ be strict partitions of the same positive weight. Set $\lambda_2=0$ for a one-part target. If $m=\mu_1\ge\lambda_2$ and $r\ge1$, write $\gamma+(r)$ for an increase of the first part by $r$. Then

$$
L_{\lambda+(r),\mu+(r)}-L_{\lambda\mu}
=\mathbf{1}_{\lbrace m=\lambda_2\rbrace}\ L_{(\lambda_1,\lambda_3,\ldots),\ (\mu_2,\mu_3,\ldots)} .
$$

The smallest weight where the difference is nonzero is 9. Its unique pair is $((5,4),(4,3,2))$.

**Proof of Theorem 2.** The first choice in (1) sees the same tails and difference $\lambda_1-m$ on both sides. A negative difference excludes that choice on both sides. The second part remains $\lambda_2$. Before the increase the second choice occurs precisely at equality, with negative sign, empty strip and multiplicity one. Afterwards $m+r>\lambda_2$. No later part qualifies. Subtraction gives the formula, correcting the unconditional equality under the weak inequality in [JJL, Proposition 3.7, (3.11)] v1.

At a failure $m=\lambda_2$, strictness forces $2m+1\le N\le m(m+1)/2$ by the first two target parts and the largest possible input. Thus $m\ge4$ and $N\ge9$. At 9 we must have $m=4$ and $\lambda=(5,4)$. Only $3+2$ writes 5 in distinct parts below 4. Formula (1) gives $2t^2+4t^3$ before and $4t^2+4t^3$ after the increase, for every $r\ge1$. ∎

### Lemma 2. Three input parts

For $\ell(\mu)\le3$, all coefficients of $L_{\lambda\mu}$ are nonnegative.

Tudose and Zabrocki [TZ, Proposition 8] prove nonnegativity when $\mu_i \ge \mu_{i+1} + \mu_{i+2} + \cdots$ for every $i$.

**Proof of Lemma 2.** One part is immediate. An input $(b,c)$ gives $(b+j,c-j)$ for $0\le j\le c$, dropping zero, with multiplier 1 at zero and $2t^j$ otherwise. Thus for $\mu=(m,b,c)$ a contributing outer strip shape has at most two parts and $\ell(\lambda)\le3$. Also $N\le3m-3$ excludes a third choice. Only $\lambda=(L,R,S)$ with $R\ge m$ needs attention, allowing $S=0$.

For a second choice $(i,j)$ we have $i\ge L\ge j\ge S$ and $i+j=b+c$. Map it to $(x,y)=(i-L+R,j+L-R)$. Then $x\ge R$ and $S<y=b+c-x\le R-3$. This invertible translation preserves whether the upper row grows. The lower row now grows and its columns stay separate from the upper ones. The number of runs cannot decrease. Both tail multipliers have scalar 2 since $i,x>b$, and $L-m+x-b=R-m+i-b$. Each negative term is therefore covered in its own degree by a distinct positive term of at least equal multiplicity. ∎

## 4. Cells, hooks and a determinant

### Definition 2

Use French coordinates $(i,j)$ starting at $(1,1)$ in a nonempty ordinary partition $\mu\vdash d$. Write $r_j$ and $r'_i$ for row lengths and column heights. For independent $q,t$ set

$$
B=\sum_{\mu}q^{i-1}t^{j-1},\quad T=\prod_{\mu}q^{i-1}t^{j-1},
\quad A=B-1,\quad M=(1-q)(1-t),\quad \Xi=1-MB.
$$

Brackets denote plethysm, with subtraction on power sums. Write $h_i=h_i[A]$, $e_i=e_i[A]$, $s_\gamma=s_\gamma[A]$, $h_0=e_0=1$ and $h_i=e_i=0$ for $i<0$. Put $P=e_2[\Xi]/(Mqt)$ and $D=h_2-P$.

### Theorem 3. A cell formula, hook bounds and a determinant

For any nonempty diagram,

$$
P=\sum_{(i,j)\in\mu}q^{i+r_j-2}t^{j+r'_i-2}.
\tag{2}
$$

For a hook $(u+1,1^v)$ of size $d\ge4$, $D\in\mathbb N[q,t]$ and $\deg_w D\ge2w(u_3)$, where $u_3$ is a third heaviest letter of $A$ for any positive weights on $q,t$.

For $`d\ge4`$ and $`n\ge a\ge b\ge1`$, put $`\lambda=(d^{n-a},(d-1)^{a-b},(d-2)^b,2,1^{a+b-2})`$. The Schur coefficient $`[s_\lambda]\widetilde H_\mu^{1,n}`$ is $`T J_{a,b}`$, where

$$
J_{a,b}=-\det\begin{pmatrix}
h_{a-1}&h_a&h_{a+1}\\h_{b-2}&h_{b-1}&h_b\\1&h_1&P
\end{pmatrix}
=\begin{cases}
D s_{(a-1,b-1)}-s_{(a-1,b-1,2)}&b\ge3,\\
D s_{(a-1,1)}&b=2,\\
D h_{a-1}+\mathbf{1}_{\lbrace a\ge2\rbrace}s_{(a-1,1,1)}&b=1 .
\end{cases}
$$

The last summand is omitted at $a=b=1$. The two cases $b\le2$ are coefficientwise nonnegative.

**Proof of Theorem 3, cell formula.** Using $2e_2=p_1^2-p_2$ gives $2qtP=MB^2+(1+q)(1+t)B(q^2,t^2)-2B$. Set $U_k=(1-q^{r_{k+1}})/(1-q)$ for $k\ge0$, so $B=\sum t^kU_k$. In $qtP$ the diagonal contributes $t^{2k}U_k(1+tq^{r_{k+1}})$. The paired terms $j<k$ contribute $(1-t)t^{j+k}U_k(1-q^{r_{j+1}})$. Since $t^{2k}+(1-t)\sum_{j<k}t^{j+k}=t^k$, the terms without row-end powers cancel against $B$. The remainder divided by $qt$ is

$$
\sum_{J\ge1} q^{r_J-1}t^{J-1}
\left(t^{J-1}U_{J-1}+\sum_{K>J}(t^{K-1}-t^{K-2})U_{K-1}\right).
$$

For column $i\le r_J$ the inner powers telescope to $t^{r'_i-1}$, giving (2). ∎

**Proof of Theorem 3, hook bound.** The corner in (2) gives $q^ut^v$. The other cells contribute $\sum_{i=u+1}^{2u}q^i+\sum_{j=v+1}^{2v}t^j$. Remove the pairs using the last letter of each axis from its complete function of degree two. With empty sums understood as zero this gives

$$
\begin{aligned}
D={}&h_2[q+\cdots+q^{u-1}]+h_2[t+\cdots+t^{v-1}]\\
&+\sum_{\substack{1\le i\le u,\ 1\le j\le v\\(i,j)\ne(u,v)}}q^it^j
-\mathbf{1}_{\lbrace v=0\rbrace}q^u-\mathbf{1}_{\lbrace u=0\rbrace}t^v .
\end{aligned}
$$

If $v=0$, then $u\ge3$ and one copy of $q^u$ comes from $q\cdot q^{u-1}$. The other axis works identically. Removing at most two terminal letters leaves a letter of weight at least $w(u_3)$. The square of the heaviest remaining letter survives even on a single axis since $2u-2>u$ for $u\ge3$, and similarly for $v$. This proves the bound including ties. It rules out the strict degree test of [JL] on these hooks. ∎

## 5. The coefficient kernel

Use $\Omega[X]=\sum_{i\ge0}h_i[X]$. For the Macdonald series $\mathcal H$ of [JL, (3.7)], with $Z=z_1+\cdots+z_d$ and $Z^*=\sum z_i^{-1}$, put

$$
R[U,V]=\Omega[-UV]\langle\mathcal H,\Omega[UZ]\Omega[VZ^*]\rangle_d,\qquad
r_{\alpha,\delta}=[s_\alpha[U]s_\delta[V]]R .
$$

Here the pairing extracts rational $`\mathrm{GL}_ d`$ character coefficients. The coefficient of the Schur product inside this pairing after multiplication by $`\Omega[-UV]`$ is $`\sum_\kappa(-1)^{|\kappa|}s_{\alpha/\kappa}[Z]s_{\delta/\kappa'}[Z^*]`$ by dual Cauchy. For $`\ell(\alpha)+\ell(\delta)\le d`$ this is $`\chi_\eta`$ with $`\eta_i=\alpha_i-\delta_{d+1-i}`$ by Albion [Alb, (10)], cited in [JL, (3.37)]. For $`\alpha,\delta\vdash k`$ and $`n\ge1`$, the polynomial projection of [BHMPS, Theorem 5.2.1] therefore gives

$$
[s_{(\eta+n1^d)'}]\widetilde{H}_\mu^{1,n}=T r_{\alpha,\delta}
\quad\bigl(\ell(\alpha)+\ell(\delta)\le d,\ \delta_1\le n\bigr).
\tag{3}
$$

Indeed the shift by $n$ keeps precisely the nonnegative weights and the involution $\omega$ transposes their indices.

**Completion of Theorem 3.** Take $\alpha=(a+b-1,1)$, $\delta=(a,b)$ in (3). The shifted transpose is the stated $\lambda$ of size $nd$. The two-letter extraction of [JL, Lemmas 2.1 and 3.3] gives $h_1s_{\delta/(1)}-P s_{\delta/(1,1)}-s_\delta$. Indeed the linear term in a second letter selects $(a+b-1,1)$ and the one-row contribution $s_\delta$, which is subtracted. Skew Jacobi–Trudi gives the displayed determinant even for $b=1,2$. Replacing $P$ by $h_2$ leaves the indicated Schur minor for $b\ge3$, equal rows for $b=2$, and a row exchange for $b=1$ (a repetition at $a=1$). At $n=a=b=1$ cancellation of $T$ as below gives $D=\widetilde{K}_{(d-2,2),\mu}$. Haiman positivity [Hai] finishes the proof. ∎

## 6. The two-column family

Define $E_X(z)=\sum e_i[X]z^i$. Put $H_{-1}=0$ and define $H_c$ for $c\ge0$ by the identity

$$
\begin{aligned}
M\sum_{c\ge0} H_c z^c
&=(q+t-1+(q+t-qt)z)E_A(z)-qt\ C(z),\\
C(z)&=\frac{E_B(z/q)E_B(z/t)}{(1+z)E_A(z/(qt))}.
\end{aligned}
\tag{4}
$$

### Theorem 4. Symmetry and two columns

For arbitrary alphabets $R[U,V]=R[V,U]$ and $r_{(k),\delta}=r_{\delta,(k)}=s_\delta[A]$ for $\delta\vdash k$, $k\ge1$. Both one-row families give nonnegative coefficients after (3), subject to $\ell(\delta)\le d-1$ and respectively $\delta_1\le n$ or $k\le n$.

For $d\ge3$, $0\le b\le a\le d-2$, $k=a+b\ge2$ one has

$$
[s_{(d-b,d-a,2,1^{k-2})}]\widetilde{H}_\mu^{1,2}
=T\bigl(H_a e_b-H_{b-1}e_{a+1}\bigr).
\tag{5}
$$

These coefficients are nonnegative for $b\le2$. For $d\ge2$ the endpoints and interior are

$$
H_0=-1,\quad H_1=0,\quad
H_c=\widetilde{K}_{(d-c,2,1^{c-2}),\mu}\quad(2\le c\le d-2),
\qquad H_{d-1}=0,\quad H_d=-T,
$$

and $H_c=0$ for $c>d$.

**Proof of Theorem 4.** Write $`\mathcal E_\tau=\omega\widetilde H_\tau`$, and let $`w_\tau`$ be the product over cells of $`(q^a-t^{l+1})(t^l-q^{a+1})`$ for arm $`a`$ and leg $`l`$. By [JL, Lemma 3.2, (3.19) and (3.28)],

$$
R[U,V]=\Omega[UV/M-UV]\sum_\tau
\frac{(-1)^{|\tau|}\mathcal{E}_\tau[U]\mathcal{E}_\tau[V]\mathcal{E}_\tau[\Xi]}{w_\tau T_\tau}.
$$

This proves symmetry. For one ordinary letter $u$, the sum becomes $S(V)=\Omega[-uV\Xi/M]$ by [JL, (3.33)], so $R[u,V]=\Omega[uAV]$. Cauchy extraction proves the one-row formulas.

We keep $V$ arbitrary in the calculation of [JL, (3.32)–(3.36)]. Let $\overline M=M/(qt)$ and $\mathcal L f=\mathrm{CT}_w\Omega[-wV]f[V+\overline M/w]$. The linear term of the spectral sum at $U=u+\varepsilon$ is $(1-\mathcal L)S/(u\overline M)$ by the eigenvalue calculation there. The shift in $S$ yields

$$
\frac{\mathcal L S}{S}
=\mathrm{CT}_w\Omega[-wV]\Omega[-u\Xi/(qtw)]
=\sum_{m\ge0}(u/qt)^m e_m[V]e_m[\Xi].
$$

After including the outer factor, multiply the linear term by $u$ and subtract $R[u,V]$. In bidegree $(k,k)$ for $k\ge2$ this removes the one-row term and isolates the shape $(k-1,1)$, since only this shape and $(k)$ have a tableau with one second letter. Thus if

$$
F(z)=-1+(1/M-1)z+(qt/M)(1-E_\Xi(z/(qt))),
$$

the coefficient at $\delta\vdash k$ equals $\sum_{m=0}^k [z^m]F(z)\ s_{\delta/(1^m)}[A]$ by vertical Pieri. For $\delta=(2^b,1^{a-b})$, dual Jacobi–Trudi gives

$$
s_{\delta/(1^m)}[A]=e_{a-m}e_b-e_{a+1}e_{b-1-m}.
$$

Since $\Xi=1-B+qB+tB-qtB$, $E_\Xi(z/(qt))E_A(z)=C(z)$. Consequently $F(z)E_A(z)=\sum H_cz^c$ by (4). The minor gives (5) via (3), using $a+2\le d$ and $\delta_1\le2$.

The first two terms of $`F`$ are $`-1+e_1z`$, so $`H_0=-1,H_1=0`$. For $`2\le c\le d-2`$ set $`a=c,b=0`$ and now use $`n=1`$ in (3). The transpose is $`(d-c,2,1^{c-2})`$. The normalization in [BHMPS, Section 5.2] is $`\widetilde H_\mu^{1,1}=\nabla\widetilde H_\mu=T\widetilde H_\mu`$. Hence

$$
T H_c=T\widetilde{K}_{(d-c,2,1^{c-2}),\mu}.
$$

Cancel $T\ne0$. For $b=0,1,2$ the subtracted term in (5) uses $H_{-1},H_0,H_1$, respectively. Positivity follows from [Hai] and the nonnegative alphabet $A$, including $a=1$.

For the remaining indices use zero-based cells $(i,j)$. Every denominator factor $1+zq^{i-1}t^{j-1}$ for a nonorigin cell has a distinct numerator occurrence. If $i>0$ use $(i-1,j)$ in $E_B(z/t)$, otherwise use $(0,j-1)$ in $E_B(z/q)$. Downward closure supplies the cells. The extra $1+z$ uses the still unused $(1,0)$ in $E_B(z/q)$ or, for a single column, $(0,1)$ in $E_B(z/t)$. This injection leaves exactly $d$ factors. Write $A^*=\sum_{x\in A}x^{-1}$. Taking their product and then their reciprocal sum gives

$$
[z^d]C=\frac T{qt},\qquad
[z^{d-1}]C=\frac T{qt}\bigl((q+t)(1+A^*)-1-qtA^*\bigr).
$$

Subtracting the denominator reciprocal sum is legitimate because each occurrence has been paired. The top terms of $E_A$ are $Tz^{d-1}+TA^*z^{d-2}$. Substitution in (4) gives $H_{d-1}=0$, $H_d=-T$ and zero thereafter. ∎

The boundary computation uses no character transfer beyond its length range. The sign of the general two-column difference for $b\ge3$ is left open.

## Appendix A. Finite certificate

The accompanying `verify.py` enumerates decreasing lists by choosing the first part and recurring with a smaller cap. Each list is produced once. For a tail row and every nonzero entry indexed by $\xi$, the algorithm chooses each $\nu_i$ in $[\xi_{i+1},\xi_i]$, rejects ties and deletes a terminal zero. It inserts $m+|\xi|-|\nu|$ into $\nu$ with the sign in (1). Every omitted target is zero by this exhaustive inverse description. The program independently translates the modes of $Q_\xi$, including zero modes and contractions, and compares the branching multiplicities.

| Weight | Nonzero pairs | Negative terms |
| --- | ---: | ---: |
| $1$ to $34$ and $37$ to $43$ | 4,222,275 | 0 |
| 35 | 136,845 | 1 |
| 36 | 177,369 | 2 |
| 44 | 1,264,615 | 1 |
| All 14,897,066 pairs | 5,801,104 | 4 |

| $N$ | $\lambda$ | $\mu$ | Term |
| --- | ---: | ---: | ---: |
| 35 | $(9,8,7,6,5)$ | $(8,7,6,5,4,3,2)$ | $-4t^6$ |
| 36 | $(9,8,7,6,5,1)$ | $(8,7,6,5,4,3,2,1)$ | $-4t^6$ |
| 36 | $(10,8,7,6,5)$ | $(8,7,6,5,4,3,2,1)$ | $-8t^7$ |
| 44 | $(11,10,9,8,6)$ | $(9,8,7,6,5,4,3,2)$ | $-8t^{10}$ |

**Exact sign test.** At tail weight $s$ let $U(s)$ maximize $\prod_i(1+2(\xi_i-\xi_{i+1}))$ over strict $\xi$ of weight $s$. This bounds the absolute row-sum multiplier since each positive row movement costs at most two and merging only lowers the count. The largest product of $U(s)$ over nonempty proper suffix weights of one input through 44 is $232\ 964\ 414\ 858\ 896\ 875<2^{63}$. Thus evaluation at $2^{64}$ preserves every coefficient as a balanced digit. Degree is bounded by $\sum_j(j-1)\mu_j$, the sum of suffix weights. In the lowest negative position no lower digit borrows, so the high bit there is set. If every coefficient is nonnegative all these bits are clear. Balanced remainders recover each flagged row entry.

**Additional checks.** Through weight 24, 52,197 pairs meet Theorem 2's hypothesis. There are 1,487 nonzero corrections. The program tests increments 1, 2 and 3. For three-part inputs with $\lambda_2\ge\mu_1$ through 36 there are 416 pairs with $\ell(\lambda)>3$ and 1,864 live second-choice strips on the remaining pairs. Of 99 hooks of sizes 4 through 14, 77 have both arms and 22 require an axis correction.

## Appendix B. Character checks and Lean scope

**Direct character extraction.** For each diagram of size 2 through 6 the verifier uses the raising series of [BHMPS, Definition 3.1.1, (13)]. It expands the factors in positive roots and alternates the shifted exponents with $\rho=(d-1,\ldots,0)$. Assigning the last exponent first fixes the total incoming root degree at that position. Enumerating its weak compositions determines the possible earlier positions. A prefix already exceeding the sum of the corresponding largest remaining exponents cannot be completed, since later transfers only increase prefix sums. This finite calculation tests both orders of the character indices independently of the kernel extraction.

The one-row check uses Schur branching for all admissible partners of weight at most 5 (435 cases). The two-column check covers all 222 admissible choices in this diagram range. The three determinant branches are checked for $1\le b\le a\le6$ in sizes 4 through 6, including direct character comparisons for $a+b\le5$. Identity (2) and the series endpoints are checked separately through size 14, the latter starting at size 2.

**Grade C formal supplement.** The Lean 4.35 recurrence is a function on lists with integer coefficient lists as output. It verifies negative examples at 35, 36 and 44 and one witness for every weight above 44 by common insertion. It also evaluates the weight-nine boundary pair and proves elementary inequalities and scalar cancellation under explicit hypotheses. The 22 declarations listed in `lean/Check.lean` include definitions. The model has no formal identification with Schur $Q$-functions, the Macdonald kernel or Haiman's theorem. The finite exclusions are certified computationally in Appendix A.

## AI-Assistance Disclosure

Large language models (Claude Opus, Gemini, and GPT/Codex) were used in proof search, exact-integer verification, Lean 4 formalization, and drafting. KΛRMA Research directed the research, set the verification standards, reviewed all results, and takes full responsibility for the content.

## References

**[Alb]** S. P. Albion. Universal characters twisted by roots of unity. *Algebraic Combinatorics* 6 (2023), 1653–1676. [doi:10.5802/alco.320](https://doi.org/10.5802/alco.320).

**[BHMPS]** J. Blasiak, M. Haiman, J. Morse, A. Pun and G. H. Seelinger. A raising operator formula for Macdonald polynomials. *Forum Math. Sigma* 13 (2025), e47. [doi:10.1017/fms.2025.8](https://doi.org/10.1017/fms.2025.8). [arXiv:2307.06517v1](https://arxiv.org/abs/2307.06517v1).

**[Hai]** M. Haiman. Hilbert schemes, polygraphs and the Macdonald positivity conjecture. *J. Amer. Math. Soc.* 14 (2001), 941–1006. [doi:10.1090/S0894-0347-01-00373-3](https://doi.org/10.1090/S0894-0347-01-00373-3).

**[JJL]** A. Jiang, N. Jing and N. Liu. $Q$-Kostka polynomials and spin Green polynomials. [arXiv:2304.07439v1](https://arxiv.org/abs/2304.07439v1). Journal record, *Monatsh. Math.* 201 (2023), 109–125. [doi:10.1007/s00605-023-01843-0](https://doi.org/10.1007/s00605-023-01843-0).

**[JL]** N. Jing and N. Liu. Determinantal identities and negative coefficients in Schur and Schur $Q$ expansions. [arXiv:2612.36091v1](https://arxiv.org/abs/2612.36091v1).

**[TZ]** G. Tudose and M. Zabrocki. A $q$-analog of Schur's $Q$-functions. In N. Jing (ed.), *Algebraic Combinatorics and Quantum Groups*, World Scientific, 2003, pp. 135–161. [doi:10.1142/9789812775405_0007](https://doi.org/10.1142/9789812775405_0007). [arXiv:math/0203046v2](https://arxiv.org/abs/math/0203046v2).
