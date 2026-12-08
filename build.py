import base64,json,mimetypes,shutil
from pathlib import Path
p=Path('dist/server');p.mkdir(exist_ok=True,parents=True)
assets={'/'+f.name:[mimetypes.guess_type(f.name)[0] or 'application/octet-stream',base64.b64encode(f.read_bytes()).decode()] for f in Path('public').iterdir() if f.is_file()}
src='const assets='+json.dumps(assets)+';\n'
for var in ['defaults','schema','exams']:src+='const '+var+'='+Path('server/'+var+'.json').read_text()+';\n'
(p/'index.js').write_text(src+Path('server/appointments.js').read_text()+Path('server/admin-access.js').read_text()+Path('server/course.js').read_text()+Path('server/worker.js').read_text())
Path('dist/.openai').mkdir(exist_ok=True);shutil.copy('.openai/hosting.json','dist/.openai/hosting.json')
