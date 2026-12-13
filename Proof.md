# Infinite-time error bound for the reciprocal yield

**Claim.** For the fixed S-wave model in PC-000101, `tests/verifier/statement.md`,

$$1.011453289525139\le
\frac{Y_2(\infty)}{Y_2^{\rm fo}(\infty)}\le 1.011453289724861.$$

## Initial condition and normalization

Let $L=1.22\cdot10^{12}\sqrt{\pi/45}$, $c_0=45L/(200\pi^4)$,
$E=c_0x^2K_2(x)=LY_0$ and $z=1/(LY_2)$. With $A=\sqrt{E^2-x^2E'}$,
the starting equation is $A'-E'=0$. The original yield equation becomes

$$ z'=x^{-2}-(Ez/x)^2,\qquad z(x_*)=1/A(x_*). $$

At $z=0$ the field points into the positive half-line. Since also
$z'\le x^{-2}$, this positive solution stays bounded and continues to infinity.
The normalization point solves $-x_2^2 E'(x_2)-3E(x_2)^2=0$. Thus the requested
ratio is $N/z(\infty)$ where $N=1/(2E(x_2))+1/x_2$.

For $B_j=c_0 x^2 K_j(x)$ the identities $E'=-B_1$,
$E''=B_0-B_1/x$ and $E'''=3B_0/x-B_1$ give derivatives of both scalar
equations. The verifier at 55 decimal digits bounds each derivative away
from zero on its prescribed bracket and checks opposite endpoint signs.
Interval bisection gives the following outward bounds:

$$
\begin{aligned}
18.868955938943326 &< x_* < 18.868955938943625,\\
20.406221150762073 &< x_2 < 20.406221150762075.
\end{aligned}
$$

The Bessel bounds do not require a convergent asymptotic series. For
$\nu=0,1,2$ use the positive integral representation

$$
\frac{K_\nu(x)}{e^{-x}\sqrt{\pi/(2x)}}=
\frac{1}{\Gamma(\nu+1/2)}\int_0^\infty e^{-t}t^{\nu-1/2}
\left(1+\frac{t}{2x}\right)^{\nu-1/2}\,dt .
$$

The 24th derivative of the binomial factor with respect to $t/(2x)$ has
constant sign and decreasing magnitude on the positive axis. The degree-23
Taylor remainder has that sign and magnitude bounded by the first omitted
term. Integration therefore brackets the factor by the degree-23 and
degree-24 sums, with successive term ratio
$(4\nu^2-(2j-1)^2)/(8jx)$. These bounds are used at points and on slabs.

## Constructing the trial curve

The generator uses 45-digit decimal arithmetic. A 35th-order Bessel expansion
and scalar bisection supply trial data, not certified root bounds. For each
short step it generates Taylor coefficients through degree 12 for $z$ using

$$xE''=xE+3E',\qquad x^2z'=1-(Ez)^2.$$

The second identity determines the next coefficient from products of known
coefficients. A backward trial step from $x_*$ supplies the extra knot at
18.86. Forward steps produce positions, values and slopes, ultimately written
with 12, 24 and 24 fractional digits respectively.

Most cells are concentrated near freeze-out. If the local defect bound is
approximately $c(x)h^4$, summing over cells with density $d=1/h$ gives
$\int c d^{-3}dx$. At fixed $\int d\,dx$, stationarity suggests
$d\propto c^{1/4}$. The script inverts a piecewise-linear density fitted to
trial fourth roots. The cutoff 36.25 keeps the tail small without spending
many cells far into the decay region.

The first cell must cover $x_*$, so it cannot be shortened like its neighbors.
It ends at 18.86895594. For its raw midpoint residual derivative $r'(m)$,
add $\Delta=h r'(m)/2$ to the starting slope and subtract it from the ending
slope. This adds $h\Delta t(1-t)$ in normalized cell coordinate $t$, changing
the second derivative by $-r'(m)$ and preserving both values. The nonlinear
part of the residual is recomputed, not assumed to vanish. A $10^{-6}$-wide
cell returns the shared slope to the ODE trial slopes. No step-size error
estimate from this construction enters the proof.

## Defect and stability

On each cell $[a,b]$ let $h=b-a$, $m=(a+b)/2$, and $p$ be the cubic Hermite
interpolant. Its Bernstein coefficients are
$z_a,z_a+hd_a/3,z_b-hd_b/3,z_b$. The checker verifies nonnegativity using
the exact decimal rationals, so $p\ge0$ and the joined curve is $C^1$.
Set $g=Ep/x$ and $r=p'-x^{-2}+g^2$. For $v=p-z$,

$$ v'+(E/x)^2(p+z)v=r. $$

The integrating factor gives $|v(b)|\le|v(a)|+\int_a^b|r|\,dx$ because
the damping coefficient is nonnegative. For the first cell, start at $x_*$
and overestimate the defect integral by taking the whole cell. For every cell,
Taylor expansion about $m$ and integration of absolute powers give

$$
\int_a^b|r|\,dx\le h|r(m)|+\tfrac{h^2}4|r'(m)|+
\tfrac{h^3}{24}\sup_{[a,b]}|r''|,
\qquad r''=p'''-6/x^4+2[(g')^2+gg''].
$$

The verifier evaluates the first two terms at the midpoint and encloses the
last on the full slab. Including the starting mismatch, all 4096 cells give
an error $\epsilon<5.104687\cdot10^{-12}$ at $X=36.25$.

## Infinite tail and division

Put $[A_-,A_+]=p(X)+[-\epsilon,\epsilon]+1/X$. For $x\ge X$, integration
of $z'\le x^{-2}$ gives $z(x)\le A_+$. Since $E'=-B_1<0$, the omitted
nonnegative integral is bounded by

$$0\le\int_X^\infty (Ez/x)^2\,dx\le E(X)^2 A_+^2/X<1.13013\cdot10^{-13}.$$

Both terms in the integrated equation converge. Subtracting the tail only
from the lower bound gives $z(\infty)\in[0.05227599713281378,
0.05227599714313617]$, separated from zero. Dividing the interval for $N$
by the unrounded reciprocal enclosure, the checker obtains, rounded outward,

$$R\in[1.01145328952513952,\;1.01145328972486063].$$

This lies strictly inside the submitted interval. The exact submitted width
is $1.99722\cdot10^{-10}<0.01$. The comparison uses the characteristic roots
of the specified equations and the infinite-time limit throughout.
