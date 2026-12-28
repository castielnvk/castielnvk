"""timeline: her voice opens; six sung phrases sit in the real pauses of the narration"""
OV,VD=3.62,69.32
# pause in the narration, key, take (work/bed), start of that take in the episode, sung phrase from-to (episode time)
INS=[(20.20,"xos","v6",39,65.62,69.95),(26.15,"sq","v4",59,60.70,63.55),(31.35,"rey","v2",37.5,38.33,42.90),(36.70,"yem","v1a",59.5,60.15,62.30),(58.10,"yasa","v8",47,72.45,75.88),(62.90,"bes","v5",28,51.95,54.62)]
PAD=.12
dur=lambda q:q[5]-q[4]+PAD
def v(s): return OV+s+sum(dur(q) for q in INS if q[0]<=s+1e-6)
INAT={q[1]:OV+q[0]+sum(dur(z) for z in INS if z[0]<q[0]) for q in INS}      # where each phrase starts in the film
END=v(VD); TOTAL=END+2.3
