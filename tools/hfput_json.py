"""PUT several files using a saved media_upload result. usage: hfput_json.py RESULT.json file1 file2 ... (same order). Prints media_id file status."""
import json,sys,subprocess
from concurrent.futures import ThreadPoolExecutor as T
t=open(sys.argv[1]).read();u=json.loads(t[t.index('{'):t.rindex('}')+1])['uploads']
def f(a):
    r=subprocess.run(['curl','-s','-o','/dev/null','-w','%{http_code}','-X','PUT','-H','Content-Type: '+a[0]['content_type'],'-H','If-None-Match: *','--data-binary','@'+a[1],a[0]['upload_url']],capture_output=True,text=True).stdout
    return a[0]['media_id'],a[1],r
with T(6) as p:
    for r in p.map(f,zip(u,sys.argv[2:])): print(*r)
