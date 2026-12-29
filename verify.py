"""KΛRMA Research | Exact integer checks for the four theorems."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import prod
from pathlib import Path
import ast
import sys

def require(test, label):
    if not test:
        raise ValueError(label)

def parts(n,cap,strict=True):
    if n==0:
        yield ()
    for x in range(min(n,cap),0,-1):
        for tail in parts(n-x,x-strict,strict):
            yield (x,)+tail

@lru_cache(None)
def flows(length,total):
    if not length:
        return [((),1)] if not total else []
    return [((i,)+u,1) for i in range(total+1) for u,_ in flows(length-1,total-i)]

@lru_cache(None)
def translate(x):
    # Compute Q_x[X+u] by translating modes, including contractions.
    if not x:
        return {():1}
    ans=defaultdict(int)
    h=x[0]
    for y,w in translate(x[1:]).items():
        for j,p in enumerate(y):
            ans[y[:j]+y[j+1:]]+=(-4 if (j+p)%2 else 4)*w
        ans[y]+=(-2 if len(y)%2 else 2)*w
        for a in range(1,h+1):
            if a not in y:
                j=sum(p>a for p in y)
                ans[y[:j]+(a,)+y[j:]]+=(-w if j%2 else w)*(1 if a==h else 2)
    return {k:v for k,v in ans.items() if v}

def strips(x):
    entries=[]
    for y in product(*(range(b,a+1) for a,b in zip(x,x[1:]+(0,)))):
        if any(a==b for a,b in zip(y,y[1:])):
            continue
        cols={j for u,v in zip(x,y) for j in range(v+1,u+1)}
        runs=sum(j+1 not in cols for j in cols)
        entries.append((tuple(filter(bool,y)),len(cols),runs))
    require({y:1<<a for y,r,a in entries}==translate(x),("branching",x))
    return entries

def sweep(flip):
    lines=[list(parts(n,n)) for n in range(45)]
    cost=[max(prod(1+2*(x-y) for x,y in zip(p,p[1:]+(0,))) for p in line)
          for line in lines]
    bound=max(prod(cost[sum(v[j:])] for j in range(1,len(v)))
              for line in lines for v in line)
    require(bound==232964414858896875 and bound<1<<63,"radix")
    # With nested tails the total shift is at most sum(j*mu[j]).
    top=max(sum(i*a for i,a in enumerate(v)) for line in lines for v in line)
    sign=sum(1<<(64*k+63) for k in range(top+1))
    radix=1<<64
    @lru_cache(None)
    def branch(x):
        return strips(x)
    @lru_cache(None)
    def steps(m,x):
        a=[]
        for y,r,c in branch(x):
            p=m+r
            if p in y:
                continue
            j=sum(b>p for b in y)
            a.append((y[:j]+(p,)+y[j:],64*r+c,j%2))
        return a
    def expand(m,tail):
        result=defaultdict(int)
        for x,w in tail.items():
            for y,h,odd in steps(m,x):
                result[y]+=(-w if odd else w)<<h
        return {a:z for a,z in result.items() if z}
    rows={():{():1}}
    found=[]
    totals=Counter()
    eligible=failures=0
    first=[]
    for n in range(1,45):
        previous=None
        for mu in lines[n]:
            m=mu[0]
            if m!=previous:
                steps.cache_clear()
                previous=m
            tail=rows[mu[1:]]
            row=expand(m,tail)
            require(row[mu]==1 and row.keys()<=sets[n],("indices",mu))
            if n+m<44:
                rows[mu]=row
            totals[n]+=len(row)
            for lam,z in row.items():
                if z & sign:
                    j=0
                    while z:
                        c=(z+(1<<63))%radix-(1<<63)
                        if c<0:
                            found.append((n,lam,mu,j,c))
                        z=(z-c)>>64
                        j+=1
            if n<=24:
                shifts=[expand(m+r,tail) for r in (1,2,3)]
                for lam in lines[n]:
                    second=(lam+(0,))[1]
                    if second>m:
                        continue
                    eligible+=1
                    extra=tail.get(lam[:1]+lam[2:],0) if m==second else 0
                    failures+=int(bool(extra))
                    if extra and n<=9:
                        first.append((n,lam,mu,extra))
                    for r,nextrow in enumerate(shifts,1):
                        require(nextrow.get((lam[0]+r,)+lam[1:],0)==row.get(lam,0)+extra,"boundary")
        print("weight",n,"strict",len(lines[n]),"nonzero",totals[n],flush=True)
    u=(8,7,6,5,4,3,2)
    v=(9,8,7,6,5)
    expected=[(35,v,u,6,-4+flip),(36,v+(1,),u+(1,),6,-4),
              (36,(10,8,7,6,5),u+(1,),7,-8),(44,(11,10,9,8,6),(9,)+u,10,-8)]
    pairs=sum(len(x)**2 for x in lines[1:])
    quiet=sum(totals[n] for n in totals if n not in (35,36,44))
    print("pairs",pairs,"nonzero",sum(totals.values()),"quiet",quiet,"bound",bound)
    print("negatives",sorted(found),"boundary",eligible,failures)
    require((pairs,sum(totals.values()),quiet,totals[35],totals[36],totals[44])==
            (14897066,5801104,4222275,136845,177369,1264615),"counts")
    require((eligible,failures)==(52197,1487) and
            first==[(9,(5,4),(4,3,2),2*radix**2)],"minimum")
    require(sorted(found)==sorted(expected),"negative coefficient mismatch")

sets=[set(parts(n,n)) for n in range(45)]
def injection():
    long=valid=0
    for n in range(6,37):
        for mu in sets[n]:
            if len(mu)!=3:
                continue
            m,b,c=mu
            for lam in sets[n]:
                if len(lam)<2 or lam[1]<m:
                    continue
                if len(lam)>3:
                    long+=1
                    continue
                L,R,S=(lam+(0,))[:3]
                def runs(i,j,u):
                    cols=set(range(u+1,i+1))|set(range(S+1,j+1))
                    return sum(k-1 not in cols for k in cols)
                seen=set()
                for j in range(S,b+c-L+1):
                    i=b+c-j
                    x,y=i-L+R,j+L-R
                    require(i>=L>=j and i>b and x>=R>b and S<y<=R-3
                            and x+y==b+c and L-m+x-b==R-m+i-b
                            and runs(x,y,R)>=runs(i,j,L) and x not in seen,"injection")
                    seen.add(x)
                    valid+=1
    require((long,valid)==(416,1864),"strip totals")
    print("long targets",long,"live strips",valid)


class Poly(dict):
    def __add__(x,y):
        out=Poly(x)
        for k,v in y.items():
            out[k]=out.get(k,0)+v
            if not out[k]:del out[k]
        return out
    def __neg__(x):return Poly((k,-v) for k,v in x.items())
    def __sub__(x,y):return x+(-y)
    def __mul__(x,y):
        out=defaultdict(int)
        for (a,b),v in x.items():
            for (i,j),w in y.items():out[a+i,b+j]+=v*w
        return Poly((k,v) for k,v in out.items() if v)
    def move(x,a,b):return Poly(((i+a,j+b),v) for (i,j),v in x.items())
    def polynomial(x):return all(min(k)>=0 for k in x)

def letter(i,j):return Poly({(i,j):1})
O,I,q,t=Poly(),letter(0,0),letter(1,0),letter(0,1)
M=(I-q)*(I-t)
qt=q*t

def divideM(f):
    g=f
    for axis in [0,1]:
        if not g:break
        u=defaultdict(int)
        high=max(k[axis] for k in g)
        for (a,b),v in g.items():
            for s in range(high-(a,b)[axis]):u[a+s*(1-axis),b+s*axis]+=v
        g=Poly((k,v) for k,v in u.items() if v)
    if M*g!=f:raise ValueError(("not divisible",f))
    return g

def coeffs(X,n,complete=False):
    out=[I]+[O]*n
    for (a,b),c in X.items():
        for _ in range(abs(c)):
            for j in (range(1,n+1) if (c>0)==complete else range(n,0,-1)):
                p=out[j-1].move(a,b)
                out[j]=out[j]+(p if c>0 else -p)
    return out

def three(R,S,U):
    x,y,z=R
    a,b,c=S
    r,s,t=U
    return x*(b*t-c*s)-y*(a*t-c*r)+z*(a*s-b*r)

def diagram(mu):return Poly(((i,j),1) for j,w in enumerate(mu) for i in range(w))

def direct(mu):
    # Extract [chi_eta] by assigning shifted exponents right-to-left.
    boxes=sorted(diagram(mu),key=lambda x:(-x[1],x[0]))
    d=len(boxes)
    @lru_cache(None)
    def edge(i,j,s):
        if not s:return I
        x,y=boxes[i]
        if not y or boxes.index((x,y-1))>j:return letter(s,0)
        poly=Poly(((s-k,k),1) for k in range(s+1))
        num=(1,1) if boxes.index((x,y-1))<j else (mu[y]-x,-sum(w>x for w in mu[y+1:]))
        return poly-Poly(((s-k-1+num[0],k+num[1]),1) for k in range(s))
    @lru_cache(None)
    def rec(cur,want):
        j=len(cur)-1
        if not j:return I if cur==want else O
        ans=O
        for k,h in enumerate(want):
            s=cur[j]-h
            if s<0:continue
            rest=want[:k]+want[k+1:]
            for inc,_ in flows(j,s):
                nxt=tuple(a+b for a,b in zip(cur,inc))
                if any(sum(nxt[:i])>sum(rest[:i]) for i in range(1,j)):continue
                val=rec(nxt,rest)
                if val:
                    for i,n in enumerate(inc):
                        if n:val=val*edge(i,j,n)
                    ans=ans+(-val if (j-k)&1 else val)
        return ans
    def get(alpha,delta,allow_overlap=False):
        if not allow_overlap and len(alpha)+len(delta)>d:raise ValueError("length")
        r=tuple(reversed(range(d)))
        w=tuple(h+a-b for h,a,b in zip(r,alpha+(0,)*d,(0,)*(d-len(delta))+delta[::-1]))
        return rec(r,w)
    return get


def schur(shape,alphabet):
    if not shape:
        return I
    if len(shape)>len(alphabet):
        return O
    x,y=alphabet[-1]
    total=O
    for v in product(*(range(j,i+1) for i,j in zip(shape,shape[1:]+(0,)))):
        k=sum(shape)-sum(v)
        total=total+schur(tuple(filter(bool,v)),alphabet[:-1]).move(k*x,k*y)
    return total

def mac():
    shapes=hooks=degenerate=single=columns=branches=0
    for d in range(1,15):
        for mu in parts(d,d,False):
            shapes+=1
            B=diagram(mu)
            A=B-I
            T=letter(sum(i for i,j in B),sum(j for i,j in B))
            h=coeffs(A,7,True)+[O,O]
            P=sum((letter(i+mu[j]-1,j+sum(w>i for w in mu)-1) for i,j in B),O)
            require(P*M*qt==coeffs(I-M*B,2)[2],"cell identity")
            D=h[2]-P
            if d>=4 and all(s==1 for s in mu[1:]):
                u,v=mu[0]-1,len(mu)-1
                X=Poly(((i,0),1) for i in range(1,u))
                Y=Poly(((0,j),1) for j in range(1,v))
                Z=Poly(((i,j),1) for i in range(1,u+1) for j in range(1,v+1)
                       if (i,j)!=(u,v))
                trial=coeffs(X,2,True)[2]+coeffs(Y,2,True)[2]+Z
                degenerate+=int(trial!=D)
                hooks+=1
                require(D==trial-(O if u*v else letter(u,v)) and min(D.values())>0,"hook")
                if u>=2:
                    require((2*u-2,0) in D,"horizontal square")
                if v>=2:
                    require((0,2*v-2) in D,"vertical square")
            if d==1:
                continue
            g=direct(mu) if d<=6 else None
            if d<=6:
                for k in range(1,6):
                    for delta in parts(k,k,False):
                        if len(delta)<d:
                            require(g((k,),delta)==schur(delta,list(A))==g(delta,(k,)),"one row")
                            single+=1
                if d>=4:
                    for a in range(1,7):
                        for b in range(1,a+1):
                            x=h[a-1:a+2]
                            y=[h[b-2],h[b-1],h[b]]
                            J=-three(x,y,[I,h[1],P])
                            if b==1:
                                rhs=D*h[a-1]+three(x,[I,h[1],h[2]],[O,I,h[1]])
                            else:
                                rhs=D*(h[a-1]*h[b-1]-h[a]*h[b-2])-three(x,y,[I,h[1],h[2]])
                            require(J==rhs,"J branches")
                            if a+b<=5:
                                require(g((a+b-1,1),(a,b))==J,"J character")
                            branches+=1
            # Cancel labelled denominator factors before extracting coefficients.
            factors=Counter((i-1,j) for i,j in B)
            factors.update((i,j-1) for i,j in B)
            den=Counter((i-1,j-1) for i,j in A)
            den[0,0]+=1
            require(not den-factors,"cancellation")
            C=coeffs(factors-den,d+2)
            E=coeffs(A,d+2)
            H=[divideM((q+t-I)*E[k]+(q+t-qt)*(E[k-1] if k else O)-qt*C[k])
               for k in range(d+3)]
            require(H[0]==-I and H[1]==H[d-1]==O and H[d]==-T and
                    not any(H[d+1:]),"endpoints")
            if d>=4:
                require(H[2]==D,"H2")
            if d<=6:
                for a in range(1,d-1):
                    for b in range(a+1):
                        if a+b<2:
                            continue
                        alpha=(a+b-1,1)
                        delta=(2,)*b+(1,)*(a-b)
                        f=H[a]*E[b]-(H[b-1] if b else O)*E[a+1]
                        require(g(alpha,delta)==f==g(delta,alpha),"two columns")
                        if b<=2:
                            require(all(c>0 for c in f.values()),"small b")
                        columns+=1
    print("shapes hooks degenerate one-row two-column J",shapes,hooks,degenerate,single,columns,branches)
    require((shapes,hooks,degenerate,single,columns,branches)==(507,99,22,435,222,483),"totals")

if __name__=="__main__":
    try:
        nodes=list(ast.walk(ast.parse(Path(__file__).read_text(encoding="utf8"))))
        div=sum(isinstance(v,ast.Div) for v in nodes)
        floats=sum((isinstance(v,ast.Constant) and isinstance(v.value,(float,complex)))
                   or (isinstance(v,ast.Call) and isinstance(v.func,ast.Name)
                       and v.func.id in {"float","complex"}) for v in nodes)
        print("FloatOps=%d AstDiv=%d"%(floats,div))
        require(not (div or floats),"arithmetic")
        require(sys.argv[1:] in ([],["--force-fail"]),"arguments")
        injection()
        mac()
        sweep(int(bool(sys.argv[1:])))
    except ValueError as err:
        print("BAD=1",err)
        sys.exit(1)
    print("BAD=0")
