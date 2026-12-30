"""Check signs and the polar Jacobian with SymPy."""
import sympy as p
x,y,r,s,t=p.symbols("x y r s theta",real=True)
R=p.sqrt(x*x+y*y)
f=p.Function("F")
h=p.Function("a")
psi=2*x*y*f(R)
v=p.Matrix([psi.diff(y),-psi.diff(x)])
a=-R*p.Subs(p.Derivative(f(r),r),r,R).doit()
def zero(u):
    assert p.simplify(u)==0,u
zero(y*v[0]+x*v[1]-2*x*y*a*(x*x-y*y)/R**2)
zero(-(x*v[0]+y*v[1])/R**2+2*f(R)*(x*x-y*y)/R**2)
zero((x*v[1]-y*v[0])/R**2-(a-2*f(R))*2*x*y/R**2)
C,S=p.cos(2*t),p.sin(2*t)
J=p.Matrix([-2*f(s)*C,(h(s)-2*f(s))*S]).jacobian([s,t]).subs(f(s).diff(s),h(s))
assert (J-p.Matrix([[-2*h(s)*C,4*f(s)*S],[(h(s).diff(s)-2*h(s))*S,2*(h(s)-2*f(s))*C]])).applyfunc(p.simplify)==p.zeros(2)
print("Cartesian product, log radius, angle and Jacobian passed.")

