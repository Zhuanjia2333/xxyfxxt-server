import urllib.request,http.cookiejar,json
BASE="http://127.0.0.1:8766"
cj=http.cookiejar.CookieJar();op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
r=urllib.request.Request(BASE+"/api/auth/login",data=json.dumps({"username":"admin","password":"Admin@12345"}).encode(),headers={"Content-Type":"application/json"},method="POST");op.open(r)
h=op.open(BASE+"/api/batches/4/report?format=html").read().decode()
print("strong",h.count("<strong"),"b tags",h.count("<b>"))
i=h.find("<strong"); print(h[i-120:i+160] if i>0 else "none")
