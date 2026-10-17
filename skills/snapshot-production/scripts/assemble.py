import subprocess,sys,json,os
SRC=sys.argv[1]; OUT=sys.argv[2]
SONG=os.path.expanduser("~/Library/CloudStorage/GoogleDrive-neil@meandmyoldman.co.uk/Shared drives/Snapshot/01 Founding Five/03 Clients - Internal/Emma Fletcher/04 Raise Our Voices.m4a")
SD=os.path.expanduser("~/Library/CloudStorage/GoogleDrive-neil@meandmyoldman.co.uk/Shared drives/Editing/Music & Stings/New Stings Sep-26/")
segs={l:(a,b) for l,a,b in json.load(open('edl_final.json'))}
# fixes from probes
segs['intro']=(5362.0,5370.6); segs['day2']=(338.0,429.7); segs['why']=(453.5,705.8); segs['stage']=(738.6,1309.8)
segs['house']=(1388.6,1998.9); segs['corner']=(2602.8,2778.0); segs['photo']=(3352.1,3412.6); segs['hard']=(3673.9,3763.6); segs['high']=(3769.7,3879.0)
order=["intro","|1.0","day","|0.6","day2","S25 - Guitar-pick-neutral-7s.wav","why","S24 - short-wistful-curious-Guitar-Pick-5s-or-11s-good.wav","stage",
"S20 - best-upbeat-guitar-journey-13s.wav","house","|0.8","money","S21 - slow-caught-in-time-nostalgia-piano-pensive.wav","feel",
"S06 - The-Mountain-Piano.wav","corner","|0.7","corner2","S04 - Nostalgic-Piano.wav","photo","|0.7","photo2",
"S26 - pensive-neutral-curious-slow-guitar-copy.wav","hard","|1.0","high","|1.0","portugal","|1.0","phrase",
"S29 - Best-morning-sun-rise-vibes-cross-fade-out-12s.mp3","next","|0.7","next2","S23 - pensive-long-slow-flickering-scaling-up-journey-17s-preferred.wav","ten",
"S09 - Leberch-Piano.wav","parents","S22 - slow-piano-pensive-short-5s-only.wav","else","OUTRO","wrap"]
STING_LEN=10.0; STING_SHORT={"S22 - slow-piano-pensive-short-5s-only.wav":6.0,"S25 - Guitar-pick-neutral-7s.wav":7.3}
inputs=[];filt=[];mix=[];t=float(os.environ.get('T0','18.0'));log=[]
def add_input(args):
    inputs.extend(args); return len([x for x in inputs if x=='-i'])-1
# speech
for item in order:
    if item.startswith('|'): t+=float(item[1:]); continue
    if item.startswith('S') and item[1:3].isdigit():
        name=item[1:]; L=STING_SHORT.get(item,STING_LEN)
        t+=0.8
        i=add_input(['-t',str(L),'-i',SD+name])
        filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-23:TP=-3,afade=t=in:d=2.5,afade=t=out:st={L-3:.2f}:d=3,adelay={int(t*1000)}:all=1[x{i}]")
        mix.append(f"[x{i}]"); log.append((round(t,1),'STING',name)); t+=L+0.6; continue
    if item=='OUTRO':
        E=t; bed=E-5.0; t+=2.5; log.append((round(E,1),'OUTRO bed starts at',round(bed,1))); continue
    a,b=segs[item]; d=b-a
    i=add_input(['-ss',f"{a:.3f}",'-t',f"{d:.3f}",'-i',SRC])
    filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.04,afade=t=out:st={d-0.06:.3f}:d=0.06,adelay={int(t*1000)}:all=1[x{i}]")
    mix.append(('speech',f"[x{i}]")); log.append((round(t,1),item,round(d,1))); t+=d
W=t  # wrap end
# speech stem normalised separately
sp=[m[1] for m in mix if isinstance(m,tuple)]; st=[m for m in mix if not isinstance(m,tuple)]
filt.append(''.join(sp)+f"amix=inputs={len(sp)}:normalize=0:dropout_transition=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[speech]")
# intro music: song 0..22, fade in 2, fade out 18.5->22
i=add_input(['-ss','3.0','-t','21.0','-i',SONG])
filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=2,afade=t=out:st=17.0:d=3.5[mi]")
# outro music: song from 188 to end, placed at bed
song_end=231.5; P0=188.0; dur=song_end-P0
i=add_input(['-ss',str(P0),'-t',str(dur),'-i',SONG])
r0=E-bed; # rel time of E in bed
vol=(f"if(lt(t,{r0}),-20,"
     f"if(lt(t,{r0+1.0}),-20+10*(t-{r0}),"
     f"if(lt(t,{r0+2.2}),-10,"
     f"if(lt(t,{W-bed}),-17,"
     f"if(lt(t,{W-bed+2.5}),-17+17*(t-{W-bed})/2.5,0)))))")
filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume='pow(10,({vol})/20)':eval=frame,afade=t=in:d=3,afade=t=out:st={dur-7:.2f}:d=7,adelay={int(bed*1000)}:all=1[mo]")
total=bed+dur+5.0
filt.append("[speech]"+''.join(st)+f"[mi][mo]amix=inputs={2+len(st)+1}:normalize=0:dropout_transition=0,alimiter=limit=0.89,apad=whole_dur={total:.2f}[out]")
open('assemble_filter.txt','w').write(';\n'.join(filt))
for l in log: print(l)
print('wrap end',round(W,1),'total',round(total,1))
if OUT!='-': subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-/filter_complex','assemble_filter.txt','-map','[out]','-t',f'{total:.2f}','-c:a','libmp3lame','-b:a','192k',OUT],check=True)
