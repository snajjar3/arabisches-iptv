import json, pathlib, subprocess, concurrent.futures, os, re
ROOT=pathlib.Path(__file__).parent
OUT=ROOT/'public'; OUT.mkdir(exist_ok=True)
def check(s):
    if not s.get('authorized') or not s.get('evidence') or not s['url'].startswith(('https://','http://')): return None
    try:
        p=subprocess.run(['ffprobe','-v','error','-rw_timeout','10000000','-show_entries','stream=codec_type,codec_name','-of','json',s['url']],capture_output=True,text=True,timeout=25)
        streams=json.loads(p.stdout).get('streams',[])
        if p.returncode==0 and any(x.get('codec_type')=='video' for x in streams): return s
    except (OSError,ValueError,subprocess.TimeoutExpired): pass
    return None
def clean(s): return re.sub(r'[\r\n\"]',' ',s)
def main():
    sources=json.loads((ROOT/'sources.json').read_text())
    unique={}
    for s in sources:
        if s['url'] not in unique: unique[s['url']]=s
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool: valid=[s for s in pool.map(check,unique.values()) if s]
    seen=set(); lines=['#EXTM3U']
    for s in sorted(valid,key=lambda s:(s['country'],s['name'])):
        key=(s['country'],s['name'].casefold())
        if key in seen: continue
        seen.add(key)
        lines.extend([f'#EXTINF:-1 group-title="{clean(s["country"])}",{clean(s["name"])}',s['url']])
    target=OUT/'arabisch.m3u'; backup=OUT/'backup.m3u'
    if not seen:
        print('Keine geprüften Streams; bestehende Liste bleibt erhalten.'); return
    if target.exists(): backup.write_bytes(target.read_bytes())
    else: backup.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    tmp=target.with_suffix('.tmp'); tmp.write_text('\n'.join(lines)+'\n',encoding='utf-8'); os.replace(tmp,target)
    print(f'{len(seen)} Sender veröffentlicht')
if __name__=='__main__': main()
