import subprocess,sys,json
V,out,segs=sys.argv[1],sys.argv[2],json.loads(sys.argv[3])
X=0.25; inputs=[];f=[]
for i,(a,b) in enumerate(segs):
    inputs+=['-ss',f"{a:.3f}",'-t',f"{b-a:.3f}",'-i',V]
    f.append(f"[{i}:v]settb=AVTB,setpts=PTS-STARTPTS,fps=24,format=yuv420p[v{i}];[{i}:a]asetpts=PTS-STARTPTS[a{i}]")
pv,pa='v0','a0'; acc=segs[0][1]-segs[0][0]
for i in range(1,len(segs)):
    f.append(f"[{pv}][v{i}]xfade=transition=fade:duration={X}:offset={acc-X:.3f}[xv{i}];[{pa}][a{i}]acrossfade=d={X}[xa{i}]")
    pv,pa=f"xv{i}",f"xa{i}"; acc+=segs[i][1]-segs[i][0]-X
f.append(f"[{pv}]fade=t=in:d=0.6,fade=t=out:st={acc-0.8:.3f}:d=0.8[v];[{pa}]afade=t=in:d=0.3,afade=t=out:st={acc-0.8:.3f}:d=0.8,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]")
vb=int(min(2500,(9.2*8*1000/acc)-128))
subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',';'.join(f),'-map','[v]','-map','[a]','-c:v','libx264','-preset','slow','-b:v',f'{vb}k','-maxrate',f'{int(vb*1.5)}k','-bufsize',f'{vb*2}k','-c:a','aac','-b:a','128k','-movflags','+faststart',out],check=True)
print('dur',round(acc,1))
