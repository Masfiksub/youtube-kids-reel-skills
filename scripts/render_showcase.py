#!/usr/bin/env python3
"""Render video showcase MP4 animasi programatis + suara sintetis.

Gerakan: karakter berjalan/melambai (lengan-kaki berartikulasi), ikon berdenyut,
awan dan confetti bergerak, caption berganti adegan, ajakan di tengah durasi.
Ini bukti gaya, bukan animasi 3D final.
"""
import os,sys,argparse,subprocess,math,wave,struct
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit.packs import PACKS
from kit.render import scene
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOWCASE=['lagu-hewan','belajar-huruf-az','cerita-harta-karun','bermain-tebak-suara',
 'alam-sampah','shorts-tebak','belajar-hewan-ternak','cerita-luar-angkasa','thumbnail-wajah-besar']
CAPTIONS=["Halo teman-teman! Ayo mulai petualangannya!",
 "Lihat baik-baik, ya. Kamu bisa menebaknya?",
 "Like dan subscribe dulu, ya, untuk melanjutkan petualangannya.",
 "Hebat! Kamu berhasil. Sampai jumpa di video berikutnya!"]
def make_wav(path,seed,dur=8.0):
    sr=22050; notes=[523.25,587.33,659.25,783.99,659.25,587.33,523.25,587.33]
    with wave.open(path,'wb') as wf:
        wf.setnchannels(1);wf.setsampwidth(2);wf.setframerate(sr)
        frames=b''
        for i in range(int(sr*dur)):
            tt=i/sr; note=notes[(int(tt*2)+seed)%len(notes)]
            env=0.55+0.45*math.sin(2*math.pi*0.5*tt)
            v=int(9000*env*math.sin(2*math.pi*note*tt)+3500*math.sin(2*math.pi*note*2*tt))
            frames+=struct.pack('<h',max(-32767,min(32767,v)))
        wf.writeframes(frames)
def render(pack,out,dur=8,fps=24,W=540,H=960):
    wav=out+'.wav'; make_wav(wav,pack['index'],dur)
    cmd=['ffmpeg','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),
         '-i','-','-i',wav,'-c:v','libx264','-pix_fmt','yuv420p','-crf','23','-preset','medium',
         '-c:a','aac','-b:a','96k','-shortest',out]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    total=int(dur*fps)
    for i in range(total):
        t=i/fps
        cap=CAPTIONS[min(3,int(t/dur*4))]
        img=scene(pack,t=t,W=W,H=H,caption=cap,progress=t/dur)
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait(); os.remove(wav)
    if proc.returncode!=0: raise SystemExit(f'ffmpeg gagal: {out}')
    print('showcase',out)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--only',default='');a=ap.parse_args()
    os.makedirs(os.path.join(ROOT,'showcase'),exist_ok=True)
    by={p['slug']:p for p in PACKS}
    for slug in SHOWCASE:
        if a.only and slug!=a.only: continue
        render(by[slug],os.path.join(ROOT,'showcase',slug+'.mp4'))
