# v3: picture AND sound come from one Riverside video export (Magic Audio applied, Neil off, 9:16), so Riverside's own
# render decides the sync. Title card holds about 5s, the voice comes in as the card cross-fades out (about 1s overlap).
# usage: clip3.py RIVERSIDE_EXPORT.mp4 title.png end.png out.mp4 '[[a,b],...]' [audio_lead_ms]
# audio_lead_ms: move the sound EARLIER against the picture by this many ms (fixes a recording whose sound arrives late)
import subprocess,sys,json,re,os,tempfile
V,title,end,out,segs=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],json.loads(sys.argv[5])
lead=float(sys.argv[6])/1000 if len(sys.argv)>6 else 0.0
T,E,XC,XT,XS=4.0,4.0,0.6,1.0,0.25     # title hold, end hold, end fade, title->picture overlap, dissolve between segments
n=len(segs)
ainp=[]
for a,b in segs: ainp+=['-ss',f"{a+lead:.3f}",'-t',f"{b-a:.3f}",'-i',V]
f=[f"[{i}:a]asetpts=PTS-STARTPTS,aresample=48000[a{i}]" for i in range(n)]
pa='a0'
for i in range(1,n): f.append(f"[{pa}][a{i}]acrossfade=d={XS}[sa{i}]"); pa=f"sa{i}"
tmp=tempfile.mktemp(suffix=".wav")
subprocess.run(['ffmpeg','-v','error','-y',*ainp,'-filter_complex',';'.join(f),'-map',f'[{pa}]','-ac','1',tmp],check=True)
m=subprocess.run(['ffmpeg','-v','info','-i',tmp,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r"\n\s+I:\s+(-?[\d.]+) LUFS",m)[-1]); gain=-16-I; os.remove(tmp)
inp=['-loop','1','-framerate','24','-t',str(T),'-i',title]
for a,b in segs: inp+=['-ss',f"{a:.3f}",'-t',f"{b-a:.3f}",'-i',V]
inp+=['-loop','1','-framerate','24','-t',str(E),'-i',end]
for a,b in segs: inp+=['-ss',f"{a+lead:.3f}",'-t',f"{b-a:.3f}",'-i',V]
f=[f"[0:v]scale=720:1280,setsar=1,format=yuv420p,fps=24,fade=t=in:d=0.6[c0]"]
for i in range(n):
    f.append(f"[{i+1}:v]settb=AVTB,setpts=PTS-STARTPTS,scale=720:1280:flags=lanczos,setsar=1,fps=24,format=yuv420p[v{i}];[{n+2+i}:a]asetpts=PTS-STARTPTS,aresample=48000[a{i}]")
f.append(f"[{n+1}:v]scale=720:1280,setsar=1,format=yuv420p,fps=24[ce]")
pv,pa='v0','a0'; acc=segs[0][1]-segs[0][0]
for i in range(1,n):
    f.append(f"[{pv}][v{i}]xfade=transition=fade:duration={XS}:offset={acc-XS:.3f}[sv{i}];[{pa}][a{i}]acrossfade=d={XS}[sa{i}]")
    pv,pa=f"sv{i}",f"sa{i}"; acc+=segs[i][1]-segs[i][0]-XS
body=acc
f.append(f"[c0][{pv}]xfade=transition=fade:duration={XT}:offset={T-XT}[x1]")
tot1=T+body-XT
f.append(f"[x1][ce]xfade=transition=fade:duration={XC}:offset={tot1-XC:.3f},fade=t=out:st={tot1+E-XC-0.8:.3f}:d=0.8[v]")
total=tot1+E-XC
f.append(f"[{pa}]afade=t=in:d=1.0,afade=t=out:st={body-XC:.3f}:d={XC},volume={gain:.2f}dB,alimiter=limit=0.89:level=disabled,aresample=48000,adelay={int((T-XT)*1000)}:all=1,apad,atrim=0:{total:.3f}[a]")
vb=int(min(2500,(9.2*8*1000/total)-128))
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(f),'-map','[v]','-map','[a]','-c:v','libx264','-preset','slow','-b:v',f'{vb}k','-maxrate',f'{int(vb*1.5)}k','-bufsize',f'{vb*2}k','-c:a','aac','-b:a','128k','-movflags','+faststart',out],check=True)
print(out,round(total,1),f"gain {gain:+.1f}dB (segments {I:.1f} LUFS)")
