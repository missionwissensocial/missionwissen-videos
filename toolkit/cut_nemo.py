import subprocess,re,json
out=subprocess.run(["ffmpeg","-i","vo.mp3","-af","silencedetect=noise=-35dB:d=0.32","-f","null","-"],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",out)]; en=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",out)]
cuts=[(a+0.11,b-0.11) for a,b in zip(st,en) if b-a>0.32 and a>0.05]
cuts+= [(15.25,16.95),(47.90,49.72)]
cuts.sort(); m=[]
for a,b in cuts:
    if m and a<=m[-1][1]: m[-1]=(m[-1][0],max(b,m[-1][1]))
    else: m.append((a,b))
cuts=m
dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","vo.mp3"],capture_output=True,text=True).stdout)
keep=[];p=0
for a,b in cuts: keep.append((p,a)); p=b
keep.append((p,dur))
f="".join(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0,b-a-0.012):.3f}:d=0.012[k{i}];" for i,(a,b) in enumerate(keep))+"".join(f"[k{i}]" for i in range(len(keep)))+f"concat=n={len(keep)}:v=0:a=1[o]"
subprocess.run(["ffmpeg","-loglevel","error","-y","-i","vo.mp3","-filter_complex",f,"-map","[o]","vo_cut.mp3"],check=True)
ws=json.load(open("ws_raw.json"))
drop=[i for i,t in enumerate(ws) if any(a<=t<b for a,b in cuts)]
print("dropped words",drop)
def mp(t): return t-sum(min(b,max(a,t))-a for a,b in cuts)
json.dump([round(mp(t),3) for i,t in enumerate(ws) if i not in drop],open("ws.json","w")); json.dump(dict(cuts=cuts),open("cuts.json","w"))
print(len(cuts),"cuts")
