import re,sys,html,subprocess
cat=sys.argv[1]
t=subprocess.run(['curl','-sS','-m','30','-A','Mozilla/5.0','-L',f'https://mixkit.co/free-sound-effects/{cat}/'],capture_output=True,text=True).stdout
ids=[];[ids.append(x) for x in re.findall(r'/sfx/(\d+)/\1-preview\.mp3',t) if x not in ids]
for sid in ids:
    i=t.find(f'/sfx/{sid}/'); m=re.search(r'<h2[^>]*>\s*([^<]{3,80}?)\s*</h2>',t[i:i+6000])
    d=re.search(r'data-test-id="duration"[^>]*>\s*([0-9:]+)',t[i:i+8000])
    print(sid,'|',html.unescape(m.group(1)) if m else '?','|',d.group(1) if d else '')
