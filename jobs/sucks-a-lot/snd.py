import numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt
SR=48000; rg=np.random.default_rng(3)
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
class Mix:
    def __init__(s,d): s.d=d; s.a=np.zeros((int(d*SR),2))
    def add(s,t,x,g=1,pan=0):
        i=int(t*SR); 
        if i<0: x=x[-i:]; i=0
        x=x[:max(0,len(s.a)-i)]
        s.a[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.41; s.a[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.41
def tt(d): return np.arange(int(d*SR))/SR
def env(pts,d): return np.interp(tt(d),[p[0] for p in pts],[p[1] for p in pts])
def vacuum(d):
    t=tt(d); n=rg.standard_normal(len(t)); w=1+.012*np.sin(2*np.pi*.7*t); ph=2*np.pi*np.cumsum(118*w)/SR
    hum=sum(np.sin(k*ph+k)/k**.8 for k in (1,2,3,4,6,9)); whine=np.sin(ph*11.02)*.10+np.sin(ph*17.03)*.05
    return .22*hum*.5+bp(n,250,3200)*.55+bp(n,3500,9000)*.18+whine
def paw(): t=tt(.07); return bp(rg.standard_normal(len(t)),300,1800)*np.exp(-t*75)+np.sin(2*np.pi*120*t)*np.exp(-t*60)*.5
def thump(f=70,d=.3): t=tt(d); return np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*22))/22*4))*np.exp(-t*14)+lp(rg.standard_normal(len(t)),500)*np.exp(-t*30)*.8
def rustle(d=.18): t=tt(d); return bp(rg.standard_normal(len(t)),700,5200)*np.sin(np.pi*t/d)**1.5*(1+.6*np.sin(2*np.pi*31*t))
def whoosh(d=.35): t=tt(d); return bp(rg.standard_normal(len(t)),350,1700)*np.sin(np.pi*t/d)**2
def card(d=.12): t=tt(d); return bp(rg.standard_normal(len(t)),180,1100)*np.exp(-t*26)+thump(95,d)*.6
def pop(): t=tt(.12); return np.sin(2*np.pi*(300*t+2600*t*t))*np.exp(-t*24)+bp(rg.standard_normal(len(t)),600,5000)*np.exp(-t*45)*.6
def snore(d=1.0): t=tt(d); e=np.sin(np.pi*t/d)**2; return bp(rg.standard_normal(len(t)),110,650)*e*(.6+.4*np.sign(np.sin(2*np.pi*27*t)))*1.0
def mid(m): return 440*2**((m-69)/12)
def pluck(m,d=.5): f=mid(m); t=tt(d); return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*3.98*f*t)*np.exp(-t*22)+.18*np.sin(2*np.pi*2*f*t))*np.exp(-t*8)*np.minimum(1,t*500)
def bass(m,d=.45): f=mid(m); t=tt(d); return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*5)*np.minimum(1,t*200)
def bell(m,d=1.6): f=mid(m); t=tt(d); return (np.sin(2*np.pi*f*t)+.25*np.sin(2*np.pi*2.76*f*t)*np.exp(-t*5))*np.exp(-t*3)
def shaker(): t=tt(.05); return bp(rg.standard_normal(len(t)),5000,12000)*np.exp(-t*70)
def tune(m,a,b,bpm,mel,bs,g=.16,sh=0,fn=pluck):
    s=60/bpm/2; i=0; t=a
    while t<b-.05:
        x=mel[i%len(mel)]
        if x: m.add(t,fn(x),g,.25*(-1)**i)
        if i%2==0 and bs: m.add(t,bass(bs[(i//2)%len(bs)]),g*1.25)
        if sh and i%2: m.add(t,shaker(),sh,.3)
        i+=1; t+=s
sneak=[57,0,60,0,64,0,63,0,57,0,60,62,64,0,56,0]; sb=[45,45,40,40]
happy=[72,0,76,79,0,76,79,84,74,0,77,81,0,77,79,74]; hb=[48,55,53,55]
lull=[76,0,79,0,84,0,79,0,77,0,81,0,79,0,76,0]; lb=[48,52,53,48]
def room(m): 
    n=lp(rg.standard_normal(len(m.a)),900)*.012; m.a+=n[:,None]
def steps(m,a,b,per,g=.5,p0=0,p1=0):
    t=a
    while t<b: m.add(t+rg.uniform(-.01,.01),paw(),g*rg.uniform(.75,1.1),p0+(p1-p0)*(t-a)/(b-a)); t+=per
def rev():
    m=Mix(11.5); room(m); v=vacuum(4.7)*env([(0,0),(.12,.35),(1.1,1),(2.2,1),(2.78,.8),(2.95,.12),(3.8,.03),(4.5,0)],4.7); m.add(0,v,.5)
    m.add(.9,whoosh(),.5); m.add(1.16,thump(),.6); steps(m,1.2,2.2,.085,.6,0,-.8)
    tune(m,2.95,6.98,104,sneak,sb,.17); m.add(3.55,thump(85,.25),.7,.3); m.add(3.5,rustle(),.45,.3); steps(m,3.35,3.7,.12,.3,-.6,-.3)
    steps(m,4.75,6.05,.2,.33,-.5,0); 
    for q in(6.3,6.45,6.6):m.add(q,rustle(.09),.25)
    m.add(7.0,whoosh(.4),.8); m.add(7.4,thump(60,.4),1.0); tune(m,7.4,9.08,138,happy,hb,.2,.12)
    for i in range(9): m.add(7.5+i*.15,rustle(.14),.65,.4*(-1)**i)
    tune(m,9.2,11.5,84,lull,lb,.15,0,bell)
    m.add(9.5,snore(),.32); m.add(10.75,snore(.75),.26)
    for q in(10.35,10.55,10.75):m.add(q,rustle(.1),.15,-.4)
    return m
def bxx():
    m=Mix(10.5); room(m); tune(m,0,4.95,96,sneak,sb,.15)
    for a,b in((.25,.95),(1.6,2.4),(4.3,4.95)):
        t=a
        while t<b: m.add(t,card(),.85*rg.uniform(.7,1),rg.uniform(-.3,.3)); t+=.085
    m.add(2.85,whoosh(.3),.3); m.add(3.05,rustle(.25),.4); m.add(3.55,card(),.25); m.add(3.95,card(),.25); m.add(4.2,whoosh(.25),.4)
    m.add(5.0,pop(),1.0); m.add(5.02,thump(65,.4),.8); m.add(5.05,whoosh(.5),.6); m.add(5.05,bell(84),.2); m.add(5.12,bell(88),.18); m.add(5.19,bell(91),.18)
    tune(m,5.2,10.5,132,happy,hb,.18,.11); 
    for q in(5.75,6.55,7.45):m.add(q,rustle(.15),.3)
    steps(m,8.25,9.75,.21,.5,-.5,.1)
    for i in range(6):m.add(8.3+i*.3,rustle(.12),.2,.2)
    return m
def res():
    m=Mix(11.8); room(m); v=vacuum(9.2)*env([(0,.2),(1.2,.55),(2.5,1),(2.65,.5),(4.5,.55),(4.65,.9),(6.4,1),(7.7,.75),(7.9,.16),(8.7,.05),(9.2,0)],9.2); m.add(0,v,.48)
    tune(m,0,4.55,112,[45,0,45,46,0,45,0,44],[33,33],.15); 
    t=0.1
    while t<4.5: m.add(t,thump(48,.22),.5); m.add(t+.17,thump(44,.2),.35); t+=.62
    m.add(2.65,whoosh(.3),.35); m.add(3.5,whoosh(.2),.35); m.add(4.0,whoosh(.25),.45)
    tune(m,4.6,7.75,150,[64,0,67,69,0,67,72,0],[40,40,45,47],.2,.14); steps(m,4.6,5.7,.085,.65,-.9,0); m.add(5.85,rustle(.3),.8); m.add(5.95,whoosh(.35),.7); steps(m,6.2,7.6,.085,.65,0,-.9)
    tune(m,7.9,11.8,88,lull,lb,.17,0,bell)
    for q in(8.4,8.95,9.4):m.add(q,rustle(.16),.25)
    m.add(10.4,snore(),.3); return m
for n,f in(('revenge',rev),('box',bxx),('rescue',res)):
    a=f().a; k=int(.25*SR); a[-k:]*=np.linspace(1,0,k)[:,None]; a/=np.abs(a).max()*1.05; sf.write(n+'.wav',a,SR)
