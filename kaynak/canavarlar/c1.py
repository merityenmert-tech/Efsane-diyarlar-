from forge import *
def quadleg(c,x,zf,zb,yf,yb,rf,rb,foot,zone=DARK,hoof=False,out=0.0,shin=1.):
    # ön
    c.bone2('fu',(x,yf,zf),'chest'); c.bone2('fl',(x+out*.5,yf*.52,zf-.02),'fu'); c.bone2('ff',(x+out,yf*.13,zf+.03),'fl')
    c.cap('fuL',(x*.92,yf,zf),(x+out*.5,yf*.55,zf-.03),rf,rf*.62,m=True,k=.09); c.cap('flL',(x+out*.5,yf*.55,zf-.03),(x+out,yf*.13,zf+.02),rf*.58,rf*.4*shin,m=True,k=.04)
    # arka
    c.bone2('bu',(x,yb,zb),'hips'); c.bone2('bl',(x+out*.5,yb*.56,zb+.1),'bu'); c.bone2('bf',(x+out,yb*.28,zb-.12),'bl')
    c.cap('buL',(x*.85,yb,zb),(x+out*.5,yb*.58,zb+.09),rb,rb*.55,m=True,k=.09); c.cap('blL',(x+out*.5,yb*.56,zb+.09),(x+out,yb*.29,zb-.12),rb*.5,rb*.33*shin,m=True,k=.04); c.cap('bfL',(x+out,yb*.29,zb-.12),(x+out,yb*.1,zb-.06),rb*.33*shin,rb*.3*shin,m=True,k=.03)
    for b,z in (('ff',zf+.06),('bf',zb-.02)):
        if hoof: c.cap(b+'L',(x+out,foot*1.5,z-.02),(x+out,foot*.55,z+.01),foot*.8,foot,DARK,m=True,k=.02)
        else: c.ell(b+'L',(x+out,foot*.75,z),(foot*1.05,foot*.8,foot*1.4),zone,m=True,k=.04)
def tufts(c,b,pts,L,r,z=MAIN,flat=.5,m=False):
    for p,d in pts: p=V(*p); d=V(*d); d/=np.linalg.norm(d); c.horn(b,[p-d*r*.8,p+d*L*.45,p+d*L+V(0,-.12*L,0)],[r,r*.62,.002],z,5,m=m,flat=flat)
def wolf():
    c=C('wolf',.03,3300,.09)
    c.bone('body',(0,.92,-.05)); c.bone('hips',(0,.95,-.36),'body'); c.bone('chest',(0,.95,.2),'body'); c.bone('neck',(0,1.08,.46),'chest'); c.bone('head',(0,1.36,.72),'neck'); c.bone('jaw',(0,1.27,.8),'head')
    c.ell('chest',(0,.95,.26),(.25,.31,.36)); c.cap('body',(0,.98,.1),(0,1.0,-.35),.22,.18); c.ell('hips',(0,.98,-.4),(.2,.22,.26)); c.ell('body',(0,.84,-.02),(.16,.16,.34),SEC,k=.1)
    c.cap('neck',(0,1.08,.36),(0,1.32,.68),.21,.16); c.ell('neck',(0,1.0,.5),(.17,.22,.16),SEC,k=.1)
    c.ell('head',(0,1.4,.78),(.19,.17,.21)); c.cap('head',(0,1.37,.92),(0,1.335,1.17),.105,.068,k=.07); c.ell('head',(.12,1.33,.8),(.1,.11,.13),SEC,m=True,k=.06); c.cap('head',(0,1.31,.95),(0,1.29,1.15),.07,.045,SEC,k=.03)
    c.ell('head',(.085,1.475,.92),(.06,.03,.07),m=True,k=.04,rx=.3)
    c.cap('jaw',(0,1.245,.86),(0,1.225,1.12),.062,.036,SEC,k=.015)
    c.ball('head',(0,1.375,1.225),(.045,.035,.035),DARK); c.ball('head',(.093,1.435,.945),(.03,.026,.026),GLOW,m=True); c.ball('head',(.098,1.435,.967),(.012,.018,.012),DARK,m=True)
    c.horn('head',[(.11,1.5,.76),(.15,1.63,.755),(.17,1.8,.74)],[.095,.07,.004],MAIN,6,m=True,flat=.5); c.horn('head',[(.115,1.52,.795),(.15,1.63,.785),(.165,1.73,.765)],[.05,.04,.003],DARK,5,m=True,flat=.3)
    for x,z in ((.045,1.13),(.055,1.05)): c.horn('head',[(x,1.29,z),(x,1.215,z+.005)],[.017,.001],HORN,5,m=True)
    c.horn('jaw',[(.035,1.245,1.1),(.037,1.31,1.105)],[.014,.001],HORN,5,m=True)
    quadleg(c,.17,.3,-.42,.88,.9,.135,.175,.075,MAIN)
    for z in (.36,-.36):
        b='ffL' if z>0 else 'bfL'
        for dx in (-.045,0,.045): c.horn(b,[(.17+dx,.05,.43 if z>0 else -.37),(.17+dx,.015,.5 if z>0 else -.3)],[.024,.002],DARK,5,m=True)
    P=(0,1.05,-.6); pts=[(0,1.05,-.58),(0,.98,-.8),(0,.84,-1.0),(0,.72,-1.2)]
    for i in range(3): c.bone(f'tail{i+1}',pts[i],'hips' if i==0 else f'tail{i}')
    c.cap('tail1',pts[0],pts[1],.08,.12,k=.05); c.cap('tail2',pts[1],pts[2],.12,.12,k=.05); c.cap('tail3',pts[2],pts[3],.115,.03,SEC,k=.05)
    r=np.random.default_rng(4)
    for i in range(9): # yele
        a=-1.9+i*3.8/8; tufts(c,'neck',[((np.sin(a)*.18,1.16+np.cos(a)*.16,.47),(np.sin(a)*.9,np.cos(a)*.8,-.75))],.26,.13)
        tufts(c,'chest',[((np.sin(a)*.21,1.02+np.cos(a)*.22,.24),(np.sin(a)*.6,np.cos(a)*.55,-1))],.26,.14)
    for i in range(5): tufts(c,'body' if i<3 else 'hips',[((0,1.17-.01*i,.08-i*.14),(0,.55,-1))],.2,.11)
    for i in range(6): a=i*1.05; tufts(c,'tail2',[((np.sin(a)*.08,.92+np.cos(a)*.08,-.88),(np.sin(a)*.5,np.cos(a)*.5-.4,-1))],.24,.1)
    tufts(c,'hips',[((.17,.85,-.56),(.3,-.3,-1)),((.16,.72,-.5),(.2,-.4,-1))],.17,.1,m=True)
    def paint(v,N,Z,T):
        n=fbm(v*[1,1,.45],9,1); T*=.82+.36*n; up=np.clip(N[:,1],0,1); T*=1-.28*up*(v[:,1]>.95); T*=np.where(v[:,1]<.5,.9,1)
    c.paint=paint; return c.build()
def dragon():
    c=C('dragon',.04,5600,.1)
    c.bone('body',(0,1.0,-.1)); c.bone('hips',(0,1.0,-.5),'body'); c.bone('chest',(0,1.05,.2),'body')
    nk=[(0,1.25,.5),(0,1.6,.68),(0,1.92,.74),(0,2.12,.86)]
    c.bone('neck1',nk[0],'chest'); c.bone('neck2',nk[1],'neck1'); c.bone('neck3',nk[2],'neck2'); c.bone('head',nk[3],'neck3'); c.bone('jaw',(0,2.04,.98),'head')
    c.ell('chest',(0,1.05,.22),(.36,.42,.46)); c.cap('body',(0,1.03,.1),(0,1.02,-.5),.36,.27); c.ell('hips',(0,1.02,-.5),(.29,.3,.34)); c.ell('body',(0,.84,-.05),(.24,.22,.55),SEC,k=.12); c.ell('chest',(0,.98,.44),(.24,.34,.24),SEC,k=.1)
    c.cap('neck1',(0,1.15,.38),nk[1],.27,.17); c.cap('neck2',nk[1],nk[2],.17,.145); c.cap('neck3',nk[2],nk[3],.145,.13)
    c.cap('neck1',(0,1.2,.58),(0,1.57,.8),.15,.095,SEC,k=.07); c.cap('neck2',(0,1.57,.8),(0,1.88,.85),.095,.08,SEC,k=.06)
    c.ell('head',(0,2.16,.92),(.17,.15,.22),k=.07); c.cap('head',(0,2.13,1.05),(0,2.07,1.44),.115,.082,k=.07); c.ell('head',(0,2.12,1.43),(.085,.06,.08),k=.05); c.ell('head',(.1,2.25,1.02),(.06,.045,.13),m=True,k=.05,rx=.25); c.ell('head',(.13,2.08,.92),(.08,.1,.14),m=True,k=.06)
    c.cap('jaw',(0,2.0,.98),(0,1.95,1.36),.085,.055,SEC,k=.015); c.cap('jaw',(0,2.005,1.02),(0,1.985,1.32),.05,.03,DARK,k=.01)
    c.ball('head',(.118,2.19,1.12),(.03,.03,.042),GLOW,m=True); c.ball('head',(.138,2.19,1.128),(.008,.026,.012),DARK,m=True); c.ball('head',(.045,2.15,1.5),(.02,.014,.02),DARK,m=True)
    c.horn('head',[(.09,2.26,.86),(.16,2.42,.66),(.2,2.5,.42),(.18,2.62,.22)],[.062,.05,.034,.002],HORN,8,m=True); c.horn('head',[(.16,2.12,.8),(.27,2.14,.64),(.32,2.2,.46)],[.045,.03,.002],HORN,7,m=True); c.horn('head',[(.14,2.02,.86),(.22,1.96,.72),(.25,1.95,.6)],[.035,.022,.002],HORN,6,m=True); c.horn('head',[(0,2.15,1.42),(0,2.25,1.42),(0,2.32,1.37)],[.04,.025,.002],HORN,6)
    for i,z in enumerate((1.45,1.36,1.27,1.18)): c.horn('head',[(.062+.012*i,2.055+.01*i,z),(.066+.012*i,1.965+.012*i,z)],[.018 if i else .024,.001],HORN,5,m=True)
    for i,z in enumerate((1.33,1.24,1.15)): c.horn('jaw',[(.045+.01*i,1.975+.008*i,z),(.05+.01*i,2.05,z)],[.015,.001],HORN,5,m=True)
    quadleg(c,.3,.3,-.52,.98,.98,.19,.25,.1,MAIN,out=.05)
    for b,z in (('ffL',.46),('bfL',-.4)):
        for dx in (-.07,0,.07): c.cap(b,(.35+dx*.6,.07,z-.1),(.35+dx*1.1,.045,z),.04,.032,m=True,k=.03); c.horn(b,[(.35+dx*1.1,.06,z),(.35+dx*1.25,.055,z+.07),(.35+dx*1.3,.005,z+.12)],[.03,.022,.001],HORN,6,m=True)
    tl=[(0,1.05,-.78),(0,.92,-1.15),(0,.72,-1.5),(0,.55,-1.88),(0,.5,-2.3),(0,.62,-2.65)]; rr=[.25,.19,.145,.1,.06,.03]
    for i in range(5): c.bone(f'tail{i+1}',tl[i],'hips' if i==0 else f'tail{i}'); c.cap(f'tail{i+1}',tl[i],tl[i+1],rr[i],rr[i+1],k=.06); c.cap(f'tail{i+1}',V(*tl[i])-V(0,rr[i]*.45,0),V(*tl[i+1])-V(0,rr[i+1]*.45,0),rr[i]*.72,rr[i+1]*.72,SEC,k=.04)
    c.horn('tail5',[(0,.6,-2.55),(0,.66,-2.75),(0,.8,-3.0)],[.1,.13,.004],HORN,6,flat=.25)
    # sırt dikenleri
    sp=[('head',(0,2.29,.82),.13),('neck3',(0,2.09,.68),.15),('neck2',(0,1.87,.6),.17),('neck2',(0,1.68,.53),.18),('neck1',(0,1.52,.44),.2),('chest',(0,1.42,.26),.22),('chest',(0,1.42,.06),.22),('body',(0,1.37,-.15),.21),('hips',(0,1.31,-.36),.2),('hips',(0,1.28,-.58),.19),('tail1',(0,1.2,-.83),.17),('tail1',(0,1.08,-1.03),.16),('tail2',(0,.99,-1.24),.14),('tail3',(0,.83,-1.5),.12),('tail3',(0,.72,-1.7),.11),('tail4',(0,.62,-1.95),.09)]
    for b,p,h in sp: p=V(*p); c.horn(b,[p-V(0,.06,-.03),p+V(0,h*.5,-h*.25),p+V(0,h,-h*.75)],[h*.46,h*.3,.002],HORN,6,flat=.35)
    # kanatlar
    S0,E0,W0=V(.24,1.36,.12),V(.95,1.95,-.05),V(1.6,2.25,.12)
    c.bone2('w1',S0,'chest'); c.bone2('w2',E0,'w1'); c.bone2('w3',W0,'w2')
    c.cap('w1L',S0,E0,.12,.065,m=True,k=.09); c.cap('w2L',E0,W0,.062,.045,m=True,k=.03)
    tips=[V(2.75,2.1,-.15),V(2.45,1.75,-.85),V(1.85,1.5,-1.25)]
    for t in tips: mid=(W0+t)/2+V(0,.12,0); c.horn('w3L',[W0,mid,t],[.042,.03,.006],MAIN,6,m=True)
    c.horn('w3L',[W0,W0+V(.05,.12,.08),W0+V(.04,.18,.2)],[.04,.028,.002],HORN,6,m=True)
    def finger(a,b,b1,b2,up=.12,n=8): return [((b1 if i<1 else b2),a+(b-a)*i/n+V(0,up*np.sin(np.pi*i/n),0)) for i in range(n+1)]
    f=[finger(W0,t,'w3L','w3L') for t in tips]; body=V(.22,1.2,-.62); f4=[('w2L' if i==0 else [('w2L',max(0,1-i/3)),('w1L',min(1,i/3)*.7),('chest',min(1,i/3)*.3)],E0+(V(.98,1.28,-1.05)-E0)*i/8) for i in range(9)]; f5=[('chest',S0+(body-S0)*i/8+V(0,-.03,0)) for i in range(9)]
    def fill(A,B,k=5,sag=.1,sc=.28):
        R=[]
        for j in range(k+1):
            u=j/k; r=[]
            for i in range(len(A)):
                pa,pb=A[i],B[i]; q=pa[1]*(1-u)+pb[1]*u; e=np.sin(np.pi*u); s=i/(len(A)-1); q=q-V(0,sag*e*s,0); c0=(A[0][1]*(1-u)+B[0][1]*u); q=q+(c0-q)*sc*e*s**2
                wa=pa[0] if isinstance(pa[0],list) else [(pa[0],1)]; wb=pb[0] if isinstance(pb[0],list) else [(pb[0],1)]; r.append(([(b,w*(1-u)) for b,w in wa]+[(b,w*u) for b,w in wb],q))
            R.append(r)
        return R
    def sym(rows): return [[([(x[:-1]+'R' if x.endswith('L') else x,w) for x,w in b],V(-p[0],p[1],p[2])) for b,p in r] for r in rows]
    for A,B in ((f[0],f[1]),(f[1],f[2]),(f[2],f4),(f4,f5)): R=fill(A,B); c.sheet(R); c.sheet(sym(R))
    def paint(v,N,Z,T):
        n=fbm(v,6,2); T*=.8+.4*n; b=Z[:,SEC]>.5; band=.5+.5*np.sin((v[:,2]*.6+v[:,1])*38); T[b]*=(.82+.26*band[b]); T*=1-.2*np.clip(N[:,1],0,1)*(Z[:,MAIN]>.5)
        sc=noise(v,16,5); m=(Z[:,MAIN]>.6); T[m]*=.86+.28*(sc[m]>.5)
    c.paint=paint; return c.build()
def golem():
    c=C('golem',.032,4200,.02); c.sig=.02
    c.bone('hips',(0,.95,0)); c.bone('chest',(0,1.12,0),'hips'); c.bone('head',(0,1.95,.16),'chest')
    c.rock('hips',(0,.92,0),(.36,.24,.28),seed=2); c.rock('chest',(0,1.2,0),(.34,.24,.27),seed=8)
    c.rock('chest',(0,1.62,-.02),(.72,.46,.46),seed=3,n=16); c.rock('chest',(.34,1.72,.18),(.33,.26,.26),seed=5,m=True); c.rock('chest',(0,1.86,-.28),(.42,.3,.28),seed=9)
    c.rock('head',(0,2.02,.3),(.25,.23,.25),seed=11); c.rock('head',(0,2.14,.42),(.23,.07,.14),seed=4); c.rock('head',(0,1.86,.42),(.18,.1,.16),seed=6)
    c.ball('head',(.095,2.035,.535),(.05,.034,.03),m=True)
    c.bone2('ua',(.78,1.78,0),'chest'); c.bone2('fa',(.92,1.2,.02),'ua')
    c.rock('uaL',(.82,1.84,0),(.34,.32,.34),seed=13,m=True,n=14); c.rock('uaL',(.9,1.42,0),(.19,.26,.2),seed=14,m=True); c.rock('faL',(.95,1.0,.06),(.27,.34,.28),seed=15,m=True,n=14); c.rock('faL',(.95,.62,.12),(.25,.2,.26),seed=16,m=True)
    for i,dx in enumerate((-.13,.02,.16)): c.rock('faL',(.94+dx,.42,.2),(.085,.13,.1),seed=20+i,m=True)
    c.rock('faL',(.74,.56,.24),(.08,.13,.09),seed=25,m=True)
    c.bone2('th',(.3,.88,0),'hips'); c.bone2('sh',(.34,.5,.02),'th'); c.bone2('ft',(.35,.14,.02),'sh')
    c.rock('thL',(.32,.72,0),(.23,.27,.24),seed=30,m=True); c.rock('shL',(.35,.34,.02),(.25,.27,.26),seed=31,m=True); c.rock('ftL',(.36,.1,.1),(.27,.13,.35),seed=32,m=True)
    for p,r,b in (((.5,2.12,-.16),.2,'chest'),((-.42,2.14,-.2),.24,'chest'),((.1,2.2,-.32),.26,'chest'),((-.12,2.05,-.42),.2,'chest')):
        p=V(*p); d=V(p[0]*.6,.8,-.55); d/=np.linalg.norm(d); c.horn(b,[p-d*.18,p+d*r*.7,p+d*r*1.8],[r*.42,r*.34,.004],GLOW if 0 else SEC,5)
    c.horn('uaL',[(.88,2.05,-.05),(.98,2.25,-.08),(1.03,2.42,-.12)],[.12,.09,.004],SEC,5,m=True); c.horn('uaL',[(1.02,1.95,.05),(1.18,2.08,.05),(1.27,2.2,.04)],[.09,.06,.004],SEC,5,m=True)
    for b,p,q in (('chest',(0,1.36,.02),(.3,.12,.24)),('chest',(0,1.86,.12),(.2,.1,.2)),('hips',(0,1.03,0),(.27,.08,.21))): c.ell(b,p,q,GLOW,k=.005)
    c.ell('uaL',(.93,1.23,.02),(.15,.1,.15),GLOW,k=.005,m=True); c.ell('uaL',(.58,1.78,0),(.14,.2,.18),GLOW,k=.005,m=True); c.ell('thL',(.34,.53,0),(.17,.07,.17),GLOW,k=.005,m=True); c.ell('chest',(0,1.62,.4),(.13,.15,.1),GLOW,k=.005)
    c.disp=lambda P:(fbm(P,5,3)-.5)*.05
    def paint(v,N,Z,T):
        n=fbm(v,3.5,2); T*=.72+.56*n; T*=1+.22*np.clip(N[:,1],-.6,1)
        mo=(N[:,1]>.55)&(fbm(v,2.2,9)>.5)&(Z[:,GLOW]<.5); Z[mo]*=.25; Z[mo,SEC]+=.75
    c.paint=paint; return c.build()
