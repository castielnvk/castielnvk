import subprocess
ov=[("t1",.3,3.2),("c1",3.65,7.0),("c2",7.4,9.7),("c3",10.0,12.6),("c4",13.15,16.45),("c5",16.5,18.5),("c6",20.1,22.95),("c7",23.0,24.1),("c8",24.15,26.6),("c9",31.6,33.55),("end",33.6,37.4)]
inp=["-i","base.mp4","-loop","1","-framerate","25","-t","37.4","-i","ov/frame.png"]
fc="[0:v]pad=1080:1920:0:200:0x060a0d[b];[b][1:v]overlay=0:0:enable='lt(t,33.6)'[v0];"
for i,(n,a,z) in enumerate(ov):
    d=z-a;inp+=["-loop","1","-framerate","25","-t",f"{d:.2f}","-i",f"ov/{n}.png"]
    fd=.35 if n=="end" else .18
    out="" if n=="end" else f",fade=t=out:st={d-.15:.2f}:d=0.15:alpha=1"
    fc+=f"[{i+2}:v]format=rgba,fade=t=in:d={fd}:alpha=1{out},setpts=PTS+{a}/TB[o{i}];[v{i}][o{i}]overlay=0:0:eof_action=pass[v{i+1}];"
fc+=f"[v{len(ov)}]fade=t=in:d=0.3,fade=t=out:st=36.9:d=0.5,format=yuv420p[v]"
subprocess.run(["ffmpeg","-v","error","-y",*inp,"-i","mix.wav","-filter_complex",fc,"-map","[v]","-map",f"{len(ov)+2}:a","-t","37.4","-c:v","libx264","-preset","fast","-crf","16","-pix_fmt","yuv420p","-c:a","aac","-b:a","256k","-movflags","+faststart","final.mp4"],check=True)
