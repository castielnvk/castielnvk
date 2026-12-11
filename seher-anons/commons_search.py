import sys,json,subprocess,urllib.parse
q=sys.argv[1]; n=sys.argv[2] if len(sys.argv)>2 else '15'
u="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({'action':'query','format':'json','generator':'search','gsrnamespace':6,'gsrlimit':n,'gsrsearch':q+' filetype:audio','prop':'imageinfo','iiprop':'url|size|extmetadata','iiextmetadatafilter':'LicenseShortName'})
r=subprocess.run(['curl','-sS','-m','40','-A','ArazAnonsBot/1.0 (audio for radio promo)',u],capture_output=True,text=True).stdout
try: d=json.loads(r)
except Exception: print('ERR',r[:200]); sys.exit()
for p in (d.get('query',{}).get('pages',{}) or {}).values():
    ii=p['imageinfo'][0]; lic=ii.get('extmetadata',{}).get('LicenseShortName',{}).get('value')
    print(p['title'][5:80],'|',lic,'|',ii.get('size'),'|',ii['url'])
