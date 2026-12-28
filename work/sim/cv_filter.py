"""How often does a useless judge get past the 55% check on left-out themes? Taps are pure chance here.
Two versions compete (no prior; prior on a random 'public' direction); the better one counts."""
import numpy as np
def fit(D,W,mu,lam=1.0,it=8):          # ridge logistic on difference vectors, all wins
    w=mu.copy()
    for _ in range(it):
        p=1/(1+np.exp(-D@w)); g=D.T@(W*(1-p))-lam*(w-mu); H=(D*(W*p*(1-p))[:,None]).T@D+lam*np.eye(len(w)); w=w+np.linalg.solve(H,g)
    return w
def one(g,k=20,T=24,skill=0.):
    true=g.standard_normal(k); true/=np.linalg.norm(true)
    themes=[];D=[];W=[]
    for n,m in ((120,2),(150,4)):
        for i in range(n):
            X=g.standard_normal((m,k)); u=skill*(X@true)+g.gumbel(size=m); a=u.argmax()
            for b in range(m):
                if b!=a: D.append(X[a]-X[b]);W.append(1 if m==2 else .5);themes.append(i%T)
    D=np.array(D);W=np.array(W);themes=np.array(themes); pub=g.standard_normal(k);pub/=np.linalg.norm(pub)
    acc=[]
    for mu in (np.zeros(k),pub):
        ok=np.zeros(len(D))
        for f in range(6):
            te=themes%6==f; ok[te]=(D[te]@fit(D[~te],W[~te],mu,3.))>0
        acc.append((ok*W).sum()/W.sum())
    return max(acc),acc[0]
g=np.random.default_rng(1); 
for s in (0.,.4,.7):
    r=np.array([one(g,skill=s) for _ in range(1200)]); print('signal',s,'mean',r.mean(0).round(3),'passes 55%:',(r>=.55).mean(0).round(3),'(better of two, single)')
