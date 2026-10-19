# v2: picture from the guest's video, sound from a Magic Audio WAV on the same timeline, static gain (no dynamic loudnorm).
# usage: clip2.py VIDEO AUDIO_WAV title.png end.png out.mp4 cropx '[[a,b],...]'
import subprocess,sys,json,re,os,tempfile
V,A,title,end,out,cx,segs=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],sys.argv[5],int(sys.argv[6]),json.loads(sys.argv[7])
T,E,XC,XS=3.5,4.0,0.6,0.25
n=len(segs)
def audio_chain(gain_db=None):
    f=[]
    for i,(a,b) in enumerate(segs): f.append(f"[{i}:a]asetpts=PTS-STARTPTS,aresample=48000[a{i}]")
    pa='a0'; acc=segs[0][1]-segs[0][0]
    for i in range(1,n):
        f.append(f"[{pa}][a{i}]acrossfade=d={XS}[sa{i}]"); pa=f"sa{i}"; acc+=segs[i][1]-segs[i][0]-XS
    return f,pa,acc
ainp=[]
for a,b in segs: ainp+=['-ss',f"{a:.3f}",'-t',f"{b-a:.3f}",'-i',A]
f,pa,body=audio_chain()
tmp=tempfile.mktemp(suffix=".wav")
subprocess.run(['ffmpeg','-v','error','-y',*ainp,'-filter_complex',';'.join(f),'-map',f'[{pa}]','-ac','1',tmp],check=True)
m=subprocess.run(['ffmpeg','-v','info','-i',tmp,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r"\n\s+I:\s+(-?[\d.]+) LUFS",m)[-1]); gain=-16-I; os.remove(tmp)
inp=['-loop','1','-framerate','30','-t',str(T),'-i',title]
for a,b in segs: inp+=['-ss',f"{a:.3f}",'-t',f"{b-a:.3f}",'-i',V]
inp+=['-loop','1','-framerate','30','-t',str(E),'-i',end]
for a,b in segs: inp+=['-ss',f"{a:.3f}",'-t',f"{b-a:.3f}",'-i',A]
f=[f"[0:v]scale=720:1280,setsar=1,format=yuv420p,fps=30,fade=t=in:d={XC}[c0]"]
for i in range(n):
    f.append(f"[{i+1}:v]settb=AVTB,setpts=PTS-STARTPTS,crop=405:720:{cx}:0,scale=720:1280:flags=lanczos,setsar=1,fps=30,format=yuv420p[v{i}]")
    f.append(f"[{n+2+i}:a]asetpts=PTS-STARTPTS,aresample=48000[a{i}]")
f.append(f"[{n+1}:v]scale=720:1280,setsar=1,format=yuv420p,fps=30[ce]")
pv,pa='v0','a0'; acc=segs[0][1]-segs[0][0]
for i in range(1,n):
    f.append(f"[{pv}][v{i}]xfade=transition=fade:duration={XS}:offset={acc-XS:.3f}[sv{i}];[{pa}][a{i}]acrossfade=d={XS}[sa{i}]")
    pv,pa=f"sv{i}",f"sa{i}"; acc+=segs[i][1]-segs[i][0]-XS
body=acc
f.append(f"[c0][{pv}]xfade=transition=fade:duration={XC}:offset={T-XC}[x1]")
tot1=T+body-XC
f.append(f"[x1][ce]xfade=transition=fade:duration={XC}:offset={tot1-XC:.3f},fade=t=out:st={tot1+E-XC-0.8:.3f}:d=0.8[v]")
total=tot1+E-XC
f.append(f"[{pa}]afade=t=in:d=0.3,afade=t=out:st={body-XC:.3f}:d={XC},volume={gain:.2f}dB,alimiter=limit=0.89:level=disabled,aresample=48000,adelay={int((T-XC)*1000)}:all=1,apad,atrim=0:{total:.3f}[a]")
vb=int(min(2500,(9.2*8*1000/total)-128))
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(f),'-map','[v]','-map','[a]','-c:v','libx264','-preset','slow','-b:v',f'{vb}k','-maxrate',f'{int(vb*1.5)}k','-bufsize',f'{vb*2}k','-c:a','aac','-b:a','128k','-movflags','+faststart',out],check=True)
print(out,round(total,1),f"gain {gain:+.1f}dB (segments {I:.1f} LUFS)")
