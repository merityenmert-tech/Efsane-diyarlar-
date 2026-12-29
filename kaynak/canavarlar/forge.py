# Canavar yontma aracı: SDF ilkeleri -> yürüyen küpler -> sadeleştirme -> iskelet ağırlığı + renk bölgeleri + gölge
import numpy as np, bpy, bmesh
from skimage.measure import marching_cubes
MAIN,SEC,HORN,DARK,GLOW,MEM=range(6)
def V(*a): return np.array(a,float)
def _h(i,j,k,s): n=(i*374761393+j*668265263+k*2147483647+s*1274126177)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; return ((n^(n>>16))&0xffff)/65535.
def noise(P,f=1.,s=0):
    Q=P*f+1000.; I=np.floor(Q).astype(np.int64); F=Q-I; F=F*F*(3-2*F); r=0
    for dx in (0,1):
        for dy in (0,1):
            for dz in (0,1):
                w=(F[:,0] if dx else 1-F[:,0])*(F[:,1] if dy else 1-F[:,1])*(F[:,2] if dz else 1-F[:,2]); r=r+w*_h(I[:,0]+dx,I[:,1]+dy,I[:,2]+dz,s)
    return r
def fbm(P,f=1.,s=0,o=3): return sum(noise(P,f*2**i,s+i)*.5**i for i in range(o))/sum(.5**i for i in range(o))
class C:
    def __init__(s,name,res=.035,tris=3000,k=.08):
        s.name,s.res,s.tris,s.k=name,res,tris,k; s.bones=[]; s.bi={}; s.pr=[]; s.hard=[]; s.disp=None; s.paint=None; s.sig=.06; s.facet=0
    def bone(s,n,p,parent=None): s.bi[n]=len(s.bones); s.bones.append((n,V(*p),s.bi[parent] if parent else -1)); return s
    def bone2(s,n,p,parent):
        for x,q in ((1,'L'),(-1,'R')): s.bone(n+q,(p[0]*x,p[1],p[2]),(parent+q) if parent+q in s.bi else parent)
    def _add(s,**q): s.pr.append(q)
    def cap(s,b,a,c,ra,rb=None,z=MAIN,k=None,sq=(1,1,1),m=False,sub=False):
        s._add(t='c',b=b,a=V(*a),c=V(*c),ra=ra,rb=ra if rb is None else rb,z=z,k=s.k if k is None else k,sq=V(*sq),sub=sub)
        if m: s._add(t='c',b=s.mb(b),a=V(-a[0],a[1],a[2]),c=V(-c[0],c[1],c[2]),ra=ra,rb=ra if rb is None else rb,z=z,k=s.k if k is None else k,sq=V(*sq),sub=sub)
    def ell(s,b,c,r,z=MAIN,k=None,rx=0,m=False,sub=False,rz=0):
        def one(b,c,rz):
            cx,sx=np.cos(rx),np.sin(rx); cz,sz=np.cos(rz),np.sin(rz); R=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
            s._add(t='e',b=b,c=V(*c),r=V(*r),R=R,z=z,k=s.k if k is None else k,sub=sub)
        one(b,c,rz)
        if m: one(s.mb(b),(-c[0],c[1],c[2]),-rz)
    def rock(s,b,c,r,z=MAIN,k=.02,seed=0,m=False,cut=.8,n=11):
        def one(b,c,sg):
            g=np.random.default_rng(seed); D=g.normal(size=(n,3)); D/=np.linalg.norm(D,axis=1)[:,None]; D=np.vstack([D,np.eye(3),-np.eye(3)]); D[:,0]*=sg; h=cut+g.random(len(D))*.22; s._add(t='r',b=b,c=V(*c),r=V(*r),D=D,h=h,z=z,k=k,sub=False)
        one(b,c,1)
        if m: one(s.mb(b),(-c[0],c[1],c[2]),-1)
    def mb(s,b): return b[:-1]+'R' if b.endswith('L') else b
    # sert parça: boynuz, diş, pençe, diken (kıvrımlı koni)
    def horn(s,b,pts,rs,z=HORN,n=7,m=False,flat=1.,ref=None):
        s.hard.append(('h',b,np.array(pts,float),np.array(rs,float),z,n,flat,ref))
        if m: q=np.array(pts,float); q[:,0]*=-1; s.hard.append(('h',s.mb(b),q,np.array(rs,float),z,n,flat,ref))
    def ball(s,b,c,r,z=GLOW,m=False,n=8):
        r=V(r,r,r) if np.isscalar(r) else V(*r); s.hard.append(('b',b,V(*c),r,z,n))
        if m: s.hard.append(('b',s.mb(b),V(-c[0],c[1],c[2]),r,z,n))
    # zar: parmak uçları arasında gerilen yüzey. rows: her biri (kemik,nokta) listesi
    def sheet(s,rows,z=MEM,m=False,sag=0.):
        s.hard.append(('s',rows,z,sag))
        if m: s.hard.append(('s',[[(s.mb(b),(-p[0],p[1],p[2])) for b,p in r] for r in rows],z,sag))
    def d1(s,q,P):
        if q['t']=='c':
            sq=q['sq']; A,B=q['a'],q['c']; ab=B-A; t=np.clip(((P-A)@ab)/max(ab@ab,1e-9),0,1); D=(P-(A+t[:,None]*ab))/sq; return (np.linalg.norm(D,axis=1)-(q['ra']+(q['rb']-q['ra'])*t))*sq.min()
        if q['t']=='e':
            L=(P-q['c'])@q['R']; k0=np.linalg.norm(L/q['r'],axis=1); k1=np.linalg.norm(L/q['r']**2,axis=1); return np.where(k0<1e-6,-q['r'].min(),k0*(k0-1)/np.maximum(k1,1e-9))
        L=(P-q['c'])/q['r']; return ((L@q['D'].T)-q['h']).max(1)*q['r'].min()
    def sdf(s,P,each=False):
        d=None; E=[]
        for q in s.pr:
            e=s.d1(q,P); E.append(e); k=q['k']
            if d is None: d=e; continue
            if q['sub']: h=np.clip(.5-.5*(d+e)/k,0,1); d=d*(1-h)-e*h+k*h*(1-h)
            else: h=np.clip(.5+.5*(d-e)/k,0,1); d=d*(1-h)+e*h-k*h*(1-h)
        if s.disp is not None: d=d+s.disp(P)
        return (d,np.array(E)) if each else d
    def build(s):
        lo=np.min([np.minimum(q['a'],q['c'])-max(q['ra'],q['rb'])*q['sq'].max() if q['t']=='c' else q['c']-q['r'].max() for q in s.pr if not q['sub']],0)-.12; hi=np.max([np.maximum(q['a'],q['c'])+max(q['ra'],q['rb'])*q['sq'].max() if q['t']=='c' else q['c']+q['r'].max() for q in s.pr if not q['sub']],0)+.12
        n=np.ceil((hi-lo)/s.res).astype(int)+1; ax=[lo[i]+np.arange(n[i])*s.res for i in range(3)]; G=np.empty(n)
        yz=np.stack(np.meshgrid(ax[1],ax[2],indexing='ij'),-1).reshape(-1,2)
        for i,x in enumerate(ax[0]): G[i]=s.sdf(np.column_stack([np.full(len(yz),x),yz])).reshape(n[1],n[2])
        v,f,_,_=marching_cubes(G,0.); v=v*s.res+lo
        me=bpy.data.meshes.new('m'); me.from_pydata(v.tolist(),[],f.tolist()); ob=bpy.data.objects.new('o',me); bpy.context.collection.objects.link(ob)
        bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
        # kopuk küçük parçaları at
        bm.to_mesh(me); bm.free()
        md=ob.modifiers.new('d','DECIMATE'); md.ratio=min(1,s.tris/len(f)); md.use_symmetry=False
        ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); ev.calc_loop_triangles()
        v=np.array([x.co for x in ev.vertices]); f=np.array([t.vertices for t in ev.loop_triangles]); bpy.data.objects.remove(ob)
        e=s.res*.8; g=np.stack([s.sdf(v+V(*(e*np.eye(3)[i])))-s.sdf(v-V(*(e*np.eye(3)[i]))) for i in range(3)],1); N=g/np.maximum(np.linalg.norm(g,axis=1),1e-9)[:,None]
        fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
        if (fn*N[f[:,0]]).sum()<0: f=f[:,::-1]; fn=-fn
        if s.facet: # kaya: yüz normali, köşeler ayrılır
            v=v[f].reshape(-1,3); N0=N[f].reshape(-1,3); fn/=np.maximum(np.linalg.norm(fn,axis=1),1e-12)[:,None]; N=np.repeat(fn,3,0)*s.facet+N0*(1-s.facet); N/=np.linalg.norm(N,axis=1)[:,None]; f=np.arange(len(v)).reshape(-1,3)
        _,E=s.sdf(v,True); pos=[i for i,q in enumerate(s.pr) if not q['sub']]; E=E[pos]; pr=[s.pr[i] for i in pos]
        W=np.zeros((len(v),len(s.bones))); m=E.min(0)
        for q,e in zip(pr,E): W[:,s.bi[q['b']]]=np.maximum(W[:,s.bi[q['b']]],np.exp(-(e-m)/s.sig))
        W=W**1.5; Z=np.zeros((len(v),6))
        for q,e in zip(pr,E): Z[:,q['z']]=np.maximum(Z[:,q['z']],np.exp(-(e-m)/.012))
        Z/=Z.sum(1)[:,None]
        ao=np.zeros(len(v))
        for i,h in enumerate((.05,.11,.2,.34)): ao+=np.clip(h-s.sdf(v+N*h),0,h)/h*(.42-.06*i)
        ao=np.clip(1-ao*.85,.18,1)
        T=np.ones(len(v))
        if s.paint: s.paint(v,N,Z,T)
        out=[(v,N,Z,W,ao*T,f)]
        for h in s.hard: out.append(s._hard(h))
        V_=np.vstack([o[0] for o in out]); N_=np.vstack([o[1] for o in out]); Z_=np.vstack([o[2] for o in out]); W_=np.vstack([o[3] for o in out]); A_=np.concatenate([o[4] for o in out]); k=0; F=[]
        for o in out: F.append(o[5]+k); k+=len(o[0])
        F=np.vstack(F); W_=np.pad(W_,((0,0),(0,max(0,4-W_.shape[1])))); idx=np.argsort(-W_,1)[:,:4]; w=np.take_along_axis(W_,idx,1); w[w<.04*w[:,:1]]=0; w/=w.sum(1)[:,None]; wi=np.floor(w*255).astype(int); wi[:,0]+=255-wi.sum(1)
        print(f'{s.name:10s} kose {len(V_):5d} ucgen {len(F):5d} kemik {len(s.bones):2d} boy {V_[:,1].max():.2f}')
        return dict(name=s.name,v=V_,n=N_,z=Z_,j=idx,w=wi,a=A_,f=F,bones=s.bones)
    def _hard(s,h):
        nb=len(s.bones)
        if h[0]=='h':
            _,b,P,R,z,n,flat,ref=h; v=[];N=[];f=[]; m=len(P)
            for i in range(m):
                t=P[min(i+1,m-1)]-P[max(i-1,0)]; t/=np.linalg.norm(t); u=np.cross(t,V(*ref) if ref is not None else V(0,1,0) if abs(t[1])<.9 else V(1,0,0)); u/=np.linalg.norm(u); w=np.cross(t,u)
                for j in range(n): a=2*np.pi*j/n; d=u*np.cos(a)+w*np.sin(a)*flat; v.append(P[i]+d*max(R[i],1e-3)); nn=u*np.cos(a)*flat+w*np.sin(a); N.append(nn/np.linalg.norm(nn))
            for i in range(m-1):
                for j in range(n): a,b2,c,d=i*n+j,i*n+(j+1)%n,(i+1)*n+j,(i+1)*n+(j+1)%n; f+=[[a,c,b2],[b2,c,d]]
            v=np.array(v);N=np.array(N);f=np.array(f); fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
            if (fn*N[f[:,0]]).sum()<0: f=f[:,::-1]
            sh=np.repeat(np.linspace(.55,1.1,m),n) if z==HORN else np.repeat(np.linspace(.8,1.08,m),n)
        elif h[0]=='b':
            _,b,c,r,z,n=h; v=[];f=[]; m=n//2+2
            for i in range(m):
                for j in range(n): t=np.pi*i/(m-1); a=2*np.pi*j/n; v.append([np.sin(t)*np.cos(a),np.cos(t),np.sin(t)*np.sin(a)])
            for i in range(m-1):
                for j in range(n): a,b2,cc,d=i*n+j,i*n+(j+1)%n,(i+1)*n+j,(i+1)*n+(j+1)%n; f+=[[a,b2,cc],[b2,d,cc]]
            N=np.array(v); v=N*r+c; f=np.array(f); sh=np.ones(len(v))
        else:
            _,rows,z,sag=h; m=len(rows); n=len(rows[0]); v=np.array([[p for _,p in r] for r in rows],float).reshape(-1,3); f=[]
            for i in range(m-1):
                for j in range(n-1): a=i*n+j; f+=[[a,a+1,a+n],[a+1,a+n+1,a+n]]
            f=np.array(f); N=np.zeros_like(v); fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
            for i in range(3): np.add.at(N,f[:,i],fn)
            N/=np.maximum(np.linalg.norm(N,axis=1),1e-9)[:,None]
            if N[:,1].sum()<0: N=-N; f=f[:,::-1]
            W=np.zeros((len(v),nb)); k=0
            for r in rows:
                for b,_ in r:
                    if isinstance(b,str): W[k,s.bi[b]]=1
                    else:
                        for bb,ww in b: W[k,s.bi[bb]]+=ww
                    k+=1
            Z=np.zeros((len(v),6)); Z[:,z]=1; sh=np.tile(np.linspace(1.05,.7,n),m); return v,N,Z,W,sh,f
        W=np.zeros((len(v),nb)); W[:,s.bi[b]]=1; Z=np.zeros((len(v),6)); Z[:,z]=1
        return v,N,Z,W,sh,f
def pack(L,path):
    import json; idx=[]; B=bytearray()
    def put(a):
        while len(B)%4: B.append(0)
        o=len(B); B.extend(a.tobytes()); return o
    for m in L:
        lo,hi=m['v'].min(0),m['v'].max(0); sz=np.maximum(hi-lo,1e-6); n=len(m['v']); e=dict(n=n,i=len(m['f'])*3,lo=lo.round(5).tolist(),sz=sz.round(6).tolist())
        q=np.zeros((n,4),np.uint16); q[:,:3]=np.round((m['v']-lo)/sz*65535); e['p']=put(q)
        q=np.zeros((n,4),np.int8); q[:,:3]=np.round(m['n']*127); e['nr']=put(q)
        z=np.round(np.clip(m['z'],0,1)*255).astype(np.uint8); e['z']=put(z); e['a']=put(np.round(np.clip(m['a'],0,1.4)/1.4*255).astype(np.uint8)); e['j']=put(m['j'].astype(np.uint8)); e['w']=put(m['w'].astype(np.uint8)); e['x']=put(m['f'].astype(np.uint16))
        e['b']=[[b,(p-(m['bones'][par][1] if par>=0 else 0)).round(4).tolist(),par] for b,p,par in m['bones']]; idx.append([m['name'],e])
    J=json.dumps(dict(idx),separators=(',',':')).encode(); J+=b' '*((-len(J))%4); open(path,'wb').write(len(J).to_bytes(4,'little')+J+bytes(B)); print(path,(len(J)+len(B)+4)//1024,'KB')
