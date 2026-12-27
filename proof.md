# Does a Hertz pulse remember lattice phase?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. A new question on solitary waves, with results for review.

## 1. One contact spacing

Let $K(t)=(1-|t|)_+$. Consider even, strictly positive, continuous functions $u$ on the real line tending to zero at both ends, with $\log u$ concave, that solve
$$
 u(x)=\int_{-1}^1 K(t)u(x-t)^p\,dt .
 \tag{1}
$$
The exponent for elastic spheres is $p=3/2$. The maximum is centered at zero and the speed is normalized to one. No uniqueness assumption is made.

**Question.** For $p=3/2$, must the real-variable limit
$$
 \lim_{x\to+\infty} p^{-x}\log\frac1{u(x)}
$$
fail to exist for every such pulse? Prove this, or exhibit or prove existence of one such pulse with a limit.

The following partial results are proved below for $p>1$. The class is nonempty. For each pulse there is a positive, continuously differentiable function $L$ of period one such that
$$
 p^{-x}\log\frac1{u(x)}=L(x)+O((1+x)p^{-x}).
$$
We give the next terms and finite inequalities for $L$. For **every** $p\ge48$ we prove $L(0.45)>L(0.88)$ for all pulses in this class.

Thus the question for spheres is whether $L$ is necessarily nonconstant. One must distinguish successive integer translates of a fixed phase from arbitrary real positions. The numerical signal at $3/2$ looks extremely small. Our estimates for large exponents do not settle it.

\newpage

## 2. From the chain to the phase question

For a row of identical particles without static compression, take the repulsive force at overlap $r$ to be $(r_+)^p$. In suitable units the bond strains obey
$$
 \ddot r_j=(r_{j-1})_+^p-2(r_j)_+^p+(r_{j+1})_+^p.
$$
A positive wave $r_j(t)=u(j-t)$ satisfies
$$
 u''(x)=u(x-1)^p-2u(x)^p+u(x+1)^p .
$$
This is equivalent to (1) with vanishing ends: the second distributional derivative of $K$ gives the three point masses, and the affine integration ambiguity vanishes. At speed $c>0$, replace the strain amplitude by $c^{2/(p-1)}$ for the same profile coordinate $j-ct$. This multiplication does not affect the normalized tail limit.

The double-exponential scale is classical [1–3]. Ahnert and Pikovsky [2, Section III C] approximate the integral at its dominant endpoint. After dropping a logarithmic correction their equation for $W=-\log u$ is $W(x+1)=pW(x)$. They use $W(x)=C p^x$. The reduced equation also admits $p^x L(x)$ with a periodic $L$. It does not determine which phases the nonlinear pulse selects.

A modulation of $L$ is a change in the leading exponent, not a small periodic factor multiplying the strain. It matters, for example, when extrapolating the very weak contact force ahead of a pulse from samples taken at a fixed crossing phase. Even a precise mean slope in a double-logarithm plot need not detect it.

We give proofs of the relevant tail properties under the stated shape assumption. We do not assume that all possible traveling waves are log-concave.

\newpage

## 3. Producing log-concave pulses

We include a compactness argument to ensure the shape restriction is not vacuous. Let $r=(p+1)/p$, $r'=p+1$ and $Tf=K*f$. Young's convolution inequality gives a bounded map $T:L^r\to L^{r'}$ since $K\in L^{(p+1)/2}$. Write
$$
 E(f)=\int f Tf .
$$
This quadratic form is positive semidefinite because $K$ is the convolution square of the indicator of $[-1/2,1/2]$. Indeed $E(f)$ is the squared $L^2$ norm of convolution with this indicator for real $f$, first on test functions, then by continuity.

Start with a positive even Gaussian of unit $L^r$ norm and iterate
$$
 f_{j+1}=\mathcal T f_j,\qquad
 \mathcal T f=\frac{(Tf)^p}{\|(Tf)^p\|_r}.
$$
Evenness, positivity and log-concavity are preserved by convolution and positive powers; for convolution use the Prékopa–Leindler inequality on the two translated products. The tent is log-concave on its support. The next iterate is the unique real norm-one maximizer of $\int g Tf_j$ by Hölder's inequality. Hence
$$
 E(f_j)\le\|Tf_j\|_{r'}
  =\int f_{j+1}Tf_j
  \le\sqrt{E(f_{j+1}) E(f_j)} .
$$
The last step uses positivity of the quadratic form. Thus $E(f_j)$ increases to a finite positive limit, and the same is true of the intervening norms in the sense that they converge to that limit.

The argument so far does not assert convergence of the full iteration. For existence, one strong limit point in $L^r$ will suffice.

\newpage

## 4. Compactness and rescaling

All inputs have unit $L^r$ norm, so $Tf_j$ and its first derivative are uniformly bounded by Hölder's inequality applied with $K,K'$. The normalizers are $\|Tf_j\|_{r'}^p$ and bounded away from zero. Thus the iterates are uniformly bounded and equicontinuous. Also
$$
 E(f_j)\le\|f_j\|_2^2\le f_j(0)^{2-r}
$$
since $K$ has unit integral and the maximum occurs at zero. The peaks are therefore bounded below by some $m>0$.

Fix $R$ large enough that $(2R)^{-1/r}<m/2$. By evenness and monotonicity, $f_j(R)\le(2R)^{-1/r}$. Concavity of $\log f_j$ then gives $f_j(x)\le f_j(0)2^{-|x|/R}$ for $|x|\ge R$. We can extract a locally uniform and strongly $L^r$ convergent subsequence with limit $f$ of unit norm. The defining inequalities for log-concavity pass to the limit even if zeros occur.

By continuity and Section 3, $E(f)=\|Tf\|_{r'}>0$. Equality in Hölder forces $f=\mathcal T f$. Thus $Tf=b f^{1/p}$ for a positive constant $b$. Positivity on a neighborhood of zero extends to the whole line by this identity and the positive interior of $K$. The function
$$
 u=b^{-1/(p-1)}f^{1/p}
$$
solves (1) with all the required properties.

For any member of the class, log-concavity and vanishing at infinity already imply at least exponential decay. The second derivative identity in Section 2 and positivity give smoothness by bootstrapping. In particular $W=-\log u$ is smooth and convex, with $W'\ge0$ to the right of zero.

\newpage

## 5. An exact shift and a finite tail bracket

Put $k(s)=\min(s,2-s)$ for $0\le s\le2$. For $x\ge0$ the integral for $u(x+1)$ samples only points at or to the right of $x$:
$$
 u(x+1)=\int_0^2 k(s)e^{-pW(x+s)}\,ds .
 \tag{2}
$$
Comparing with its largest input and restricting to $0\le s\le d\le1$ give
$$
 pW(x)\le W(x+1)\le pW(x+d)+\log(2/d^2).
 \tag{3}
$$
Thus $p^{-n}W(x+n)$ is increasing in integer $n\ge0$.

Fix $0<h\le1$ and distribute a total shift $h$ by
$$
 d_j=h(1-1/p)p^{-j},\qquad j=0,1,\ldots .
$$
Starting at $x+n$ use the upper inequality backwards, spending $d_0$ on the step nearest $x$, $d_1$ on the next, and so on. Divide by $p^n$ and use monotonicity:
$$
 p^{-n}W(x+n)
 \le W(x+h)+\sum_{j=0}^{n-1}p^{-j-1}\log(2/d_j^2).
$$
The series converges with full sum
$$
 B_p(h)=\frac{\log[2/(h(1-1/p))^2]}{p-1}
                 +\frac{2\log p}{(p-1)^2}.
$$
Consequently $M(x)=\lim_{n\to\infty}p^{-n}W(x+n)$ exists and
$$
 W(x)\le M(x)\le W(x+h)+B_p(h).
 \tag{4}
$$
It is positive at every $x$ since some later $W(x+n)$ is positive. Also $M(x+1)=pM(x)$. No smoothness estimate was needed to obtain these brackets.

\newpage

## 6. The logarithmic slope

Write $v=W'$ and denote expectation in the probability measure proportional to the integrand in (2) by $\mathbb E_x$. Differentiating exactly gives
$$
 v(x+1)=p\mathbb E_x v(x+s),\qquad
 v'(x+1)=p\mathbb E_x v'(x+s)-p^2\operatorname{Var}_x v(x+s).
 \tag{5}
$$
By convexity $v(x+1)\ge p v(x)$, so $v(x)\ge c p^x$ for large $x$, using one point with positive slope.

There is a quick matching upper estimate. Convexity gives $v(x)\le W(x+1)-W(x)$. By (4), $W(x+1)\le M(x+1)$, and $M$ is bounded on $[0,1]$ by the same bracket. Thus
$$
 c p^x\le v(x)\le C p^x
 \tag{6}
$$
for large $x$. Here and below lower and upper constants can depend on the pulse and on $p$.

Equation (4) with $h=p^{-x}$ and the upper slope bound give
$$
 0\le M(x)-W(x)\le C(1+x).
 \tag{7}
$$
In particular the convergence defining $M$ is uniform on compact intervals, so $M$ is continuous. The desired periodic function is $L(x)=p^{-x}M(x)$ extended by period one. We have already proved the estimate in Section 1.

To resolve the correction hidden in (7), we next control the curvature of $W$. In (5) the variance has a favorable sign for an upper bound. The averaging interval reaches beyond $x+1$, so we cannot simply take a maximum over the past. We use concentration near $s=0$ to handle the rest of the interval.

\newpage

## 7. Localizing the averaging operator

Let the reduced integral in (2) be
$$
 D(x)=u(x+1)e^{pW(x)}
 =\int_0^2 k(s)e^{-p(W(x+s)-W(x))}\,ds .
$$
On this interval (6) sandwiches the exponent difference $p(W(x+s)-W(x))$ between positive multiples of $p^x s$ for large $x$. Restricting to $s\le p^{-x}$ gives $D(x)\ge c p^{-2x}$, while using $k(s)\le s$ gives $D(x)\le C p^{-2x}$. Hence
$$
 \mathbb E_x s\le C p^{-x},\qquad
 \Pr_x(s\ge p^{-x/2})\le C p^{2x}\exp(-c p^{x/2}).
 \tag{8}
$$
The moment bound follows by integrating $s^2\exp(-c p^x s)$ before normalization. These estimates are uniform in the fractional part of $x$.

A rough curvature bound follows from the profile equation:
$$
 0\le v'=v^2-u''/u\le v^2+2u^{p-1}\le C p^{2x}
$$
for large $x$. Therefore the long part $s\ge p^{-x/2}$ in the expectation for $v'$ in (5) contributes at most $C p^{4x}\exp(-c p^{x/2})$. In particular we may bound its contribution including the factor $p$ by one for all sufficiently large $x$. Put $\delta(x)=p^{-x/2}$. Dropping the negative variance,
$$
 v'(x+1)\le p\max_{x\le y\le x+\delta(x)}v'(y)+1 .
 \tag{9}
$$
The small slip $\delta(x)$ in the backward step is summable. This is what will keep the exponent in the curvature estimate equal to that in (6).

\newpage

## 8. Convergence of the slope at each phase

Choose $R$ so that (9) holds for $x\ge R$ and $\delta(R)\le1/2$. From $t\ge R+1$ move to a maximizing point in $[t-1,t-1+\delta(t-1)]$ and repeat until reaching $[R,R+1)$. Consecutive points decrease by at least $1/2$. Hence the sum of all slips is bounded by
$$
 \sum_{j\ge0} p^{-(R+j/2)/2}.
$$
The number of steps is at most $t-R$ plus this constant. Iterating (9) gives
$$
 0\le v'(t)\le C p^t .
 \tag{10}
$$
By (5), (8) and (10),
$$
 0\le v(x+1)-pv(x)
 \le p\sup_{x\le y\le x+2}v'(y)\,\mathbb E_x s\le C .
$$
It follows by geometric summation that $p^{-n}v(x+n)$ converges locally uniformly to a continuous $V(x)$, and $0\le V(x)-v(x)\le C$ for all large $x$. Thus $M'=V$ by differentiation of the limit. In particular $M$ is convex, $V(x+1)=pV(x)$ and
$$
 V(x)=p^x J(x),\qquad J(x)=L'(x)+(\log p)L(x).
$$
Both $L$ and $J$ are positive and periodic. Positivity of $J$ with a uniform lower bound follows by (6). The derivative estimate (10) also gives local Lipschitz continuity of $V$ by a uniform bound on the derivatives of its defining sequence on compact intervals.

The estimate of $V-v$ is additive. Its relative size is $O(p^{-x})$, which allows the endpoint approximation of the convolution to be iterated without an accumulating constant error in the logarithm.

\newpage

## 9. Keeping the logarithmic correction

Let $\lambda=pv(x)$. Convexity and (10) yield
$$
 0\le p(W(x+s)-W(x))-\lambda s\le C p^x s^2,
 \qquad 0\le s\le2 .
$$
Compare $D(x)$ with $\int_0^\infty s e^{-\lambda s}ds=\lambda^{-2}$. The difference is nonnegative when subtracting $D(x)$ from that integral, and is at most
$$
 C p^x\int_0^1 s^3 e^{-\lambda s}\,ds
       +\int_1^\infty s e^{-\lambda s}\,ds .
$$
Indeed $k(s)=s$ on the first interval and $1-e^{-a}\le a$ for $a\ge0$. By (6) the absolute error is $O(p^{-3x})$. Taking logarithms and substituting $V$ for $v$ gives
$$
 W(x+1)-pW(x)=2\log(pV(x))+O(p^{-x}) .
$$
The ratio estimate in Section 8 justifies the last substitution. The sign of the logarithm reflects the vanishing of the triangular kernel at the endpoint.

Multiply the shifted relations at $x+j$ by $p^{-j-1}$ and sum over $j\ge0$. Since $V(x+j)=p^j V(x)$ the result is
$$
 M(x)-W(x)
 =\frac{2\log V(x)}{p-1}
    +\frac{2p\log p}{(p-1)^2}+O(p^{-x}).
 \tag{11}
$$
Here $\sum_{j\ge0}(j+1)p^{-j-1}=p/(p-1)^2$. The remainder series is bounded by a constant times $p^{-x}\sum p^{-2j-1}$. All these estimates are uniform over the phases in a unit interval in the tail.

\newpage

## 10. What the measured slope can miss

Exponentiating (11) gives a relative asymptotic for the actual strain:
$$
 u(x)=p^{2p/(p-1)^2}\,
 [p^x J(x)]^{2/(p-1)}
 \exp[-p^x L(x)]\,\big(1+O(p^{-x})\big).
$$
In particular even constant $L$ would not imply a unit ratio between $u(x)$ and a bare double exponential. The question concerns the leading term of the negative logarithm.

For large $x$ the continuous slope in a double-log plot satisfies
$$
 \frac{d}{dx}\log|\log u(x)|
   =\frac{v(x)}{W(x)}
   =\log p+\frac{L'(x)}{L(x)}+O((1+x)p^{-x}).
$$
The integral of $L'/L$ over any unit interval vanishes. Thus the slope averaged over a full lattice spacing tends to $\log p$ regardless of the answer. On the other hand, convergence of the instantaneous slope would imply constant $L$, since the periodic continuous correction must then be constant and have mean zero.

A shift of the wave center also cannot create or destroy nonconstancy. Replacing $u(x)$ by $u(x-a)$ transforms $L(x)$ to $p^{-a}L(x-a)$. We fix the even centering to compare numerical values at prescribed fractions of one spacing.

The next sections prove that a periodic variation really occurs for sufficiently steep power laws. The strategy is to compare (4) at two points in the central part of the wave, using a dilation identity to control the width of the force distribution. No numerical wave profile is used in that proof.

\newpage

## 11. A dilation identity for every profile

Return to a solution of (1) with arbitrary $p>1$. Let $F=u^p$ be the force and $r=(p+1)/p$. We have $TF=F^{r-1}$. Along any differentiable path preserving the $L^r$ norm of $F$, the derivative of $E$ in Section 3 therefore vanishes at $F$: it is twice the integral of $F^{r-1}$ times the tangent. No maximizing property is used.

Take $F_b(x)=b^{1/r}F(bx)$. The derivative at $b=1$ exists in $L^r$ by the tail bounds for $W,v$ and evenness. Changing variables gives
$$
 E(F_b)=b^{2/r-2}\iint F(x)F(y)K((x-y)/b)\,dx\,dy .
$$
We may differentiate at one by dominated convergence using the finite first moment; the corners lie on measure-zero lines. Thus
$$
 \iint_{|x-y|<1}|x-y|F(x)F(y)\,dx\,dy
 =\frac{2}{p+1} E(F).
$$
Let $X,Y$ be independent with density $F/\int F$. Writing $Z=|X-Y|$, substitute $K=(1-Z)_+$ in this equality to obtain
$$
 \mathbb E[Z\mid Z<1]=\frac{2}{p+3}=:d .
 \tag{12}
$$
This is a conditional mean. It does not immediately bound the mean of a draw from the full distribution. We use log-concavity again to bound the part beyond one.

In particular the large-power result below applies to every profile satisfying Section 1, not just those obtained as limit points of the construction in Sections 3–4.

\newpage

## 12. Bounding the width of the force

Let $g$ be the density of $Z$ divided by $\Pr(Z<1)$, defined on the **whole** positive half-line. It is decreasing in the non-strict sense and log-concave, since the difference density is an even convolution of log-concave densities. Then
$$
 \int_0^1g=1,\qquad \int_0^1z g(z)\,dz=d .
$$
A density capped by $g(0)$ on this interval has first moment at least $1/(2g(0))$ at unit mass: filling from zero to $1/g(0)$ gives the smallest possible value. Also $g(1/2)/8\le d$ by integrating the lower bound $g(1/2)$ against $z$ up to $1/2$. Hence
$$
 g(0)\ge1/(2d),\qquad g(1/2)\le8d .
$$
For $16d^2<1$, put $\ell=-2\log(16d^2)$. Concavity of $\log g$ implies
$$
 g(z)\le 8d\,e^{-\ell(z-1/2)}\quad(z\ge1/2).
$$
Integrating $zg$ on $[1,\infty)$ and noting $\int_0^\infty g\ge1$ gives
$$
 \mathbb E |X|\le\mathbb E Z
 \le D_p:=d+8d e^{-\ell/2}(1/\ell+1/\ell^2).
 \tag{13}
$$
The first inequality uses conditional Jensen with $\mathbb E Y=0$. The expression $D_p$ decreases as $p$ increases in this regime.

This gives a bound on the spatial spread of $u^p$ relative to one contact spacing. In the rest of the large-power argument take $p\ge48$, so in particular $D_p<0.041$, as checked below.

\newpage

## 13. Comparison with a tent

For $0\le x\le1$, $y\ge0$ one has
$$
 \frac{K(x-y)+K(x+y)}{2}\ge K(x)K(y).
$$
Indeed for $y\le1$ the left side is at least $1-\max(x,y)$, which bounds the product from above. For larger $y$ the product is zero. For $0\le x\le1/2$ the same average is at most $1-x$: when $x+y\le1$ it is $1-\max(x,y)$, and otherwise it is at most $1/2$.

Use the representation $u(x)/u(0)=\mathbb E K(x-X)/\mathbb E K(X)$ and symmetry. With $w=u/u(0)$,
$$
 K(x)\le w(x),\qquad
 w(x)\le\frac{1-x}{1-D_p}\quad(0\le x\le1/2).
$$
The lower estimate is valid everywhere. At the peak, (1) gives
$$
 u(0)^{1-p}=\int K w^p\in[2/(p+2),1] .
$$
Thus $0\le\log u(0)\le b_p:=\log((p+2)/2)/(p-1)$.

For $0<a\le1/2$ and $0<b<b+h<1$, (4) now yields
$$
 \begin{aligned}
 p^a L(a)&\ge \log\frac{1-D_p}{1-a}-b_p,\\
 p^b L(b)&\le -\log(1-b-h)+B_p(h).
 \end{aligned}
 \tag{14}
$$
The two inequalities need different pieces of information. A lower estimate on normalized strain controls the upper phase, but the lower phase estimate also requires a force width bound and a peak bound.

\newpage

## 14. Two different phases at every power from 48 on

Choose $a=0.45$, $b=0.88$, $h=0.01$. It suffices to check
$$
 p^{0.43}\left[\log\frac{1-D_p}{0.55}-b_p\right]
 >-\log(0.11)+B_p(0.01).
 \tag{15}
$$
At $48$ the left side is greater than $2.579$ and the right side less than $2.423$, using **large.py** with 128-bit balls. This same sufficient test fails at $32$, which says nothing about constancy there.

Here is an independent, less tight check at $48$. With $d=2/51$ one has $\ell>7.2$ and $e^{-\ell/2}=16d^2$, giving $D_p<0.041$. Also
$$
 b_p<0.069,\quad \log(0.959/0.55)>0.55,\quad
 48^{0.43}>5.2 .
$$
The left side exceeds $5.2(0.55-0.069)=2.5012$. The right side is less than
$$
 2.21+(10+8/47)/47<2.427 .
$$
The rational check in **rational.py** uses the exponential series through degree 69 and bounds the tail by the first omitted term divided by $1-x/71$ for each positive argument $x<71$. The fractional power is checked by raising to power 100.

For $p\ge48$ the positive bracket on the left increases since $D_p$ and $b_p$ decrease. On the right, $B_p(h)$ decreases: the logarithm in its first term is positive and decreasing, and $\log p/(p-1)$ decreases. These monotonicities follow by differentiation. Thus (15) proves $L(0.45)>L(0.88)$ throughout the stated range.

\newpage

## 15. A uniform core bound for the Hertz exponent

For the rest of the note return to $p=3/2$. Formula (13) is not useful here. However (12) still gives a uniform size bound. Define
$$
 C(z)=\int F(x)F(x+z)\,dx .
$$
Since $F$ increases then decreases, $\int |F(x+z)-F(x)|\,dx\le2zF(0)$ for $z\ge0$ by total variation. Therefore
$$
 C(0)-C(z)=\tfrac12\int (F(x+z)-F(x))^2\,dx\le zF(0)^2.
$$
On the other hand $g(0)=C(0)/\int_0^1 C$ in Section 12 is at least $1/(2d)$. Integrating the last estimate gives
$$
 C(0)-F(0)^2/2\le2d C(0).
$$
At $d=4/9$ this yields $\int (u/u(0))^3\le9/2$. Thus $u(18)\le u(0)/2$, by integrating on $[-18,18]$. The peak estimate from Section 13 only used the lower comparison with the tent for its upper peak bound. Consequently
$$
 1\le u(0)\le49/16,\qquad
 u(x)\le u(0)2^{-|x|/18}\quad(|x|\ge18).
$$
Finally $|u'|\le16$ from $\|K'\|_1=2$ and $u<4$.

The solution class is compact in local uniform convergence. Indeed the bounds give subsequential limits; (1), evenness and the multiplicative log-concavity inequalities pass to the limit. The peak prevents the zero limit, and (1) propagates positivity. We next use this compactness to address the word “every” in the proposed question.

\newpage

## 16. A finite strict test

For any admissible pulse, any $x,y\ge0$, and $0<h\le1$, (4) shows that
$$
 p^{-x} W(x)>p^{-y}[W(y+h)+B_p(h)]
 \tag{16}
$$
implies $L(x)>L(y)$. Conversely a pulse with nonconstant $L$ passes at least one such test with nonnegative dyadic $x,y$ and dyadic $h>0$. Indeed, choose dyadic phases with a strict gap by continuity, then choose a small fixed dyadic displacement $h$ preserving the gap even after replacing the lower phase value $L(b)$ by $p^h L(b+h)$. Add the same large integer to both phases. The $B_p(h)$ term is then negligible and the remaining terms tend to the separated values.

Each strict test defines an open subset of the class, since it depends on finitely many positive values. If all pulses have nonconstant $L$, a finite set of such tests covers the class by compactness. In particular a uniform positive gap in the oscillation of $L$ would follow, by shrinking each strict gap slightly before taking a finite subcover.

This is more than a criterion on an asymptotic expansion with unknown constants. For a single test one only needs an upper bound on $u(x)$ and a lower bound on $u(y+h)$, in the indicated directions. When strain is extremely small these bounds can instead be supplied in logarithms. They must concern true solutions, not just an iterate of the profile map.

We describe one theoretical method of verification. Its role is to show that a true affirmative answer has a finite exhaustive test. It is not a claim of feasible enumeration at the observed physical scales.

\newpage

## 17. Finite outer approximations

At level $m\ge1$ put $\Delta=2^{-m}$, $\epsilon=\Delta^2$, take the grid on $[-(18+m),18+m]$ with spacing $\Delta$ and enumerate even arrays $z_i$ in $[0,4]$ in steps of $\epsilon$. Keep the following necessary conditions for rounding a solution down at the nodes.

* $z_0\ge1-\epsilon$, and the array is nonincreasing to the right, with $z_{18/\Delta}\le z_0/2+\epsilon$.
* Adjacent differences have magnitude at most $16\Delta+2\epsilon$. Whenever all three indices are present,
$$
 z_i^2\ge z_{i-j}z_{i+j}-16\epsilon .
$$
* At all nodes with the full stencil present, require
$$
 \left| z_i-\Delta\sum_{|j|\le1/\Delta} K(j\Delta) z_{i-j}^{3/2}\right|
 \le 52\Delta .
$$

The product slack follows since each entry is at most four. For the last inequality, $u^{3/2}$ has Lipschitz constant at most 48 by Section 15. On each subinterval interpolate the product of the kernel and sampled power linearly. The kernel is itself linear and nonnegative there, so the pointwise error is at most $48\Delta$ times the kernel. The resulting trapezoid sum has exactly the displayed weights, summing to one. Rounding adds at most $3\epsilon$ inside the sum and $\epsilon$ outside. All comparisons here are algebraic.

From any sequence of retained arrays of increasing levels, linear interpolation and a diagonal extraction give a locally uniform subsequential limit. The stencils pass to the integral equation by uniform convergence on each compact interval and convergence of the Riemann sums. The array inequalities imply evenness, monotonicity, and midpoint log-concavity by grid approximation of centers and distances. The peak and integral equation give positivity. Continuity then gives full log-concavity, and the drop at 18 forces decay. The limit is in the required class.

\newpage

## 18. A stopping rule and an example target

At each level, for each retained array try all tests (16) on the nonnegative grid, with $x,y,y+h$ present and $0<h\le1$. Replace $W(x)$ by $-\log(z_{x/\Delta}+\epsilon)$ and $W(y+h)$ by $-\log z_{(y+h)/\Delta}$. Skip the test if the latter entry is zero. These are respectively lower and upper bounds for any solution rounded down to this array. Use a rational enclosure of the difference between sides to absolute width at most $\Delta$ and require a positive lower endpoint. These elementary-function enclosures can be computed to arbitrary accuracy, without deciding equality of logarithms.

Stop if every retained array passes some test. This proves the universal assertion. Conversely if there is no stopping level, choose one failing array at each level. Section 17 gives a subsequence converging to a true pulse. If its $L$ were nonconstant, a fixed dyadic strict test would eventually pass on the subsequence by positivity and convergence at its two sample points. This is impossible. Thus the procedure stops exactly in the affirmative case.

For orientation, one possible **conditional target** suggested by the numerical work is
$$
 \begin{aligned}
 x&=90.25,\qquad y=90.75,\qquad h=10^{-13},\\
 p^{-x} W(x)&>6.69627118092,\\
 p^{-y} W(y+h)&<6.69627118085 .
 \end{aligned}
$$
These are ordinary real test arguments, not part of the dyadic enumeration. Here $B_p(h)<130$ and $130 p^{-90}<2\cdot10^{-14}$, far below the proposed gap. Establishing these two inequalities for every pulse would suffice. We have not certified them even for a single continuum solution.

At these distances $W$ itself can be of order $10^{16}$. An absolute enclosure on $u$ at the scale of the peak is not enough for this task.

\newpage

## 19. Exploratory numerics at the sphere exponent

Work with $V(x)=-\log(u(x)/u(0))$. A normalized iteration computes
$$
 Y(x)=-\log\int_{-1}^1 K(t)e^{-pV(x-t)}\,dt,\qquad
 V_{\rm new}(x)=Y(x)-Y(0).
$$
At a fixed point $W=V-Y(0)/(p-1)$. To estimate $L$, sample $p^{-x}W(x)$ in the last spacing $[R-1,R)$, using $n$ equally spaced phases. The first complex coefficient uses the weight $e^{-2\pi i j/n}$ divided by $n$.

**spline.py** uses B-splines for $V$, Gauss–Legendre quadrature on each half and logarithmic summation. **independent.cpp** uses local interpolation through 16 points with reflection at zero, tanh-sinh quadrature, a local offset in the exponential and extended precision. In the far tail, for a target position $x$, the integration window starts at $x-1$. Only its first $95p^{-x}$ or $132p^{-x}$ is retained, respectively, once that length falls below one. These cutoffs are numerical choices without rigorous error bounds.

Representative results for the first coefficient in units of $10^{-11}$:
$$
 \begin{array}{l|rr|rr}
 &n&R&\Re&\Im\\ \hline
 \text{spline}&12&108&1.2041&-3.3350\\
 \text{spline}&32&108&1.2050&-3.3349\\
 \text{local}&16&106&1.2051&-3.3366\\
 \text{local}&24&114&1.2051&-3.3366
 \end{array}
$$
The estimated mean is about $6.696271180885$. The sampled peak-to-trough variation is about $1.4\cdot10^{-10}$. Neither its sign at any chosen pair of phases nor its nonvanishing is proved by this agreement.

\newpage

## 20. Failure modes and checks

Two numerical pitfalls were material.

* At $R=45$ the sampled variation can exceed $4\cdot10^{-7}$, three orders of magnitude above the long-run variation. Even an exact profile has a finite-distance correction from (11) with a linear factor in $x$. Evaluating $p^{-x}W(x)$ over a spacing before the correction is small introduces a trend even if the limiting coefficient is constant.
* With a one-sided interpolation stencil near the center, one trial at $n=24$ converged to a discrete profile with mean tail coefficient near $6.56$ and small iteration residual. Its minimum core second difference in $V$ was about $-0.0049$, violating convexity. Reflecting points through the center in the interpolation restored agreement with the spline calculation. The diagnostics now check discrete convexity in the core. Passing this test does not establish continuum convexity or convergence.

The rigorous tests are separate. **large.py** and **rational.py** check the sufficient inequality in Section 14. They do not enclose a Hertz profile. The shape assumption, the estimates for continuous profiles, and the completeness of the finite stopping rule require mathematical review.

An affirmative answer must control the full log-concave class, or prove uniqueness in that class and certify a nonconstant coefficient for the unique solution. Finding one positive pulse with a periodic signal does not suffice. For a negative answer a single pulse suffices, but the constant-coefficient property must be exact. Upper bounds on the oscillation at any one fixed tolerance do not imply constancy.

The scale, normalization and distinction between integer and real limits are essential. The known upper estimate for the pulse at integer offsets does not provide a phase comparison.

\newpage

## 21. Sources and status

[1] J. English and R. Pego, [On the solitary wave pulse in a chain of beads](https://doi.org/10.1090/S0002-9939-05-07851-2), Proceedings of the AMS (2005). The abstract reports double-exponential decay and a numerical iteration. We use the convolution formulation also recorded in [3]. We checked the bibliographic record and abstract of [1], not its full text.

[2] Karsten Ahnert and Arkady Pikovsky, [Compactons and Chaos in Strongly Nonlinear Lattices](https://arxiv.org/abs/0808.3059v3), [Phys. Rev. E 79, 026209](https://doi.org/10.1103/PhysRevE.79.026209). See Section III C, Eqs. (20)–(27) and the averaging discussion after Fig. 3. The endpoint method and the formal constant-coefficient model are prior work. They credit A. Chatterjee, [Phys. Rev. E 59, 5912](https://doi.org/10.1103/PhysRevE.59.5912).

[3] Atanas Stefanov and Panayotis Kevrekidis, [On the existence of solitary traveling waves for generalized Hertzian chains](https://arxiv.org/abs/1105.3364v1), [journal article](https://doi.org/10.1007/s00332-011-9119-9). See Eqs. (7)–(9), Theorem 1 and Section 3 for the integral equation, an iterative bound and bell-shaped existence. Our class additionally specifies log-concavity.

The [Commons dimer problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/88) concerns existence at unequal masses. The [dimer tail submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/6072) gives window bounds in that setting. Here the masses are equal and the question resolves phases within the leading exponent.

We did not find a decision of this precise phase question in the sources checked through 27 December 2026. We submit it as a newly posed problem, without claiming an exhaustive search.
