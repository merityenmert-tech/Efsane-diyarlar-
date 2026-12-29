from c2 import *
def bat():
    c=C('bat',.026,3000,.06); Y=1.35; c.bone('body',(0,Y,0)); c.bone('head',(0,Y+.24,.16),'body'); c.bone('jaw',(0,Y+.2,.28),'head'); c.bone2('ft',(.1,Y-.28,-.05),'body')
    c.ell('body',(0,Y,0),(.25,.31,.24)); c.ell('body',(0,Y+.02,.12),(.18,.24,.15),SEC); c.ell('head',(0,Y+.33,.17),(.23,.2,.2)); c.ell('head',(0,Y+.29,.34),(.09,.07,.07),SEC,k=.04); c.cap('jaw',(0,Y+.2,.27),(0,Y+.19,.37),.065,.045,DARK,k=.012)
    c.horn('head',[(.12,Y+.45,.14),(.2,Y+.64,.12),(.24,Y+.86,.06)],[.11,.09,.004],MAIN,6,m=True,flat=.4); c.horn('head',[(.125,Y+.47,.17),(.2,Y+.63,.155),(.23,Y+.78,.1)],[.07,.055,.003],SEC,5,m=True,flat=.25)
    eyes(c,'head',(.1,Y+.38,.325),.034); c.horn('head',[(.04,Y+.24,.385),(.045,Y+.13,.4)],[.02,.001],HORN,5,m=True); c.ball('head',(0,Y+.315,.41),(.03,.025,.02),DARK)
    c.cap('ftL',(.1,Y-.24,0),(.11,Y-.4,.03),.05,.03,m=True,k=.03); [c.horn('ftL',[(.11+d,Y-.4,.04),(.11+d*1.5,Y-.47,.1)],[.02,.001],HORN,4,m=True) for d in (-.035,0,.035)]
    for i in range(9): a=-2.2+i*.55; fur(c,[((np.sin(a)*.2,Y+.17,.03+np.cos(a)*.17),(np.sin(a),-.3,np.cos(a)*.8))],.14,.09,'body')
    S0,E0,W0=V(.2,Y+.12,0),V(.62,Y+.42,-.05),V(1.12,Y+.5,.08); c.bone2('w1',S0,'body'); c.bone2('w2',E0,'w1'); c.bone2('w3',W0,'w2'); c.cap('w1L',S0,E0,.055,.035,m=True,k=.05); c.cap('w2L',E0,W0,.034,.028,m=True,k=.02); c.horn('w3L',[W0,W0+V(.02,.1,.05),W0+V(0,.17,.12)],[.03,.02,.002],HORN,5,m=True)
    n=7; tips=[V(1.78,Y+.22,-.02),V(1.5,Y-.08,-.42),V(1.0,Y-.22,-.6)]; f=lambda A,Bq,b,b0=None,up=.1: [((b0 if b0 and i==0 else b),A+(Bq-A)*i/n+V(0,up*np.sin(np.pi*i/n),0)) for i in range(n+1)]
    fs=[f(W0,t,'w3L') for t in tips]; [c.horn('w3L',[q[0][1],q[4][1],q[-1][1]],[.024,.016,.003],MAIN,5,m=True) for q in fs]; fs+=[f(E0,V(.55,Y-.22,-.5),'w2L',up=.02),f(S0,V(.17,Y-.2,-.2),'body',up=0)]
    wingfill(c,fs,.27,4,.05); c.paint=coat(11,.3,2,.1,(1,1,1)); return c.build()
def bird():
    c=C('bird',.026,3000,.06); Y=1.3; c.bone('body',(0,Y,0)); c.bone('head',(0,Y+.14,.3),'body'); c.bone('jaw',(0,Y+.21,.5),'head'); c.bone2('ft',(.1,Y-.2,-.06),'body'); c.bone('tail1',(0,Y,-.36),'body')
    c.cap('body',(0,Y,.16),(0,Y+.02,-.3),.23,.12); c.ell('body',(0,Y-.08,.1),(.17,.16,.24),SEC); c.cap('head',(0,Y+.08,.22),(0,Y+.25,.4),.15,.13); c.ell('head',(0,Y+.28,.42),(.15,.145,.15),SEC,k=.04)
    c.horn('head',[(0,Y+.3,.52),(0,Y+.29,.66),(0,Y+.21,.76),(0,Y+.13,.755)],[.075,.06,.035,.003],HORN,7); c.horn('jaw',[(0,Y+.225,.5),(0,Y+.2,.62),(0,Y+.19,.68)],[.045,.03,.002],HORN,6); eyes(c,'head',(.12,Y+.335,.5),.03); c.horn('head',[(.06,Y+.39,.54),(.14,Y+.4,.46),(.19,Y+.42,.38)],[.03,.03,.004],DARK,5,m=True,flat=.5)
    for i in range(3): fur(c,[((0,Y+.4-.03*i,.38-.08*i),(0,.6,-1))],.17,.06,'head',DARK)
    c.cap('ftL',(.1,Y-.18,-.04),(.12,Y-.38,0),.065,.035,m=True,k=.04); [c.horn('ftL',[(.12,Y-.38,.0),(.12+dx,Y-.42,dz),(.12+dx*1.3,Y-.5,dz*1.3)],[.028,.022,.002],HORN,5,m=True) for dx,dz in ((-.07,.09),(0,.12),(.07,.09),(0,-.1))]
    for i in range(5): a=(i-2)*.22; p=V(np.sin(a)*.08,Y+.03,-.36); q=V(np.sin(a)*.62,Y-.03,-.36-np.cos(a)*.6); c.horn('tail1',[p,(p+q)/2,p+(q-p)*.92,q],[.05,.085,.08,.01],DARK if i%2 else MAIN,5,flat=.12)
    S0,E0,W0=V(.17,Y+.1,.12),V(.62,Y+.26,.14),V(1.08,Y+.24,.16); c.bone2('w1',S0,'body'); c.bone2('w2',E0,'w1'); c.bone2('w3',W0,'w2'); c.cap('w1L',S0,E0,.085,.06,m=True,k=.06,sq=(1,.7,1.3)); c.cap('w2L',E0,W0,.06,.04,m=True,k=.03,sq=(1,.7,1.3))
    for i in range(12): # tüyler
        u=i/11; L=.55+.25*np.sin(u*2.4); b='w1L' if u<.34 else 'w2L' if u<.7 else 'w3L'; p=(S0+(E0-S0)*u/.5 if u<.5 else E0+(W0-E0)*(u-.5)/.5)+V(0,-.01-.004*i,-.02); d=V(.12+u**3*1.6,-.06,-1); d/=np.linalg.norm(d); q=p+d*L*(1+.15*u); c.horn(b,[p,p+d*L*.5,p+d*L*.9*(1+.15*u),q],[.05,.085,.075,.01],DARK if u>.62 else MAIN,5,m=True,flat=.1)
    for i in range(8): u=i/7; b='w1L' if u<.45 else 'w2L'; p=S0+(E0-S0)*u/.5 if u<.5 else E0+(W0-E0)*(u-.5)/.5; d=V(.1+u*.4,.02,-1); d/=np.linalg.norm(d); p=p+V(0,.045,.02); c.horn(b,[p,p+d*.17,p+d*.32],[.05,.075,.01],SEC,5,m=True,flat=.14)
    c.paint=coat(12,.3,2,.05,(1,1,1)); return c.build()
def wyvern():
    c=C('wyvern',.032,4200,.07); Y=1.35; c.bone('body',(0,Y,0)); c.bone('neck',(0,Y+.12,.34),'body'); c.bone('head',(0,Y+.42,.72),'neck'); c.bone('jaw',(0,Y+.36,.8),'head'); c.bone2('ft',(.16,Y-.16,-.18),'body')
    c.cap('body',(0,Y,.2),(0,Y,-.32),.27,.2); c.ell('body',(0,Y-.1,.1),(.18,.18,.34),SEC); c.cap('neck',(0,Y+.06,.3),(0,Y+.4,.66),.19,.115); c.cap('neck',(0,Y-.01,.4),(0,Y+.3,.72),.11,.07,SEC,k=.04)
    c.ell('head',(0,Y+.46,.76),(.14,.13,.18)); c.cap('head',(0,Y+.44,.86),(0,Y+.38,1.2),.095,.05,k=.05); c.cap('jaw',(0,Y+.33,.82),(0,Y+.3,1.14),.065,.035,SEC,k=.012); eyes(c,'head',(.105,Y+.51,.88),.03)
    [c.horn('head',[(.045+.012*i,Y+.36,1.16-.08*i),(.05+.012*i,Y+.29,1.165-.08*i)],[.015,.001],HORN,4,m=True) for i in range(4)]; c.horn('head',[(.08,Y+.55,.7),(.14,Y+.68,.5),(.16,Y+.74,.28)],[.055,.04,.002],HORN,7,m=True)
    c.cap('ftL',(.15,Y-.12,-.18),(.22,Y-.38,-.08),.12,.06,m=True,k=.05); c.cap('ftL',(.22,Y-.38,-.08),(.22,Y-.55,-.16),.055,.04,m=True,k=.03); [c.horn('ftL',[(.22,Y-.55,-.15),(.22+dx,Y-.6,dz-.15),(.22+dx*1.3,Y-.7,dz*1.35-.15)],[.036,.028,.002],HORN,5,m=True) for dx,dz in ((-.08,.1),(0,.14),(.08,.1),(0,-.1))]
    T=[(0,Y,-.42),(0,Y-.04,-.8),(0,Y-.04,-1.2),(0,Y+.05,-1.65)]; r=[.17,.11,.07,.025]
    for i in range(3): c.bone(f'tail{i+1}',T[i],'body' if i==0 else f'tail{i}'); c.cap(f'tail{i+1}',T[i],T[i+1],r[i],r[i+1],k=.05)
    c.horn('tail3',[(0,Y+.04,-1.55),(0,Y+.09,-1.76),(0,Y+.16,-2.0)],[.03,.14,.003],DARK,5,flat=.2)
    for b,p,h in (('neck',(0,Y+.5,.55),.13),('neck',(0,Y+.35,.36),.15),('body',(0,Y+.25,.15),.17),('body',(0,Y+.24,-.05),.16),('body',(0,Y+.21,-.25),.15),('tail1',(0,Y+.14,-.48),.13),('tail1',(0,Y+.09,-.7),.11),('tail2',(0,Y+.05,-.95),.09)): p=V(*p); c.horn(b,[p-V(0,.04,0),p+V(0,h*.5,-h*.3),p+V(0,h,-h*.9)],[h*.45,h*.3,.002],HORN,5,flat=.35)
    S0,E0,W0=V(.22,Y+.12,.08),V(.72,Y+.46,-.05),V(1.3,Y+.58,.1); c.bone2('w1',S0,'body'); c.bone2('w2',E0,'w1'); c.bone2('w3',W0,'w2'); c.cap('w1L',S0,E0,.085,.05,m=True,k=.07); c.cap('w2L',E0,W0,.048,.036,m=True,k=.02); c.horn('w3L',[W0,W0+V(.03,.12,.06),W0+V(0,.2,.15)],[.036,.025,.002],HORN,5,m=True)
    n=7; tips=[V(2.15,Y+.3,-.05),V(1.8,Y,-.6),V(1.2,Y-.15,-.85)]; f=lambda A,Bq,b,up=.1:[(b,A+(Bq-A)*i/n+V(0,up*np.sin(np.pi*i/n),0)) for i in range(n+1)]
    fs=[f(W0,t,'w3L') for t in tips]; [c.horn('w3L',[q[0][1],q[4][1],q[-1][1]],[.032,.022,.004],MAIN,5,m=True) for q in fs]; fs+=[f(E0,V(.65,Y-.12,-.72),'w2L',.02),f(S0,V(.16,Y-.02,-.42),'body',0)]; wingfill(c,fs,.26,4,.06)
    def paint(v,N,Z,T): T*=.8+.4*(noise(v,17,5)>.5); T*=1-.2*np.clip(N[:,1],0,1)*(Z[:,MAIN]>.5)
    c.paint=paint; return c.build()
def imp():
    c=C('imp',.026,3600,.055); Y=1.25; c.bone('body',(0,Y,0)); c.bone('head',(0,Y+.3,.06),'body'); c.bone('jaw',(0,Y+.33,.16),'head'); c.bone2('ft',(.1,Y-.18,0),'body')
    c.cap('body',(0,Y+.16,0),(0,Y-.12,0),.19,.17); c.ell('body',(0,Y-.02,.1),(.14,.17,.11),SEC); c.ell('head',(0,Y+.5,.1),(.27,.24,.24)); c.ell('head',(0,Y+.59,.27),(.22,.04,.07),k=.04); c.ell('head',(0,Y+.4,.28),(.17,.02,.07),DARK,k=.01); c.ell('jaw',(0,Y+.34,.22),(.16,.06,.12),k=.012)
    c.ball('head',(.1,Y+.51,.315),(.06,.048,.03),GLOW,m=True); [c.horn('jaw',[(x,Y+.37,.31),(x,Y+.45,.33)],[.018,.001],HORN,5,m=True) for x in (.05,.1)]; c.horn('head',[(.14,Y+.68,.08),(.25,Y+.83,.06),(.24,Y+1.0,.16)],[.065,.045,.002],HORN,7,m=True); c.horn('head',[(.24,Y+.5,.06),(.42,Y+.58,-.02),(.56,Y+.66,-.08)],[.09,.06,.003],MAIN,6,m=True,flat=.4)
    c.bone2('ua',(.2,Y+.18,0),'body'); c.cap('body',(.18,Y+.18,0),(.38,Y+.02,.14),.06,.045,m=True); c.cap('body',(.38,Y+.02,.14),(.4,Y+.02,.36),.045,.05,m=True); [c.horn('body',[(.4+d,Y+.02,.38),(.4+d*1.6,Y+.0,.5)],[.024,.002],DARK,5,m=True) for d in (-.04,0,.04)]
    c.cap('ftL',(.1,Y-.18,0),(.16,Y-.38,.12),.09,.06,m=True); c.cap('ftL',(.16,Y-.38,.12),(.16,Y-.58,0),.055,.04,m=True,k=.03); [c.horn('ftL',[(.16+d,Y-.58,.02),(.16+d*1.5,Y-.62,.12)],[.026,.002],DARK,5,m=True) for d in (-.04,0,.04)]
    T=[(0,Y-.16,-.14),(0,Y-.36,-.36),(0,Y-.3,-.66),(0,Y-.02,-.82)]
    for i in range(3): c.bone(f'tail{i+1}',T[i],'body' if i==0 else f'tail{i}'); c.cap(f'tail{i+1}',T[i],T[i+1],.045-.01*i,.035-.01*i,k=.02)
    c.horn('tail3',[(0,Y-.04,-.82),(0,Y+.07,-.86),(0,Y+.2,-.88)],[.02,.08,.002],DARK,5,flat=.3)
    S0,E0=V(.13,Y+.2,-.16),V(.55,Y+.62,-.26); c.bone2('w1',S0,'body'); c.bone2('w2',E0,'w1'); c.horn('w1L',[S0,(S0+E0)/2,E0],[.045,.036,.03],MAIN,5,m=True); n=6; f=lambda A,Bq,b,up=.07:[(b,A+(Bq-A)*i/n+V(0,up*np.sin(np.pi*i/n),0)) for i in range(n+1)]
    fs=[f(E0,t,'w2L') for t in (V(1.15,Y+.55,-.4),V(.98,Y+.15,-.5),V(.6,Y-.02,-.48))]; [c.horn('w2L',[q[0][1],q[3][1],q[-1][1]],[.024,.017,.003],MAIN,5,m=True) for q in fs]; fs.append([('w1L',E0+(V(.12,Y-.05,-.2)-E0)*i/n) for i in range(n+1)]); wingfill(c,fs,.24)
    c.paint=coat(9,.3,2,.1,(1,1,1)); return c.build()
def bee():
    c=C('bee',.026,3200,.04); Y=1.25; c.bone('body',(0,Y,0)); c.bone('head',(0,Y+.04,.3),'body'); c.bone('jaw',(0,Y-.06,.42),'head'); c.bone2('ft',(.12,Y-.16,.05),'body'); c.bone('tail1',(0,Y,-.2),'body'); c.bone('tail2',(0,Y-.08,-.5),'tail1')
    c.ell('body',(0,Y,.02),(.24,.24,.24),SEC); c.cap('tail1',(0,Y-.02,-.3),(0,Y-.1,-.55),.27,.24); c.cap('tail2',(0,Y-.12,-.6),(0,Y-.24,-.86),.2,.07); c.ell('head',(0,Y+.04,.34),(.2,.19,.16),DARK,k=.02)
    c.ell('head',(.13,Y+.07,.38),(.085,.12,.1),GLOW,m=True,k=.008); c.horn('jaw',[(.05,Y-.09,.44),(.085,Y-.15,.52),(.02,Y-.2,.56)],[.035,.028,.002],HORN,6,m=True); c.horn('head',[(.06,Y+.2,.4),(.12,Y+.38,.5),(.16,Y+.4,.68),(.17,Y+.38,.72)],[.02,.016,.016,.024],DARK,5,m=True); c.horn('tail2',[(0,Y-.23,-.84),(0,Y-.32,-1.0),(0,Y-.45,-1.1)],[.05,.03,.001],DARK,7)
    for i in range(11): a=i*.571; fur(c,[((np.sin(a)*.17,Y+np.cos(a)*.17,.17),(np.sin(a),np.cos(a),.35))],.13,.1,'body',SEC); fur(c,[((np.sin(a+.3)*.2,Y+np.cos(a+.3)*.2,-.02),(np.sin(a+.3),np.cos(a+.3),-.4))],.12,.1,'body',SEC)
    for z,L in ((.12,.3),(-.02,.34),(-.14,.42)): c.horn('ftL',[(.13,Y-.15,z),(.32,Y-.2,z+.02),(.36,Y-.2-L*.6,z-.05),(.33,Y-.2-L,z+.02)],[.035,.032,.026,.012],DARK,5,m=True)
    S0=V(.12,Y+.2,-.02); c.bone2('w1',S0,'body'); n=6
    for (tz,L,wd) in ((.1,1.15,.34),(-.45,.8,.26)):
        rows=[]
        for j in range(5):
            u=j/4-.5; r=[]
            for i in range(n+1): s=i/n; d=V(np.cos(tz),.25,np.sin(tz)); d/=np.linalg.norm(d); w=wd*np.sin(np.pi*min(1,s*.86+.06))**.7; r.append(('w1L',S0+d*L*s+V(0,0,-1)*u*w*1.6+V(0,.02*np.cos(u*3),0)))
            rows.append(r)
        c.sheet(rows,MEM,m=True)
    def paint(v,N,Z,T):
        s=Z[:,MAIN]>.5; k=np.sin((v[:,2]*1.0+(v[:,1]-Y)*.35)*27)>.0; q=s&k; Z[q]=0; Z[q,DARK]=1; T*=.85+.3*fbm(v,10,2)
    c.paint=paint; return c.build()
def bugleg(c,i,yb,x0,z0,ang,L1,L2,r,up=.3,z=MAIN,yk=None):
    d=V(np.cos(ang),0,np.sin(ang)); A=V(x0,yb,z0); K=A+d*L1+V(0,up,0); F=A+d*(L1+L2); F[1]=.0; M=(K+F)/2+d*.05+V(0,.06,0)
    c.bone2(f'l{i}',A,'body'); c.bone2(f'k{i}',K,f'l{i}'); c.cap(f'l{i}L',A,K,r*1.05,r*.8,z,m=True,k=.02); c.cap(f'k{i}L',K,M,r*.85,r*.6,z,m=True,k=.02); c.horn(f'k{i}L',[M-(M-K)*.1,(M+F)/2,F],[r*.62,r*.45,.004],DARK,6,m=True)
def spider():
    c=C('spider',.028,3600,.05); Y=.5; c.bone('body',(0,Y,0)); c.bone('tail1',(0,Y+.05,-.12),'body')
    c.ell('body',(0,Y,.18),(.27,.19,.29)); c.ell('body',(0,Y+.04,.42),(.18,.14,.13)); c.ell('tail1',(0,Y+.2,-.52),(.41,.36,.47),k=.03); c.cap('body',(0,Y+.02,-.02),(0,Y+.06,-.16),.1,.09,k=.04)
    for x,y,z,r in ((.055,.1,.545,.036),(.13,.12,.5,.028),(.05,.17,.505,.024),(.16,.07,.5,.02)): c.ball('body',(x,Y+y,z),r,GLOW,m=True)
    c.bone2('f1',(.09,Y-.03,.5),'body'); c.cap('f1L',(.09,Y-.02,.48),(.1,Y-.14,.58),.075,.05,DARK,m=True,k=.015); c.horn('f1L',[(.1,Y-.13,.59),(.09,Y-.24,.6),(.05,Y-.33,.55)],[.04,.028,.001],HORN,6,m=True)
    for i,(z,a) in enumerate(((.32,.95),(.2,.3),(.08,-.32),(-.03,-.95))): bugleg(c,i+1,Y,.2,z,a,.52,.62,.056,.42)
    r=np.random.default_rng(1)
    for i in range(26):
        a,b=r.random()*6.28,r.random()*1.4; d=V(np.sin(b)*np.cos(a),np.cos(b),np.sin(b)*np.sin(a)-.25); d/=np.linalg.norm(d); p=V(0,Y+.2,-.52)+d*V(.4,.35,.46); fur(c,[(p,d+V(0,0,-.6))],.13,.032,'tail1',DARK,.8)
    def paint(v,N,Z,T):
        T*=.8+.4*fbm(v,9,2); ab=v[:,2]<-.15; x=np.abs(v[:,0]); z=v[:,2]+.52; m=ab&(v[:,1]>Y+.25)&((x<.045+.05*(np.sin(z*20)>0))|((np.abs(x-.14-.1*np.sin(z*9))<.035))); Z[m]=0; Z[m,SEC]=1
        q=(v[:,1]<Y+.5)&~ab&(np.abs(v[:,0])>.35)&(np.sin(np.abs(v[:,0])*24)>.55); Z[q]*=.3; Z[q,SEC]+=.7
    c.paint=paint; c.tris=4200; return c.build()
def scorpion():
    c=C('scorpion',.028,4200,.03); Y=.42; c.bone('body',(0,Y,0))
    c.ell('body',(0,Y,.3),(.33,.19,.3)); 
    for i in range(5): z=.08-i*.17; w=.34-abs(i-1)*.03; c.ell('body',(0,Y+.02,z),(w,.2-.012*i,.13),k=.012)
    c.ell('body',(0,Y-.08,-.1),(.26,.12,.5),SEC); [c.ball('body',(x,Y+y,z),r,GLOW,m=True) for x,y,z,r in ((.06,.165,.44,.034),(.17,.1,.52,.024))]
    c.bone2('f1',(.07,Y-.02,.56),'body'); c.horn('f1L',[(.08,Y,.52),(.1,Y-.02,.66),(.04,Y-.05,.72)],[.06,.045,.004],HORN,6,m=True)
    for i,(z,a) in enumerate(((.2,.5),(.04,.12),(-.12,-.25),(-.28,-.65))): bugleg(c,i+1,Y-.02,.26,z,a,.36,.42,.05,.2)
    c.bone2('c1',(.26,Y+.02,.45),'body'); c.bone2('c2',(.6,Y+.12,.78),'c1'); c.cap('c1L',(.24,Y+.02,.42),(.58,Y+.1,.55),.085,.075,m=True,k=.02); c.cap('c1L',(.58,Y+.1,.55),(.6,Y+.12,.82),.08,.09,m=True,k=.02); c.ell('c2L',(.58,Y+.12,1.02),(.17,.13,.24),m=True,k=.01)
    c.horn('c2L',[(.66,Y+.12,1.16),(.68,Y+.12,1.38),(.55,Y+.12,1.56)],[.085,.06,.003],DARK,7,m=True,flat=.8); c.horn('c2L',[(.5,Y+.12,1.16),(.44,Y+.12,1.32),(.5,Y+.12,1.47)],[.065,.045,.003],DARK,7,m=True,flat=.8)
    P=[(0,Y+.04,-.68),(0,Y+.22,-.95),(0,Y+.55,-1.08),(0,Y+.9,-1.0),(0,Y+1.15,-.75),(0,Y+1.2,-.45)]
    for i in range(5): c.bone(f'tail{i+1}',P[i],'body' if i==0 else f'tail{i}'); a,b=V(*P[i]),V(*P[i+1]); r=.15-.014*i; c.ell(f'tail{i+1}',(a+b)/2,(r,r*1.0,r*1.0) if 0 else (r,np.linalg.norm(b-a)*.56,r),k=.01,rx=np.arctan2((b-a)[2],(b-a)[1])); c.horn(f'tail{i+1}',[(a+b)/2+np.cross(V(1,0,0),(b-a)/np.linalg.norm(b-a))*-r*.8*s+V(0,0,0) for s in (1,1.7)],[.05,.002],DARK,5) if 0 else None
    c.ell('tail5',(0,Y+1.17,-.33),(.13,.13,.17),DARK,k=.01); c.horn('tail5',[(0,Y+1.17,-.2),(0,Y+1.1,-.02),(0,Y+.93,.06)],[.075,.05,.002],GLOW,7)
    def paint(v,N,Z,T): T*=.78+.44*fbm(v,8,2); T*=1+.25*np.clip(N[:,1],0,1)
    c.paint=paint; c.tris=4600; return c.build()
def crab():
    c=C('crab',.03,3800,.04); Y=.48; c.bone('body',(0,Y,0)); c.ell('body',(0,Y+.05,0),(.62,.27,.46)); c.ell('body',(0,Y-.05,.02),(.55,.2,.42),SEC,k=.02)
    for i in range(7): a=-1.2+i*.4; p=V(np.sin(a)*.58,Y+.1,np.cos(a)*.42); c.horn('body',[p*V(.95,1,.95),p+V(np.sin(a)*.14,.03,np.cos(a)*.14)],[.055,.003],HORN,6)
    for x,z in ((0,-.05),(.25,.0),(-.25,.0),(.13,-.25),(-.13,-.25)): p=V(x,Y+.05+.27*np.sqrt(1-(x/.62)**2-(z/.46)**2),z); c.horn('body',[p-V(0,.04,0),p+V(x*.2,.14,z*.2-.04)],[.075,.004],HORN,7)
    c.bone2('f1',(.13,Y+.14,.4),'body'); c.cap('f1L',(.13,Y+.1,.38),(.16,Y+.38,.48),.034,.03,m=True,k=.02); c.ball('f1L',(.16,Y+.43,.49),.08,HORN,m=True); c.ball('f1L',(.165,Y+.435,.545),(.038,.05,.03),DARK,m=True); c.cap('body',(-.13,Y-.03,.44),(.13,Y-.03,.44),.035,z=DARK,k=.01)
    for i,(z,a) in enumerate(((.16,.42),(.0,.08),(-.16,-.28),(-.28,-.62))): bugleg(c,i+1,Y-.04,.5,z,a,.3,.42,.062,.2)
    c.bone2('c1',(.5,Y+.02,.28),'body'); c.bone2('c2',(.84,Y+.14,.55),'c1'); c.cap('c1L',(.48,Y,.26),(.84,Y+.1,.4),.1,.09,m=True,k=.02); c.cap('c1L',(.84,Y+.1,.4),(.82,Y+.15,.58),.095,.11,m=True,k=.02)
    c.ell('c2L',(.76,Y+.2,.78),(.22,.21,.27),m=True,k=.01); c.horn('c2L',[(.84,Y+.24,.95),(.84,Y+.27,1.2),(.66,Y+.24,1.36)],[.13,.095,.004],MAIN,8,m=True,flat=.8); c.horn('c2L',[(.64,Y+.14,.95),(.57,Y+.13,1.12),(.6,Y+.17,1.27)],[.09,.065,.004],MAIN,8,m=True,flat=.8)
    [c.horn('c2L',[(.74-.03*i,Y+.25,1.02+.1*i),(.68-.03*i,Y+.23,1.06+.09*i)],[.035,.003],HORN,5,m=True) for i in range(3)]
    def paint(v,N,Z,T): T*=.8+.4*fbm(v,7,2); s=(noise(v,9,7)>.72)&(N[:,1]>.2)&(Z[:,MAIN]>.6); T[s]*=1.35; tip=(v[:,2]>.98); T[tip]*=.7
    c.paint=paint; c.tris=4400; return c.build()
def snakebase(c,n=9,r0=.2,seg=.24,z0=.05,r1=.03,belly=True):
    for i in range(n):
        z=z0-i*seg; c.bone(f's{i+1}',(0,r0*.92,z),'root'); R=lambda q: r0*(1-(q/n)**1.7)+r1*(q/n); a,b=(0,R(i)*.95,z),(0,R(i+1)*.95,z-seg); c.cap(f's{i+1}',a,b,R(i),R(i+1),k=.04)
        if belly: c.cap(f's{i+1}',(0,R(i)*.55,z),(0,R(i+1)*.55,z-seg),R(i)*.75,R(i+1)*.75,SEC,k=.02)
def scales(seed=3,f=15,band=0):
    def paint(v,N,Z,T):
        T*=.78+.44*(noise(v*[1.2,1,1],f,seed)>.5)*.6+.12; T*=1-.12*np.clip(N[:,1],0,1)
        if band: b=(np.sin((v[:,2]-v[:,1]*.8)*band+np.abs(v[:,0])*8)>.35)&(Z[:,MAIN]>.6); Z[b]*=.2; Z[b,DARK]+=.8
        s=Z[:,SEC]>.6; T[s]*=.85+.25*(np.sin((v[s,2]-v[s,1])*48)>0)
    return paint
def serpent():
    c=C('serpent',.028,3400,.05); c.bone('root',(0,0,0)); snakebase(c); nk=[(0,.2,.1),(0,.5,.22),(0,.82,.16),(0,1.12,.14)]
    for i in range(3): c.bone(f'n{i+1}',nk[i],'root' if i==0 else f'n{i}'); c.cap(f'n{i+1}',nk[i],nk[i+1],[.2,.185,.155][i],[.185,.155,.13][i],k=.05); c.cap(f'n{i+1}',V(*nk[i])+V(0,0,.09),V(*nk[i+1])+V(0,0,.07),.14,.11,SEC,k=.03)
    c.bone('head',nk[3],'n3'); c.bone('jaw',(0,1.14,.24),'head'); c.ell('head',(0,1.22,.24),(.19,.115,.22)); c.cap('head',(0,1.21,.32),(0,1.17,.56),.12,.075,k=.05,sq=(1.2,.8,1)); c.cap('jaw',(0,1.1,.24),(0,1.075,.53),.095,.06,SEC,k=.012,sq=(1.3,.6,1)); c.cap('head',(0,1.13,.3),(0,1.12,.5),.07,.05,DARK,k=.008)
    eyes(c,'head',(.14,1.275,.37),.034); c.horn('head',[(.06,1.14,.54),(.062,1.05,.565),(.06,.96,.54)],[.024,.018,.001],HORN,5,m=True); c.horn('head',[(.11,1.3,.22),(.17,1.4,.08),(.19,1.44,-.06)],[.045,.03,.002],HORN,6,m=True)
    c.bone('tongue',(0,1.115,.5),'jaw'); [c.horn('tongue',[(0,1.115,.5),(0,1.11,.68),(s*.05,1.09,.8)],[.014,.012,.002],GLOW,4) for s in (1,-1)]
    c.paint=scales(3,15,13); return c.build()
def naga():
    c=C('naga',.034,4800,.06); c.bone('root',(0,0,0)); snakebase(c,9,.25,.28); nk=[(0,.24,.12),(0,.62,.3),(0,1.02,.24),(0,1.4,.2)]
    for i in range(3): c.bone(f'n{i+1}',nk[i],'root' if i==0 else f'n{i}'); c.cap(f'n{i+1}',nk[i],nk[i+1],[.25,.23,.19][i],[.23,.19,.14][i],k=.05); c.cap(f'n{i+1}',V(*nk[i])+V(0,0,.12),V(*nk[i+1])+V(0,0,.09),.17,.12,SEC,k=.03)
    c.ell('n3',(0,1.15,.12),(.5,.42,.075),k=.06); c.ell('n3',(0,1.13,.17),(.38,.36,.05),SEC,k=.03) # kobra yakası
    c.bone('head',nk[3],'n3'); c.bone('jaw',(0,1.43,.33),'head'); c.ell('head',(0,1.53,.32),(.2,.13,.23)); c.cap('head',(0,1.52,.42),(0,1.46,.68),.13,.08,k=.05,sq=(1.2,.8,1)); c.cap('jaw',(0,1.39,.34),(0,1.36,.64),.1,.065,SEC,k=.012,sq=(1.3,.6,1)); c.cap('head',(0,1.43,.4),(0,1.41,.62),.075,.05,DARK,k=.008)
    eyes(c,'head',(.145,1.59,.47),.036); c.horn('head',[(.065,1.43,.66),(.068,1.33,.69),(.06,1.22,.66)],[.028,.02,.001],HORN,5,m=True)
    for i in range(7): a=-1.2+i*.4; h=.34-.05*abs(i-3); p=V(np.sin(a)*.17,1.62,.26-np.cos(a)*.08); c.horn('head',[p-V(0,.04,0),p+V(np.sin(a)*h*.35,h*.6,-.06),p+V(np.sin(a)*h*.6,h*1.15,-.1)],[.045,.04,.002],HORN,6,flat=.5) # taç
    c.ball('head',(0,1.69,.43),(.045,.06,.03),GLOW); c.bone('tongue',(0,1.41,.6),'jaw'); [c.horn('tongue',[(0,1.4,.62),(0,1.395,.82),(s*.06,1.37,.95)],[.016,.013,.002],GLOW,4) for s in (1,-1)]
    for i in range(7): z=-.1-i*.27; r=.25*(1-(i/9)**1.7); c.horn(f's{i+2}',[(0,r*1.8,z),(0,r*1.8+.12,z-.08),(0,r*1.8+.2,z-.2)],[.07,.05,.002],DARK,5,flat=.35)
    base=scales(3,14,11)
    def paint(v,N,Z,T):
        base(v,N,Z,T)
        for x in (1,-1): d=np.hypot((v[:,0]-x*.24)/.1,(v[:,1]-1.2)/.12); m=(d<1)&(np.abs(v[:,2]-.12)<.2); Z[m]=0; Z[m,GLOW]=1; e=(d>=1)&(d<1.5)&(np.abs(v[:,2]-.12)<.2); Z[e]=0; Z[e,DARK]=1
    c.paint=paint; c.tris=5200; return c.build()
def worm():
    c=C('worm',.03,4000,.03); c.bone('root',(0,0,0)); n=7
    for i in range(n): z=-.0-i*.27; r=.27*(1-(i/8)**2); c.bone(f's{i+1}',(0,r*.8,z),'root'); c.ell(f's{i+1}',(0,r*.85,z),(r,r,.19),k=.02); c.ell(f's{i+1}',(0,r*.45,z),(r*.8,r*.6,.17),SEC,k=.02)
    nk=[(0,.25,.12),(0,.5,.32),(0,.8,.38),(0,1.08,.44)]
    for i in range(3):
        c.bone(f'n{i+1}',nk[i],'root' if i==0 else f'n{i}'); a,b=V(*nk[i]),V(*nk[i+1])
        for u in (0,.5): p=a+(b-a)*u; r=.28+.012*i; c.ell(f'n{i+1}',p,(r,.15,r),k=.02,rx=[.9,.3,.2][i]); c.ell(f'n{i+1}',p+V(0,0,.1),(r*.75,.12,r*.75),SEC,k=.02)
    c.bone('head',nk[3],'n3'); H=V(0,1.18,.5); ax=V(0,.75,.66); ax/=np.linalg.norm(ax); up=np.cross(V(1,0,0),ax); c.ell('head',H,(.36,.24,.34),k=.03,rx=.72); c.ell('head',H+ax*.24,(.24,.13,.24),DARK,k=.02,rx=.72); c.ell('head',H+ax*.3,(.2,.17,.2),sub=True,k=.04,rx=.72)
    for ring,(R,L,m) in enumerate(((.27,.2,12),(.18,.14,9))):
        for i in range(m): a=i*2*np.pi/m+ring*.2; d=V(1,0,0)*np.cos(a)+up*np.sin(a); p=H+ax*(.16-.03*ring)+d*R; c.horn('head',[p-ax*.05,p+ax*L*.5+d*.05,p+ax*L-d*.05],[.045,.035,.002],HORN,5)
    for i in range(3): a=1.57+i*2.094; d=V(1,0,0)*np.cos(a)+up*np.sin(a); p=H+ax*.08+d*.34; c.horn('head',[p-d*.05,p+d*.16+ax*.18,p+ax*.42+d*.02],[.1,.075,.003],DARK,7)
    c.ell('head',H+ax*.15,(.13,.1,.13),GLOW,k=.005)
    for i in range(6): z=-.02-i*.26; r=.27*(1-(i/8)**2); [c.horn(f's{i+1}',[(s*r*.6,r*1.55,z),(s*r*.9,r*1.55+.13,z-.09)],[.055,.002],DARK,5) for s in (1,-1)]
    for i in range(3): p=V(*nk[i]); [c.horn(f'n{i+1}',[p+V(s*.17,.1,-.22),p+V(s*.24,.2,-.38)],[.055,.002],DARK,5) for s in (1,-1)]
    c.paint=coat(8,.4,4,-.1,(1,1,1)); return c.build()
def slime():
    c=C('slime',.03,2200,.12); c.bone('root',(0,0,0)); c.bone('top',(0,.55,0),'root'); c.ell('root',(0,.34,0),(.66,.36,.62)); c.ell('top',(0,.62,-.02),(.46,.42,.43)); c.cap('top',(0,.95,-.05),(.09,1.18,-.12),.16,.05); c.ell('root',(.45,.1,.25),(.25,.12,.24)); c.ell('root',(-.4,.09,.35),(.24,.1,.22)); c.ell('root',(.1,.1,-.5),(.3,.12,.2))
    for x,z,r in ((.62,.5,.08),(-.66,-.2,.1),(-.62,.52,.06)): c.ell('root',(x,.05,z),(r*1.3,r*.7,r*1.3),k=.01)
    c.ball('top',(.17,.7,.36),(.105,.125,.07),HORN,m=True,n=10); c.ball('top',(.175,.69,.415),(.052,.075,.035),DARK,m=True); c.ell('top',(0,.45,.55),(.2,.06,.09),DARK,k=.012); [c.horn('top',[(x,.52,.62),(x,.43,.645)],[.03,.002],HORN,5,m=True) for x in (.06,.13)]
    r=np.random.default_rng(5); 
    for i in range(7): a=r.random()*6.28; h=.25+r.random()*.6; q=.6 if h<.45 else .42; c.ball('top' if h>.5 else 'root',(np.sin(a)*q,h,np.cos(a)*q*.93),.05+.04*r.random(),SEC)
    def paint(v,N,Z,T): m=Z[:,MAIN]>.5; T[m]*=(.62+.55*np.clip(v[m,1],0,1.1)); T[m]*=.92+.16*fbm(v,5,2)[m]
    c.paint=paint; return c.build()
def shroom():
    c=C('shroom',.028,3600,.05); c.bone('hips',(0,.55,0)); c.bone('head',(0,.98,0),'hips'); c.bone2('th',(.16,.3,0),'hips'); c.bone2('ua',(.27,.78,.02),'hips')
    c.cap('hips',(0,.42,0),(0,1.0,0),.33,.24,SEC); c.cap('thL',(.16,.32,0),(.18,.1,.03),.14,.13,SEC,m=True); c.ell('thL',(.18,.07,.08),(.13,.075,.18),SEC,m=True); c.cap('uaL',(.27,.78,.03),(.45,.5,.12),.085,.065,SEC,m=True); c.ell('uaL',(.46,.46,.14),(.09,.09,.09),SEC,m=True)
    c.ell('head',(0,1.2,-.02),(.82,.5,.78),k=.03); c.ell('head',(0,.85,0),(.72,.27,.68),sub=True,k=.03); c.ell('head',(0,1.06,0),(.62,.07,.58),SEC,k=.02); c.cap('head',(0,1.6,-.05),(.05,1.82,-.12),.22,.07,k=.12)
    for i in range(20): a=i*.314; c.horn('head',[(np.sin(a)*.2,1.04,np.cos(a)*.2),(np.sin(a)*.45,1.0,np.cos(a)*.43),(np.sin(a)*.72,1.03,np.cos(a)*.68)],[.012,.035,.01],SEC,4)
    r=np.random.default_rng(8)
    for a,b,s in ((0,.35,.17),(1.1,.75,.15),(2.2,.6,.18),(3.3,.8,.14),(4.3,.55,.16),(5.3,.85,.15),(.6,1.15,.1),(1.8,1.12,.11),(2.9,1.15,.1),(4.9,1.18,.1),(5.9,1.1,.12)): d=V(np.sin(a)*np.sin(b),np.cos(b),np.cos(a)*np.sin(b)); c.ell('head',V(0,1.2,-.02)+d*V(.8,.48,.76),(s,s*.6,s),HORN,k=.01)
    c.ell('hips',(.1,.8,.27),(.075,.05,.05),DARK,m=True,k=.012); c.ball('hips',(.1,.8,.305),(.036,.036,.025),GLOW,m=True); c.horn('hips',[(.03,.87,.29),(.11,.9,.3),(.19,.94,.25)],[.012,.032,.01],DARK,5,m=True); c.ell('hips',(0,.63,.32),(.13,.06,.06),DARK,k=.01); [c.horn('hips',[(x,.68,.35),(x,.6,.375)],[.024,.001],HORN,5,m=True) for x in (.035,.085)]
    c.paint=lambda v,N,Z,T: T.__imul__((.74+.4*fbm(v,6,2))*np.where(Z[:,MAIN]>.5,.65+.4*np.clip((v[:,1]-1.05)/.6,0,1),1)); c.tris=4200; return c.build()
def plant():
    c=C('plant',.028,3800,.04); c.bone('root',(0,0,0)); nk=[(0,.12,0),(0,.42,-.14),(0,.76,-.12),(0,1.02,.06)]
    for i in range(3): c.bone(f'n{i+1}',nk[i],'root' if i==0 else f'n{i}'); c.cap(f'n{i+1}',nk[i],nk[i+1],.13-.02*i,.11-.02*i,DARK)
    c.bone('head',nk[3],'n3'); c.bone('jaw',(0,1.1,.12),'head'); c.ell('head',(0,1.27,.32),(.37,.22,.42),k=.03,rx=-.18); c.ell('head',(0,1.12,.36),(.34,.14,.4),SEC,sub=True,k=.02); c.ell('head',(0,1.21,.36),(.29,.06,.34),SEC,k=.01); c.ell('jaw',(0,1.0,.36),(.35,.13,.4),k=.015,rx=.12); c.ell('jaw',(0,1.08,.38),(.28,.05,.32),SEC,k=.01)
    for i in range(9): a=-1.5+i*.375; x,z=np.sin(a)*.33,.36+np.cos(a)*.38; c.horn('head',[(x,1.2,z),(x*1.04,1.12,z+.03),(x*.95,1.03,z)],[.036,.026,.001],HORN,5); 
    for i in range(8): a=-1.35+i*.385; x,z=np.sin(a)*.31,.36+np.cos(a)*.37; c.horn('jaw',[(x,1.05,z),(x*1.04,1.13,z+.02),(x*.95,1.2,z)],[.032,.023,.001],HORN,5)
    for i in range(9): a=i*.698; d=V(np.sin(a),np.cos(a),-.35); d/=np.linalg.norm(d); p=V(0,1.14,.06); c.horn('head',[p+d*.12,p+d*.42+V(0,0,-.04),p+d*.68+V(0,-.03,.06),p+d*.82+V(0,-.06,.14)],[.07,.17,.12,.01],MAIN if i%2 else SEC,6,flat=.16)
    c.horn('jaw',[(0,1.08,.45),(0,1.06,.8),(.06,.98,1.0),(.04,.86,1.08)],[.06,.05,.035,.004],GLOW,6)
    for i in range(6):
        a=i*1.047+.3; c.bone(f'v{i+1}',(np.sin(a)*.1,.1,np.cos(a)*.1),'root'); P=[V(np.sin(a+t*.4)*r,y,np.cos(a+t*.4)*r) for t,(r,y) in enumerate(((.08,.1),(.34,.16),(.6,.07),(.84,.14)))]
        for q in range(3): c.cap(f'v{i+1}',P[q],P[q+1],.075-.02*q,.055-.02*q,DARK,k=.02)
        for q in (1,2): c.horn(f'v{i+1}',[P[q],P[q]+V(0,.12,0)],[.03,.001],HORN,4)
        b=a+.5; d=V(np.sin(b),.35,np.cos(b)); p=V(np.sin(b)*.08,.14,np.cos(b)*.08); c.horn('root',[p,p+d*.32,p+d*.58+V(0,-.05,0),p+d*.78+V(0,-.2,0)],[.05,.16,.12,.006],DARK,5,flat=.14)
    def paint(v,N,Z,T):
        T*=.78+.44*fbm(v,8,3); m=(Z[:,MAIN]>.6)&(noise(v,13,4)>.68); Z[m]*=.4; Z[m,HORN]+=.6
    c.paint=paint; return c.build()
def ghost():
    c=C('ghost',.03,3800,.07); Y=1.3; c.bone('root',(0,Y,0)); c.bone('head',(0,Y+.36,.04),'root'); c.bone('jaw',(0,Y+.42,.15),'head'); c.bone2('ua',(.28,Y+.18,0),'root'); c.bone2('fa',(.46,Y-.08,.12),'ua')
    c.ell('root',(0,Y+.12,0),(.33,.3,.22)); T=[(0,Y-.02,0),(0,Y-.36,-.06),(0,Y-.72,-.18),(0,Y-1.02,-.36)]; r=[.3,.25,.16,.03]
    for i in range(3): c.bone(f't{i+1}',T[i],'root' if i==0 else f't{i}'); c.cap(f't{i+1}',T[i],T[i+1],r[i],r[i+1])
    c.ell('head',(0,Y+.56,.02),(.29,.33,.29)); c.cap('head',(0,Y+.8,-.08),(0,Y+.92,-.3),.16,.03); c.ell('head',(0,Y+.52,.24),(.185,.22,.14),DARK,sub=True,k=.03); c.ell('head',(0,Y+.52,.1),(.185,.215,.13),DARK,k=.01); c.ell('jaw',(0,Y+.37,.19),(.09,.035,.06),HORN,k=.008)
    [c.horn('head',[(.03,Y+.55,.235),(.085,Y+.575,.25),(.135,Y+.62,.215)],[.012,.042,.006],GLOW,6,m=True)]; [c.horn('jaw',[(x,Y+.38,.235),(x,Y+.45,.24)],[.018,.002],HORN,5) for x in (-.06,-.02,.02,.06)]
    c.cap('uaL',(.27,Y+.2,0),(.47,Y-.08,.1),.12,.12,m=True); c.cap('faL',(.47,Y-.08,.1),(.5,Y-.16,.4),.12,.16,m=True); c.cap('faL',(.5,Y-.16,.38),(.5,Y-.16,.52),.05,.045,HORN,m=True,k=.01); [c.horn('faL',[(.5+d,Y-.16,.54),(.5+d*1.8,Y-.15,.66),(.5+d*1.6,Y-.22,.76)],[.024,.018,.002],HORN,5,m=True) for d in (-.045,-.015,.015,.045)]
    for i in range(10): a=i*.628; p=V(np.sin(a)*.24,Y-.35,-.05+np.cos(a)*.22); c.horn('t2',[p,p+V(np.sin(a)*.1,-.25,np.cos(a)*.08),p+V(np.sin(a)*.12,-.5-.1*(i%3),np.cos(a)*.1-.12)],[.09,.07,.004],MAIN,5,flat=.35)
    for i in range(6): a=i*1.047; c.horn('faL',[(.5+np.sin(a)*.12,Y-.2+np.cos(a)*.1,.36),(.5+np.sin(a)*.15,Y-.38+np.cos(a)*.06,.36),(.5+np.sin(a)*.12,Y-.52-.05*(i%2),.32)],[.06,.045,.003],MAIN,5,m=True,flat=.4)
    c.paint=lambda v,N,Z,T: T.__imul__((.75+.45*fbm(v*[1.6,.5,1.6],6,2))*np.clip(.55+(v[:,1]-.3)*.45,.45,1.1)); return c.build()
def spirit():
    c=C('spirit',.028,3600,.06); Y=1.25; c.bone('root',(0,Y,0)); c.bone('head',(0,Y+.28,0),'root'); c.bone2('ua',(.33,Y+.12,0),'root'); c.bone2('fa',(.55,Y-.05,.08),'ua'); c.bone('orbit',(0,Y,0))
    c.ell('root',(0,Y+.05,0),(.27,.28,.22),GLOW); T=[(0,Y-.12,0),(0,Y-.42,-.05),(0,Y-.72,-.14),(0,Y-.98,-.28)]; r=[.22,.17,.1,.015]
    for i in range(3): c.bone(f't{i+1}',T[i],'root' if i==0 else f't{i}'); c.cap(f't{i+1}',T[i],T[i+1],r[i],r[i+1],GLOW if i<2 else SEC)
    c.ell('head',(0,Y+.45,.02),(.2,.21,.2),GLOW); c.horn('head',[(.025,Y+.43,.215),(.085,Y+.47,.21),(.15,Y+.53,.15)],[.014,.046,.005],DARK,6,m=True); [c.horn('head',[(x-.022,Y+.36,.2),(x,Y+.325+.03*(i%2),.205),(x+.022,Y+.36,.2)],[.012,.014,.012],DARK,4) for i,x in enumerate((-.066,-.022,.022,.066))]
    for i in range(7): a=-1.5+i*.5; p=V(np.sin(a)*.16,Y+.56,-.02-.05*np.cos(a)); h=.46-.06*abs(i-3); c.horn('head',[p,p+V(np.sin(a)*.12,h*.5,-.05),p+V(np.sin(a)*.1+.03*(-1)**i,h,-.16)],[.1,.075,.003],SEC if i%2 else GLOW,6,flat=.6)
    c.rock('root',(0,Y+.1,.12),(.26,.17,.14),MAIN,k=.004,seed=3); c.rock('uaL',(.36,Y+.2,0),(.2,.13,.18),MAIN,k=.004,seed=5,m=True); c.cap('uaL',(.33,Y+.12,0),(.54,Y-.06,.08),.08,.07,GLOW,m=True); c.cap('faL',(.55,Y-.05,.08),(.57,Y-.1,.34),.075,.06,GLOW,m=True); c.rock('faL',(.57,Y-.08,.22),(.13,.12,.13),MAIN,k=.004,seed=7,m=True); [c.horn('faL',[(.57+d,Y-.1,.38),(.57+d*1.7,Y-.1,.54)],[.03,.002],SEC,5,m=True) for d in (-.05,0,.05)]; c.rock('head',(0,Y+.58,.12),(.2,.055,.12),MAIN,k=.004,seed=9)
    for i in range(9): a=i*.698; p=V(np.sin(a)*.18,Y-.18,np.cos(a)*.16); c.horn('t1',[p,p+V(np.sin(a)*.12,-.2,np.cos(a)*.1),p+V(np.sin(a)*.06,-.46-.08*(i%2),np.cos(a)*.05-.08)],[.09,.065,.003],SEC,5,flat=.6)
    for i in range(5): a=i*1.257; c.rock('orbit',(np.sin(a)*.78,Y-.05+.18*(i%2),np.cos(a)*.78),(.085,.1,.085),MAIN,k=.002,seed=20+i)
    c.paint=coat(8,.3,3,-.1,(1,1,1)); return c.build()
