#!/usr/bin/env python3
"""Generate the sound-library-sfx core library: 100% original procedural
foley (deterministic seed), dedicated CC0. No third-party recordings.
Usage: python3 synth_library.py [library_dir]"""
import json, math, os, sys, wave
import numpy as np

SR = 48000
rng = np.random.default_rng(20261219)

def t(d): return np.arange(int(SR*d))/SR
def env(n, a=0.005, d=None):
    e = np.ones(n); na = max(1,int(SR*a)); e[:na] = np.linspace(0,1,na)
    if d:
        nd = min(n, int(SR*d)); e[-nd:] *= np.linspace(1,0,nd)
    return e
def decay(d, tau): return np.exp(-t(d)/tau)
def noise(d): return rng.standard_normal(int(SR*d))
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR)
    m = ((f>=lo)&(f<=hi)).astype(float)
    # soften edges
    m = np.convolve(m, np.ones(9)/9, mode='same')
    return np.fft.irfft(X*m, len(x))
def tone(d, f0, f1=None, kind='sine'):
    tt = t(d); f = np.linspace(f0, f1 or f0, len(tt))
    ph = 2*np.pi*np.cumsum(f)/SR
    return np.sin(ph) if kind=='sine' else np.sign(np.sin(ph))*0.6
def bell(d, f, tau=0.4):
    tt=t(d); y=sum(a*np.sin(2*np.pi*f*r*tt)*np.exp(-tt/(tau/(1+i)))
                   for i,(r,a) in enumerate([(1,1),(2.02,.5),(2.74,.25),(3.76,.12)]))
    return y*env(len(y),0.002)
def burst(d, lo, hi, tau):
    x = band(noise(d), lo, hi); return x*decay(d,tau)*env(len(x),0.002)
def place(base, sig, at, gain=1.0):
    i=int(SR*at); j=min(len(base), i+len(sig))
    if j>i: base[i:j] += sig[:j-i]*gain
    return base
def seq(d, events):  # events: (at, sig, gain)
    y=np.zeros(int(SR*d))
    for at,s,g in events: place(y,s,at,g)
    return y
def pad(y,n):
    return np.pad(y,(0,max(0,n-len(y))))[:n]
def norm(y, peak=0.89):
    m=np.max(np.abs(y)) or 1; return y/m*peak

S = {}
# --- footsteps خطوات ---
def step(lo,hi,tau,body):
    return norm(burst(0.22,lo,hi,tau)*0.8 + pad(tone(0.18,body,body*0.6)*decay(0.18,0.05)*0.7,int(SR*0.22)))
S['footsteps/step-concrete-a'] = step(300,2500,0.05,90)
S['footsteps/step-concrete-b'] = step(250,2000,0.045,80)
S['footsteps/step-wood-a'] = norm(burst(0.25,200,1200,0.07)+pad(tone(0.22,140,90)*decay(0.22,0.09)*0.9,int(SR*0.25)))
S['footsteps/step-wood-b'] = norm(burst(0.25,180,1000,0.06)+pad(tone(0.22,120,80)*decay(0.22,0.08)*0.9,int(SR*0.25)))
S['footsteps/step-grass'] = norm(band(noise(0.3),800,6000)*decay(0.3,0.1)*env(int(SR*0.3),0.03,0.1))
S['footsteps/step-gravel'] = norm(band(noise(0.28),500,7000)*decay(0.28,0.08)*env(int(SR*0.28),0.01,0.08))
S['footsteps/walk-concrete-4steps'] = seq(2.2,[(i*0.55, S['footsteps/step-concrete-a' if i%2==0 else 'footsteps/step-concrete-b'],1) for i in range(4)])
S['footsteps/run-concrete-6steps'] = seq(2.0,[(i*0.32, S['footsteps/step-concrete-a' if i%2==0 else 'footsteps/step-concrete-b'],1.1) for i in range(6)])
# --- clock ساعة ---
def tick(f=2200): return norm(burst(0.06,f*0.6,f*1.8,0.012)+pad(tone(0.05,f,f*0.8)*decay(0.05,0.012)*0.5,int(SR*0.06)))
S['clock/clock-tick'] = tick(2400); S['clock/clock-tock'] = tick(1800)
S['clock/clock-ticking-4s'] = seq(4.0,[(i*0.5, S['clock/clock-tick' if i%2==0 else 'clock/clock-tock'],0.9) for i in range(8)])
S['clock/alarm-clock-bell'] = seq(1.6,[(i*0.09, bell(0.25,2100,0.08),0.8) for i in range(16)])
S['clock/clock-chime-hour'] = seq(2.4,[(i*0.7, bell(1.2,660,0.6),0.9) for i in range(3)])
# --- whoosh / transitions انتقالات ---
def whoosh(d,lo,hi,up=True):
    x=noise(d); y=np.zeros_like(x); n=8
    for i in range(n):
        seg=slice(i*len(x)//n,(i+1)*len(x)//n)
        c=lo*(hi/lo)**(i/(n-1) if up else 1-i/(n-1))
        y[seg]=band(x[seg],c*0.5,c*2)
    tt=t(d); return norm(y*np.sin(np.pi*tt/d)**1.5)
S['whoosh/whoosh-soft'] = whoosh(0.6,300,1800)
S['whoosh/whoosh-fast'] = whoosh(0.35,500,3500)
S['whoosh/whoosh-whip'] = whoosh(0.28,800,6000)
S['whoosh/whoosh-reverse'] = whoosh(0.7,400,3000,up=False)
S['whoosh/whoosh-sub'] = norm(whoosh(0.8,80,500)*0.8+tone(0.8,70,45)*np.sin(np.pi*t(0.8)/0.8)*0.7)
S['whoosh/swipe-card'] = whoosh(0.22,900,4500)
S['transition/riser-2s'] = norm(tone(2,200,1400)*np.linspace(0,1,int(SR*2))**2*0.6+band(noise(2),1000,6000)*np.linspace(0,0.5,int(SR*2)))
S['transition/riser-short'] = norm(tone(0.8,300,1800)*np.linspace(0,1,int(SR*0.8))**2*0.6)
S['transition/glitch'] = seq(0.5,[(i*0.07, burst(0.06,1000,8000,0.02)*np.sign(np.sin(2*np.pi*90*t(0.06))),1) for i in range(7)])
S['transition/page-turn'] = norm(band(noise(0.45),600,5000)*np.sin(np.pi*t(0.45)/0.45)**2)
S['transition/sparkle'] = seq(0.9,[(i*0.09, bell(0.4,2400+i*350,0.15),0.6) for i in range(8)])
# --- pop / ding / ui ---
S['pop/pop'] = norm(tone(0.12,500,120)*decay(0.12,0.035))
S['pop/bubble-pop'] = norm(tone(0.15,300,900)*decay(0.15,0.05))
S['pop/plop'] = norm(tone(0.2,220,70)*decay(0.2,0.07))
S['ding/ding'] = norm(bell(0.9,1560,0.35))
S['ding/chime-confirm'] = seq(0.8,[(0,bell(0.6,880,0.3),0.9),(0.14,bell(0.7,1318,0.35),0.9)])
S['ding/error-buzz'] = norm(tone(0.35,160,150,'square')*env(int(SR*0.35),0.005,0.05)*0.7)
S['ding/error-soft'] = seq(0.5,[(0,tone(0.18,392,392)*decay(0.18,0.12),0.8),(0.2,tone(0.25,311,311)*decay(0.25,0.15),0.8)])
S['ui/click-a'] = norm(burst(0.05,1500,6000,0.01))
S['ui/click-b'] = norm(burst(0.05,1000,4500,0.012))
S['ui/tick-counter'] = tick(3000)
S['ui/switch'] = seq(0.15,[(0,burst(0.04,800,4000,0.01),1),(0.06,burst(0.04,600,3000,0.01),0.9)])
S['ui/notification'] = seq(0.7,[(0,bell(0.5,1046,0.25),0.8),(0.16,bell(0.5,1568,0.25),0.8)])
S['ui/keyboard-typing-3s'] = seq(3.0,[(float(x),burst(0.05,900,5000,0.012),float(rng.uniform(0.5,1))) for x in np.sort(rng.uniform(0,2.8,26))])
S['ui/mouse-click'] = seq(0.12,[(0,burst(0.03,1200,6000,0.008),1),(0.05,burst(0.03,1000,5000,0.008),0.7)])
# --- paper / printer ورق وطابعة ---
S['paper/paper-flutter'] = norm(band(noise(0.7),700,6500)*np.abs(np.sin(2*np.pi*7*t(0.7)))*env(int(SR*0.7),0.02,0.15))
S['paper/paper-slide'] = norm(band(noise(0.4),500,4000)*np.sin(np.pi*t(0.4)/0.4))
S['paper/paper-tear'] = norm(band(noise(0.5),400,7000)*np.linspace(0.2,1,int(SR*0.5))*decay(0.5,0.25))
S['paper/printer-chatter'] = seq(1.6,[(i*0.11, burst(0.07,600,4500,0.03),0.9) for i in range(14)]+[(0,tone(1.6,110,110)*0.15,1)])
S['paper/receipt-print'] = seq(1.4,[(i*0.09, burst(0.05,900,6000,0.02),0.8) for i in range(13)]+[(1.25,burst(0.15,500,5000,0.05),1)])
S['paper/card-placement'] = norm(burst(0.12,300,2000,0.04)+pad(tone(0.1,180,120)*decay(0.1,0.04)*0.6,int(SR*0.12)))
# --- machine / conveyor ماكينات وسير ---
S['machine/conveyor-loop-4s'] = norm(band(noise(4),60,500)*0.7+tone(4,55,55)*0.35+seq(4,[(i*0.5,burst(0.08,200,900,0.03),0.5) for i in range(8)]))
S['machine/motor-start'] = norm(tone(1.2,50,120)*np.linspace(0,1,int(SR*1.2))*0.7+band(noise(1.2),100,800)*np.linspace(0,0.4,int(SR*1.2)))
S['machine/servo-resume'] = norm(tone(0.6,300,900)*env(int(SR*0.6),0.02,0.1)*0.5)
S['machine/scanner-beep'] = norm(tone(0.14,2100,2100)*env(int(SR*0.14),0.003,0.02)*0.7)
S['machine/station-dings'] = seq(1.6,[(i*0.35,bell(0.6,880*1.26**i,0.3),0.85) for i in range(4)])
S['machine/power-down'] = norm(tone(1.0,220,40)*decay(1.0,0.5))
S['machine/power-up'] = norm(tone(1.0,40,220)*np.linspace(0.2,1,int(SR*1.0))*0.8)
S['machine/hum-loop-4s'] = norm(tone(4,100,100)*0.4+tone(4,200,200)*0.15)
S['machine/cable-zip'] = whoosh(0.3,1200,7000)
S['machine/knot-creak'] = norm(tone(0.5,90,60)*np.abs(np.sin(2*np.pi*13*t(0.5)))*decay(0.5,0.3))
# --- stamp / impact ختم وضربات ---
S['impact/stamp-thump'] = norm(tone(0.35,110,50)*decay(0.35,0.09)+pad(burst(0.15,200,1500,0.05)*0.8,int(SR*0.35)))
S['impact/thud-soft'] = norm(tone(0.4,85,45)*decay(0.4,0.12))
S['impact/thud-wood'] = norm(tone(0.3,150,80)*decay(0.3,0.07)+pad(burst(0.08,300,1800,0.03)*0.7,int(SR*0.3)))
S['impact/knock-door'] = seq(0.7,[(0,S['impact/thud-wood'],1),(0.32,S['impact/thud-wood'],1)])
S['impact/boom-soft'] = norm(tone(1.2,65,32)*decay(1.2,0.4)+band(noise(1.2),40,300)*decay(1.2,0.35))
S['impact/brake-squeak'] = norm(tone(0.5,2400,1700)*env(int(SR*0.5),0.03,0.15)*0.4)
# --- phone موبايل ---
S['phone/sms-buzz'] = seq(0.6,[(0,tone(0.22,180,180,'square')*env(int(SR*0.22),0.005,0.03),0.55),(0.3,tone(0.22,180,180,'square')*env(int(SR*0.22),0.005,0.03),0.55)])
S['phone/sms-ding'] = S['ui/notification']
S['phone/phone-tap'] = norm(burst(0.06,800,3500,0.015))
S['phone/ringtone-soft'] = seq(1.8,[(i*0.45,bell(0.4,1046,0.2),0.6) for i in range(4)])
# --- alarm / door ---
S['alarm/reject-alarm'] = seq(1.0,[(i*0.25,tone(0.2,740,740,'square')*env(int(SR*0.2),0.005,0.03),0.45) for i in range(4)])
S['alarm/siren-soft'] = norm(tone(1.6,600,950)*np.abs(np.sin(np.pi*t(1.6)/1.6))*0.5)
S['door/door-open-creak'] = norm(tone(0.9,180,320)*np.abs(np.sin(2*np.pi*9*t(0.9)))*env(int(SR*0.9),0.05,0.2)*0.5)
S['door/door-close'] = norm(S['impact/thud-wood']*0.9+pad(burst(0.1,400,2500,0.03)*0.5,len(S['impact/thud-wood'])))
S['door/door-bell'] = seq(1.0,[(0,bell(0.7,830,0.35),0.9),(0.35,bell(0.8,622,0.4),0.9)])
S['door/lock-click'] = seq(0.25,[(0,burst(0.04,1000,5000,0.01),1),(0.1,burst(0.05,700,3500,0.015),1)])
# --- ambience أجواء ---
S['ambience/office-loop-6s'] = norm(band(noise(6),100,900)*0.35+seq(6,[(float(x),burst(0.05,900,5000,0.012),0.25) for x in rng.uniform(0,5.8,18)]),0.5)
S['ambience/street-loop-6s'] = norm(band(noise(6),60,700)*0.8+band(noise(6),300,2500)*0.2,0.55)
S['ambience/rain-loop-6s'] = norm(band(noise(6),500,8000)*0.6,0.5)
S['ambience/wind-loop-6s'] = norm(band(noise(6),80,600)*(0.5+0.5*np.sin(2*np.pi*0.15*t(6))),0.55)
S['ambience/birds-garden-6s'] = seq(6,[(float(x),tone(0.18,float(rng.uniform(2400,4200)),float(rng.uniform(3000,5200)))*decay(0.18,0.07),0.35) for x in rng.uniform(0,5.6,14)])
S['ambience/cafe-murmur-6s'] = norm(band(noise(6),200,1600)*(0.6+0.4*np.sin(2*np.pi*0.4*t(6)+np.sin(2*np.pi*1.7*t(6)))),0.45)
S['ambience/night-crickets-6s'] = norm(tone(6,4300,4300)*np.abs(np.sin(2*np.pi*22*t(6)))*0.22+band(noise(6),100,500)*0.15,0.5)
S['ambience/market-loop-6s'] = norm(band(noise(6),150,2200)*(0.6+0.4*np.sin(2*np.pi*0.6*t(6))),0.5)
# --- cartoon كرتون وحركة ---
S['cartoon/boing'] = norm(tone(0.55,140,420)*np.exp(-t(0.55)/0.35)*np.abs(np.sin(2*np.pi*6*t(0.55))))
S['cartoon/slide-whistle-up'] = norm(tone(0.7,600,2400)*env(int(SR*0.7),0.02,0.08)*0.55)
S['cartoon/slide-whistle-down'] = norm(tone(0.8,2400,500)*env(int(SR*0.8),0.02,0.1)*0.55)
S['cartoon/squash'] = norm(tone(0.3,320,90)*decay(0.3,0.1))
S['cartoon/stretch'] = norm(tone(0.45,180,700)*env(int(SR*0.45),0.02,0.08)*0.6)
S['cartoon/slip'] = seq(0.6,[(0,tone(0.35,900,300)*env(int(SR*0.35),0.01,0.05),0.6),(0.38,S['impact/thud-soft'],0.9)])
S['cartoon/cartoon-run'] = seq(1.2,[(i*0.13,burst(0.07,400,2500,0.03),0.9) for i in range(9)])
S['cartoon/pop-mouth'] = norm(tone(0.1,700,200)*decay(0.1,0.03))
# --- nature / money / misc ---
S['nature/splash'] = norm(band(noise(0.7),400,6000)*decay(0.7,0.25)*env(int(SR*0.7),0.01,0.1))
S['nature/fire-crackle-4s'] = seq(4,[(float(x),burst(0.05,600,6000,0.015),float(rng.uniform(0.3,1))) for x in rng.uniform(0,3.9,60)]+[(0,band(noise(4),100,700)*0.3,1)])
S['nature/thunder'] = norm(band(noise(2.2),30,400)*decay(2.2,0.8)+tone(2.2,55,35)*decay(2.2,0.9)*0.8)
S['money/coin'] = seq(0.5,[(0,bell(0.35,2093,0.15),0.8),(0.09,bell(0.4,2637,0.18),0.8)])
S['money/cash-register'] = seq(0.9,[(0,bell(0.5,1568,0.25),0.8),(0.2,burst(0.3,300,3000,0.12),0.7),(0.55,S['impact/thud-wood'],0.6)])
S['misc/heartbeat'] = seq(1.6,[(0,tone(0.16,65,45)*decay(0.16,0.06),1),(0.24,tone(0.14,60,42)*decay(0.14,0.05),0.8),(0.85,tone(0.16,65,45)*decay(0.16,0.06),1),(1.09,tone(0.14,60,42)*decay(0.14,0.05),0.8)])
S['misc/breath-in'] = norm(band(noise(0.9),400,2500)*np.sin(np.pi*t(0.9)/0.9)*0.6)
S['misc/applause-3s'] = seq(3,[(float(x),burst(0.06,700,5000,0.02),float(rng.uniform(0.3,0.9))) for x in rng.uniform(0,2.9,90)])
S['misc/camera-shutter'] = seq(0.25,[(0,burst(0.04,1200,7000,0.01),1),(0.09,burst(0.04,900,6000,0.01),0.9)])
S['misc/magic-shimmer'] = S['transition/sparkle']

AR = {'footsteps':'خطوات مشي جري','clock':'ساعة دقة الساعة منبه','whoosh':'وش انتقال هواء','transition':'انتقال رايزر','pop':'بوب فرقعة','ding':'دينج جرس تأكيد خطأ','ui':'واجهة كليك كتابة','paper':'ورق إيصال طابعة','machine':'ماكينة سير متحرك محرك','impact':'ختم ضربة طرق','phone':'موبايل رسالة اهتزاز','alarm':'إنذار تنبيه','door':'باب جرس قفل','ambience':'أجواء خلفية مكتب شارع مطر','cartoon':'كرتون حركة مضحك','nature':'طبيعة ماء نار رعد','money':'فلوس عملة كاشير','misc':'قلب نفس تصفيق كاميرا'}

def main():
    out = sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(__file__),'..','library')
    catalog=[]
    for name,y in sorted(S.items()):
        cat,fn = name.split('/')
        d=os.path.join(out,cat); os.makedirs(d,exist_ok=True)
        p=os.path.join(d,fn+'.wav')
        stereo=np.stack([y,y],axis=1)
        pcm=(np.clip(stereo,-1,1)*32767).astype('<i2')
        with wave.open(p,'wb') as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
        peak=float(np.max(np.abs(y))); ipk=int(np.argmax(np.abs(y)))
        catalog.append({'id':name,'file':f'library/{cat}/{fn}.wav','category':cat,
          'duration_s':round(len(y)/SR,3),'peak_dbfs':round(20*math.log10(peak or 1e-9),2),
          'peak_at_s':round(ipk/SR,4),'license':'CC0-1.0 (original procedural synthesis, this skill)',
          'source':'scripts/synth_library.py seed 20261219','attribution_required':False,
          'commercial_ok':True,'keywords_ar':AR.get(cat,''),'keywords_en':name.replace('/',' ').replace('-',' ')})
    with open(os.path.join(out,'..','catalog.json'),'w',encoding='utf-8') as f:
        json.dump({'version':1,'sample_rate':SR,'count':len(catalog),'sounds':catalog},f,ensure_ascii=False,indent=1)
    print(f'generated {len(catalog)} sounds -> {out}')

if __name__=='__main__': main()
