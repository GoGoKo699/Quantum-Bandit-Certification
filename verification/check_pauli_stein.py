import numpy as np
from functools import reduce
from itertools import product
rng=np.random.default_rng(4417)
I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1.,-1.]).astype(complex)
D=lambda a:-0.5*np.log1p(-a*a)
count=0
for n in range(1,4):
 d=2**n
 Ps=[reduce(np.kron,s) for s in product((I,X,Y,Z), repeat=n)]
 PP=np.array([np.kron(P,P) for P in Ps[1:]])
 XX=np.array([np.kron(P,np.eye(d))+np.kron(np.eye(d),P) for P in Ps[1:]])
 bell=np.eye(d*d,dtype=complex).reshape(d,d,d*d)
 u=np.eye(d).flatten()/np.sqrt(d)
 B=np.array([np.kron(P,np.eye(d))@u for P in Ps]).T
 assert np.allclose(B.conj().T@B,np.eye(d*d))
 # exact Bell eigenvalue signature incl Y-transpose signs
 bsign=np.einsum('ib,kij,jb->kb',B.conj(),PP,B).real
 assert np.allclose(np.abs(bsign),1)
 assert np.allclose(np.mean(bsign,axis=1),0)
 for _ in range(20):
  v=rng.normal(size=d)+1j*rng.normal(size=d);v/=np.linalg.norm(v)
  m=np.array([np.vdot(v,P@v).real for P in Ps[1:]])
  assert np.isclose(np.sum(m*m),d-1)
  for a in (.05,.4,.8,.97):
   assert np.mean(-.5*np.log1p(-a*a*m*m))<=D(a)/(d+1)+1e-12
  w=rng.normal(size=d*d)+1j*rng.normal(size=d*d);w/=np.linalg.norm(w)
  for mixing in (0.,.0001,.2,1.):
   v=np.sqrt(1-mixing)*B[:,0]+np.sqrt(mixing)*w;v/=np.linalg.norm(v)
   x=np.einsum('i,kij,j->k',v.conj(),XX,v).real
   y=np.einsum('i,kij,j->k',v.conj(),PP,v).real
   probs=np.abs(B.conj().T@v)**2
   assert np.isclose(np.sum(1-y*y),d*d*(1-np.sum(probs**2)))
   assert np.sum(x*x)<=(8/d)*np.sum(1-y*y)+1e-10
   assert np.all(np.abs(x)<=1+y+1e-10)
   for a in (.05,.4,.8,.97):
    both=(1+a*a*y)**2-a*a*x*x
    assert np.all(both>=(1-a*a)**2-1e-12)
    ub=D(a*a)-np.arctanh(a*a)*y-a**4/(2*(1+a*a)**2)*(1-y*y)+a*a*x*x/(2*(1-a*a)**2)
    assert np.all(-.5*np.log(both)<=ub+1e-10)
    # every Bell outcome yields ratio tilt; average null over complete Bell basis
    expected=-np.log1p(a*a*bsign)
    assert np.max(np.abs(np.mean(expected,axis=1)-D(a*a)))<1e-12
    count+=1
print('PASS: %s two-copy finite inequality tests (n=1,2,3; a=.05,.4,.8,.97; Bell, perturbed Bell, random pure)'%count)

# Contrast both regimes, not a claim of a uniform all-bias Bell optimum.
a=0.5; d=128
assert d >= 8*(1+a*a)**2/(a*a*(1-a*a)**2)
assert D(a*a)/2 > D(a)/(d+1)
assert D(.01*.01)/2 < D(.01)/3
print('PASS: exact-pair sufficient region and small-bias counter-regime')

# Verify finite-field line partition and commutation, independently using
# polynomial coordinates over GF(2) for q=1,2,3; irreducibles x+1,x²+x+1,x³+x+1.
for n, modulus in ((1, 0b11), (2, 0b111), (3, 0b1011)):
    d=1 << n
    def prod(a,b):
        r=0
        while b:
            if b&1: r ^= a
            a <<= 1
            if a&d: a ^= modulus
            b >>= 1
        return r
    def trace(a):
        r=0
        for _ in range(n):
            r ^= a
            a=prod(a,a)
        assert r in (0,1)
        return r
    groups=[[(x,prod(m,x)) for x in range(1,d)] for m in range(d)]
    groups.append([(0,z) for z in range(1,d)])
    labels=[u for group in groups for u in group]
    assert len(labels) == d*d-1 == len(set(labels))
    for group in groups:
        for x,z in group:
            for y,w in group:
                assert trace(prod(x,w)^prod(z,y)) == 0
print('PASS: complete commuting partitions in dimensions 2,4,8')

# Check the crucial Bell/marginal tradeoff for non-Bell-diagonal mixed effects.
for n in range(1,4):
    d=2**n
    Ps=[reduce(np.kron,s) for s in product((I,X,Y,Z), repeat=n)]
    PP=np.array([np.kron(P,P) for P in Ps[1:]])
    XX=np.array([np.kron(P,np.eye(d))+np.kron(np.eye(d),P) for P in Ps[1:]])
    u=np.eye(d).flatten()/np.sqrt(d)
    B=np.array([np.kron(P,np.eye(d))@u for P in Ps]).T
    for _ in range(15):
        v=rng.normal(size=(d*d,3))+1j*rng.normal(size=(d*d,3))
        tau=v@v.conj().T; tau/=np.trace(tau)
        x=np.einsum('ij,kji->k',tau,XX).real
        y=np.einsum('ij,kji->k',tau,PP).real
        probs=np.diag(B.conj().T@tau@B).real
        assert np.isclose(np.sum(1-y*y),d*d*(1-np.sum(probs**2)))
        assert np.sum(x*x)<=(8/d)*np.sum(1-y*y)+1e-10
print('PASS: 45 mixed-effect Bell/marginal checks')
