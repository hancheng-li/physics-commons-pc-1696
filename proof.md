# A mixed convex-hull criterion for strings with Abelian anomaly inflow

**Physics Commons [PC-1696](https://openrsi.foundation/openrsi-physics/commons/p/PC-001696/) · Proposed conjecture and conditional theorems**

A magnetic string of tension $T$ and anomaly matrix $K$ should be allowed to support the magnetic Weak Gravity Conjecture (WGC) only if the bulk particle spectrum can accommodate its anomaly. The test below assigns a precise meaning to this requirement. It treats a purely off-diagonal coupling by a **product** of the two attainable charge-to-mass ratios. Either tower may be heavy. The product is sharp in a circle compactification.

The proposal goes beyond [Heidenreich, Reece and Rudelius, §§3.2, 5 and App. B](https://arxiv.org/pdf/2108.11383) and [Kaya and Rudelius, §§3, 6](https://arxiv.org/pdf/2202.04655), who identified the scale relations and asked for a mixed convex hull. [Licciardello and Martucci, §§3–4, especially (4.18)](https://arxiv.org/pdf/2606.26004) give multi-axion constraints on symmetry-breaking scales. Here the observable is the support of the particle charge-to-mass hull. The new proposal is a simultaneous constraint on that hull and the choice of magnetic WGC witnesses. Its perturbative justification uses a known spectral-flow mechanism.

## 1. Domain, normalizations and spectra

Take asymptotically flat spin theories in $d=4$ or $d\ge7$, with massless compact photons $A^I$ and compact $p=d-4$ forms $C^a$. In four dimensions the latter are axions of period $2\pi$. In a lattice basis with integral fluxes in units of $2\pi$, take

$$
S\supset \int\left[\frac{\mathcal M^2}{2}\mathcal R\,{\star}1
-\frac12\tau_{IJ}F^I\wedge\star F^J
-\frac12 G_{ab}\,dC^a\wedge\star dC^b
+\frac{K_{aIJ}}{8\pi^2} C^a\wedge F^I\wedge F^J\right] ,
\qquad \mathcal M^2=M_{\rm Pl}^{d-2}.
$$

Here $F=dA$, $G,\tau$ are positive definite at the chosen vacuum and $K_a$ are symmetric integral forms. Assume globally allowed levels, e.g. even diagonal entries suffice for the ordinary integral characteristic class, with odd entries also possible for 4D spin axion electrodynamics. Restrict to the displayed linear topological coupling with constant levels and ordinary $dC^a$. Exclude field-dependent levels, shifts acting nontrivially on the measured electric charge lattice, and further Chern–Simons terms modifying $dC^a$. Assume a fixed electric frame, no background flux or magnetic photon charge at infinity, no screening of the measured charges and no further inflow into these currents. Use additive asymptotic electric charges with the boundary moduli and branch fixed. This avoids a claim of globally defined electric flux through arbitrary surfaces linking defects. The test concerns the electric photon, electric $C$ and magnetic $C$ sectors. It does not address additional dyonic bounds, torsion, massive gauge fields, attached walls or the coincident form degrees in $d=5,6$.

For example, in local dual variables one can take

$$
H_a=dB_a-\frac{K_{aIJ}}{4\pi}A^I\wedge F^J,\qquad
\delta B_a=d\Lambda_a+\frac{K_{aIJ}}{4\pi}\lambda^I F^J,\qquad
\delta A^I=d\lambda^I .
$$

Indeed the $C$ equation gives $dH_a=-K_{aIJ}F^I\wedge F^J/(4\pi)$ for $H_a=(-1)^p2\pi G_{ab}\star dC^b$. A string with coupling $-w^a\int_\Sigma B_a$ has gauge variation $-\int_\Sigma\lambda^I K_{s,IJ}F^J/(4\pi)$, where

$$
K_s=\sum_a w_s^a K_a .
$$

Cancellation fixes the **difference** $L_s-R_s=K_s$ of positive semidefinite left and right current levels, labeling chirality by this sign, when a unitary current-algebra description exists. It fixes neither their sum nor any spacetime mass. The integral descent coefficient enters even at unit level, where the usual discrete electric higher-group argument can be empty. This local description and the distinction between defect and bulk charges agree with [2108.11383, App. B](https://arxiv.org/pdf/2108.11383) and [2606.26004, §§2.1, 3.1](https://arxiv.org/pdf/2606.26004).

Consider the leading weak-coupling spectrum in a regime of fundamental magnetic strings with well-defined intrinsic tensions. A fundamental string here has a core outside the low-energy field theory and can propagate as a closed string. No particular charged closed-string spectrum is assumed. In four dimensions $T_s$ is the local string tension at matching to its core theory, stripped of the infrared axion gradient energy. For constant $G$ the latter contributes $\pi w^TGw\log(r/r_{\rm core})$ per unit length by integrating $|\nabla C|^2/2$ with metric $G$. We exclude regimes where long-distance backreaction prevents such matching. In the perturbative test $T_s=1/(2\pi\alpha'_s)$ in the same frame as all masses. The conjecture concerns the leading spectrum, without extrapolating individual string resonances through the black-hole transition at fixed nonzero coupling.

Write $D[x]=x^TDx$. For each species use the actual joint charge vector, including all photon components. Define

$$
P=\overline{\operatorname{conv}}\{\pm q_i/m_i\},\qquad
h(u)=\sup_i |u^Tq_i|/m_i,\qquad
E=\overline{\operatorname{conv}}\{\pm n_j/U_j\}.
$$

Count bulk one-particle states, including perturbative poles at zero coupling, with $m_i>0$. Exclude modes confined to an infinite string and macroscopic black objects. A decay into available free particles with the same total charges and no larger summed mass can only improve hull inclusion. $U_j$ is the tension of an electric $(p-1)$-brane of charge $n_j$, or an instanton action at $p=0$. The magnetic data are the physical string species $(w_s,T_s)$, including genuine bound strings. A collection of separated strings supplies a convex combination and is not a new string species. Assume no massless charged particles and finite support functions. A particle hull of deficient dimension already fails the nondegenerate electric test, so take $P$ full dimensional below. Write $h_D(u)=\sup_{z\in D}u^Tz$ for any support function. Closure tests limiting ratios. It does not imply an attained extremal particle on every rational ray.

## 2. The conjecture

Specify independently the ordinary convex targets $D_1,D_p,D_2$ in their respective charge-to-mass or charge-to-tension spaces. They are fixed by the ordinary WGC one seeks to extend, before applying the mixed test. Where extremality is known, take the corresponding extremal bodies including scalar forces. For nondegenerate decoupled two-derivative extremality without scalar forces the support functions are

$$
h_{D_1}(u)=\frac{\gamma_1}{\mathcal M}\sqrt{\tau[u]},\quad
h_{D_p}(y)=\frac{\gamma_p}{\mathcal M}\sqrt{G[y]},\quad
h_{D_2}(x)=\frac{\gamma_2}{2\pi\mathcal M}\sqrt{G^{-1}[x]},
\qquad \gamma_j=\sqrt{\frac{j(d-j-2)}{d-2}} .
$$

These follow by dualizing the charge norms, with $B$ kinetic matrix $G^{-1}/(2\pi)^2$. The formula for $\gamma_j$ applies only when $0<j<d-2$. Scalar-dependent bodies need not be ellipsoids.

**Four-dimensional convention.** The axion instanton and string are degenerate cases. Use independent scalar-dependent or BPS targets if supplied by the theory. When only parametric bounds are available, use the displayed metric expressions with *unspecified positive order-one* $\gamma_0,\gamma_2$ in place of the vanishing coefficients, interpreting only the parametric dependence of these two ordinary comparisons. For $G=f^2$ this means $\gamma_0 f S\le |n|M_{\rm Pl}$ and $\gamma_2 T\le2\pi |w|fM_{\rm Pl}$. Along a scaling limit these constants must stay bounded away from zero and infinity. There is no universal numerical choice of one asserted here. For a numerical test, its ordinary targets must be specified independently of which strings pass (1). See [the WGC review, §§3.1–3.3, 3.7, 5.3](https://arxiv.org/pdf/2201.08380) for the ordinary tests and the order-one ambiguity. The per-string test below has a fixed coefficient in either case.

**Mixed test.** Retain a string $s$ if there exist real matrices $L,R\succeq0$ with $L-R=K_s$ such that

$$
\boxed{\quad
 \sqrt{L[u]}+\sqrt{R[u]}\ \le\ \sqrt{4\pi T_s}\,h(u)
 \quad\text{for every real }u .
\quad} \tag{1}
$$

The **same** split must work in all directions for this string. Require

$$
P\supseteq D_1,\qquad E\supseteq D_p,\qquad
\overline{\operatorname{conv}}\{\pm w_s/T_s:\ s\ {\rm retained}\}\supseteq D_2 . \tag{2}
$$

This is a spectrum-only conjecture. Neither an integral realization of the auxiliary split nor a particular particle ancestry is required. Measured worldsheet levels can instead be inserted in (1) for a stronger diagnostic. A light string failing (1) cannot help satisfy the last test, even if its tension alone is small enough. All strings pass (1) for $K_a=0$ by $L=R=0$, leaving precisely the ordinary closed-hull tests. Reversing orientation exchanges the levels. A change $A=U A'$ sends $q$ to $U^Tq$ and all level forms to their congruences by $U$. A change $C=V C'$ sends $w$ to $V^{-1}w$ and $K_a$ to $V^b{}_a K_b$. Thus integral basis changes preserve (1)–(2) even for kinetic mixing.

## 3. Why the square roots add

**Conditional theorem.** Inequality (1) follows for a string with a full-rank spectral-flow lattice and the following physical lift. In orthonormal chiral coordinates let the charge map to spacetime be $q=A_L x+A_R y$ with $L=A_LA_L^T,\ R=A_RA_R^T$ (a sign can be absorbed into $A_R$). Suppose flows of a massless state neutral in every chiral current occur on a full lattice in the direct sum of these current spaces, with shifted left and right levels $\|x\|^2/2,\|y\|^2/2$ above the mass shell. Require that projections preserve these states and that neutral transverse oscillators can fill the level difference to make physical bulk string states. Finite-index restrictions are harmless.

Indeed the current-algebra shift $J_0\mapsto J_0+x$ adds $x\cdot J_0+\|x\|^2/2$ to the left conformal weight by completing the square, and likewise on the right. In the usual closed-string construction integral spin permits filling the lower side with oscillators. The mass formula is then

$$
\frac{\alpha'_s m^2}{4}
=\frac12\max(\|x\|^2,\|y\|^2),\qquad
m^2=4\pi T_s\max(\|x\|^2,\|y\|^2).
$$

This is the spectral-flow and level-matching input of [Heidenreich, Reece and Rudelius, (3.7)–(3.14)](https://arxiv.org/pdf/1606.08437). Spectrum-level flow must be checked, since a vanishing supersymmetric trace alone proves no such statement. Only an upper bound on the mass is needed.

For any nonzero real pair, round large multiples to the full lattice. The relative error tends to zero since a fundamental cell is bounded. Thus the supremum of projected charge divided by mass is at least

$$
\frac{1}{\sqrt{4\pi T_s}}
\max_{\|x\|,\|y\|\le1}u^T(A_Lx+A_Ry)
=\frac{\sqrt{L[u]}+\sqrt{R[u]}}{\sqrt{4\pi T_s}} .
$$

This proves (1), including for singular projections. The maximum uses independent real directions in the two chiral spaces. Flow only along the bulk generator need not suffice. For one photon with $A_L=\sqrt{N+1}$ and $A_R=\sqrt N$, the bulk flow $(x,y)=2r(A_L,-A_R)$ gives $q=2r$ and $m^2/q^2=4\pi T_s(N+1)$ for the oscillator construction, despite unit net anomaly. Even periods ensure integral spin. Neither inflow nor this restricted flow proves (1). If sufficiently many strings have the physical lift, the ordinary magnetic test on those strings implies the last part of (2). Extending this conclusion beyond verified lifts is the conjectural step.

## 4. Eliminating the chiral data

For a given string abbreviate $K=K_s,\ c(u)=4\pi T_s h(u)^2,\ k(u)=K[u]$. An exact test is

$$
c(u)\ge |k(u)|,\qquad X\pm K\succeq0,\qquad
X[u]\le b(u):=\frac{c(u)^2+k(u)^2}{2c(u)}
\quad (u\ne0). \tag{3}
$$

Here $X$ is one real symmetric matrix. Set $X=L+R$, so $L,R=(X\pm K)/2$. The squared left side of (1) is $X[u]+\sqrt{X[u]^2-k(u)^2}$. This is increasing for $X[u]\ge|k(u)|$, with inverse $b$ at $c\ge|k|$. This proves (3). For semidefinite $K$ the scalar condition alone suffices by choosing one level zero. For a polytope $P$ it suffices to impose (3) on the finitely many facet normals. In fact the left side of (1) is the support of the sum of two ellipsoids $L^{1/2}\mathbb B+R^{1/2}\mathbb B$, with $\mathbb B$ the unit ball. Containment in $\sqrt{4\pi T_s}\,P$ is determined by those facets.

**Certificate using only spectral data.** Equivalently, in addition to $c\ge|k|$, for every finite spanning list of nonzero $u_i$ and positive $\lambda_i$ require

$$
\sum_i\lambda_i b(u_i)\ \ge\
\operatorname{tr}\left|Y^{1/2}K Y^{1/2}\right|,
\qquad Y=\sum_i\lambda_i u_i u_i^T . \tag{4}
$$

The right side is the minimum of $\operatorname{tr}(YX)$ subject to $X\succeq\pm K$. Conjugate by $Y^{1/2}$ and diagonalize the transformed $K$. Each diagonal entry of the transformed $X$ is at least the absolute eigenvalue, and taking the matrix absolute value attains the sum. For sufficiency on a finite spanning list, the vectors $(X[u_i])_i$ plus the nonnegative orthant form a closed convex set. Indeed $X\succeq0$, and bounded evaluations on a spanning list bound $\operatorname{tr}X$. If $b$ lies outside, strict separation from below gives nonnegative weights by upward closure. Arbitrarily small positive additions to those weights preserve the strict violation since all evaluations are nonnegative. This contradicts (4). For infinitely many directions, include a fixed basis in every finite list. Its bounds confine $X$ to a common compact set, so finite feasibility implies simultaneous feasibility.

**Two directions.** For a two-photon parallelogram with independent facet normals $u,v$, even the matrix variable can be removed by hand. For $i=u,v$ write $C_i=\sqrt{c(i)}$, $k_i=K[i]$. Besides $C_i^2\ge|k_i|$ the exact test is

$$
2|u^TKv|\le C_u C_v+\frac{k_u k_v}{C_u C_v}.
$$

In this probe basis the largest simultaneous diagonal entries allowed by (3) are $L_{ii}=(C_i+k_i/C_i)^2/4$ and $R_{ii}=(C_i-k_i/C_i)^2/4$. Increasing both diagonals equally up to these values preserves positivity and the difference. The two off-diagonal entries can then range independently up to $\sqrt{L_{uu}L_{vv}}$ and $\sqrt{R_{uu}R_{vv}}$ in absolute value. Their difference covers precisely the interval above. On any higher-dimensional hull this gives a necessary test for each independent pair of probes.

## 5. Mixed inequalities

Write $\kappa(u,v)_a=u^TK_a v$ and $\kappa(u)=\kappa(u,u)$. For every pair of real photon probes $u,v$, the last requirement of (2) implies

$$
\boxed{\quad 4\pi\sup_i
\frac{(u^Tq_i)^2+(v^Tq_i)^2}{m_i^2}
\ \ge\ h_{D_2}\big(\kappa(u)-\kappa(v)\big) .\quad} \tag{5}
$$

**Proof.** For a symmetric matrix $D$ write $\delta(D)=\max(\lambda_{\max},0)+\max(-\lambda_{\min},0)$, the spectral diameter after adjoining zero. Then

$$
\min_{L-R=D,\ L,R\succeq0}
\ \max_{\|x\|=1}(\sqrt{L[x]}+\sqrt{R[x]})^2=\delta(D). \tag{6}
$$

For the upper bound take the positive and negative parts on orthogonal subspaces and apply Cauchy–Schwarz. For an indefinite $D$, choose unit eigenvectors $e,f$ with extreme eigenvalues $a,-b$, where $a,b>0$. Put $x=(\sqrt a\,e\pm\sqrt b\,f)/\sqrt{a+b}$, choosing the sign so the cross terms of $L$ and $R$ are both nonnegative. This works since $e^TDf=0$. Hence $L[x]\ge a^2/(a+b)$ and $R[x]\ge b^2/(a+b)$. The semidefinite case follows directly by testing a largest-magnitude eigenvector.

Apply (6) to $D=U^TK_sU$, with columns $U=(u,v)$, using the projected split in (1). Its diagonal difference in absolute value is at most $\delta(D)$. Also $\max_{\|x\|=1}h(Ux)^2=\sup_i\|U^Tq_i\|^2/m_i^2$. Divide by $T_s$ and take the supremum over retained strings. This proves (5). More generally if $h(u)^2=B[u]$ for $B\succ0$, (6) makes (1) **equivalent** to $\delta(B^{-1/2}K_sB^{-1/2})\le 4\pi T_s$. The same condition is necessary for every enclosing ellipsoid.

Two consequences make the comparison with the ordinary WGC precise.

* Taking $v=0$, the electric photon test follows whenever $h_{D_2}(\kappa(u))\ge4\pi h_{D_1}(u)^2$ for all $u$. In the metric normalization above the forced lower bound on $h(u)^2$ is $\gamma_2\sqrt{G^{-1}[\kappa(u)]}/(8\pi^2\mathcal M)$. If this vanishes on some directions they still need the ordinary electric test.
* If $\kappa(u)=\kappa(v)=0$, there is a sharper bound
  $$
  2\pi h(u)h(v)\ge h_{D_2}(\kappa(u,v)). \tag{7}
  $$
  Indeed on either probe $L[u]=R[u]\le\pi T_s h(u)^2$, and likewise for $v$. Apply Cauchy–Schwarz separately to $L,R$ to bound $|u^TK_sv|$, then use the retained string hull. Thus a purely mixed anomaly constrains both directions even when the single-direction tests vanish.

## 6. Examples and failure tests

**One 4D axion and photon.** Put $K_1=k\ne0$, $\tau=e^{-2}$, $G=f^2$. Use the parametric convention just stated. A retained string gives $h(1)^2\ge |wk|/(4\pi T)$. If an instanton of charge $n\ne0$ and action $S_g$ itself satisfies $\gamma_0 f S_g\le |n| M_{\rm Pl}$, then the magnetic hull and this assumption give

$$
h(1)^2\ge \frac{\gamma_2 |k|}{8\pi^2 f M_{\rm Pl}}
\ge \frac{\gamma_0\gamma_2 |k| S_g}{8\pi^2 |n| M_{\rm Pl}^2}.
$$

The identification $S_g=8\pi^2/e^2$ is **extra input** in [Kaya and Rudelius, (3.18)–(3.23)](https://arxiv.org/pdf/2202.04655). With this input the rightmost expression exceeds the scalar-free photon target squared only if $\gamma_0\gamma_2>|n|/(2|k|)$. To see the sensitivity, a Euclidean self-dual Abelian field with $N_F=\int F\wedge F/(8\pi^2)$ would have Maxwell action $4\pi^2 |N_F|/e^2$ and $|n|=|k N_F|$ in §1. This checks conventions without assuming such a saddle exists or meets the instanton bound. An unrelated instanton cannot fix the photon scale.

The hull bounds a ratio. For an individual mass suppose a retained unit-winding string realizes the tension bound and admits a purely chiral flow through $r$ bulk periods with $r^2|k|$ even. Require the physical lift of §3 for that flow, including a neutral seed, survival of the projection and neutral oscillator filling to a propagating bulk state. Then $|q|=r|k|$ and $m^2\le4\pi T r^2|k|$. For $S_g=8\pi^2/e^2$ this gives $m^2\le r^2|kn| e^2 M_{\rm Pl}^2/(\gamma_0\gamma_2)$. Fixed small $r,|k|,|n|$ therefore recover the parametric charged-particle scale $eM_{\rm Pl}$.

**Purely mixed coupling in a compactification.** Take the Kaluza–Klein (KK) and winding photons for a circle of radius $\rho$ on a rectangular type II six-torus with zero background two-form. Use the 4D axion dual to the spacetime $B$ field. In this projection $K_s$ has zero diagonal and both off-diagonal entries one. Set $a=\rho/\sqrt{2\alpha'}$, $b=\sqrt{\alpha'/2}/\rho$. With $A_L=(a,b)^T$, $A_R=(a,-b)^T$ the levels have the required difference. The lattice for momentum and winding $(n,w)$ is

$$
x,y=\sqrt{\alpha'/2}\big(n/\rho\ \pm w\rho/\alpha'\big).
$$

It gives $q=(n,w)$ and level difference $nw$. Filling the lower side yields $m=|n|/\rho+|w|\rho/\alpha'$ by §3. These states alone generate a diamond with $h(u)=\max(\rho|u_1|,\alpha'|u_2|/\rho)$. This agrees with the support predicted by the split since $|a u_1+b u_2|+|a u_1-b u_2|=2\max(|a u_1|,|b u_2|)$. The axis product is exactly $\alpha'=1/(2\pi T)$, saturating the one-string bound behind (7) at every radius. The winding state can be arbitrarily heavy relative to the string scale. The diamond is also the scalar-dependent electric target in this sector. See [2108.11383 §3.2](https://arxiv.org/pdf/2108.11383), [1606.08437 (3.5), (3.13)–(3.17) and the text after (3.17)](https://arxiv.org/pdf/1606.08437) and [1509.06374 §§3.2.2–3.3](https://arxiv.org/pdf/1509.06374).

For all six circles together, write $D=\operatorname{diag}(\rho_1,\ldots,\rho_6)$. Apply the same charge map componentwise and level match by $n\cdot w$. The lattice has full rank twelve, so the flowed states generate the support

$$
h_{\rm flow}(u,v)=\tfrac12\left(\|Du+\alpha'D^{-1}v\|+\|Du-\alpha'D^{-1}v\|\right)
$$

for probes of momentum and winding respectively. This realizes (1) with $K_s=\left(\begin{smallmatrix}0&I\\I&0\end{smallmatrix}\right)$ and the two actual level matrices. The claim concerns the NS–NS projection, without a test of other gauge sectors.

One can also check the string and instanton normalizations here. At tree level choose the asymptotic Einstein and string metrics equal. For physical torus volume $V$, tension $T=1/(2\pi\alpha')$ and string coupling $g_s$, the dimensionally reduced Einstein term and a unit Euclidean NS5-brane wrapping the torus give

$$
M_{\rm Pl}^2=\frac{2V}{(2\pi)^7g_s^2\alpha'^4},\qquad
S_5=\frac{V}{(2\pi)^5g_s^2\alpha'^3},\qquad TS_5=\pi M_{\rm Pl}^2 .
$$

The normalized two-form is $B=T B_{\rm NS}$. Its kinetic coefficient is $M_{\rm Pl}^2/(2T^2)=1/(2\pi f)^2$, so $T/(2\pi f M_{\rm Pl})=fS_5/M_{\rm Pl}=1/\sqrt2$. These witnesses meet the parametric 4D tests for the single spacetime-$B$ axion. For instance they meet numerical reference tests with both coefficients one in this example. This makes no assertion about the ordinary target for any internal axions. Here an instanton is a charged Euclidean saddle whether or not its fermion zero modes allow a potential. The brane tensions, gravitational normalization and kinetic term are given by [Peet (2.31)–(2.35)](https://arxiv.org/pdf/hep-th/0008241) and [Mohaupt (4.13), (4.55)–(4.57)](https://arxiv.org/pdf/hep-th/0004098).

**A spectrum excluded only by mixing.** In units $4\pi T=1$, suppose the sole magnetic generator has that same off-diagonal $K_s$, the particle hull is $[-1,1]^2$, and the ordinary targets are the unit electric disk and the magnetic segment with endpoints $\pm1/T$. These can be set by the kinetic matrices. Supply an instanton meeting its separate test. All ordinary tests pass. Even (5) passes since the supremum over the square's corners is at least $\|u\|^2+\|v\|^2\ge |K_s[u]-K_s[v]|$. But (7) demands $h(e_1)h(e_2)\ge2$, while the actual product is one. Equivalently (4) with the two axes and unit weights has left side one and right side two. The trial spectrum is ruled out. This example specifies trial spectral data only.

**Rank and multiple strings.** With $4\pi T=1$ and $K_s=(1,1)^T(1,1)$, (1) requires the segment with endpoints $\pm(1,1)$ inside $P$. It imposes nothing along $(1,-1)$. A diamond of axis radius $3/2$ contains the unit disk and passes both coordinate tests, yet fails at $(1,1)$. Conversely two strings of this tension with levels $\operatorname{diag}(1,0)$ and $\operatorname{diag}(0,1)$ both pass for the unit-axis diamond. That diamond fails the unit-disk electric test. Separate strings do not imply a particle carrying both charges or an automatic joint WGC. This is why (2) retains the ordinary tests wherever a mixed implication has not been established.

## 7. Independent geometric check on K3

There is a second way to obtain the sum of the two norms in (1). It uses calibrated areas alone, without postulating the full spectral-flow spectrum of §3. This is a **conditional** check of the mixed test for one string in seven dimensions, at leading geometric order.

Consider a smooth hyperkähler K3 of volume $V$ in a flux-free M-theory reduction, in the metric inherited from the product. Use the unit string obtained from an M5 wrapping K3, of tension $T=VT_5$. The 22 electric probes $u$ belong to $H^2({\rm K3},\mathbb R)$ in an integral basis, with intersection pairing $I$ of signature $(3,19)$. An M2 on a curve with Poincaré dual $Q$ has charge pairing $I(u,Q)$. See [Witten, §4 on the seven-dimensional reduction](https://arxiv.org/pdf/hep-th/9503124#page=47) and [Cherkis and Schwarz, (45)–(46) and the discussion after (48)](https://arxiv.org/pdf/hep-th/9703062). In [Witten's cubic term, (4.2)](https://arxiv.org/pdf/hep-th/9609122#page=11), insert $G_4=dC_3+F^I\wedge b_I$ with integral basis $b_I$. The three choices of the external four-form in $-2\pi\int(G_4/2\pi)^3/6$ give the coefficient $-I_{IJ}/(8\pi^2)$ multiplying $C_3 F^I F^J$ on the boundary. We keep only the local term quadratic in the photons. Choose the orientation so $K_s=I$ (the other orientation just exchanges the two parts). The brane normalization is $T_2^2=2\pi T_5$ by [de Alwis, (0.6)](https://arxiv.org/pdf/hep-th/9607011).

Let $Q=Q_++Q_-$ be its Hodge projection onto the self-dual positive three-plane and the negative orthogonal complement. Write $\|\cdot\|$ for the positive norms on each, using $-I$ on the second. Use a generic smooth metric without enhanced gauge symmetry. For every integral $Q$ with $I(Q,Q)>0$ there is an effective curve, possibly reducible, holomorphic in some complex structure for the **same** metric. Indeed rotate the Kähler form to $\sqrt{2V} Q_+/\|Q_+\|$. The class is then of type $(1,1)$ with positive Kähler pairing. Riemann–Roch gives $\chi=2+I(Q,Q)/2>0$ and the negative class cannot be effective. See [Bryan and Leung, Prop. 3.1](https://archive.ymsc.tsinghua.edu.cn/pacm_download/60/583-2000_Enumerative_geometry_of_K3__modular_form_JAMS.pdf#page=9). Its calibrated area is $\sqrt{2V}\|Q_+\|$.

Assume the wrapped components supply allowed bulk particles of total mass at most $T_2$ times this area, with their additive M2 charges. This is the physical input in this check. If a cycle splits, charge over summed mass is already a convex combination. The test uses the leading calibrated spectrum for each fixed class before taking the closed hull. It does not count arbitrarily large black objects at fixed coupling. Dividing through by the calibrated mass and using $2VT_2^2=4\pi T$ gives

$$
 \sqrt{4\pi T}\,h(u)\ge
 \sup_{Q\ {\rm integral},\ I(Q,Q)>0}
 \frac{|I(u,Q)|}{\|Q_+\|}=\|u_+\|+\|u_-\|.
$$

For the last equality, each ratio is bounded by the stated sum by Cauchy–Schwarz and $\|Q_-\|<\|Q_+\|$. Conversely choose a real unit positive component parallel to $u_+$ and a negative component antiparallel to $u_-$ of length tending to one from below. Choose an arbitrary direction in any zero component. For each strict inequality approximate this real pair by rational lattice coordinates, then clear denominators. The homogeneous ratios approach the sum. Thus $L[u]=\|u_+\|^2$, $R[u]=\|u_-\|^2$ provide a single split for all probes. This verifies the proposed inequality on the stated geometric inputs. It neither assumes nor establishes a complete classification of quantum M2 states.
