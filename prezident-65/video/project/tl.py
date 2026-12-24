B=60/130;F=30;G='new/';N=14;P=N//2
L=[("xa9uskw",152.0,4,1015,790,None),("xbvjo1q",28.6,2,960,1050,"zoom"),("xbutju6_a",102.14,3,925,796,"subj"),("xbvozcu",29.0,3,800,796,"whip"),
("xbv4ony",86.2,3,1060,1080,"blade"),("xbvjo1q",34.4,3,960,1050,"star"),("xake4uu",11.85,4,1125,1080,"subj"),
("xbutju6_a",109.52,4,925,796,"blade"),("xa9uskw",158.6,3,1062,790,"whip"),("xa9uskw",164.35,3,1215,690,"subj"),
("xa9uskw",138.3,4,662,690,"star"),("xbvozcu",12.6,2,1060,796,"zoom"),("xbv4ony",79.0,2,890,1080,"whip"),("x9tf86c",30.0,3,945,1080,"blade"),
("xaa2wry",73.5,3,722,796,"star"),("xbv4ony",82.3,2,740,1080,"zoom"),("xbvjo1q",60.8,3,960,1050,"subj"),("xbv4ony",93.0,3,840,1080,"whip"),("xbutju6_a",994.95,6,1080,796,"blade")]
W,H=1080,1500
S=[round(sum(x[2] for x in L[:i])*B*F) for i in range(len(L)+1)]
