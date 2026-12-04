"""Sprechpausen > 0,45 s auf 0,3 s kürzen (vo.mp3 -> vo_cut.mp3), Wortzeiten ws_raw.json -> ws.json, cuts.json."""
import subprocess, re, json
out = subprocess.run(["ffmpeg","-i","vo.mp3","-af","silencedetect=noise=-35dB:d=0.45","-f","null","-"],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",out)]; en=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",out)]
cuts=[(a+0.15,b-0.15) for a,b in zip(st,en) if b-a>0.45 and a>0.05]
dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","vo.mp3"],capture_output=True,text=True).stdout)
keep=[]; p=0
for a,b in cuts: keep.append((p,a)); p=b
keep.append((p,dur))
f="".join(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[k{i}];" for i,(a,b) in enumerate(keep))+"".join(f"[k{i}]" for i in range(len(keep)))+f"concat=n={len(keep)}:v=0:a=1[o]"
subprocess.run(["ffmpeg","-loglevel","error","-y","-i","vo.mp3","-filter_complex",f,"-map","[o]","vo_cut.mp3"],check=True)
ws=json.load(open("ws_raw.json"))
def m(t): return t-sum(min(b,max(a,t))-a for a,b in cuts)
json.dump([round(m(t),3) for t in ws],open("ws.json","w")); json.dump(dict(cuts=cuts),open("cuts.json","w"))
print(len(cuts),"Schnitte, gespart",round(sum(b-a for a,b in cuts),2),"s; neu",round(dur-sum(b-a for a,b in cuts),2))
