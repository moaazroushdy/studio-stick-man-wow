#!/usr/bin/env python3
"""Multi-layer mix: narration (A) + element foley (B) + transitions (C)
+ ambience (D), cues placed by measured peak on their event time,
ducked under narration, loudnorm-measured to -14 LUFS / <=-1.5 dBTP.

Cue file JSON: {"narration":"voice.wav","duration":12.0,
 "cues":[{"sound":"footsteps/walk-concrete-4steps","at":1.0,"layer":"B","gain_db":-12},
         {"sound":"clock/clock-ticking-4s","at":0.0,"layer":"D","gain_db":-24},
         {"sound":"whoosh/whoosh-soft","at":5.0,"layer":"C","gain_db":-14}]}
Usage: mix_layers.py cues.json out.wav [--library DIR]
"""
import argparse, json, os, subprocess, sys
import numpy as np, wave

SR = 48000
def read_wav(p):
    with wave.open(p) as w:
        n, ch, sw = w.getnframes(), w.getnchannels(), w.getsampwidth()
        raw = w.readframes(n)
    if sw == 2: x = np.frombuffer(raw, '<i2').astype(float)/32768
    elif sw == 4: x = np.frombuffer(raw, '<i4').astype(float)/2**31
    else: raise ValueError(f'{p}: sample width {sw}')
    return x.reshape(-1, ch).mean(axis=1) if ch > 1 else x

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('cues'); ap.add_argument('out')
    ap.add_argument('--library', default=os.path.join(os.path.dirname(__file__),'..','library'))
    a = ap.parse_args()
    spec = json.load(open(a.cues, encoding='utf-8'))
    cat = {s['id']: s for s in json.load(open(os.path.join(os.path.dirname(__file__),'..','catalog.json'), encoding='utf-8'))['sounds']}
    voice = read_wav(spec['narration']) if spec.get('narration') else np.zeros(0)
    dur = spec.get('duration') or len(voice)/SR
    mix = np.zeros(int(SR*dur)); mix[:min(len(mix),len(voice))] += voice[:len(mix)]
    # narration envelope for ducking (per 10ms RMS, smoothed)
    hop = SR//100; env = np.zeros(len(mix)//hop+1)
    for i in range(len(env)):
        seg = voice[i*hop:(i+1)*hop]; env[i] = np.sqrt(np.mean(seg**2)) if len(seg) else 0
    env = np.convolve(env, np.ones(15)/15, mode='same')
    duck = 1.0 - 0.65*np.clip(env/ (np.max(env) or 1), 0, 1)  # up to ~-9dB extra under speech
    for cue in spec.get('cues', []):
        sid = cue['sound']; path = os.path.join(a.library, sid + '.wav')
        if not os.path.exists(path): print('MISSING', sid); continue
        x = read_wav(path) * 10**(cue.get('gain_db', -14)/20)
        peak_at = cat.get(sid, {}).get('peak_at_s', 0)
        start = int(SR*(cue['at'] - (peak_at if cue.get('place_by_peak', True) else 0)))
        for j in range(len(x)):
            k = start + j
            if 0 <= k < len(mix):
                d = duck[min(k//hop, len(duck)-1)] if cue.get('layer','B') in 'BCD' else 1.0
                mix[k] += x[j]*d
        print(f"cue {sid} layer {cue.get('layer','B')} at {cue['at']}s gain {cue.get('gain_db',-14)}dB peak-aligned")
    tmp = a.out + '.pre.wav'
    pcm = (np.clip(np.stack([mix,mix],1),-1,1)*32767).astype('<i2')
    with wave.open(tmp,'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    # two-pass loudnorm to -14 LUFS / -1.5 dBTP
    r = subprocess.run(['ffmpeg','-i',tmp,'-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],
                       capture_output=True, text=True)
    stats = json.loads(r.stderr[r.stderr.rindex('{'):r.stderr.rindex('}')+1])
    filt = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={stats['input_i']}:measured_TP={stats['input_tp']}"
            f":measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}"
            f":offset={stats['target_offset']}:linear=true")
    subprocess.run(['ffmpeg','-y','-i',tmp,'-af',filt,'-ar','48000',a.out], capture_output=True)
    r2 = subprocess.run(['ffmpeg','-i',a.out,'-af','loudnorm=print_format=json','-f','null','-'],
                        capture_output=True, text=True)
    s2 = json.loads(r2.stderr[r2.stderr.rindex('{'):r2.stderr.rindex('}')+1])
    os.remove(tmp)
    print(f"MEASURED {a.out}: integrated {s2['input_i']} LUFS, true peak {s2['input_tp']} dBTP (target -14 / <=-1.5)")

if __name__ == '__main__': main()
