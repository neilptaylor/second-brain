# Snapshot full audio edit assembler.
# usage: assemble.py <magic-audio.wav> <out.mp3 | -> <config.json>
# config: name, segments {label:[start,end]} on the guest's track timeline, order (labels,
# "|0.6" gaps, "S<sting file name>" stings, "OUTRO" before the sign-off label), and music timings.
# Music: the one audio file in "03 Clients - Internal/<name>/". Stings: the shared Snapshot stings folder.
import subprocess,sys,json,os,glob
SRC=sys.argv[1]; OUT=sys.argv[2]; CFG=json.load(open(sys.argv[3]))
BASE=os.path.expanduser("~/Library/CloudStorage/GoogleDrive-neil@meandmyoldman.co.uk/Shared drives/Snapshot/01 Founding Five/03 Clients - Internal/")
music=[f for f in glob.glob(BASE+CFG['name']+'/*') if f.lower().endswith(('.m4a','.mp3','.wav','.aac'))]
if 'music' in CFG: music=[f for f in music if os.path.basename(f)==CFG['music']]  # Neil names the track when the folder holds more than one
assert len(music)==1, f"expected one music file in the guest's Internal folder, found {music}"
SONG=music[0]
SD=os.path.expanduser("~/Library/CloudStorage/GoogleDrive-neil@meandmyoldman.co.uk/Shared drives/Editing/Music & Stings/New Stings Sep-26/")
segs={k:tuple(v) for k,v in CFG['segments'].items()}
order=CFG['order']
STING_LEN=10.0; STING_SHORT={"S22 - slow-piano-pensive-short-5s-only.wav":6.0,"S25 - Guitar-pick-neutral-7s.wav":7.3}
inputs=[];filt=[];mix=[];t=float(CFG.get('voice_in_at',18.0));log=[];first_speech=True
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
        E=t; bed=E-float(CFG.get('outro_bed_before',5.0)); t+=(0.0 if CFG.get('outro_mode')=='swell' else 2.5); log.append((round(E,1),'OUTRO bed starts at',round(bed,1))); continue
    a,b=segs[item]; d=b-a
    i=add_input(['-ss',f"{a:.3f}",'-t',f"{d:.3f}",'-i',SRC])
    vf=float(CFG.get('voice_fade_in',0.04)) if first_speech else 0.04
    first_speech=False
    filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d={vf}:curve=qsin,afade=t=out:st={d-0.06:.3f}:d=0.06,adelay={int(t*1000)}:all=1[x{i}]")
    mix.append(('speech',f"[x{i}]")); log.append((round(t,1),item,round(d,1))); t+=d
W=t  # wrap end
# speech stem normalised separately
sp=[m[1] for m in mix if isinstance(m,tuple)]; st=[m for m in mix if not isinstance(m,tuple)]
filt.append(''.join(sp)+f"amix=inputs={len(sp)}:normalize=0:dropout_transition=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[speech]")
# intro music. Default: song fades out 17->20.5. With intro_bed_db set (Neil, 19 Oct): the music never drops to zero before the voice,
# it ducks smoothly to a bed over intro_duck_d seconds ending at voice_in_at, holds under the first words, then fades out.
VI=float(CFG.get('voice_in_at',18.0))
i=add_input(['-ss',str(CFG.get('intro_song_start',0.0)),'-t',str(CFG.get('intro_song_len',21.0)),'-i',SONG])
if 'intro_bed_db' in CFG:
    D=float(CFG.get('intro_duck_d',3.0)); BED=float(CFG['intro_bed_db']); H=float(CFG.get('intro_bed_hold',5.0)); TL=float(CFG.get('intro_tail_d',5.0))
    VD=VI-float(CFG.get('intro_duck_lead',0.0))   # the bed is already at its level this many seconds before the first word
    ivol=(f"if(lt(t,{VD-D}),0,if(lt(t,{VD}),{BED}*(1-cos(PI*(t-{VD-D})/{D}))/2,if(lt(t,{VI+H}),{BED},"
          f"if(lt(t,{VI+H+TL}),{BED}+(-70-({BED}))*(1-cos(PI*(t-{VI+H})/{TL}))/2,-70))))")
    filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={CFG.get('intro_gain_db',0)}dB,volume='pow(10,({ivol})/20)':eval=frame,afade=t=in:d={CFG.get('intro_fade_in',2)}:curve=hsin[mi]")
else:
    filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={CFG.get('intro_gain_db',0)}dB,afade=t=in:d={CFG.get('intro_fade_in',2)}:curve=hsin,afade=t=out:st={CFG.get('intro_fade_out_at',17.0)}:d={CFG.get('intro_fade_out_d',3.5)}:curve=hsin[mi]")
# outro music: song from 188 to end, placed at bed
P0=float(CFG['outro_song_from']); song_end=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',SONG],capture_output=True,text=True).stdout); dur=song_end-P0
i=add_input(['-ss',str(P0),'-t',str(dur),'-i',SONG])
r0=E-bed; # rel time of E in bed
if CFG.get('outro_mode')=='swell':
    # no sign-off: bed rises slowly under the last answer (never over the voice), swells to full outro_swell_after seconds after the last word
    B0=float(CFG.get('outro_bed_start_db',-26)); B1=float(CFG.get('outro_bed_end_db',-17)); SA=float(CFG.get('outro_swell_after',1.0)); SD=float(CFG.get('outro_swell_d',2.5))
    vol=(f"if(lt(t,{r0}),{B0}+({B1}-({B0}))*t/{r0},if(lt(t,{r0+SA}),{B1},"
         f"{B1}+(0-({B1}))*(1-cos(PI*min(1,(t-{r0+SA})/{SD})))/2))")
elif CFG.get('outro_mode')=='grow':
    RP=float(CFG.get('grow_ramp',8.0)); PK=float(CFG.get('outro_peak_db',-4.0))
    vol=f"(-20+({PK}+20)*(1-cos(PI*min(1,max(0,(t-{r0})/{RP}))))/2)"
else:
    vol=(f"if(lt(t,{r0}),-20,"
     f"if(lt(t,{r0+1.0}),-20+10*(t-{r0}),"
     f"if(lt(t,{r0+2.2}),-10,"
     f"if(lt(t,{W-bed}),-17,"
     f"if(lt(t,{W-bed+2.5}),-17+17*(t-{W-bed})/2.5,0)))))")
filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume='pow(10,({vol})/20)':eval=frame,afade=t=in:d=3:curve=hsin,afade=t=out:st={dur-float(CFG.get('outro_fade_out',7)):.2f}:d={CFG.get('outro_fade_out',7)}:curve=hsin,adelay={int(bed*1000)}:all=1[mo]")
total=bed+dur+5.0
filt.append("[speech]"+''.join(st)+f"[mi][mo]amix=inputs={2+len(st)+1}:normalize=0:dropout_transition=0,alimiter=limit=0.89,apad=whole_dur={total:.2f}[out]")
open('assemble_filter.txt','w').write(';\n'.join(filt))
for l in log: print(l)
print('wrap end',round(W,1),'total',round(total,1))
if OUT!='-': subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-/filter_complex','assemble_filter.txt','-map','[out]','-t',f'{total:.2f}','-c:a','libmp3lame','-b:a','192k',OUT],check=True)
