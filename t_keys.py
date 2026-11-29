import json, urllib.request, http.cookiejar
BASE="http://127.0.0.1:8766"
cj=http.cookiejar.CookieJar(); op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
r=urllib.request.Request(BASE+"/api/auth/login",data=json.dumps({"username":"admin","password":"Admin@12345"}).encode(),headers={"Content-Type":"application/json"},method="POST"); op.open(r)
d=json.loads(op.open(BASE+"/api/batches/4/informants").read().decode())
rows=d["rows"] if "rows" in d else d.get("informants")
print(type(rows), len(rows))
print(json.dumps(rows[0],ensure_ascii=False)[:600])
