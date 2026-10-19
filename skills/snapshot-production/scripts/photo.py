# Photo-of-the-year clip: the guest's photo on screen the whole time (full width over a blurred copy of itself, 9:16),
# voice from the Riverside export (Magic Audio applied, Neil off) fading in over 2s. No cards.
# usage: photo.py RIVERSIDE_EXPORT.mp4 photo.jpg out.mp4 '[[a,b],...]'
import subprocess,sys,json,re,os,tempfile
V,photo,out,segs=sys.argv[1],sys.argv[2],sys.argv[3],json.loads(sys.argv[4])
XS=0.25; n=len(segs)
ainp=[]
for a,b in segs: ainp+=['-ss',f"{a:.3f}",'-t',f"{b-a:.3f}",'-i',V]
f=[f"[{i}:a]asetpts=PTS-STARTPTS,aresample=48000[a{i}]" for i in range(n)]
pa='a0'; acc=segs[0][1]-segs[0][0]
for i in range(1,n):
    f.append(f"[{pa}][a{i}]acrossfade=d={XS}[sa{i}]"); pa=f"sa{i}"; acc+=segs[i][1]-segs[i][0]-XS
tmp=tempfile.mktemp(suffix=".wav")
subprocess.run(['ffmpeg','-v','error','-y',*ainp,'-filter_complex',';'.join(f),'-map',f'[{pa}]','-ac','1',tmp],check=True)
m=subprocess.run(['ffmpeg','-v','info','-i',tmp,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r"\n\s+I:\s+(-?[\d.]+) LUFS",m)[-1]); gain=-16-I
total=acc+0.8  # picture holds 0.8s after the voice ends, fading out
vf=("[0:v]split[bg][fg];[bg]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,boxblur=30:5,eq=brightness=-0.15[b];"
    "[fg]scale=720:-2[p];[b][p]overlay=0:(H-h)/2,format=yuv420p,fps=24,"
    f"fade=t=in:d=0.6,fade=t=out:st={total-0.8:.3f}:d=0.8[v]")
vb=int(min(2500,(9.2*8*1000/total)-128))
tmp2=tempfile.mktemp(suffix=".wav")
subprocess.run(['ffmpeg','-v','error','-y',*ainp,'-filter_complex',';'.join(f)+f";[{pa}]afade=t=in:d=2.0,afade=t=out:st={acc-0.15:.3f}:d=0.15,volume={gain:.2f}dB,alimiter=limit=0.89:level=disabled,aresample=48000,apad,atrim=0:{total:.3f}[a]",'-map','[a]','-ac','1',tmp2],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','24','-t',f"{total:.3f}",'-i',photo,'-i',tmp2,'-filter_complex',vf,'-map','[v]','-map','1:a','-c:v','libx264','-preset','slow','-b:v',f'{vb}k','-maxrate',f'{int(vb*1.5)}k','-bufsize',f'{vb*2}k','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',out],check=True)
os.remove(tmp); os.remove(tmp2)
print(out,round(total,1),f"gain {gain:+.1f}dB (segments {I:.1f} LUFS)")
