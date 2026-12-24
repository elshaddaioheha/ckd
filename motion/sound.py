"""Synthesises the soundtrack: five-string bass, light kit, key clicks at the film's exact typing times."""
import json,sys,numpy as np,wave
OUT=sys.argv[1];SR=48000;D=32;N=SR*D;rs=np.random.RandomState(5)
keys=json.load(open(OUT+'/keys.json'));E=dict(card=19.574,name=20.308,ring=20.603,av=21.151,btn=22.349)
bus=np.zeros((N,2));rev=np.zeros(N)
def add(x,t,g=1,pan=0,send=0):
    a=int(t*SR);x=x[:max(0,N-a)]*g
    bus[a:a+len(x),0]+=x*np.sqrt((1-pan)/2)*1.414;bus[a:a+len(x),1]+=x*np.sqrt((1+pan)/2)*1.414;rev[a:a+len(x)]+=x*send
def lp(x,f):  # FFT low-pass, gentle slope
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(q/f)**4),len(x))
def hp(x,f):return x-lp(x,f)
T=lambda d:np.arange(int(d*SR))/SR
hz=lambda m:440*2**((m-69)/12)
def bass(m,d,bright=1.):
    t=T(d+.12);f=hz(m);x=np.zeros_like(t)
    for h in range(1,22):
        if f*h>5000:break
        x+=np.sin(2*np.pi*f*h*t*(1+.00006*h*h))*np.sin(np.pi*h*.23)/h**1.05*np.exp(-t*(1.1+.55*h/bright))
    x+=lp(rs.randn(len(t)),2600)*np.exp(-t*140)*.5
    x*=np.minimum(1,t/.003)*np.clip((d+.12-t)/.1,0,1);return np.tanh(x*1.5)*.6
def kick():t=T(.32);return np.sin(2*np.pi*(46*t+34*(1-np.exp(-t*28))/9))*np.exp(-t*11)
def hat(d=.05):t=T(d*3);return hp(rs.randn(len(t)),7000)*np.exp(-t/d*1.6)
def snap():t=T(.2);return (hp(lp(rs.randn(len(t)),6000),900)*np.exp(-t*26)+.5*np.sin(2*np.pi*190*t)*np.exp(-t*34))
def whoosh(d,up=True):
    t=T(d);n=rs.randn(len(t));a=lp(n,700);b=hp(lp(n,5000),700);k=t/d;e=k**2.5 if up else np.sin(np.pi*k)**2
    return (a*(1-k)+b*k*.8)*e
def key(kind):
    t=T(.09);f=rs.uniform(1700,2900);x=hp(rs.randn(len(t)),2200)*np.exp(-t*420)*.55+np.sin(2*np.pi*f*t)*np.exp(-t*260)*.18
    lo=dict(key=210,space=140,enter=120,mouse=320)[kind]*rs.uniform(.92,1.08);x+=np.sin(2*np.pi*lo*t)*np.exp(-t*75)*(.7 if kind=='enter' else .4)
    if kind!='key':b=int(.045*SR);x[b:]+=.5*x[:-b]
    return x
def bell(m,d=1.4):t=T(d);f=hz(m);return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*4)+.15*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*14))*np.exp(-t*3.6)*np.minimum(1,t/.002)
for t,k in keys:add(key(k),t,{'key':.42,'space':.38,'enter':.6,'mouse':.75}[k]*rs.uniform(.75,1.1),rs.uniform(-.25,.25),.05)
# room tone / drone
t=T(3.1);add((np.sin(2*np.pi*hz(28)*t)+.5*np.sin(2*np.pi*hz(40)*t)+.25*np.sin(2*np.pi*hz(47)*t))*np.minimum(1,t/1.5)*np.clip((3.1-t)/.1,0,1),0,.13)
# groove: 2-bar riff in E minor, dropping to the low B string; (step16, midi, length in 16ths)
R=[(0,28,3),(3,40,1),(4,28,1),(6,31,2),(8,33,3),(11,45,1),(12,33,1),(14,34,1),(15,35,1),
   (16,28,3),(19,40,1),(20,28,1),(22,38,2),(24,23,4),(28,26,2),(30,27,2)]
def groove(a,b,g=1.):
    for bar in np.arange(3,30,4.):
        for s,m,l in R:
            x=bar+s*.125
            if a-1e-6<=x<b:add(bass(m,l*.125*.95),x,.44*g,0,.04)
groove(3,8.2,.85);groove(9,17.9);groove(24,27)
for x in np.arange(3,27,.5):
    i=round((x-3)*2)
    if x<8.2 or 18<=x<23:add(hat(.025),x+.25,.035,.3);continue
    if x<9 or 23<=x<24:continue
    if i%2==0:add(kick(),x,.6)
    elif x>=13:add(snap(),x,.17,0,.25)
    for h,g in((0,.03),(.25,.07),(.375,.03)):add(hat(.03),x+h,g,.3)
# transitions
add(whoosh(.55),2.45,.22,0,.2);add(kick(),3,.8,0,.2)
add(whoosh(1.0),8.05,.6,0,.2);add(kick(),9.05,.9,0,.3);add(bell(64),9.05,.14,0,.6)
for x,m in((9.95,64),(10.45,67),(11.45,71),(12.2,76)):add(bell(m,1),x,.09,.35,.4)   # worker picks up a job
t=T(.3);add(np.sign(np.sin(2*np.pi*72*t))*np.exp(-t*9),11.1,.13,.4,.2)               # heartbeat lost
for x in(12.75,13.8,14.8,15.8,16.8,17.85):add(whoosh(.45,False),x,.2,(-1)**int(x)*.3,.1)
# the build: each part of the hero gets a note, bass holds underneath
for x,m in((18,28),(19,28),(20,31),(21,33),(22,35)):add(bass(m,.9,1.4),x,.42,0,.08)
for k,m in(('card',64),('name',67),('ring',71),('av',76),('btn',79)):add(bell(m),E[k]+.03,.16,0,.5);add(kick(),E[k]+.03,.35)
add(whoosh(1.05),22.97,.65,0,.2);add(kick(),24,1,0,.3)
for m in(52,59,64,67):add(bell(m,2.5),24,.08,0,.6)
add(whoosh(.7,False),27.0,.25,0,.3)
add(bass(23,2.9,1.6),29,.5,0,.15);add(bass(35,2.9,1.6),29,.2,0,.2)
for i,m in enumerate((64,71,76,78)):add(bell(m,2.6),29+i*.09,.09,(i-1.5)*.25,.7)
# small room
L=int(1.5*SR);tt=np.arange(L)/SR
for c in(0,1):
    ir=lp(rs.randn(L),5200)*np.exp(-tt*4.5)*.035;n=2**int(np.ceil(np.log2(N+L)));bus[:,c]+=np.fft.irfft(np.fft.rfft(rev,n)*np.fft.rfft(ir,n),n)[:N]
bus*=np.clip((D-np.arange(N)/SR)/.35,0,1)[:,None]
bus=np.tanh(bus/np.abs(bus).max()*1.5);bus*=.89/np.abs(bus).max()
w=wave.open(OUT+'/sound.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((bus*32767).astype('<i2').tobytes());w.close()
