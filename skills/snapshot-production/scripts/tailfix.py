# Riverside's own clip cut can land mid-word on the last word (loud right to the last frame). This finds where the clip ends
# on the Magic Audio WAV (envelope match on the last 3s), then appends EXTRA seconds of the WAV's voice (level-matched) and holds the
# last picture frame for them. Use only for a closing syllable (0.2 to 0.5s); stop before the next word starts.
# usage: tailfix.py CLIP.mp4 MAGIC_AUDIO.wav SEARCH_FROM SEARCH_TO EXTRA out.mp4
import subprocess,sys,struct,math,re
clip,W,s0,s1,extra,out=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),sys.argv[6]
def env(args,step=0.02):
    raw=subprocess.run(['ffmpeg','-v','error']+args+['-vn','-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    x=struct.unpack('<%dh'%(len(raw)//2),raw); n=int(16000*step)
    return [20*math.log10(math.sqrt(sum(v*v for v in x[j:j+n])/n)+1) for j in range(0,len(x)-n,n)]
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def mean(args):
    m=subprocess.run(['ffmpeg','-v','info']+args+['-vn','-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r"mean_volume: (-?[\d.]+)",m)[0])
D=dur(clip)
c=env(['-ss',str(D-3),'-i',clip]); w=env(['-ss',str(s0),'-t',str(s1-s0),'-i',W])
best=None
for off in range(0,len(w)-len(c)):
    b=w[off:off+len(c)]; ma=sum(c)/len(c); mb=sum(b)/len(b)
    s=sum((x-ma-(y-mb))**2 for x,y in zip(c,b))
    if best is None or s<best[0]: best=(s,off)
end=s0+best[1]*0.02+len(c)*0.02
print(f"clip ends at WAV {end:.2f}s (match error {best[0]/len(c):.1f})")
gain=mean(['-ss',str(D-1.5),'-i',clip])-mean(['-ss',f"{end-1.5:.3f}",'-t','1.5','-i',W])
print(f"tail gain {gain:+.1f} dB")
XF=0.03
fa=(f"[0:a]aresample=48000[a0];[1:a]aresample=48000,volume={gain:.2f}dB,afade=t=out:st={extra-0.12:.3f}:d=0.12[a1];"
    f"[a0][a1]acrossfade=d={XF}[a]")
fv=f"[0:v]tpad=stop_mode=clone:stop_duration={extra-XF:.3f}[v]"
subprocess.run(['ffmpeg','-v','error','-y','-i',clip,'-ss',f"{end-XF:.3f}",'-t',f"{extra+XF:.3f}",'-i',W,'-filter_complex',fa+';'+fv,
  '-map','[v]','-map','[a]','-c:v','libx264','-preset','slow','-crf','18','-c:a','aac','-b:a','128k','-movflags','+faststart',out],check=True)
print(out,round(dur(out),2))
