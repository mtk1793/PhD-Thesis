import json, pathlib, urllib.request, hashlib, zipfile
root=pathlib.Path(__file__).resolve().parent
out=root/'downloads'; out.mkdir(exist_ok=True)
report=[]
for item in json.loads((root/'manifest.json').read_text()):
    if item['license_status'] not in ('MIT','GPL-3.0'): continue
    name=item['repository']; target=out/(item['id']+'_'+name.split('/')[-1]+'.zip')
    try:
        req=urllib.request.Request('https://api.github.com/repos/'+name,headers={'User-Agent':'CAPSM-source-acquisition'})
        with urllib.request.urlopen(req,timeout=60) as r: meta=json.load(r)
        license_id=(meta.get('license') or {}).get('spdx_id')
        if license_id not in ('MIT','GPL-3.0'): raise ValueError('Review current upstream license: '+str(license_id))
        branch=meta['default_branch']
        with urllib.request.urlopen('https://api.github.com/repos/'+name+'/commits/'+branch,timeout=60) as r: sha=json.load(r)['sha']
        urllib.request.urlretrieve('https://codeload.github.com/'+name+'/zip/'+sha,target)
        with zipfile.ZipFile(target) as z:
            if z.testzip(): raise ValueError('Corrupt ZIP')
            models=[n for n in z.namelist() if n.lower().endswith(('.slx','.mdl','.plecs'))]
        report.append(dict(repository=name,commit=sha,sha256=hashlib.sha256(target.read_bytes()).hexdigest(),models=models))
    except Exception as e:
        report.append(dict(repository=name,error=str(e)))
(out/'acquisition_report.json').write_text(json.dumps(report,indent=2))
raise SystemExit(any('error' in r for r in report))
