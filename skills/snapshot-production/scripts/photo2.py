# Photo-of-the-year clip with TWO photos and a slow Ken Burns move on each (Geoff Griffiths, 20 Oct 2026).
# Photos full width over a blurred copy (9:16), photo A then a 1s cross-fade to photo B at SPLIT seconds.
# Voice from the Riverside Magic Audio WAV (Neil off), fading in over 2s. No cards, no face footage.
# usage: photo2.py MAGIC_AUDIO.wav photoA.jpg photoB.jpg out.mp4 '[[a,b],...]' SPLIT_SECONDS
import subprocess,sys,json,re,os,tempfile
V,pa_,pb_,out,segs,SPLIT=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],json.loads(sys.argv[5]),float(sys.argv[6])
XS=0.1; XP=1.0; n=len(segs)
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
total=acc+0.8
tmp2=tempfile.mktemp(suffix=".wav")
subprocess.run(['ffmpeg','-v','error','-y',*ainp,'-filter_complex',';'.join(f)+f";[{pa}]afade=t=in:d=2.0,afade=t=out:st={acc-0.15:.3f}:d=0.15,volume={gain:.2f}dB,alimiter=limit=0.89:level=disabled,aresample=48000,apad,atrim=0:{total:.3f}[a]",'-map','[a]','-ac','1',tmp2],check=True)
dA=SPLIT+XP; dB=total-SPLIT   # each clip's own length, overlapped by XP at the join
def kb(i,dur,zin):
    N=int(dur*24)+2
    z=f"min(1+0.12*on/{N},1.12)" if zin else f"max(1.12-0.12*on/{N},1.0)"
    return (f"[{i}:v]scale=2160:-2,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s=720x960:fps=24,setsar=1[k{i}]")
vf=(f"[0:v]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,boxblur=30:5,eq=brightness=-0.15,fps=24,format=yuv420p[bg];"
    + kb(1,dA,True)+";"+kb(2,dB,False)+";"
    f"[k1][k2]xfade=transition=fade:duration={XP}:offset={SPLIT}[kk];"
    f"[bg][kk]overlay=0:(H-h)/2:shortest=1,format=yuv420p,fade=t=in:d=0.6,fade=t=out:st={total-0.8:.3f}:d=0.8[v]")
vb=int(min(2500,(9.2*8*1000/total)-128))
subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','24','-t',f"{total:.3f}",'-i',pa_,
  '-loop','1','-framerate','24','-t',f"{dA+1:.3f}",'-i',pa_,'-loop','1','-framerate','24','-t',f"{dB+1:.3f}",'-i',pb_,'-i',tmp2,
  '-filter_complex',vf,'-map','[v]','-map','3:a','-t',f"{total:.3f}",'-c:v','libx264','-preset','slow','-b:v',f'{vb}k','-maxrate',f'{int(vb*1.5)}k','-bufsize',f'{vb*2}k','-c:a','aac','-b:a','128k','-movflags','+faststart',out],check=True)
os.remove(tmp); os.remove(tmp2)
print(out,round(total,1),f"gain {gain:+.1f}dB (segments {I:.1f} LUFS)")
