# A necessary radial shear rate for double-exponential growth

Partial result for [Physics Commons PC-10043](https://openrsi.foundation/openrsi-physics/#commons/p/PC-10043). 周惠民, 清华大学 (zhouhm23).

[Drivas and Elgindi, equation (123), Problem 7](https://arxiv.org/abs/2203.17221) isolate an angular frequency-two contribution to the Euler stream function. The question asks for a single smooth compactly supported datum giving sustained double-exponential growth of the Cartesian vorticity gradient. We give an obstruction for data odd across **one** line through the origin. There is no quadrant sign or radial monotonicity assumption.

## Result

Consider a smooth solution on the plane in the classical compact-support class (bounded support on compact time intervals). Rotate coordinates so that $\omega_0(x,-y)=-\omega_0(x,y)$. Let $R$ exceed the initial support radius. Define

$$
a(r,t)=\frac1\pi\int_0^{2\pi}\omega(r,\theta,t)\sin(2\theta)\,d\theta,
\qquad F(r,t)=\int_r^R a(\rho,t)\frac{d\rho}{\rho}.
$$

The following constants depend only on the initial data and $R$. For every $T\ge1$ in the lifespan,

1. $\sup_r |F(r,T)|\le C(1+T)$. The Cartesian gradient on both axes, and throughout $r\le R\exp(-CT^2)$, is at most $\exp(CT^2)$.
2. Along any nonzero trajectory $X(t)=(r(t),\theta(t))$ ending inside the support, put
$$
D_X(T)=\int_0^T |\sin(2\theta(t))\,r(t)\partial_r a(r(t),t)|\,dt .
$$
Then
$$
\log(1+|\nabla\omega(X(T),T)|)
\le C\left(T^2+T\sqrt{D_X(T)}\right).
$$
3. If $\|\nabla\omega(T)\|_\infty\ge\exp(\exp(cT))$ for all sufficiently large $T$, then for **each** such large $T$ some single trajectory satisfies
$$
\min_{0\le t\le T} r(t)\ge R\exp(-C'T^2),\qquad
D_X(T)\ge c_0\,\exp(2cT)/T^2 .
$$
In particular $\sup_{0\le t\le T,r>0}|r\partial_r a(r,t)|\ge c_0\exp(2cT)/T^3$. Here $c_0>0$. Subexponential growth of this last shear supremum excludes the requested growth for this symmetry class.

The rate concerns the derivative of just one angular coefficient. Smoothness at each finite time alone gives no such subexponential bound. The result does not decide existence.

## 1. Symmetry and radial support

The model is transport by $u=(\partial_y\psi,-\partial_x\psi)$, with $\psi=r^2\int_r^\infty P_2\omega(\rho,\theta)\,d\rho/\rho$. The flow is incompressible. Outside the initial support disk the scalar stays zero. To see this, on a finite time interval choose a common support disk of radius $B>R$. The exterior tail $b(t)=\sup_{r\ge R}|\omega|$ bounds the velocity there by $C_B(1+\log(B/R)) b(t)$, using the formula and its first derivatives. Integrating $\partial_t\omega=-u\cdot\nabla\omega$ at fixed points and using the finite gradient bound gives $b=0$ by Gronwall. Hence the exterior is stationary.

Odd reflection across the horizontal axis commutes with this evolution (the stream function also changes sign under the reflected transformation). For uniqueness in this class the velocity of a difference $f$ is bounded in supremum norm by $CR\|f\|_\infty$, since $r(1+\log(R/r))$ is bounded by $R$ on the disk. Integrating the difference equation along characteristics proves uniqueness on every finite interval. At the origin the velocity extends smoothly by Taylor expansion of the angular mode, whose coefficient starts at order $r^2$. Thus the odd symmetry persists and $P_2\omega=a\sin(2\theta)$.

## 2. A product that cancels the accumulated strain

Now $\psi=2xyF$ and the exact equations are

$$
\dot x=x(2F-2a\sin^2\theta),\qquad
\dot y=y(-2F+2a\cos^2\theta).
$$

In particular both coordinate reflections commute with the velocity field in the vector sense, even though the scalar need only have one odd symmetry. Writing $A=4\|\omega_0\|_\infty/\pi$ gives $|a|\le A$ by transport. Multiplication cancels the potentially large integral $F$,

$$
\frac{d}{dt}(xy)=2a\cos(2\theta)\,xy .
$$

Only the part $g=(\omega(x,y)-\omega(-x,y))/2$ contributes to $a$. It is transported by the same velocity, and is odd in both variables. Hence $|g_0(x,y)|\le K |xy|$ by integrating its bounded mixed derivative from the axes. Transport and the product equation give

$$
|g(x,y,t)|\le K e^{2At}|xy|,\qquad
|a(r,t)|\le\min(A,K e^{2At}r^2/2).
$$

The second estimate uses $|xy|=r^2|\sin(2\theta)|/2$. Splitting the integral for $F$ at $R e^{-At}$ yields $|F(r,t)|\le KR^2/4+A^2t$. This linear bound needs neither a bound on the evolving gradient nor a lower bound on the distance to the axes.

## 3. A trajectory estimate in logarithmic polar coordinates

Set $s=\log(R/r)$, so $F_s=a$. Away from the origin,

$$
\dot s=-2F\cos(2\theta),\qquad
\dot\theta=(a-2F)\sin(2\theta).
$$

Consequently $|\log(r(t)/r(t'))|\le C_1 T^2$ for $0\le t,t'\le T$. The Jacobian of the right hand side in $(s,\theta)$ is

$$
J=\begin{pmatrix}
-2a\cos(2\theta)&4F\sin(2\theta)\\
(a_s-2a)\sin(2\theta)&2(a-2F)\cos(2\theta)
\end{pmatrix}.
$$

The shear $a_s$ enters just one off-diagonal entry. For a constant $\mu\ge1$, use coordinates $(\mu s,\theta)$. The upper right entry acquires a factor $\mu$, the lower left a factor $1/\mu$. The integral of the transformed matrix norm along $X$ is therefore at most $C_2\mu T^2+D_X/\mu$. The gradient of a transported scalar in these coordinates obeys the negative transpose equation. Returning to $(s,\theta)$ costs a factor at most $\mu$. Since $|(\omega_s,\omega_\theta)|=r|\nabla\omega|$, we obtain

$$
|\nabla\omega(X(T),T)|\le
\|\nabla\omega_0\|_\infty\mu
\exp(C_1T^2+C_2\mu T^2+D_X/\mu).
$$

Taking $\mu=\max(1,\sqrt{D_X}/T)$ proves the trajectory bound. On the invariant axes $D_X=0$, and the origin follows by continuity.

## 4. Excluding the inner disk

For a fixed horizon $T\ge1$ let

$$
b(t)=R\exp\left(-BT^2-\int_0^t 2\|F(\cdot,\tau)\|_\infty\,d\tau\right)
$$

with a constant $B$ to be chosen. Every trajectory ending in $r\le b(t)$ lies inside the corresponding disks at all earlier times, by the radial equation. Bootstrap $r|\nabla\omega|\le1$ there. This holds strictly at time zero for sufficiently large $B$. As long as it holds, $|a_s|\le4/\pi$ throughout the disks, by differentiating the defining angular integral. The preceding gradient estimate with $\mu=1$ then gives $|\nabla\omega|\le\exp(C_3T^2)$ in the disks up to that time. The same estimate applies at intermediate times by using $T$ as an upper bound on interval length. The constant $C_3$ is independent of $B$.

Choose $B$ so large that $R\exp((C_3-B)T^2)<1/2$ for $T\ge1$. Continuity closes the bootstrap. Since $b(T)\ge R\exp(-(B+C_1)T^2)$, the inner-disk assertion follows. For a maximizing trajectory at a time of double-exponential growth, the endpoint must eventually lie outside this disk. The radial displacement bound transports the lower radius back to every earlier time, and the trajectory inequality gives the claimed necessary shear integral.

## What remains possible

The accumulating hyperbolic rate $F$ cannot by itself yield the proposed growth in this class. A different term, the logarithmic radial derivative of the projected mode, would have to produce large shear along a path away from the axes in the weighted sense above. The proof supplies no upper bound on that term in the outer region, and does not handle an evolving orientation of the angular mode.
