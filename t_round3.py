# -*- coding: utf-8 -*-
import json, urllib.request, http.cookiejar, re
BASE="http://127.0.0.1:8766"
def sess():
    cj=http.cookiejar.CookieJar(); op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj)); return op
def post(op,path,obj):
    r=urllib.request.Request(BASE+path,data=json.dumps(obj).encode(),headers={"Content-Type":"application/json"},method="POST")
    return op.open(r,timeout=90)
def get(op,path):
    return op.open(BASE+path,timeout=120)
def login(u,p):
    op=sess(); r=post(op,"/api/auth/login",{"username":u,"password":p}); return op,json.loads(r.read().decode())
a,_=login("admin","Admin@12345")
b=json.loads(get(a,"/api/state").read().decode())
print("batches",[ (x["id"],x.get("records")) for x in b.get("batches",[])][:5])
print("stations",len(json.loads(get(a,"/api/stations").read().decode())["rows"]))
print("notices",len(json.loads(get(a,"/api/notices").read().decode())["rows"]))
print("notice_post",json.loads(post(a,"/api/notices",{"title":"关于开展本学期第二次随堂评教的通知","body":"请各学院信息员、站长于12月5日前完成第二轮报送。","audience":"all"}).read().decode()))
bid=b["batches"][0]["id"] if b.get("batches") else 0
r=get(a,f"/api/batches/{bid}/report?format=html"); h=r.read().decode()
print("report has ** :", "**" in h, "len", len(h))
r=get(a,f"/api/batches/{bid}/report?format=docx"); d=r.read(); print("docx", len(d), r.headers.get("Content-Type"))
r=get(a,f"/api/batches/{bid}/export.xlsx?template=source"); print("source xlsx", len(r.read()))
r=get(a,f"/api/batches/{bid}/source-file"); print("source-file", r.status, len(r.read()))
r=get(a,f"/api/certificates?batch={bid}"); ch=r.read().decode(); print("cert page", r.status, "证书" in ch)
# station login
op,_=login("T20260303","T20260303")
st=json.loads(get(op,"/api/auth/me").read().decode()) if True else {}
print("station me", st.get("user",{}).get("role"), st.get("must_change"))
try:
    s=json.loads(get(op,"/api/state").read().decode()); print("station state ok", [x["id"] for x in s.get("batches",[])])
except Exception as e: print("station state err", e)
try:
    print("station stations", len(json.loads(get(op,"/api/stations").read().decode())["rows"]))
except Exception as e: print("station stations err", e)
try:
    print("station notices", len(json.loads(get(op,"/api/notices").read().decode())["rows"]))
except Exception as e: print("station notices err", e)
try:
    get(op,"/api/users"); print("station users ALLOWED (bad)")
except Exception as e: print("station users denied", getattr(e,"code","?"))
