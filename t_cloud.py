import json,urllib.request,http.cookiejar
BASE="http://8.137.149.106:8765"
cj=http.cookiejar.CookieJar();op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
def post(p,o):
    r=urllib.request.Request(BASE+p,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"},method="POST");return op.open(r,timeout=180)
post("/api/auth/login",{"username":"admin","password":"Admin@12345"})
print("stations",len(json.loads(op.open(BASE+"/api/stations").read().decode())["rows"]))
print("notices",len(json.loads(op.open(BASE+"/api/notices").read().decode())["rows"]))
b=json.loads(op.open(BASE+"/api/state").read().decode());bid=b["batches"][0]["id"]
h=op.open(BASE+f"/api/batches/{bid}/report?format=html").read().decode();print("bid",bid,"strong",h.count("<strong"),"star",h.count("**"))
d=op.open(BASE+f"/api/batches/{bid}/report?format=docx").read();print("docx",len(d))
x=op.open(BASE+f"/api/batches/{bid}/export.xlsx?template=source").read();print("source",len(x))
c=op.open(BASE+f"/api/certificates?batch={bid}").read().decode();print("cert",len(c))
st=json.loads(op.open(BASE+"/api/roster/overview").read().decode());print("roster stations",st.get("stations"))
