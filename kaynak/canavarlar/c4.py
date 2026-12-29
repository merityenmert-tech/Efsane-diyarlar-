from c3 import *
def frame(name,sh=.36,res=.028,tris=3800,k=.05,hip=.95):
    c=C(name,res,tris,k); c.sh=sh; c.bone('hips',(0,hip,0)); c.bone('chest',(0,1.2,0),'hips'); c.bone('head',(0,1.8,.03),'chest'); c.bone2('ua',(sh,1.64,0),'chest'); c.bone2('fa',(sh+.14,1.24,.02),'ua'); c.bone2('th',(.17,.9,0),'hips'); c.bone2('sh',(.19,.5,.02),'th'); c.bone2('ft',(.2,.12,0),'sh'); c.hx,c.hy,c.hz=sh+.2,.82,.1; return c
def body(c,z=MAIN,arm=.1,leg=.125,armz=None,legz=None,fz=DARK,hz=SEC,w=.27,chest=.33):
    sh=c.sh; armz=z if armz is None else armz; legz=z if legz is None else legz
    c.ell('hips',(0,.96,0),(w*.95,.17,w*.75),legz); c.cap('chest',(0,1.08,0),(0,1.3,0),w*.85,w*.92,z,sq=(1,1,.78)); c.ell('chest',(0,1.5,.01),(chest,.24,.23),z); c.cap('chest',(0,1.62,0),(0,1.8,.02),.1,.095,hz)
    c.ell('uaL',(sh,1.62,0),(arm*1.35,)*3,armz,m=True); c.cap('uaL',(sh,1.62,0),(sh+.13,1.27,.01),arm*1.05,arm*.85,armz,m=True); c.cap('faL',(sh+.13,1.26,.01),(sh+.19,.92,.07),arm*.95,arm*.72,armz,m=True,k=.03); c.ell('faL',(c.hx,c.hy,c.hz),(.085,.09,.09),hz,m=True,k=.02); [c.cap('faL',(c.hx+d,c.hy-.02,c.hz+.07),(c.hx+d*.6-.02,c.hy-.07,c.hz+.02),.03,.026,hz,m=True,k=.015) for d in (-.045,0,.045)]
    c.cap('thL',(.15,.9,0),(.19,.53,.03),leg*1.15,leg*.82,legz,m=True); c.cap('shL',(.19,.52,.03),(.2,.13,-.01),leg*.88,leg*.66,legz,m=True,k=.03); c.cap('ftL',(.2,.09,-.02),(.21,.075,.16),.085,.075,fz,m=True,k=.03); c.cap('shL',(.2,.2,-.01),(.2,.34,.01),leg*.86,leg*1.0,fz,m=True,k=.008)
def cape(c,z=MEM,w=.34,L=1.15,flare=1.5,torn=0,y=1.62,zz=-.2):
    c.bone('cape1',(0,y,zz),'chest'); c.bone('cape2',(0,y-L*.5,zz-.1),'cape1'); n,m=9,7; rows=[]
    for i in range(m):
        t=i/(m-1); r=[]
        for j in range(n):
            u=j/(n-1)*2-1; ww=w*(1+(flare-1)*t); dy=L*t*(1-(torn*(.12 if j%2 else 0))*(t>.95)); q=V(u*ww,y-dy-.05*abs(u)*(1-t),zz-.03-.16*t+.17*u*u*(1-.5*t)+.035*np.sin(j*2.1)*t); a=max(0,min(1,(t-.35)*2.5)); r.append(([('chest',1.)] if i==0 else [('cape1',1-a),('cape2',a)],q))
        rows.append(r)
    c.sheet([list(x) for x in rows],z)
def sword(c,L=1.25,w=.07,z=HORN,edge=GLOW,b='faR',two=False,guard=DARK):
    x=c.hx*(-1 if b[-1]=='R' else 1); y,zz=c.hy-.02,c.hz+.02; c.horn(b,[(x,y,zz-.2),(x,y,zz+.13)],[.027,.027],DARK,6); c.ball(b,(x,y,zz-.22),.042,HORN,n=6); c.horn(b,[(x,y-.17*(1+two*.5),zz+.17),(x,y,zz+.12),(x,y+.17*(1+two*.5),zz+.17)],[.02,.042,.02],guard,6)
    c.horn(b,[(x,y,zz+.12),(x,y,zz+.22),(x,y,zz+.12+L*.75),(x,y,zz+.12+L)],[w*.8,w,w*.92,.003],z,6,flat=.2); 
    if edge is not None: c.horn(b,[(x,y,zz+.16),(x,y,zz+.12+L*.7)],[w*.3,w*.16],edge,4,flat=.95)
def staff(c,top='orb',z=DARK,H=2.0,b='faR',oz=GLOW):
    x=c.hx*(-1 if b[-1]=='R' else 1); y,q=c.hy,c.hz+.03; c.horn(b,[(x,y-.72,q),(x+.012,y,q),(x-.015,y+.6,q),(x,y+H-.85,q)],[.024,.032,.028,.036],z,6); t=y+H-.8
    if top=='orb':
        c.ball(b,(x,t+.12,q),.1,oz,n=10); [c.horn(b,[(x,t-.05,q),(x+np.cos(a)*.13,t+.08,q+np.sin(a)*.13),(x+np.cos(a)*.08,t+.28,q+np.sin(a)*.08)],[.034,.028,.003],HORN,5) for a in (.5,2.1,3.7,5.3)]
    elif top=='crook': c.horn(b,[(x,t-.06,q),(x+.03,t+.14,q),(x+.17,t+.24,q),(x+.28,t+.13,q),(x+.2,t+.02,q)],[.036,.036,.034,.028,.01],z,6); c.ball(b,(x+.13,t+.09,q),.062,oz)
    elif top=='sun': c.horn(b,[(x+np.cos(a)*.17,t+.17+np.sin(a)*.17,q) for a in np.linspace(0,6.283,15)],[.026]*15,HORN,5); c.ball(b,(x,t+.17,q),.09,oz,n=10); [c.horn(b,[(x+np.cos(a)*.18,t+.17+np.sin(a)*.18,q),(x+np.cos(a)*.32,t+.17+np.sin(a)*.32,q)],[.036,.002],HORN,4) for a in np.arange(8)*.785]
    elif top=='skull': c.ball(b,(x,t+.1,q),(.1,.11,.11),HORN,n=8); c.ball(b,(x,t+.01,q+.05),(.06,.05,.06),HORN,n=6); [c.ball(b,(x+s*.042,t+.1,q+.095),.028,oz,n=6) for s in (1,-1)]; [c.horn(b,[(x+s*.07,t+.16,q),(x+s*.2,t+.26,q),(x+s*.22,t+.42,q+.04)],[.035,.025,.002],DARK,5) for s in (1,-1)]
def skull(c,y=2.0,s=1.,z=HORN,jaw=True):
    c.ell('head',(0,y+.03*s,.02),(.2*s,.2*s,.215*s),z,k=.03); c.ell('head',(0,y-.1*s,.13*s),(.12*s,.09*s,.1*s),z,k=.03); c.ell('head',(.13*s,y-.05*s,.1*s),(.055*s,.04*s,.08*s),z,m=True,k=.03)
    c.ell('head',(.08*s,y,.185*s),(.058*s,.056*s,.06*s),DARK,m=True,k=.004); c.ball('head',(.08*s,y,.225*s),.026*s,GLOW,m=True); c.horn('head',[(0,y-.05*s,.215*s),(0,y-.11*s,.232*s)],[.004,.026*s],DARK,3); c.horn('head',[(.02*s,y+.065*s,.225*s),(.13*s,y+.095*s,.17*s)],[.02*s,.018*s],z,5,m=True)
    [c.ball('head',(x*s,y-.175*s,.205*s),(.014*s,.022*s,.014*s),z,n=5) for x in (-.05,-.017,.017,.05)]
    if jaw: c.bone('jaw',(0,y-.12*s,.04),'head'); c.cap('jaw',(-.06*s,y-.24*s,.13*s),(.06*s,y-.24*s,.13*s),.045*s,z=z,k=.02); c.cap('jaw',(.1*s,y-.14*s,.03),(.07*s,y-.23*s,.12*s),.03*s,z=z,m=True,k=.02); [c.ball('jaw',(x*s,y-.205*s,.175*s),(.013*s,.02*s,.013*s),z,n=5) for x in (-.034,0,.034)]
def cloth(f=7,a=.3,stretch=(1,.4,1),mz=(MAIN,MEM)):
    def paint(v,N,Z,T): T*=1-a/2+a*fbm(v*np.array(stretch),f,3); T*=np.clip(.72+.2*v[:,1],.7,1.1)
    return paint
def panels(c,z,n=8,r=.27,top=1.0,L=.5,bone='hips',tip=.05,fl=.3,back=True):
    for i in range(n):
        a=2*np.pi*(i+.5)/n
        if not back and np.cos(a)<-.35: continue
        c.horn(bone,[(np.sin(a)*r*.9,top,np.cos(a)*r*.78),(np.sin(a)*r*1.08,top-L*.5,np.cos(a)*r*.95),(np.sin(a)*r*1.18,top-L,np.cos(a)*r*1.05)],[r*.42,r*.44,tip],z,5,flat=fl)
def robe(c,z=MAIN,r=.42,trim=SEC,y0=.12):
    c.cap('hips',(0,.32,0),(0,1.0,0),r,.25,z,k=.05,sq=(1,1,.92)); c.ell('hips',(0,y0-.12,0),(r*1.4,.14,r*1.3),sub=True,k=.02)
    for i in range(14): a=i*.4488; c.horn('hips',[(np.sin(a)*r*.93,.36,np.cos(a)*r*.86),(np.sin(a)*r*1.05,.2,np.cos(a)*r*.96),(np.sin(a)*r*1.1,.02+.04*(i%2),np.cos(a)*r*1.0)],[r*.26,r*.27,r*.16],z if i%2 else trim,5,flat=.3)

def skel():
    c=frame('skel',.31,.022,5200,.02); H=HORN
    c.ell('hips',(0,.98,0),(.19,.1,.12),H,k=.03); c.ell('hips',(.1,.96,.02),(.09,.12,.08),H,m=True,k=.03); c.cap('chest',(0,1.0,-.03),(0,1.78,-.02),.05,z=H,k=.02)
    for i in range(5):
        y=1.62-.1*i; w=.225-.018*abs(i-1.2)-.01*i
        for s in (1,-1): c.horn('chest',[(0,y+.03,-.08),(s*w*.75,y+.02,-.11),(s*w,y-.02,.02),(s*w*.72,y-.06,.14),(s*.03,y-.05,.17)],[.026,.028,.028,.026,.022],H,5)
    c.cap('chest',(0,1.62,.16),(0,1.22,.17),.036,.02,H,k=.01); c.cap('chest',(-.3,1.67,.0),(.3,1.67,.0),.036,z=H,k=.02); skull(c,2.02,1.12)
    j=lambda b,p,r:c.ell(b,p,(r,r,r),H,m=True,k=.03)
    j('uaL',(.31,1.65,0),.066); c.cap('uaL',(.31,1.64,0),(.44,1.27,.01),.037,z=H,m=True); j('faL',(.44,1.26,.01),.055); c.cap('faL',(.45,1.24,.02),(.5,.92,.07),.032,z=H,m=True); c.cap('faL',(.42,1.24,.0),(.47,.92,.05),.024,z=H,m=True); c.ell('faL',(c.hx,c.hy,c.hz),(.055,.07,.06),H,m=True); [c.cap('faL',(c.hx+d,c.hy-.02,c.hz+.06),(c.hx+d*.6-.02,c.hy-.08,c.hz+.02),.02,z=H,m=True,k=.01) for d in (-.04,0,.04)]
    j('thL',(.14,.92,0),.062); c.cap('thL',(.14,.9,0),(.18,.54,.03),.045,z=H,m=True); j('shL',(.18,.52,.03),.062); c.cap('shL',(.18,.5,.03),(.19,.12,-.01),.04,z=H,m=True); c.cap('ftL',(.19,.07,-.04),(.2,.045,.16),.05,.045,H,m=True,k=.03)
    c.rock('uaL',(.37,1.72,0),(.17,.1,.17),MAIN,k=.004,seed=4,m=True); c.rock('chest',(0,1.45,.16),(.17,.22,.06),MAIN,k=.004,seed=2) ; panels(c,MEM,7,.2,1.0,.42); c.cap('hips',(0,1.0,0),(0,1.02,0),.21,z=DARK,k=.004,sq=(1,.16,.75))
    c.cap('head',(0,2.12,.0),(0,2.2,-.0),.245,.2,MAIN,k=.004,sq=(1,.75,1)); c.ell('head',(0,2.12,0),(.265,.035,.27),MAIN,k=.004); c.horn('head',[(.2,2.17,0),(.33,2.24,0),(.38,2.38,.03)],[.055,.04,.002],HORN,6,m=True)
    sword(c,1.05,.065,MAIN,None); x=c.hx+.05; c.horn('faL',[(x,1.0,.12),(x+.05,1.0,.12),(x+.07,1.0,.12)],[.36,.34,.06],MAIN,14); c.horn('faL',[(x+.055,1.0,.12),(x+.13,1.0,.12)],[.11,.02],HORN,8); [c.ball('faL',(x+.045,1.0+np.sin(a)*.27,.12+np.cos(a)*.27),.03,HORN,n=5) for a in np.arange(6)*1.047]
    c.paint=coat(9,.4,3,.1,(1,1,1)); return c.build()
def zombie():
    c=frame('zombie',.36); body(c,MEM,.095,.12,SEC,DARK,SEC,SEC); c.ell('chest',(0,1.22,.17),(.15,.13,.06),DARK,k=.01); [c.horn('chest',[(s*.13,1.3-i*.075,.19),(s*.02,1.28-i*.075,.235)],[.022,.018],HORN,5) for i in range(3) for s in (1,-1)]
    c.ell('head',(0,2.0,.04),(.21,.225,.215),SEC); c.ell('head',(0,1.9,.14),(.13,.1,.11),SEC); c.bone('jaw',(0,1.87,.05),'head'); c.ell('jaw',(.01,1.79,.15),(.12,.06,.1),SEC,k=.012); c.ell('head',(0,1.855,.2),(.09,.03,.06),DARK,k=.008); [c.horn('jaw',[(x,1.83,.23),(x,1.885,.235)],[.014,.004],HORN,4) for x in (-.06,-.01,.05)]
    c.ell('head',(.08,2.03,.215),(.055,.05,.04),DARK,m=True,k=.006); c.ball('head',(.08,2.03,.235),.028,GLOW,m=True); c.ball('head',(-.1,2.17,.1),(.08,.05,.08),(4*0+5)); [fur(c,[((np.sin(a)*.17,2.12,-.02+np.cos(a)*.14),(np.sin(a)*.6,-.6,np.cos(a)*.5-.3))],.2,.05,'head',DARK) for a in (1.7,2.4,3.1,3.9,4.6)]
    panels(c,MEM,9,.27,1.02,.4,tip=.01); [c.horn('uaL',[(c.sh+np.sin(a)*.1,1.5,np.cos(a)*.1),(c.sh+.08+np.sin(a)*.14,1.36,np.cos(a)*.14)],[.07,.01],MEM,5,m=True,flat=.3) for a in np.arange(6)*1.047]; [c.horn('faL',[(c.hx+d,c.hy-.05,c.hz+.06),(c.hx+d*1.3,c.hy-.17,c.hz+.12)],[.024,.002],HORN,5,m=True) for d in (-.05,0,.05)]
    def paint(v,N,Z,T): T*=.72+.5*fbm(v,8,4); s=(noise(v,7,9)>.74)&(Z[:,SEC]>.6); Z[s]*=.4; Z[s,DARK]+=.6
    c.paint=paint; return c.build()
def mummy():
    c=frame('mummy',.37); body(c,MAIN,.105,.13,MAIN,MAIN,MAIN,MAIN); c.ell('head',(0,2.0,.03),(.215,.24,.22),MAIN); c.ell('head',(0,1.9,.12),(.13,.1,.12),MAIN); c.cap('head',(-.12,2.03,.17),(.12,2.03,.17),.05,z=DARK,k=.008); c.ball('head',(.08,2.035,.225),.034,GLOW,m=True)
    c.horn('head',[(.235*np.sin(a),2.14+.03*np.cos(a),.03+.235*np.cos(a)) for a in np.linspace(0,6.283,15)],[.032]*15,HORN,5); c.horn('head',[(0,2.14,.26),(0,2.27,.31),(0,2.35,.26),(0,2.33,.32)],[.035,.045,.035,.004],HORN,6)
    c.cap('chest',(0,1.55,.0),(0,1.62,.0),.33,.24,HORN,k=.006,sq=(1,.5,.8)); c.ball('chest',(0,1.5,.24),.055,GLOW); panels(c,MEM,7,.27,1.03,.5); c.cap('hips',(0,1.02,0),(0,1.04,0),.275,z=HORN,k=.004,sq=(1,.17,.78)); c.horn('hips',[(0,1.0,.22),(0,.72,.28),(0,.45,.3)],[.09,.1,.07],HORN,5,flat=.2)
    for b in ('faL','shL'): x,y0,y1=(c.sh+.17,1.02,1.1) if b=='faL' else (.2,.25,.33); c.cap(b,(x,y0,.05 if b=='faL' else 0),(x-.01,y1,.03 if b=='faL' else 0),.105 if b=='faL' else .115,z=HORN,m=True,k=.004)
    [c.horn(b,[p,V(*p)+V(.02,-.16,-.02),V(*p)+V(.0,-.34,.04)],[.05,.045,.015],MAIN,4,flat=.15) for b,p in (('faL',(c.hx,.98,.0)),('faR',(-c.hx,1.1,-.05)),('head',(.1,1.85,-.18)),('uaR',(-c.sh-.05,1.4,-.08)))]
    x=-c.hx; y,q=c.hy-.02,c.hz; c.horn('faR',[(x,y,q-.12),(x,y,q+.4),(x,y+.12,q+.62),(x,y-.02,q+.88),(x,y-.2,q+.95)],[.03,.035,.075,.07,.003],HORN,6,flat=.25)
    def paint(v,N,Z,T): m=Z[:,MAIN]>.6; w=np.sin((v[:,1]*1.0+np.abs(v[:,0])*.35+fbm(v,2,2)*.12)*70); T[m]*=.74+.3*(w[m]>-.55)+.1*fbm(v,8,2)[m]
    c.paint=paint; c.res=.024; c.tris=4800; return c.build()
def pharaoh():
    c=frame('pharaoh',.4); body(c,MAIN,.11,.135,MAIN,MAIN,HORN,MAIN,.27,.37); skull(c,2.02,1.12,MAIN)
    c.ell('head',(0,2.12,-.03),(.29,.27,.28),SEC,k=.004); c.ell('head',(0,1.97,.2),(.2,.24,.2),sub=True,k=.01)
    for s in (1,-1): c.horn('head',[(s*.24,2.2,0),(s*.34,1.95,.04),(s*.32,1.7,.1),(s*.22,1.42,.2)],[.09,.12,.12,.07],SEC,7,flat=.55)
    c.horn('head',[(0,2.2,-.2),(0,1.9,-.3),(0,1.5,-.27)],[.13,.1,.06],SEC,7); c.horn('head',[(.27*np.sin(a),2.21,-.0+.27*np.cos(a)) for a in np.linspace(-1.7,1.7,9)],[.036]*9,HORN,5); c.horn('head',[(0,2.2,.27),(0,2.36,.33),(.0,2.46,.27),(0,2.45,.36)],[.045,.06,.045,.004],HORN,6); c.ball('head',(0,2.24,.31),.04,GLOW); c.horn('head',[(0,1.78,.22),(0,1.62,.28),(0,1.5,.27)],[.035,.04,.03],SEC,6)
    c.ell('chest',(0,1.6,.0),(.41,.13,.29),HORN,k=.006); c.ell('chest',(0,1.68,0),(.3,.08,.22),SEC,k=.004); c.ball('chest',(0,1.5,.27),(.08,.07,.04),GLOW); [c.horn('chest',[(s*.07,1.5,.27),(s*.2,1.56,.26),(s*.34,1.5,.2)],[.04,.055,.01],HORN,5,flat=.35) for s in (1,-1)]
    c.rock('uaL',(c.sh+.02,1.7,0),(.18,.11,.18),HORN,k=.004,seed=5,m=True); c.cap('faL',(c.sh+.16,1.0,.05),(c.sh+.14,1.14,.03),.115,.12,HORN,m=True,k=.004); c.cap('uaL',(c.sh+.08,1.42,0),(c.sh+.06,1.47,0),.125,z=HORN,m=True,k=.004)
    panels(c,MEM,9,.3,1.04,.62,tip=.09,back=False); c.cap('hips',(0,1.03,0),(0,1.05,0),.3,z=HORN,k=.004,sq=(1,.2,.78)); c.horn('hips',[(0,1.0,.24),(0,.7,.33),(0,.36,.36)],[.11,.13,.1],HORN,5,flat=.18); c.ball('hips',(0,1.03,.25),.05,GLOW); cape(c,MEM,.36,1.35,1.5); staff(c,'sun',HORN,2.15); c.cap('shL',(.2,.24,0),(.2,.36,.01),.13,.135,HORN,m=True,k=.004)
    def paint(v,N,Z,T): T*=.8+.35*fbm(v,8,2); m=(Z[:,SEC]>.6)&(v[:,1]>1.75); g=np.sin(v[:,1]*44)>.1; q=m&g; Z[q]=0; Z[q,HORN]=1
    c.paint=paint; c.res=.025; c.tris=5000; return c.build()
def knight(name='knight',wings=False):
    c=frame(name,.44,.026,5200,.03); body(c,MAIN,.125,.15,MAIN,MAIN,MAIN,DARK,.29,.38)
    c.ell('chest',(0,1.48,.05),(.38,.27,.26),MAIN,k=.02); c.horn('chest',[(0,1.72,.2),(0,1.5,.33),(0,1.2,.27)],[.02,.045,.02],HORN,5); c.ell('chest',(0,1.1,.02),(.26,.1,.21),DARK,k=.006); c.ball('chest',(0,1.52,.335),(.06,.07,.03),GLOW,n=6); c.cap('chest',(0,1.7,0),(0,1.78,0),.2,.16,DARK,k=.006)
    # miğfer
    c.ell('head',(0,2.02,.02),(.225,.25,.235),MAIN,k=.02); c.cap('head',(0,1.86,.08),(0,1.8,.12),.17,.12,MAIN,k=.04); c.cap('head',(-.12,2.0,.2),(.12,2.0,.2),.034,z=DARK,k=.004); c.horn('head',[(.025,1.985,.246),(.085,2.0,.243),(.15,2.035,.2)],[.01,.024,.004],GLOW,6,m=True); c.horn('head',[(0,2.24,.16),(0,2.06,.275),(0,1.9,.265),(0,1.76,.23)],[.03,.035,.03,.01],HORN,5)
    [c.horn('head',[(s*x,1.9,.235-x*.25),(s*x*.85,1.8,.215-x*.2)],[.012,.01],DARK,4) for x in (.05,.1) for s in (1,-1)]
    if not wings:
        c.horn('head',[(.17,2.15,.02),(.34,2.24,-.0),(.43,2.42,.03),(.38,2.6,.12)],[.075,.06,.04,.002],HORN,8,m=True); [c.horn('head',[(0,2.27-.03*i,.05-.11*i),(0,2.42-.05*i,-.06-.13*i)],[.05,.002],HORN,5,flat=.4) for i in range(3)]
    else:
        for i in range(4): c.horn('head',[(.22,2.06+.03*i,0),(.34+.02*i,2.2+.07*i,-.08),(.36+.01*i,2.34+.1*i,-.2)],[.05,.05,.004],HORN,5,m=True,flat=.25)
        c.horn('head',[(np.sin(a)*.3,2.52,np.cos(a)*.3-.02) for a in np.linspace(0,6.283,19)],[.022]*19,GLOW,5)
    # omuzluk
    for i,(r,y,o) in enumerate(((.225,1.74,.06),(.2,1.64,.1),(.17,1.55,.13))): c.ell('uaL',(c.sh+o,y,0),(r,r*.55,r*1.02),MAIN,k=.004,m=True)
    if not wings: [c.horn('uaL',[(c.sh+.08+d*.4,1.82,d),(c.sh+.18+d*.3,1.98,d*1.3),(c.sh+.2,2.14,d*1.6)],[.055,.04,.002],HORN,6,m=True) for d in (-.1,.05)]
    else: c.horn('uaL',[(c.sh-.1,1.86,0),(c.sh+.1,1.9,0),(c.sh+.27,1.76,0)],[.02,.04,.01],HORN,6,m=True)
    c.cap('faL',(c.sh+.185,.96,.06),(c.sh+.13,1.2,.02),.115,.14,MAIN,m=True,k=.006); c.horn('faL',[(c.sh+.24,1.15,0),(c.sh+.36,1.27,-.04)],[.05,.002],HORN,5,m=True); c.ell('shL',(.19,.54,.09),(.1,.11,.08),HORN,m=True,k=.006); c.cap('shL',(.2,.2,0),(.2,.42,.02),.12,.135,MAIN,m=True,k=.006)
    panels(c,MAIN,8,.3,1.05,.36,tip=.07,back=False); panels(c,MEM,8,.27,1.0,.58,tip=.05,back=False); c.cap('hips',(0,1.05,0),(0,1.07,0),.29,z=DARK,k=.004,sq=(1,.17,.78)); c.ball('hips',(0,1.06,.235),(.06,.06,.03),HORN,n=6); cape(c,MEM,.38,1.42,1.6,1 if not wings else 0)
    sword(c,1.55 if not wings else 1.35,.1,HORN,GLOW,two=True,guard=HORN)
    if wings:
        for k_,(ry,L,n) in enumerate(((.55,1.45,9),(.1,1.0,6))):
            if k_==0: c.bone2('w1',(.16,1.62,-.24),'chest'); c.bone2('w2',(.62,2.0,-.42),'w1'); c.horn('w1L',[(.14,1.6,-.24),(.4,1.9,-.38),(.62,2.0,-.42)],[.07,.065,.055],HORN,6,m=True); c.horn('w2L',[(.62,2.0,-.42),(.95,2.2,-.5),(1.2,2.15,-.52)],[.055,.045,.02],HORN,6,m=True)
        A,B_,D=V(.2,1.66,-.27),V(.62,2.0,-.42),V(1.2,2.15,-.52)
        for i in range(15):
            u=i/14; p=A+(B_-A)*u/.4 if u<.4 else B_+(D-B_)*(u-.4)/.6; ang=-1.45+u**1.5*1.25; L=.75+.75*np.sin(.5+u*2.0); d=V(np.cos(ang),np.sin(ang),-.12); d/=np.linalg.norm(d); b='w1L' if u<.4 else 'w2L'; c.horn(b,[p,p+d*L*.45,p+d*L*.88,p+d*L],[.05,.105,.095,.015],SEC,5,m=True,flat=.1,ref=(0,.0,1))
            c.horn(b,[p+V(0,.02,.03),p+d*L*.28+V(0,0,.03),p+d*L*.48+V(0,0,.02)],[.06,.095,.012],HORN,5,m=True,flat=.12,ref=(0,0,1))
    def paint(v,N,Z,T): m=Z[:,MAIN]>.6; T*=.8+.32*fbm(v,6,2); T*=1+.18*np.clip(N[:,1],0,1); e=noise(v,22,5); T[m]*=.92+.14*(e[m]>.55)
    c.paint=paint; return c.build()
def seraph(): return knight('seraph',True)
def hood(c,z=MAIN,y=2.0,face=DARK):
    c.ell('head',(0,y+.02,-.01),(.26,.28,.26),z,k=.03); c.cap('head',(0,y+.18,-.08),(0,y+.2,-.28),.15,.04,z,k=.08); c.ell('head',(0,y-.02,.22),(.17,.2,.14),face,sub=True,k=.03); c.ell('head',(0,y-.02,.08),(.17,.2,.135),face,k=.008); c.cap('chest',(0,1.62,0),(0,1.76,0),.29,.17,z,k=.04,sq=(1,.8,.85))
def rogue(name='rogue',bow=False):
    c=frame(name,.36); body(c,MAIN,.095,.12,DARK if not bow else SEC,DARK,DARK,SEC,.25,.32)
    if bow: c.ell('head',(0,2.0,.03),(.215,.235,.22),SEC); c.ell('head',(0,1.93,.2),(.045,.05,.05),SEC,k=.03); eyes(c,'head',(.08,2.02,.215),.028); c.horn('head',[(.03,2.09,.235),(.13,2.115,.2)],[.018,.014],DARK,5,m=True); c.cap('head',(0,1.88,.08),(0,1.84,.1),.175,.15,MEM,k=.006); c.cap('head',(0,2.12,0),(0,2.2,-.03),.235,.17,MAIN,k=.006,sq=(1,.8,1)); [c.horn('head',[(.2,2.12,-.05-.05*i),(.3,2.3+.05*i,-.12-.07*i),(.32,2.48+.05*i,-.24-.08*i)],[.02,.055,.004],HORN if i%2 else GLOW,5,flat=.2) for i in range(3)]; c.horn('head',[(.18,1.98,.02),(.33,2.05,-.04),(.42,2.1,-.1)],[.07,.05,.003],SEC,5,m=True,flat=.4)
    else: hood(c); c.horn('head',[(.03,1.99,.2),(.085,2.01,.21),(.145,2.05,.17)],[.008,.026,.004],GLOW,6,m=True); c.cap('head',(-.09,1.87,.13),(.09,1.87,.13),.075,z=MEM,k=.008)
    c.horn('chest',[(-.3,1.68,.12),(0,1.4,.235),(.24,1.1,.17)],[.04,.045,.04],DARK,5,flat=.5); [c.horn('chest',[(-.12+i*.11,1.51-i*.1,.235),(-.09+i*.11,1.4-i*.1,.265)],[.03,.028],HORN,5) for i in range(3)]; c.cap('hips',(0,1.04,0),(0,1.06,0),.265,z=DARK,k=.004,sq=(1,.18,.78)); c.ball('hips',(0,1.05,.21),(.05,.05,.025),HORN,n=6); [c.rock('hips',(s*.24,.95,.08),(.07,.09,.07),DARK,k=.003,seed=6) for s in (1,-1)]; panels(c,MAIN,8,.26,1.02,.42,tip=.03,back=False)
    c.cap('faL',(c.sh+.18,.98,.06),(c.sh+.14,1.16,.03),.092,.105,DARK,m=True,k=.005); c.rock('uaL',(c.sh+.03,1.7,0),(.15,.09,.15),DARK,k=.004,seed=7,m=True); cape(c,MEM,.3,1.15 if not bow else .8,1.45,1)
    if not bow: [sword(c,.62,.055,HORN,None,b) for b in ('faR','faL')]; [c.horn('chest',[(s*.24,1.75,-.27),(-s*.1,1.2,-.34)],[.035,.028],DARK,5) for s in (1,-1)]
    else:
        x,y,q=c.hx,c.hy,c.hz+.06; P=[(x,y+.72,q-.1),(x,y+.62,q+.06),(x,y+.34,q+.14),(x,y,q+.02),(x,y-.34,q+.14),(x,y-.62,q+.06),(x,y-.72,q-.1)]; c.horn('faL',P,[.014,.026,.034,.036,.034,.026,.014],DARK,6); c.horn('faL',[P[0],P[-1]],[.006,.006],HORN,3)
        c.horn('chest',[(-.05,1.25,-.3),(.22,1.82,-.34)],[.095,.1],DARK,8); [c.horn('chest',[(.2+dx,1.75,-.34+dz),(.26+dx*1.3,1.98,-.36+dz)],[.012,.012],HORN,4) or c.horn('chest',[(.25+dx*1.2,1.92,-.36+dz),(.28+dx*1.3,2.05,-.36+dz)],[.04,.03],GLOW,4,flat=.2) for dx,dz in ((-.04,0),(.03,.03),(.02,-.04))]
    c.paint=cloth(); return c.build()
def archer(): return rogue('archer',True)
def lich():
    c=frame('lich',.38,.027,5000); c.cap('chest',(0,1.0,0),(0,1.5,0),.23,.27,sq=(1,1,.8)); c.ell('chest',(0,1.52,0),(.35,.2,.24)); c.cap('chest',(0,1.62,-.02),(0,1.85,0),.055,z=HORN); robe(c); c.cap('thL',(.14,.9,0),(.17,.5,0),.08,m=True); c.cap('shL',(.17,.5,0),(.18,.12,.02),.07,.06,DARK,m=True); c.ell('ftL',(.18,.06,.08),(.07,.05,.13),DARK,m=True); skull(c,2.04,1.18)
    c.horn('head',[(.235*np.sin(a),2.2,.02+.24*np.cos(a)) for a in np.linspace(0,6.283,17)],[.034]*17,SEC,5); [c.horn('head',[(.235*np.sin(a),2.2,.02+.24*np.cos(a)),(.28*np.sin(a),2.34,.02+.285*np.cos(a)),(.3*np.sin(a),2.44+(.12 if i%2==0 else 0),.02+.3*np.cos(a))],[.05,.036,.002],SEC,5) for i,a in enumerate(np.arange(8)*.785)]; c.ball('head',(0,2.23,.28),.042,GLOW)
    c.cap('uaL',(c.sh,1.6,0),(c.sh+.13,1.27,.01),.12,.12,m=True); c.cap('faL',(c.sh+.13,1.27,.01),(c.sh+.18,.98,.07),.12,.17,m=True); c.cap('faL',(c.sh+.18,.98,.07),(c.hx,c.hy+.02,c.hz),.04,z=HORN,m=True,k=.006); c.ell('faL',(c.hx,c.hy,c.hz),(.055,.065,.06),HORN,m=True,k=.02); [c.horn('faL',[(c.hx+d,c.hy-.02,c.hz+.05),(c.hx+d*1.4,c.hy-.05,c.hz+.13),(c.hx+d*1.3,c.hy-.13,c.hz+.16)],[.02,.017,.003],HORN,5,m=True) for d in (-.045,-.015,.015,.045)]
    for i,a in enumerate(np.linspace(-2.6,2.6,9)): p=V(np.sin(a)*.27,1.66,-.02-np.cos(a)*.2); c.horn('chest',[p,p+V(np.sin(a)*.12,.2,-.05-np.cos(a)*.08),p+V(np.sin(a)*.17,.42-.08*abs(a)/2.6,-.03-np.cos(a)*.1)],[.09,.075,.004],MEM,5,flat=.25)
    [c.horn('uaL',[(c.sh+.02,1.68,d),(c.sh+.15,1.86,d*1.3),(c.sh+.18,2.04,d*1.4)],[.06,.045,.002],HORN,6,m=True) for d in (-.07,.07)]; c.horn('chest',[(0,1.6,.2),(0,1.2,.23),(0,.98,.25)],[.07,.08,.08],SEC,5,flat=.3); c.ball('chest',(0,1.5,.25),.06,GLOW); c.cap('hips',(0,1.03,0),(0,1.05,0),.25,z=SEC,k=.004,sq=(1,.18,.85)); staff(c,'skull',DARK,2.2); cape(c,MEM,.34,1.42,1.6,1)
    c.paint=cloth(6,.4); return c.build()
def witch():
    c=frame('witch',.32,.027,4800); c.cap('chest',(0,1.02,0),(0,1.45,0),.2,.22,sq=(1,1,.8)); c.ell('chest',(0,1.48,.02),(.28,.18,.2)); c.cap('chest',(0,1.6,0),(0,1.8,.04),.075,z=HORN); robe(c,MAIN,.4,MEM); c.cap('thL',(.14,.9,0),(.17,.5,0),.08,m=True); c.cap('shL',(.17,.5,0),(.18,.12,.02),.07,.06,DARK,m=True); c.cap('ftL',(.18,.06,.02),(.19,.07,.24),.07,.03,DARK,m=True)
    c.ell('head',(0,1.98,.06),(.2,.21,.2),HORN); c.cap('head',(0,1.97,.24),(0,1.89,.42),.05,.018,HORN,k=.03); c.horn('head',[(0,1.8,.2),(0,1.75,.27),(0,1.76,.33)],[.07,.05,.01],HORN,6); eyes(c,'head',(.085,2.02,.225),.032); c.horn('head',[(.03,2.06,.25),(.14,2.12,.2)],[.018,.01],DARK,5,m=True); c.horn('head',[(-.09,1.855,.235),(0,1.835,.262),(.09,1.865,.235)],[.008,.018,.008],DARK,5); c.ball('head',(.05,1.95,.33),.018,HORN,n=5)
    [c.horn('head',[(np.sin(a)*.18,2.1,.02+np.cos(a)*.17),(np.sin(a)*.27,1.85,np.cos(a)*.22),(np.sin(a)*.3,1.55-.05*(i%2),np.cos(a)*.24)],[.07,.075,.01],SEC,5,flat=.5) for i,a in enumerate(np.linspace(1.15,5.13,10))]
    c.ell('head',(0,2.17,.03),(.46,.04,.44),MEM,k=.01); c.cap('head',(0,2.18,.02),(0,2.5,-.05),.22,.12,MEM,k=.03); c.cap('head',(0,2.5,-.05),(.05,2.72,-.18),.12,.065,MEM,k=.03); c.cap('head',(.05,2.72,-.18),(.13,2.76,-.36),.065,.015,MEM,k=.03); c.cap('head',(0,2.215,.02),(0,2.25,.015),.235,.225,SEC,k=.004,sq=(1,.5,1)); c.ball('head',(0,2.24,.24),(.05,.05,.025),GLOW,n=6)
    c.cap('uaL',(c.sh,1.58,0),(c.sh+.13,1.27,.01),.1,.1,m=True); c.cap('faL',(c.sh+.13,1.27,.01),(c.sh+.18,.98,.07),.1,.15,m=True); c.cap('faL',(c.sh+.18,.98,.07),(c.hx,c.hy+.02,c.hz),.04,z=HORN,m=True,k=.006); c.ell('faL',(c.hx,c.hy,c.hz),(.055,.065,.06),HORN,m=True,k=.02); [c.horn('faL',[(c.hx+d,c.hy-.02,c.hz+.05),(c.hx+d*1.4,c.hy-.05,c.hz+.13),(c.hx+d*1.3,c.hy-.14,c.hz+.17)],[.019,.016,.002],HORN,5,m=True) for d in (-.045,-.015,.015,.045)]
    c.cap('hips',(0,1.02,0),(0,1.05,0),.225,z=SEC,k=.004,sq=(1,.22,.85)); [c.rock('hips',(s*.22,.92,.08),(.055,.08,.055),GLOW if s>0 else DARK,k=.003,seed=6) for s in (1,-1)]; staff(c,'crook',DARK,2.05); cape(c,MEM,.28,1.0,1.5,1); c.paint=cloth(7,.35); return c.build()
def cultist():
    c=frame('cultist',.34,.027,4600); c.cap('chest',(0,1.02,0),(0,1.45,0),.22,.24,sq=(1,1,.8)); c.ell('chest',(0,1.5,0),(.32,.19,.22)); robe(c,MAIN,.42,MEM); c.cap('thL',(.14,.9,0),(.17,.5,0),.08,m=True); c.cap('shL',(.17,.5,0),(.18,.12,.02),.07,.06,DARK,m=True); c.ell('ftL',(.18,.06,.08),(.075,.05,.14),DARK,m=True); hood(c); c.ball('head',(.075,2.01,.2),(.032,.036,.025),GLOW,m=True)
    c.ell('head',(0,1.95,.19),(.135,.17,.05),HORN,k=.004); [c.horn('head',[(.04,2.0,.245),(.08,2.02,.245),(.12,2.055,.215)],[.01,.026,.004],GLOW,5,m=True)]; c.horn('head',[(0,2.08,.24),(0,1.85,.25)],[.012,.012],DARK,4); c.horn('head',[(.12,2.2,.05),(.26,2.34,.0),(.28,2.52,.08)],[.055,.04,.002],HORN,6,m=True)
    c.cap('uaL',(c.sh,1.6,0),(c.sh+.13,1.27,.01),.11,.11,m=True); c.cap('faL',(c.sh+.13,1.27,.01),(c.sh+.18,.98,.07),.11,.16,m=True); c.ell('faL',(c.hx,c.hy+.01,c.hz),(.065,.075,.07),SEC,m=True,k=.02); [c.cap('faL',(c.hx+d,c.hy-.02,c.hz+.06),(c.hx+d*.6-.02,c.hy-.07,c.hz+.02),.026,z=SEC,m=True,k=.012) for d in (-.04,0,.04)]
    c.horn('chest',[(0,1.58,.21),(0,1.2,.23),(0,.98,.24)],[.07,.08,.08],MEM,5,flat=.3); c.horn('chest',[(-.2,1.7,.1),(0,1.42,.26),(.2,1.7,.1)],[.016,.02,.016],HORN,5); c.ball('chest',(0,1.38,.285),(.05,.06,.025),GLOW,n=6); c.cap('hips',(0,1.03,0),(0,1.05,0),.24,z=MEM,k=.004,sq=(1,.2,.85)); staff(c,'orb',DARK,1.95); c.paint=cloth(6,.36); return c.build()
def dwarf():
    c=frame('dwarf',.42,.027,4600,.05,.72); c.hx,c.hy,c.hz=.6,.62,.14
    c.bones=[(n,V(p[0],p[1]*.8,p[2]),q) for n,p,q in c.bones]
    c.ell('hips',(0,.74,0),(.31,.17,.25),DARK); c.ell('chest',(0,.98,.05),(.36,.27,.31),MAIN); c.ell('chest',(0,1.22,0),(.41,.21,.28),MAIN); c.ell('uaL',(.43,1.27,0),(.18,.16,.18),MAIN,m=True); c.cap('uaL',(.43,1.27,0),(.55,1.0,.02),.135,.12,SEC,m=True); c.cap('faL',(.55,.99,.02),(.6,.72,.1),.135,.105,DARK,m=True,k=.01); c.ell('faL',(.6,.62,.14),(.1,.1,.1),SEC,m=True,k=.02); [c.cap('faL',(.6+d,.6,.22),(.6+d*.5-.02,.54,.16),.036,z=SEC,m=True,k=.015) for d in (-.055,0,.055)]
    c.cap('thL',(.17,.7,0),(.2,.42,.02),.16,.13,DARK,m=True); c.cap('shL',(.2,.4,.02),(.21,.12,0),.125,.12,DARK,m=True); c.cap('ftL',(.21,.09,-.03),(.23,.08,.18),.11,.1,MAIN,m=True,k=.02); c.cap('shL',(.21,.24,0),(.21,.32,.01),.14,.15,HORN,m=True,k=.004)
    c.ell('head',(0,1.6,.05),(.23,.22,.22),SEC); c.ell('head',(0,1.56,.27),(.065,.06,.07),SEC,k=.02); eyes(c,'head',(.085,1.63,.235),.027); c.horn('head',[(.02,1.685,.26),(.1,1.72,.25),(.18,1.69,.18)],[.02,.036,.01],MEM,5,m=True)
    [c.horn('head',[(np.sin(a)*.19,1.52,.05+np.cos(a)*.19),(np.sin(a)*.25,1.28,.1+np.cos(a)*.24),(np.sin(a)*.14,.94+.07*abs(a),.2+np.cos(a)*.16)],[.085,.09,.01],MEM,6,flat=.6) for a in np.linspace(-1.35,1.35,9)]; [c.horn('head',[(s*.02,1.5,.29),(s*.14,1.47,.3),(s*.26,1.5,.22)],[.035,.05,.004],MEM,5) for s in (1,-1)]; [c.horn('head',[(s*.09,1.12,.38),(s*.1,.98,.38)],[.055,.05],HORN,6) for s in (1,-1)]
    c.cap('head',(0,1.72,.03),(0,1.82,.02),.26,.19,MAIN,k=.006,sq=(1,.85,1)); c.ell('head',(0,1.7,.03),(.285,.045,.285),HORN,k=.004); c.horn('head',[(0,1.7,.3),(0,1.88,.24),(0,2.02,.05),(0,1.9,-.18)],[.03,.04,.045,.02],HORN,5); c.horn('head',[(.24,1.76,.03),(.4,1.84,.02),(.45,2.02,.08)],[.07,.05,.002],HORN,7,m=True)
    for r,y in ((.21,1.36),(.18,1.27)): c.ell('uaL',(.47,y,0),(r,r*.5,r),HORN if r>.2 else MAIN,m=True,k=.004)
    c.cap('hips',(0,.8,0),(0,.83,0),.34,z=DARK,k=.004,sq=(1,.2,.85)); c.ball('hips',(0,.815,.29),(.08,.07,.03),HORN,n=8); panels(c,MAIN,8,.33,.78,.32,tip=.08)
    x=-.6; c.horn('faR',[(x,.62,-.25),(x,.62,.95)],[.034,.034],DARK,6); [c.horn('faR',[(x,.62,.85),(x,.62+s*.2,.9),(x,.62+s*.42,.76)],[.075,.065,.004],HORN,7) for s in (1,-1)]; c.rock('faR',(x,.62,.87),(.075,.09,.09),HORN,k=.003,seed=3)
    c.paint=coat(7,.28,3,.05,(1,1,1)); return c.build()
def chief():
    c=hum('chief',.48,.34,.17,.18,belly=.05,armz=SEC); c.pr=[dict(q,z=SEC) if q['b'] in('uaL','uaR','chest') else dict(q,z=DARK) if q['b'][:2] in('th','sh','ft','hi') else q for q in c.pr]
    c.ell('head',(0,2.04,.1),(.21,.23,.21),SEC); c.ell('head',(0,2.03,.31),(.05,.055,.06),SEC,k=.03); c.ell('head',(0,2.12,.25),(.17,.04,.06),SEC,k=.03); eyes(c,'head',(.08,2.065,.29),.027); c.horn('head',[(.02,2.125,.31),(.16,2.16,.23)],[.022,.012],MEM,5,m=True); [c.horn('head',[(np.sin(a)*.18,1.97,.1+np.cos(a)*.17),(np.sin(a)*.21,1.8,.12+np.cos(a)*.2),(np.sin(a)*.1,1.55+.06*abs(a),.2+np.cos(a)*.14)],[.075,.08,.01],MEM,6,flat=.6) for a in np.linspace(-1.4,1.4,8)]
    [c.horn('head',[(np.sin(a)*.17,2.2,.06+np.cos(a)*.16),(np.sin(a)*.27,2.0,np.cos(a)*.24),(np.sin(a)*.29,1.72-.05*(i%2),-.05+np.cos(a)*.22)],[.08,.08,.01],MEM,5,flat=.5) for i,a in enumerate(np.linspace(1.4,4.88,9))]; c.cap('head',(0,2.17,.08),(0,2.22,.07),.225,.2,MAIN,k=.004,sq=(1,.6,1)); c.horn('head',[(.04,2.05,.345),(.13,1.95,.3)],[.008,.008],GLOW,4)
    c.horn('head',[(.18,2.22,.06),(.37,2.3,.04),(.5,2.42,.12),(.5,2.6,.24)],[.075,.06,.042,.002],HORN,8,m=True)
    for i in range(16): a=i*.3927; tufts(c,'chest',[((np.sin(a)*.4,1.82,np.cos(a)*.22),(np.sin(a)*.8,-.5,np.cos(a)*.7))],.24,.13,MEM); 
    [tufts(c,'uaL',[((c.sh+.05+np.sin(a)*.14,1.84,np.cos(a)*.17),(np.sin(a)*.5+.4,-.6,np.cos(a)*.7))],.24,.12,MEM,m=True,flat=.55) for a in np.arange(6)*1.047]
    c.horn('chest',[(-.4,1.8,.18),(0,1.45,.36),(.32,1.12,.3)],[.05,.06,.05],MAIN,6,flat=.4); c.ball('chest',(-.02,1.46,.4),(.075,.075,.03),HORN,n=8); loin(c,MAIN,10,.36,.46); c.cap('faL',(c.sh+.25,.9,.07),(c.sh+.21,1.14,.02),.145,.17,MAIN,m=True,k=.006); [c.horn('faL',[(c.sh+.3,1.0+i*.1,.03),(c.sh+.44,1.04+i*.1,.0)],[.035,.002],HORN,5,m=True) for i in range(2)]; c.cap('shL',(.25,.2,0),(.25,.38,.01),.15,.17,MAIN,m=True,k=.006); cape(c,MEM,.42,1.25,1.4,1,1.78,-.27)
    for sgn,b in ((-1,'faR'),(1,'faL')):
        x=sgn*(c.sh+.28); c.horn(b,[(x,.72,-.3),(x,.76,.95)],[.036,.036],DARK,6); c.horn(b,[(x,.76,.76),(x,.96,.8),(x,1.14,.78)],[.09,.19,.25],HORN,8,flat=.12); c.horn(b,[(x,.72,.78),(x,.56,.76)],[.06,.004],HORN,6)
    c.tris=5200; c.paint=coat(7,.26,3,.08,(1,1,1)); return c.build()
