# The first small gain in a stratified fluid

**Small perturbations of a stably stratified fluid**  
Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
Equal proposers. Partial results for review, 26 December 2026.

## The literature question

On $\mathbb R^2$, with $x$ horizontal and $y$ vertical, consider
$$
 \begin{aligned}
 u_t+u\cdot\nabla u+\nabla p&=\nu u_{xx}+\theta e_2,\\
 \theta_t+u\cdot\nabla\theta+u_2&=\kappa\theta_{yy},\qquad
 \nabla\cdot u=0 .
 \end{aligned} \tag{1}
$$
Here $\nu,\kappa>0$, $e_2=(0,1)$ and $\theta$ is the perturbation from the background temperature $y$, whose hydrostatic pressure is $y^2/2$. Write $z=(u,\theta)$, $E=\|z\|_{H^2}=\|(1-\Delta)z\|_2$ and $\delta=E(0)$.

**Open.** For each fixed $\nu,\kappa$, do there exist $C,\delta_0>0$ such that all divergence-free velocity data and scalar data with $\delta\le\delta_0$ give a unique global strong solution with $\sup_{t\ge0} E(t)\le C\delta$? Use $C_tH^2$ with $u_x,\theta_y$ locally in $L^2_tH^2$, equations in distributions, pressure up to a function of time. No integrability beyond $H^2$, imposed parity, horizontal period or spectral gap.

Du and Wan [1, p. 3] and Du, Li and Wan [2, p. 4] explicitly identify the whole-plane stability problem. We take the uniform size estimate as the target; asymptotic decay and global dissipation bounds are not required.

## What we can prove

The first time a small **fractional increase** can occur has a sharp power law in the data size. The upper example is an actual nonlinear solution. Its norm exceeds that of the linear evolution by a fixed fraction even for arbitrarily small data. No large amplification factor is proved, so the uniform stability question is still open. The units and the precise Bessel norm matter for the fractional-increase statement.

\newpage

# 1. A sharp transient scale

Let $\tau_\beta(\delta)$ be the infimum, over data of norm **exactly** $\delta$, of the times at which $E(t)\ge(1+\beta)\delta$ within the strong lifespan. An empty set gives infinity.

**Theorem.** Fix $\nu,\kappa>0$. There are positive $c,C,\beta_0$ depending only on these coefficients such that for each $0<\beta\le\beta_0$ and all sufficiently small $\delta>0$ (possibly depending on $\beta$),
$$
 c\beta\,\delta^{-4}\le \tau_\beta(\delta)\le C\beta\,\delta^{-4}. \tag{2}
$$
Every datum in question has a strong solution at least to $c_0\delta^{-4}$ for a uniform $c_0>0$. The example giving the upper bound in (2) is Schwartz, has zero initial temperature perturbation, and reaches the target within this common interval.

**Additional conclusions.** For small data the instantaneous increase of $\tfrac12 E^2$ is at most $C_1 E^6$; this power cannot be improved even at $t=0$ for smooth data. Along the examples at fixed sufficiently small $\beta$, the difference from the linear evolution has $H^2$ norm at least $\beta\delta$ at a time comparable to $\delta^{-4}$. Indeed the linear coupling cancels and the linear evolution contracts this norm.

## Instantaneous and sustained growth

The first test is a differential inequality for the actual norm. A long horizontal packet makes its instantaneous nonlinear production positive. That alone would not imply appreciable growth. We therefore test the whole solution against its initial profile over a **nonvanishing interval of slow time**. The temperature starts at zero, but it subtracts a term from this sustained growth estimate. The construction pays that cost.

In Sections 2–4 we prove the common lower bound on the time. Sections 5–9 construct the opposing estimate without assuming convergence to a limiting hydrostatic system. Sections 10–12 check the coefficients, scales and scope. All functions may be taken real. Norms of arrays sum component squares.

\newpage

# 2. The estimates that replace a spectral gap

Write $u=(v,w)$, $\omega=w_x-v_y$, and
$$
 D^2=\|u_x\|_{H^2}^2+\|\theta_y\|_{H^2}^2 .
$$
Constants denoted by $C$ may change. For smooth decaying fields the following estimates suffice. We suppress domain labels and denote $L^p_x(L^q_y)$ by $L^p_x L^q_y$; the exterior norm is in $x$.

1. The one-dimensional Sobolev inequality gives
$$
 \|f\|_{L^\infty_x L^2_y}\le C\|f\|_2^{1/2}\|f_x\|_2^{1/2},
 \quad
 \|f\|_{L^2_x L^\infty_y}\le C\|f\|_2^{1/2}\|f_y\|_2^{1/2}.
$$
Use the Hilbert-valued inequality for the first and Cauchy–Schwarz in $x$ for the second. Together with a third $L^2$ factor, these two mixed norms bound a triple integral by Hölder in $y$ and then $x$.
2. Applying the first inequality with values in $H^1_y$, or interchanging $x,y$, gives
$$
 \|u_y\|_\infty+\|w\|_\infty+\|\theta_x\|_\infty
 \le C\sqrt{ED}.
$$
For $u_y$ use $\|u_y\|_{L^2_x H^1_y}\lesssim E$ and $\|u_{xy}\|_{L^2_x H^1_y}\lesssim D$; for $w$ use the same horizontal argument. For $\theta_x$ use $\|\theta_x\|_{L^2_y H^1_x}\lesssim E$ and $\|\theta_{xy}\|_{L^2_y H^1_x}\lesssim D$.
3. Ordinary two-dimensional embedding and incompressibility give
$$
 \|u_x\|_\infty+\|w_y\|_\infty+\|\theta_y\|_\infty\le C D,
 \qquad w_y=-v_x .
$$
Every second derivative of $u$ except possibly $v_{yy}$ has $H^1$ norm bounded by $C D$, since $w_{yy}=-v_{xy}$. Every derivative of $\theta$ through order two that contains $y$ has the same bound.

These inequalities cost no pure third $y$ derivative of $v$ or pure third $x$ derivative of $\theta$.

\newpage

# 3. A direct energy inequality

We prove
$$
 \tfrac12(E^2)' +\min(\nu,\kappa)D^2
 \le C(E D^2+ E^{3/2}D^{3/2}). \tag{3}
$$
Use the norm squared $\|z\|_2^2+2\|\nabla z\|_2^2+\|\nabla^2 z\|_2^2$ with **ordered** Hessian indices. The buoyancy terms cancel at every derivative level. Undifferentiated transport makes no contribution. We estimate the rest in absolute value after the indicated cancellations.

## Velocity

For divergence-free $u$, $\|\nabla u\|_2=\|\omega\|_2$ and $\|\nabla^2u\|_2=\|\nabla\omega\|_2$ by Fourier transformation. Curl changes the velocity transport exactly to $u\cdot\nabla\omega$. Its enstrophy term integrates to zero. The only remaining products, up to sign, are
$$
 v_x\omega_x^2,\quad w_x\omega_y\omega_x,\quad
 v_y\omega_x\omega_y,\quad w_y\omega_y^2.
$$
The first two cost $C E D^2$ using $\|\omega_x\|_2\lesssim D$ and the other vorticity factor in $L^2$ at cost $E$. The third costs $C E^{3/2}D^{3/2}$ by Section 2. For the fourth, **do not** use $w_y$ in full $L^\infty$. Instead,
$$
 \left|\int w_y\omega_y^2\right|
 \le\|v_x\|_{L^2_x L^\infty_y}\|\omega_y\|_{L^\infty_x L^2_y}\|\omega_y\|_2
 \le C D\sqrt{ED}\,E.
$$

## First derivatives of temperature

The products are $v_x\theta_x^2,w_x\theta_y\theta_x,v_y\theta_x\theta_y,w_y\theta_y^2$. The first satisfies
$$
 \int v_x\theta_x^2=2\int w\theta_x\theta_{xy}.
$$
This and the third use $\sqrt{ED}$, $E$ and $D$; the second and fourth use $D,E,D$. This proves the required bound at this level.

\newpage

# 4. Second derivatives and continuation

For each $i,j\in\{x,y\}$ the temperature commutator tested on $\theta_{ij}$ has terms
$$
 u_i\cdot\nabla\theta_j\,\theta_{ij},\quad
 u_j\cdot\nabla\theta_i\,\theta_{ij},\quad
 u_{ij}\cdot\nabla\theta\,\theta_{ij}.
$$
Here subscripts $x,y$ on the vector $u$ denote derivatives.

**One derivative on velocity.** A $v_y$ or $w_y$ coefficient leaves a tested factor with a $y$ derivative. Use the coefficient in $L^\infty$ at cost $C\sqrt{ED}$, then $E,D$. For an $x$ derivative of velocity, use $D,E,D$ unless both temperature factors are $\theta_{xx}$. In that case
$\int v_x\theta_{xx}^2=2\int w\theta_{xx}\theta_{xxy}$, which costs $C\sqrt{ED}\,E D$.

**Two derivatives on velocity.** For $ij=xy,yx,yy$, except $v_{yy}$, use $u_{ij}$ in $L^4$ at cost $C D$, $\nabla\theta$ in $L^4$ at cost $C E$ and $\theta_{ij}$ in $L^2$ at cost $D$. For $v_{yy}\theta_x\theta_{yy}$ use $E,\sqrt{ED},D$. For $w_{xx}\theta_y\theta_{xx}$ use $D,D,E$. Finally
$$
 \int v_{xx}\theta_x\theta_{xx}
 =\int w_x(\theta_{xy}\theta_{xx}+\theta_x\theta_{xxy}),
$$
by $v_{xx}=-w_{xy}$. This costs $C D^2 E$. This completes (3).

## The time lower bound

For small $E$, absorb $C E D^2$ and apply Young's inequality with exponents $4/3,4$ to the last term of (3). For $Y=E^2$,
$$
 Y'+c_1 D^2\le C_2 Y^3,\qquad
 Y(t)\le\delta^2(1-2C_2\delta^4 t)^{-1/2}. \tag{4}
$$
Choose $c_0$ small. Continuity closes the smallness condition up to $c_0\delta^{-4}$, with $E\le 2\delta$ and $\int D^2\le C\delta^2$. For $0<\beta\le1/2$, $(1-(1+\beta)^{-4})/(2C_2)$ is bounded below by a positive constant times $\beta$. Reducing this constant to stay inside the common interval gives the lower bound in (2).

\newpage

## Justifying the strong lifespan in (4)

Here are details to avoid relying on an existence result for a different background temperature. Project to a Fourier ball of radius $n$ and apply the Leray projection to the velocity equation. Use the same orthogonal cutoff throughout, including on both nonlinearities. These bounded-frequency spaces need not be finite dimensional: the vector field is locally Lipschitz there in $L^2$ by Bernstein's estimates, giving a Banach-space ODE. All tests for (3) commute with the projections and lie in their ranges. Spatial integrations by parts follow by approximation. Thus (4) is uniform in $n$.

On the common finite interval the time derivatives are bounded in $L^\infty_t L^2$: each second derivative is controlled by $E$, and $H^2$ embeds in $L^\infty$. Local compactness and interpolation give, on a subsequence, strong convergence in $C_t H^s_{\rm loc}$ for $s<2$ and weak continuity of the limit in $H^2$. For example apply Arzelà–Ascoli on bounded balls with compactly supported spatial cutoffs and take a diagonal subsequence. This identifies both products distributionally; they are bounded in $L^\infty_tL^2$, so testing against the projected tests also passes to the limit. Lower semicontinuity gives the bounds, including the directional $L^2_t H^2$ bounds.

**Strong continuity.** The latter bounds and Section 2 give both $\nabla u$ and $\nabla\theta$ in $L^1_tL^\infty$ on this finite interval. For each derivative of order at most two, commute it through transport. All resulting product sources are in $L^1_tL^2$ by this Lipschitz integrability and the uniform $H^2$ bound. For the remaining transport of the differentiated unknown $h$, commute a spatial mollifier through $u\cdot\nabla$. The error has $L^2$ norm bounded by
$C\|\nabla u\|_\infty\|h\|_2$, by the difference of velocities in the kernel and incompressibility. It tends to zero in $L^1_t L^2$ by smooth approximation of $h$ at each time and dominated convergence. Testing the mollified equations, the Leray projection drops out, the directional derivatives converge in $L^2_tL^2$, and endpoint mollifications converge for the weakly continuous representative. This proves the energy identity between any two times. Continuity of the norm and weak continuity imply strong continuity.

The $L^2$ difference identity and Gronwall with the same integrable gradients give uniqueness. This also proves preservation of the reflection symmetry used below. For smooth data, higher integer Sobolev regularity persists on this interval by the transport commutator estimate recalled in Section 10.

\newpage

# 5. Testing a broad packet

Let $0<r\le1$ and introduce
$$
 X=rx,\quad s=r^2t,\qquad
 (v,w,\theta,p)=(rU,r^2 V,r^2 H,r^2 P).
$$
Fix Schwartz functions $(F,G)$ of $(X,y)$, with $F_X+G_y=0$, $F$ even and $G$ odd in $y$. Assume $G$ has a Schwartz second primitive in $y$. Start with $(U,V,H)=(F,G,0)$. Set $M=(1-\partial_y^2)^2$ and use inner products over $(X,y)$.

Define the four profile numbers
$$
 \begin{aligned}
 N&=\langle F,MF\rangle,\qquad D_*=\langle F_X,MF_X\rangle,\\
 W_*&=\langle\partial_y^{-1}G,M\partial_y^{-1}G\rangle,\\
 J&=-\langle F F_X+G F_y,MF\rangle .
 \end{aligned} \tag{5}
$$
Primitives here and below vanish at negative infinity. Use $N>0$. The physical initial norm satisfies
$$
 \delta(r)^2=r\big(\|(1-r^2\partial_X^2-\partial_y^2)F\|_2^2
       +r^2\|(1-r^2\partial_X^2-\partial_y^2)G\|_2^2\big)
 = r(N+O(r^2)). \tag{6}
$$
The polynomial in $r$ has nonnegative coefficients by Plancherel and leading term $Nr$. It is strictly increasing and realizes **every** sufficiently small positive initial size. By (4) there is a fixed $S>0$ on which the scaled solutions exist for $0\le s\le S$, for all small $r$. Take $S\le1$.

## Projection formula to be proved

Let
$$
 B_r(s)=\langle U(s),MF\rangle+r^2\langle V(s),MG\rangle .
$$
We claim, uniformly on this interval,
$$
 B_r(s)=B_r(0)+s\big(J-\nu D_*-\kappa^{-1}W_*\big)
               +O(s^{3/2}+r). \tag{7}
$$
Constants can depend on the fixed profiles and both coefficients. The remainder is used by fixing small $s>0$ **before** taking $r$ small. Equation (7) cannot be differentiated at $s=0$ to compute the initial rate.

\newpage

# 6. Uniform estimates in slow variables

With $T=U\partial_X+V\partial_y$, direct substitution gives
$$
\begin{aligned}
 U_s+TU+P_X&=\nu U_{XX},\\
 r^2(V_s+TV-\nu V_{XX})+P_y&=H,\\
 r^2(H_s+TH)+V&=\kappa H_{yy},\\
 U_X+V_y&=0 .
\end{aligned} \tag{8}
$$
Under $y\mapsto-y$ the first velocity and pressure are even, and the second velocity and temperature are odd, choosing a pressure gauge. This follows from invariance and uniqueness. In the weighted energy the terms $H V$ cancel exactly. In particular
$$
 \sup_{0\le s\le S}(\|U\|_2+r\|V\|_2+r\|H\|_2)\le C.
$$
The factor $r$ must not be dropped.

## Controlling vertical motion near a fixed packet

Write $a=U-F$, $b=V-G$. Incompressibility and oddness give
$$
 b(X,y)=-\int_0^y a_X(X,z)\,dz,\qquad
 |b(X,y)|\le |y|^{1/2}\|a_X(X,\cdot)\|_{L^2_y}.
$$
For any fixed Schwartz weight $h$ this implies
$$
 \|h b\|_2\le C_h\|a_X\|_2,\quad
 \int |h| b^2\le C_h\|a_X\|_2^2,\quad
 |\langle b,h\rangle|\le C_h\|a\|_2. \tag{9}
$$
The last inequality uses integration by parts in $X$ before Cauchy–Schwarz: pair $\int_0^y a(X,z)\,dz$ with $h_X$. The same three bounds hold for $(V,U)$ in place of $(b,a)$ and the first two hold for $H$ with $H_y$ in place of $a_X$. These are weighted consequences on an infinite line, without a vertical Poincaré inequality.

\newpage

# 7. Relative energy without a limiting PDE

Define $R=\tfrac12(\|a\|_2^2+r^2\|b\|_2^2+r^2\|H\|_2^2)$. Subtract the fixed velocity profile and test (8) on $(a,b,H)$. Pressure pairs with a solenoidal field and transport of each difference integrates to zero. This gives
$$
 \begin{aligned}
 R'&+\nu\big(\|a_X\|_2^2+r^2\|b_X\|_2^2\big)+\kappa\|H_y\|_2^2\\
 &= \langle a,\nu F_{XX}-TF\rangle
   + r^2\langle b,\nu G_{XX}-TG\rangle-\langle H,G\rangle .
 \end{aligned} \tag{10}
$$
In particular the last term is $-\langle H,G\rangle$, not $-\langle H,V\rangle$, since vertical momentum contributes $\langle H,b\rangle$.

## Terms with a large vertical velocity

Write $TF=U F_X+G F_y+b F_y$. The first two products have bounded $L^2$ norm. The third contributes at most
$$
 C\|a\|_2\|a_X\|_2\le \tfrac\nu2\|a_X\|_2^2+C_\nu\|a\|_2^2
$$
by (9). In the term multiplied by $r^2$ one can simply use the boundedness of $\|U\|_2,r\|V\|_2,r\|b\|_2$ and the bounded derivatives of $G$. Finally
$$
 |\langle H,G\rangle|
 =|\langle H_y,\partial_y^{-1}G\rangle|
 \le \tfrac{\kappa}{2}\|H_y\|_2^2+C_\kappa.
$$
As $R(0)=0$ and $R$ is bounded, integration yields
$$
 \sup_{\sigma\le s}\|a(\sigma)\|_2^2
 +\int_0^s \big(\|a_X\|_2^2+\|U_X\|_2^2+\|H_y\|_2^2\big)d\sigma
 \le C s . \tag{11}
$$
Here $0\le s\le S$ and the constants are independent of $r$. Although $\|b\|_2$ need not be uniformly bounded, a linear pairing against a fixed Schwartz function is now $O(\sqrt s)$ by (9).

\newpage

# 8. Evaluating the projection

Put $P_1=MF$, $P_2=MG$. Since $\partial_X P_1+\partial_y P_2=0$, no pressure occurs in $B_r'$. Integrate the transport and viscosity terms by parts to get
$$
\begin{aligned}
 B_r'={}&\langle U^2,P_{1X}\rangle+\langle UV,P_{1y}\rangle
       +\nu\langle U,P_{1XX}\rangle+\langle H,P_2\rangle\\
 &+r^2\big(\langle UV,P_{2X}\rangle+\langle V^2,P_{2y}\rangle
       +\nu\langle V,P_{2XX}\rangle\big).
\end{aligned}
$$
The second line integrates to $O(r^2 s)$ by (9)–(11). In the first three terms replace $(U,V)$ by $(F,G)$. The integrated error is $O(s^{3/2})$: $U^2-F^2=a(U+F)$, and $UV-FG=aG+Fb+ab$. The linear $b$ term uses the last inequality of (9); the last product has integral bounded by
$$
 C\sup_{\sigma\le s}\|a(\sigma)\|_2\,\sqrt s
       \left(\int_0^s\|a_X\|_2^2\,d\sigma\right)^{1/2}.
$$
By incompressibility the resulting constant terms integrate to $s(J-\nu D_*)$.

## The thermal correction

Use $Q=\partial_y^{-2}P_2$, which is Schwartz by assumption. The temperature equation yields
$$
 \kappa\int_0^s\langle H,P_2\rangle\,d\sigma
 = \int_0^s\langle V,Q\rangle\,d\sigma
 +r^2[\langle H,Q\rangle]_0^s
 -r^2\int_0^s\langle H,TQ\rangle\,d\sigma .
$$
The endpoint term is $O(r)$. The last term is $O(r^2 s)$: for $H U Q_X$ use the weighted $L^2$ bound on $H Q_X$ and $\|U\|_2$, and for $H V Q_y$ use weighted Cauchy–Schwarz and (11). The first integral is $s\langle G,Q\rangle+O(s^{3/2})$ by (9). One integration by parts gives $\langle G,Q\rangle=-W_*$. This proves (7), including the sign and the inverse diffusivity. No interchange of a time derivative with a singular limit was used.

\newpage

# 9. The packet and the time upper bound

Let $\mathcal H_j$ denote the probabilists' Hermite polynomials. For scalars $A,B$, take
$$
 \begin{aligned}
 \Psi&=-[A\mathcal H_3(y)+B X\mathcal H_5(y)]e^{-(X^2+y^2)/2},\\
 F&=\Psi_y,\qquad G=-\Psi_X .
 \end{aligned}
$$
Here $\mathcal H_3=y^3-3y$ and $\mathcal H_5=y^5-10y^3+15y$. Since differentiating the weighted $\mathcal H_j$ in $y$ gives the negative of the weighted $\mathcal H_{j+1}$, $G$ has the required second primitive. Section 11 gives, with $(A,B)=(8,1)$,
$$
 (N,D_*,W_*,J)/\pi=
 \left(\frac{10081785}{512},\frac{15300075}{1024},
       \frac{134409}{256},\frac{1146880}{243}\right).
$$
In particular $4J>D_*,W_*$. Now choose $(A,B)=\lambda(8,1)$ with $\lambda=4(\nu+\kappa^{-1})$. The first three numbers scale quadratically and $J$ cubically. For these final profiles,
$$
 \Gamma=J-\nu D_*-\kappa^{-1}W_*>0.
$$

## From a pairing to the full norm

The $H^2$ norm controls its purely vertical counterpart, hence Cauchy–Schwarz gives
$$
 B_r(s)\le r^{-1/2}E(s/r^2)\sqrt{B_r(0)},\qquad
 B_r(0)=N+O(r^2).
$$
Divide by $\delta(r)$ using (6) and apply (7). For small $s\le S$ we obtain
$$
 \frac{E(s/r^2)}{\delta(r)}
 \ge 1+\frac{\Gamma}{N}s-C(s^{3/2}+r). \tag{12}
$$
Take $s=2N\beta/\Gamma$. Choose $\beta_0>0$ small enough for $s\le S$ and $Cs^{3/2}\le\beta/2$, then $r$ small enough for $Cr\le\beta/2$. By (6), $s/r^2\le C'\beta\delta^{-4}$ for a constant independent of $\beta$. This proves the upper bound for every sufficiently small $\delta$ and completes (2).

\newpage

# 10. Initial derivative versus sustained growth

For the smooth data in Section 9, the physical initial derivative is
$$
 \left.\tfrac12\frac{d}{dt}E^2\right|_{t=0}
 =r^3(J-\nu D_*+O(r^2)). \tag{13}
$$
To check this directly set $L_r=1-r^2\partial_X^2-\partial_y^2$ and $T_0=F\partial_X+G\partial_y$. The initial temperature is zero. Pair momentum against the initial velocity in the physical Bessel inner product. The pressure drops out by incompressibility. Dividing by $r^3$ gives exactly
$$
 \langle L_r^2 F,\nu F_{XX}-T_0 F\rangle
 +r^2\langle L_r^2 G,\nu G_{XX}-T_0 G\rangle.
$$
The Jacobian is $r^{-1}$, physical horizontal and vertical velocities have factors $r,r^2$, and their material derivatives carry factors $r^3,r^4$. Since $L_r^2=M+O(r^2)$ on these fixed profiles, (13) follows.

The coefficient is strictly positive for our choice. Since $\delta^6\sim r^3 N^3$, no universal $o(E^6)$ bound on the positive part of this derivative can hold. This concerns the ordinary norm in (1), not all possible modified energies. Formula (7) has an extra subtraction $\kappa^{-1}W_*$ relative to (13); omitting the thermal term on the slow interval just because $\theta_0=0$ would be unjustified.

## Regularity at the initial time

For clarity, on smooth data one can propagate any fixed integer order $m\ge3$ in the cutoff construction. In a transport commutator, after cancellation the products are derivatives of $\nabla u$ and $\nabla z$ of total order at most $m-1$. At total order $l>0$, split $j,l-j$ derivatives using Hölder exponents $2l/j,2l/(l-j)$, allowing infinity. Gagliardo–Nirenberg interpolates each factor between its undifferentiated $L^\infty$ norm and order-$l$ derivatives in $L^2$ with weights $j/l,1-j/l$. Weighted AM–GM bounds the product by $C_m\|\nabla z\|_\infty\|z\|_{H^m}$. The case $l=0$ is direct. Section 2 and (4) give a uniform integrable coefficient; Gronwall and the same mollification argument apply. Thus for the Schwartz example all derivatives used in (13) are legitimate.

\newpage

# 11. Reproducing the constants

Strip the envelope $\exp(-(X^2+y^2)/2)$ from each profile factor. Differentiation in $q=X,y$ now acts on the polynomial as $\partial_q-q$. In a product of $m$ such factors the normalized integral of $X^i y^j$ is zero for either exponent odd. Otherwise it is
$$
 \frac1\pi\int_{\mathbb R^2} X^i y^j e^{-m(X^2+y^2)/2}\,dX\,dy
 =\frac{2}{m}\frac{(i-1)!!(j-1)!!}{m^{(i+j)/2}},
 \qquad (-1)!!=1 .
$$
Expanding (5), using $m=2$ for the quadratic terms and $m=3$ for the cubic one, gives
$$
\begin{aligned}
 N/\pi &=105(1112 A^2+24849 B^2)/512,\\
 D_*/\pi &=105(1112 A^2+74547 B^2)/1024,\\
 W_*/\pi &=3(472 A^2+14595 B^2)/256,\\
 J/\pi &=17920 A^2 B/243 .
\end{aligned}
$$
The mixed cubic sign matters. As a second formula, put $w_0=F_y$. Then $\partial_y(T_0 F)=T_0 w_0$ by $F_X+G_y=0$. Transport cancels at orders zero and one, and
$$
 J=-\int (w_0\,\partial_X w_0+G_y\,\partial_y w_0)\,\partial_y w_0 .
$$
The exact script checks both formulas. The independent Fourier grid computes derivatives and a primitive numerically. The right panel uses $\Gamma/N$ from Section 9; time evolution is not plotted.

\begin{center}
\includegraphics[width=.91\linewidth]{packet.png}
\end{center}

\newpage

# 12. Limits and literature

The argument uses no smallness of the $L^1$ norm or moments. The example has a fixed vertical shape but spreads to arbitrarily large horizontal widths. The lower time estimate holds for arbitrary data in the stated class, not just packets. The upper example imposes symmetry only on its own data.

The estimate (4) by itself gives no time-uniform control beyond a constant times $\delta^{-4}$. Equation (12) is a one-interval gain. There is no restart mechanism here that recreates the same data at larger amplitude; in particular, one cannot iterate this example to disprove global stability. Nor does a failure of uniform linear response imply a failure of a bound with $C>1$.

## Status references

[1] L. Du and M. Wan, [Global stability of the 2D Boussinesq system with vertical viscosity and vertical thermal diffusion](https://arxiv.org/pdf/2612.15214v1#page=3), 9 December 2026, Section 1.2, “Directional partial dissipation.” They mark the configuration in (1) on the plane unresolved. Their theorem has **vertical** viscosity.

[2] L. Du, D. Li and M. Wan, [Optimal decay rates for the 2D Boussinesq system with vertical viscosity and horizontal thermal diffusion](https://arxiv.org/pdf/2612.33394v1#page=4), 20 December 2026, Section 1.2, in the paragraph discussing [4]. They distinguish this whole-plane question from the opposite directions treated in their main theorem.

[3] D. Adhikari, O. Ben Said, U. R. Pandey and J. Wu, [NoDEA 29, 42 (2022)](https://doi.org/10.1007/s00030-022-00773-4). The mixed-domain $\mathbb T\times\mathbb R$ stability result is cited here as described by [1, 2] and in Case 4 of the stability table in [6].

[4] S. Gao, J. Wu and X. Zheng, [arXiv:2612.00915v1](https://arxiv.org/pdf/2612.00915v1), Theorem 1.1, on $\mathbb T^2$ with the same directions of dissipation. The horizontal period in that theorem is fixed.

[5] L. Du and M. Wan, [arXiv:2612.03895v1](https://arxiv.org/pdf/2612.03895v1), Theorem 1.1, in $\mathbb R^3$. A nonzero extension constant in one coordinate has infinite $L^2(\mathbb R^3)$ norm.

[6] K. Kang, J. Lee and D. D. Nguyen, [JDE (2024)](https://doi.org/10.1016/j.jde.2024.02.016), [preprint](https://arxiv.org/abs/2306.08286). Their Theorem 1.2 uses different componentwise viscosity coefficients.
