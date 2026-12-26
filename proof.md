# Can a bounded angular pattern persist?

**An all-time question at critical cubic feedback**  
Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
26 December 2026 / Supporting results for review

A diffusing distribution on the circle feels a sinusoidal attraction. Its direction and strength are set by a memory of the cube of the density. Sharp peaks are therefore strongly amplified. Can this feedback sustain bounded nonuniform motion for all time?

Write $e(x)=(\cos x,\sin x)$ and let all integrals on the circle use **ordinary length**, with total length $2\pi$. Our question concerns
$$
 \begin{aligned}
 u_t &=\tfrac12 u_{xx}-\partial_x(u\, A(t)\cdot e'(x)),\\
 A'  &=\tfrac13\int e(x)u(t,x)^3\,dx-A .
 \end{aligned}
$$
Assume $u>0$, $\int u=2\pi$, $u$ classical and periodic in $x$, and $A\in C^1(\mathbb R;\mathbb R^2)$. Both are defined and uniformly bounded for **every real time**.

**Question.** Must $u\equiv1$ and $A\equiv0$?

### Results for review

- All smooth positive forward data give global solutions. A nontrivial aligned, even and decreasing profile concentrates in infinite time. We also establish the subcritical bounded and supercritical finite-time regimes for the specified power family, with a separable extension to higher dimensions.
- There is no nonuniform bounded complete solution with the memory confined to a fixed ray. A rigidly rotating wave cannot supply a counterexample either.
- Every nonuniform bounded complete solution would satisfy $\sup_t |A(t)|>1/4$. We give an exact rational check of the constants. The remaining problem allows large, genuinely time-dependent fields with varying direction.

This question is motivated by the growth conjecture and stationary results of Salmaniw and Potts [1]. The all-time rigidity statement is our own proposed target.

\newpage

## 1. What the memory records

For $\delta>0$ replace $u^3/3$ in the forcing of $A$ by $u^\delta/\delta$. Introduce a field $k$ with
$$
 k_t=u^\delta/\delta-k,\qquad A=\int e(x) k(x)\,dx .
$$
With $W(x)=-\cos x$, the unnormalized convolution is $W*k=-A\cdot e(x)$. This is the single-species cosine system [1, Eq. (7.1)] with $D=1/2$ and $\chi=\alpha=\mu=1$, the parameters of their numerical study. Only the first harmonic of the memory drives the density, **not** the first harmonic of $u$ alone.

Any initial vector can be realized by smooth nonnegative initial memory: take $k_0=C+\pi^{-1}A_0\cdot e$ with $C$ large. Conversely a bounded complete solution has the unique bounded history field
$$
 k(t,x)=\int_{-\infty}^t e^{s-t}u(s,x)^\delta\,ds/\delta.
$$
Its moment has the required value because two solutions of the linear memory equation with the same forcing differ by a multiple of $e^{-t}$, unbounded in the past unless zero.

### Why complete trajectories?

For $t\ge0$, $A=0$ and
$$
 u(t,x)=1+\epsilon e^{-2t}\cos(2x),\qquad 0<\epsilon<1,
$$
give a bounded nonuniform forward solution. The half-period symmetry makes the memory forcing zero. This branch cannot continue as a positive bounded solution for all negative times.

An affirmative answer would imply convergence to uniformity for **every uniformly bounded forward solution** by compactness of time translates (Section 11). A negative answer could be any nonuniform bounded entire orbit. In particular it need not be periodic. This stronger target distinguishes bounded transients from dynamics that can persist without an initial preparation time.

\newpage

## 2. A moving heat-kernel estimate

For the growth results alone work on $\mathbb T^d$ of side $2\pi$ with mass $(2\pi)^d$, diffusion $1/2$, and potential
$$
 V(t,x)=\sum_{j=1}^d A_j(t)\cdot e(x_j),\quad
 A_j'=\frac1\delta\int_{\mathbb T^d} e(x_j)u^\delta\,dx-A_j .
$$
The density satisfies $u_t=\tfrac12\Delta u-\nabla\cdot(bu)$ with $b=\nabla V$. This uses the particular kernel $-\sum_j\cos x_j$, with no dimension-dependent averaging in the convolution. Set
$$
 X(t)=\sup_{0\le s\le t}\max_j |A_j(s)|,\qquad
 U(t)=\sup_{0\le s\le t}\|u(s)\|_\infty .
$$
Then for smooth positive data, throughout existence,
$$
 U(t)\le C(1+X(t))^{d/2}
$$
with $C$ depending only on dimension, mass and the initial supremum.

To prove this set $h=[2d(1+X(t))]^{-1}$. To evaluate at $(s,x)$, $s\le t$, follow $y'=b(r,y)$ backward from $y(s)=x$ over duration $\ell=\min(s,h)$. In coordinates $z$ centered at $y(r)$ the drift becomes $b(r,y+z)-b(r,y)$, bounded in norm by $X(t)\operatorname{dist}(0,z)$ by the diagonal Hessian. In the heat formula at $z=0$ the divergence term costs at most $d\ell X(t)U(t)$: for the periodic heat kernel $G_v$,
$$
 \int_{\mathbb T^d}\operatorname{dist}(0,z)|\nabla G_v(z)|\,dz
 \le\int_{\mathbb R^d}\frac{|z|^2}{v}(2\pi v)^{-d/2}
 e^{-|z|^2/(2v)}\,dz=d .
$$
This follows by summing the Gaussian translates and bounding torus distance by the length of each lift. The heat part is bounded by the initial supremum if $s<h$, and otherwise by $C_d h^{-d/2}$ times mass by the periodic Gaussian sum. Absorb at most $U(t)/2$ to conclude.

\newpage

## 3. Global at the critical exponent

For clarity we specify the continuation argument. On a short time interval the heat formula and the integrated vector equations are a contraction in the sup norm near the positive initial data. Indeed the heat gradient has $L^1$ norm at most $C_d t^{-1/2}$, the drift depends linearly on finitely many vectors, and $u^\delta$ is Lipschitz on any positive compact interval. The maps have Lipschitz constants bounded by $C(\sqrt t+t)$ on such a ball. The free heat evolution stays in that ball for small time (or center the ball on the free evolution). This gives uniqueness; classical regularity follows by linear parabolic smoothing with spatially smooth drift and continuously differentiable vector coefficients.

Mass is conserved. On any finite interval with $X$ bounded, the minimum principle yields $\min u(t)\ge(\min u_0)e^{-dtX(t)}$. The upper bound of Section 2 then permits extension. More explicitly, centering the local argument on the free heat evolution gives a time of existence depending only on upper and positive lower bounds and a bound on the vectors. Starting just before a putative finite endpoint suffices.

For $\delta\ge1$, $\int u^\delta\le(2\pi)^d U^{\delta-1}$; for $0<\delta<1$ use concavity. Consequently with $r=d\max(\delta-1,0)/2$,
$$
 X(t)\le X(0)+C_\delta\int_0^t e^{s-t}(1+X(s))^r ds .
$$
Indeed the convolution of this nondecreasing input increases, so it dominates the corresponding earlier integrals as required by the supremum. Here and below constants may depend on the initial data.

If $r<1$, bound the integral by $(1+X(t))^r$. The resulting scalar inequality bounds $X$ uniformly for all time, and hence also $u$ and any initially bounded $k$. For $r=1$, discarding the exponential and applying Gronwall bounds $X$ on each finite interval. Thus
$$
 \delta<1+2/d:\ \text{global and uniformly bounded},\qquad
 \delta=1+2/d:\ \text{global}.
$$
The latter assertion does not imply boundedness as time tends to infinity. We next construct the two kinds of concentration for this same kernel and normalization.

\newpage

## 4. A family that preserves its shape restrictions

Take $u(t,x)=\prod_{j=1}^d v(t,x_j)$ and all $A_j=(a,0)$. Use $v$ of mass $2\pi$, positive, even and nonincreasing from $0$ to $\pi$, and $a\ge0$. Put
$$
 p=\frac1{2\pi}\int_{-\pi}^{\pi}\cos x\,v(x)\,dx,\qquad
 M_\delta=\int_{-\pi}^{\pi}v^\delta dx .
$$
The equations reduce exactly to
$$
 \begin{aligned}
 v_t&=\tfrac12 v_{xx}+a(\sin x\, v)_x,\\
 a'&=\frac1\delta M_\delta^{d-1}\int_{-\pi}^{\pi}\cos x\,v^\delta dx-a .
 \end{aligned}
$$
The product rule verifies the reduction and uniqueness preserves it. For nonnegative prescribed $a$, evenness holds by reflection. On $(0,\pi)$ the derivative $w=v_x$ has zero boundary values and satisfies
$$
 w_t=\tfrac12 w_{xx}+a\sin x\,w_x+2a\cos x\,w-a\sin x\,v .
$$
Thus $w\le0$ by the maximum principle. Conversely the forcing of $a$ is nonnegative for decreasing even $v$, by pairing $x$ with $\pi-x$ on the half interval. To justify simultaneous invariance one can iterate: solve the linear parabolic equation for a given nonnegative $a$, then the scalar memory equation. This map is a contraction for short times on bounded time paths with fixed initial value by the heat gradient estimate of Section 3. Iteration preserves both restrictions and restarting proves the assertion.

We have $0\le p<1$. The moment equation gives
$$
 p'=-p/2+a\int \sin^2 x\,v(x)\,dx/(2\pi)
 \ \ge\ -p/2+a(1-p)/2.
$$
Indeed a primitive from zero of $\sin^2 x-(1-\cos x)/2$ is $\sin x(1-\cos x)/2$, nonnegative on $[0,\pi]$ and zero at the ends. Integrate by parts using $v_x\le0$. A nonconstant such profile has $p>0$ by the same argument with primitive $\sin x$.

\newpage

## 5. A moment estimate strong enough for criticality

For $\delta>1$, use the probability density $f=v/(2\pi)$ on $[-\pi,\pi]$, extended by zero to the line. Under this law $\cos x$ and $v^{\delta-1}$ are ordered the same way as functions of $|x|$. Their covariance is nonnegative by taking independent copies and multiplying differences, whence
$$
 \int\cos x\,v^\delta dx\ge p M_\delta .
$$
Write $s^2=\int x^2 f(x)\,dx$. The elementary bound $1-\cos x\ge2x^2/\pi^2$ on the interval gives $s^2\le\pi^2(1-p)/2$.

**For the cubic moment.** The semicircle $g=2\sqrt{(R^2-x^2)_+}/(\pi R^2)$ with $R=2s$ has unit mass, variance $s^2$ and $\int g^3=3/(4\pi^2 s^2)$ by direct integration. By convexity
$$
 \int(f^3-g^3)\ge 3\int g^2(f-g)\ge0.
$$
For the latter inequality extend $g^2$ as the quadratic without the positive part: its pairing with $f-g$ is zero by equal moments, and restoring the positive part adds a nonnegative integral outside the support of $g$. Thus
$$
 \frac{M_3}{2\pi}\ge \frac{3}{s^2}\ge\frac6{\pi^2(1-p)}.
$$
For $\delta\ge3$ Jensen under $f$ gives $M_\delta/(2\pi)\ge (M_3/(2\pi))^{(\delta-1)/2}$.

**For any $\delta>1$.** Jensen applied to the exponential gives $\int f^\delta\ge\exp((\delta-1)\int f\log f)$. Relative entropy against a centered Gaussian of variance $s^2$ is nonnegative, so $\int f\log f\ge-\tfrac12\log(2\pi\mathrm e s^2)$. This yields
$$
 \frac{M_\delta}{2\pi}\ge
 \left[\frac4{\pi\mathrm e(1-p)}\right]^{(\delta-1)/2}.
$$
We use this last bound in $d\ge2$, where the critical power can be below three. It is slightly too weak for our one-dimensional critical comparison.

\newpage

## 6. Critical concentration in infinite time

Put $z=p/(1-p)$ and $r=d(\delta-1)/2$. The preceding two sections give for $\delta\ge1+2/d$
$$
 z'\ge\tfrac12(1+z)(a-z),\qquad
 a'\ge C_{d,\delta}\,z(1+z)^{r-1}-a ,
$$
where
$$
 C_{d,\delta}=\frac{(2\pi)^d}{\delta}
 \begin{cases}
 (6/\pi^2)^r,&d=1,\\
 (4/(\pi\mathrm e))^r,&d\ge2 .
 \end{cases}
$$
These right sides are increasing in the **other** variable. Thus a nonnegative subsolution starting below the pair stays below it while both are finite. For example, on each compact subinterval with bounded variables one can estimate the sum of positive parts of the two violations by its initial value plus a Lipschitz constant times its integral, and apply Gronwall.

At $r=1$, $C_{1,3}=4/\pi$ and $C_{d,1+2/d}>4/\pi$ for $d\ge2$. For any $z_0>0$, the pair
$$
 \underline z(t)=z_0 e^{t/20},\qquad
 \underline a(t)=\tfrac98\underline z(t)
$$
is a subsolution: $1/20<1/16$ and $(9/8)(1+1/20)<4/\pi$. For any nontrivial data of Section 4 both variables are positive at some positive time. Indeed $p'\ge-p/2$, and $a'\ge-a$; a positive value of either generates the other by the displayed inequalities. Start the comparison then with $z_0$ small enough.

Section 3 ensures global existence. Now $p\to1$ and $a\to\infty$, and the normalized density tends weakly to the point mass at the selected angle in each coordinate: outside any neighborhood of zero the function $1-\cos x$ has a positive minimum. This forces the supremum to tend to infinity, for example also by Section 5 and the mass constraint. No finite initial strength threshold is necessary inside this aligned class.

With $d=1$ this rules out bounded forward solutions from the entire nontrivial class of even unimodal data with aligned first memory moment. The zero-memory initial value is allowed.

\newpage

## 7. A finite-time comparison above the critical power

Suppose $r>1$. Choose $m\ge1$ with $m(r-1)\ge1$. Take $B>0$ large enough that
$$
 B\ge2m,\qquad C_{d,\delta}B^{r-1}\ge2m+2 .
$$
Then on $0\le t<1$ put
$$
 \underline z=B(1-t)^{-m},\qquad \underline a=2\underline z.
$$
The first right side of Section 6 at this pair is at least $\underline z^2/2\ge\underline z'$. The second is at least
$$
 \underline z(C_{d,\delta}\underline z^{r-1}-2)
 \ \ge\ 2m\underline z/(1-t)=\underline a'.
$$
Choose the initial profile proportional to $e^{b\cos x}$ with $b$ sufficiently large, normalized to mass $2\pi$. Its cosine expectation tends to one by comparison of the exponential on a small neighborhood of zero with its values outside a larger one. This realizes $z(0)>B$, and we choose $a(0)>2B$. A smooth nonnegative field on the product torus realizing these moments is a sufficiently large constant plus $2a(0)\sum_j\cos x_j/(2\pi)^d$.

A smooth solution cannot extend through time one by comparison. If $T\le1$ is its finite maximal time, $a$ must be unbounded by Section 3. In fact $\int_0^T a(t)\,dt=\infty$: otherwise the maximum principle gives
$$
 \|v(t)\|_\infty\le \|v(0)\|_\infty
             \exp\left(\int_0^t a(s)\,ds\right),
$$
and the equation for $a$ then gives a bound as well. Since $(1-p)'\le1/2-a(1-p)/2$, integration from any fixed $t_0<T$ gives
$$
 \limsup_{t\uparrow T}(1-p(t))\le(T-t_0)/2 .
$$
Sending $t_0\uparrow T$ proves concentration and divergence of the density supremum, even if the solution ends strictly before the comparison singularity.

This gives examples for every supercritical exponent. The argument does not assert blowup for every perturbation. The exact half-period forward solutions in Section 1 also exist above criticality.

\newpage

## 8. No bounded complete solution on a fixed ray except uniformity

Return to $d=1,\delta=3$. Suppose $A(t)=a(t)e(0)$ after one fixed rotation, with $a(t)\ge0$ on the entire real line. We impose no initial symmetry or monotonicity on $u$.

Treat the actual field as prescribed. Write $V(t,x)=A(t)\cdot e(x)$, so that $V,V_x,V_{xx},V_t$ are bounded, the last by the memory equation and uniform boundedness. The substitution $u=e^V w$ gives
$$
 w_t=\tfrac12 w_{xx}-
 \left[V_t+\tfrac12(V_{xx}+V_x^2)\right]w .
$$
Comparison with the heat evolution times a scalar exponential gives a common positive lower bound for the unit-time transition density in the original variable. Specifically if the bracket has modulus at most $C$ and $|V|\le B$, every nonnegative input $f$ gives output at least
$$
 e^{-2B-C}(\min G_1)\int f .
$$
This comparison holds at every starting time. The linear evolution preserves mass. Subtracting a sufficiently small positive constant kernel of mass $\xi\in(0,1)$ leaves a positive operator of mass $1-\xi$ on nonnegative inputs. Thus the $L^1$ distance between two equal-mass densities contracts by at least the factor $1-\xi$ each unit time (apply the residual operator to their difference).

At any fixed time $t$, start the prescribed-field evolution from the uniform density at $t-n$. By Section 4 it arrives even and nonincreasing on the half-circle. Its distance to the actual solution at $t$ is bounded by $4\pi(1-\xi)^n$. Hence the actual profile has the same symmetry and monotonicity, by closedness in $L^1$ and continuity. This holds for every $t$. Section 6 forces the pair to be trivial if it is bounded.

This argument uses a **ray**; allowing reversal on a fixed line changes the sign of the forcing of $v_x$. The contraction is for two solutions of the same prescribed linear equation, not for arbitrary pairs of self-consistent evolutions.

\newpage

## 9. Rigid rotation gives the wrong sign

Suppose $u(t,x)=v(x-ct)$ is a bounded positive traveling pattern. Its cubic first harmonic co-rotates, and the unique bounded full-time memory must rotate at the same speed by Section 1. If its amplitude is zero, the heat equation on the circle admits no nonuniform bounded complete trajectory: each nonzero Fourier coefficient would diverge backward. If $c=0$, Section 8 applies.

Otherwise choose a phase origin such that the rotating vector is $(a,0)$ in the moving frame, $a>0$. The memory equation projected on the transverse axis gives
$$
 ca=\frac13\int\sin x\,v^3(x)\,dx .
$$
But integration of the density equation in the moving frame gives a constant $j$ with
$$
 \tfrac12 v'+a\sin x\,v+c v=j .
$$
Divide by $v$ and integrate over the circle. Since $v$ is strictly positive and periodic, $j=c h$, where $h=2\pi/\int v^{-1}$ is the harmonic mean of $v$. Its arithmetic mean is one, so $h\le1$.

Multiplying the flux equation by $v^2$ and integrating now yields
$$
 a\int\sin x\,v^3=-c\left(\int v^3-h\int v^2\right).
$$
The bracket is nonnegative since $\int v^3\ge\int v^2$ by positive covariance of $v$ and $v^2$ under uniform probability. Substitution of the transverse memory equation gives
$$
 3c a^2=-c\left(\int v^3-h\int v^2\right),
$$
impossible for $c\ne0$.

The sign argument does not extend just by making $c$ time dependent in this flux equation when the profile itself is changing. There is then a residual shape derivative, not a constant flux in the moving coordinates.

\newpage

## 10. A forbidden interval of amplitudes

We prove that any bounded complete solution with $X=\sup_{t\in\mathbb R}|A(t)|\le1/4$ is uniform. Use complex notation $a=A_1+\mathrm i A_2$ for the two real components in one dimension and set
$$
 u_n=\frac1{2\pi}\int e^{\mathrm i n x}u(x)\,dx,\qquad
 m_n=\sup_t |u_n(t)|.
$$
Here $u_0=1$, $u_{-n}=\overline{u_n}$ and $m_n\le1$ by positivity. Integrating by parts gives
$$
 u_n'=-\frac{n^2}2 u_n+\frac n2(a u_{n-1}-\overline a u_{n+1}).
$$
For $n\ge1$ integrate from the infinite past to obtain $n m_n\le X(m_{n-1}+m_{n+1})$. In particular $m_n\le2X/n$, then $m_n\le4X^2/(n^2-1)$ for $n\ge2$. Thus $S=\sum_{n\ge2} m_n$ is finite. Summing the inequalities gives
$$
 2S\le X(m_1+2S),\qquad m_1\le X(1+S).
$$
For $X\le1/4$ we conclude
$$
 S\le s:=\frac{X^2}{2-2X-X^2},\qquad m_1\le p:=X(1+s).
$$

### Separating the nonlinear terms

Put $v=u-1$, with Fourier coefficients defined as above. We have
$$
 \|v\|_\infty\le2(p+s),\quad
 (v^2)_0\le2(p^2+s^2),\quad
 |(v^2)_1|\le2s(p+s).
$$
The last bound follows from the two copies of the products of consecutive positive modes, one factor always at index at least two. Therefore $|(v^3)_1|\le4(p+s)(p^2+s^2)$. These estimates include the entire Fourier tail, without a cutoff.

\newpage

## 10 continued. Using both time directions

The first mode and the memory obey
$$
 \binom{u_1}{a}'=
 M\binom{u_1}{a}+\binom{r_1}{r_2},\qquad
 M=\begin{pmatrix}-1/2&1/2\\2\pi&-1\end{pmatrix}.
$$
Here $r_1=-\overline a u_2/2$ and $r_2=2\pi((v^2)_1+(v^3)_1/3)$. In particular
$$
 \|r_1\|_\infty\le Xs/2,\qquad
 \|r_2\|_\infty\le 2\pi R,\qquad
 R=2s(p+s)+\tfrac43(p+s)(p^2+s^2).
$$
The factor $2\pi$ is essential because the physical equations use unnormalized integrals.

Let the eigenvalues of $M$ be $\lambda>0,-\mu<0$. With $g=\sqrt{1/4+4\pi}$, $\lambda=(g-3/2)/2$ and $\mu=(g+3/2)/2$. The projectors are $(M+\mu I)/g$ and $(\lambda I-M)/g$. For a bounded complete solution integrate the growing component from the future and the decaying component from the past. Taking absolute integrals of the second rows yields
$$
 X\le b_1\|r_1\|_\infty+b_2\|r_2\|_\infty,\qquad
 b_1=\frac{2\pi}{\pi-1/2},\quad
 b_2=\frac{\mu-1}{g\lambda}+\frac{1+\lambda}{g\mu}.
$$
Using $3.14<\pi<22/7$ gives $b_1<12/5$ and $b_2<13/20$. For $0<X\le1/4$,
$$
 1\le \tfrac{12}{5}\tfrac s2+\tfrac{13}{20}\tfrac{44}7 R/X
 \le\frac{173114}{182505}<1 .
$$
Indeed $p/X$ and $s/X$ are increasing and all terms are nonnegative, so substitute $X=1/4$, $p=6/23$, $s=1/23$. This is checked in **gap.py**. Thus $X=0$ and all nonzero modes vanish. The linearization has both growing and decaying directions; stability of the uniform solution was not assumed.

\newpage

## 11. Implications for the forward dynamics

A uniformly bounded forward solution has a compact family of time translates away from its initial time in the following sense. From any $t_j\to\infty$ one can extract a subsequence on which $(u(t_j+\cdot),A(t_j+\cdot))$ converges on every compact time interval to a bounded complete classical solution, uniformly in space as well.

Here are details to avoid assuming compactness of a memory PDE. The vector is bounded with bounded derivative by its equation. For the density use the mode equations of Section 10, integrating from one time unit earlier. For $t\ge1$ the mode of index $n\ge1$ is bounded by $e^{-n^2/2}+2X/n$ with $X=\sup_{t\ge0}|A(t)|$. Inductively a bound $C_k(1+n)^{-k}$ for $t\ge k$ gives $C_{k+1}(1+n)^{-k-1}$ for $t\ge k+1$ by the same one-unit integral on the two neighboring modes, adjusting finitely many low indices. The equations give the corresponding time derivative bounds with a loss of at most two powers.

Arzelà–Ascoli on the vector and on each Fourier coefficient, diagonal extraction, then absolute tail bounds give convergence of the density and its first two space derivatives on compact time intervals. The equations give convergence of the time derivatives and passage to the limit. Mass is preserved. The unit-time lower bound from Section 8 applies without the fixed-ray assumption, so the limit is strictly positive.

### Consequences already available

Every bounded forward solution approaches $(1,0)$ uniformly if **any one** of the following holds:

- $\limsup_{t\to\infty}|A(t)|\le1/4$;
- the distance from $A(t)$ to one fixed ray tends to zero;
- $A'(t)\to0$.

Indeed every translated limit is then covered by Section 10, Section 8, or the constant-vector case of Section 8, respectively. Nonconvergence would furnish times staying a fixed distance from $(1,0)$, contradicting compactness. An affirmative answer to the open question would remove all three auxiliary conditions. We do not need or claim the converse.

\newpage

## 12. Checks and examples

![The cosine perturbation sharpens; the half-period perturbation relaxes. Both begin with zero first memory moment. The time axis covers only an initial segment.](rotors.png){width=100%}

The illustrated initial densities are $1+0.1\cos x$ and $1+0.1\cos(2x)$. The second solution is exact (Section 1). For the first, the computation **compare.py** integrates the positive Fourier modes in the even subspace and forms the cubic coefficient by linear convolution of the two-sided series. The zero coefficient is fixed to one. We compared cutoffs 40 and 80 and then used a separate conservative flux discretization on the angle grid with the sinusoidal drift evaluated at cell faces.

At time 3.3 the 80-mode run gives $p\simeq0.94975$, $a\simeq15.7572$, and peak density about 10.7796. At 100 output times through 3.3 the largest grid-to-spectral peak differences were about 0.0176, 0.00443 and 0.00112 at 160, 320 and 640 points. No finite-time computation is used to infer concentration or rule out bounded complete motion.

For the proof constants, **gap.py** gives bounds using rational arithmetic, including alternating series for the two arctangents in Machin's formula for $\pi$. **audit.py** checks the integrated absolute modal gains via a separate numerical eigendecomposition and quadrature, and checks the semicircle moment product at two radii. It also tests that a proposed extension of this particular estimate to $1/3$ is rejected: the upper ratio there exceeds one. This failure does not assert existence at that amplitude.

\newpage

## 13. What is left open

A counterexample must be a bounded, positive nonuniform solution on the whole real time axis. It must leave the amplitude interval excluded in Section 10. Its memory cannot be confined to a fixed ray throughout its history, and it cannot be a rigid traveling pattern. We do not exclude bounded patterns with both a moving center and changing shape, or with repeated reversal. The complete equation must be checked, including the contribution to the cubic moment of all higher harmonics. No truncation closure is assumed.

### Sources

1. Y. Salmaniw and J. R. Potts, [Multi-species nonlocal advection-diffusion systems coupled via spatial memory: regularity, boundedness, and positivity](https://arxiv.org/abs/2612.39293v1), 23 December 2026. Eq. (7.1), Sections 7.1–7.2, Proposition 7.1 and the discussion immediately before Table 1. Their simulations at cubic growth suggest infinite-time concentration, and the stationary analysis excludes nonconstant equilibria at these parameters. Their broader critical-power conjecture motivates Sections 2–7 here. We specify the kernel in every dimension and the parameter normalization. These results are not for arbitrary kernels, all strengths or coupled species.
2. Y. Salmaniw, D. Liu, J. Shi and H. Wang, [Dynamics of a coupled nonlocal PDE-ODE system with spatial memory: well-posedness, stability, and bifurcation analysis](https://arxiv.org/abs/2503.11550v1), for related linear and bifurcation analysis. Absence of a local Hopf mechanism is not an all-time rigidity argument.
3. J. A. Carrillo, R. S. Gvalani, G. A. Pavliotis and A. Schlichting, [Long-Time Behaviour and Phase Transitions for the McKean–Vlasov Equation on the Torus](https://doi.org/10.1007/s00205-019-01430-4), [preprint](https://arxiv.org/abs/1806.01719v3), especially Section 6.1 for the noisy Kuramoto setting. Here the dynamical memory driven by $u^3$ replaces the instantaneous first-moment interaction.

Equal proposer contributions, including guidance and computing resources: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST). The accompanying guide and research log identify the tools used, including AI assistance.
