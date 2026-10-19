# Wraps a finished Riverside clip (Magic Audio on, Neil off, 9:16) with the house title card and end card.
# 0:00-0:03 title card only, no picture, no sound. 0:03-0:04 cross-fade to the live clip while the sound fades in.
# The voice plays to the end with no fade-out and no overlap; the last frame holds while it cross-fades to the end card after the voice has finished, end card holds 3s.
# usage: clip4.py RIVERSIDE_CLIP.mp4 title.png end.png out.mp4
import subprocess,sys,re
V,title,end,out=sys.argv[1:5]
TC,XT,XE,EH=3.0,1.0,1.0,3.0       # card-only time, title cross-fade, end cross-fade, end card hold
L=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V],capture_output=True,text=True).stdout)
m=subprocess.run(['ffmpeg','-v','info','-i',V,'-vn','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r"\n\s+I:\s+(-?[\d.]+) LUFS",m)[-1]); gain=-16-I
total=TC+L+XE+EH
f=[f"[0:v]scale=720:1280,setsar=1,format=yuv420p,fps=24,fade=t=in:d=0.6[c]",
   f"[1:v]scale=720:1280:flags=lanczos,setsar=1,format=yuv420p,fps=24,tpad=stop_mode=clone:stop_duration={XE}[v]",
   f"[2:v]scale=720:1280,setsar=1,format=yuv420p,fps=24[e]",
   f"[c][v]xfade=transition=fade:duration={XT}:offset={TC}[x1]",
   f"[x1][e]xfade=transition=fade:duration={XE}:offset={TC+L}[x2]",
   f"[x2]fade=t=out:st={total-0.8:.3f}:d=0.8[vo]",
   f"[1:a]aresample=48000,afade=t=in:d={XT},afade=t=out:st={L-0.05:.3f}:d=0.05,volume={gain:.2f}dB,alimiter=limit=0.89:level=disabled,adelay={int(TC*1000)}:all=1,apad,atrim=0:{total:.3f}[a]"]
subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','24','-t',str(TC+XT),'-i',title,'-i',V,'-loop','1','-framerate','24','-t',str(XE+EH),'-i',end,
  '-filter_complex',';'.join(f),'-map','[vo]','-map','[a]','-c:v','libx264','-preset','slow','-b:v',f'{int(min(2500,(9.2*8*1000/total)-128))}k','-c:a','aac','-b:a','128k','-movflags','+faststart',out],check=True)
print(out,round(total,1),f"gain {gain:+.1f}dB")
