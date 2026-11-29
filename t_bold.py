import urllib.request,http.cookiejar,json,io,docx
BASE="http://127.0.0.1:8766"
cj=http.cookiejar.CookieJar();op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
r=urllib.request.Request(BASE+"/api/auth/login",data=json.dumps({"username":"admin","password":"Admin@12345"}).encode(),headers={"Content-Type":"application/json"},method="POST");op.open(r)
h=op.open(BASE+"/api/batches/4/report?format=html").read().decode()
print("strong",h.count("<strong"),"star",h.count("**"))
b=op.open(BASE+"/api/batches/4/report?format=docx").read()
d=docx.Document(io.BytesIO(b))
bools=[(r.text[:24],r.bold) for p in d.paragraphs for r in p.runs if r.bold and len(r.text)>6][:4]
print("docx bold runs",bools)
