# -*- coding: utf-8 -*-
import json, urllib.request, http.cookiejar
BASE="http://127.0.0.1:8766"
def sess():
    cj=http.cookiejar.CookieJar(); return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
def post(op,path,obj):
    r=urllib.request.Request(BASE+path,data=json.dumps(obj).encode(),headers={"Content-Type":"application/json"},method="POST")
    return op.open(r,timeout=180)
def get(op,path): return op.open(BASE+path,timeout=180)
def login(u,p):
    op=sess(); post(op,"/api/auth/login",{"username":u,"password":p}); return op
st=login("T20260303","T20260303")
ov=json.loads(get(st,"/api/batches/4/summary").read().decode())
m=ov.get("metrics",{}); print("station overview records",m.get("records"),"rate",m.get("rate"),"college",ov.get("college"))
try:
    r=post(st,"/api/my/feedback",{"tid":"20150001","teacher":"","course":"","class_name":"","content":"文旅学院站长测试报送：课堂组织有序，建议增加随堂练习。","rating":5})
    print("station submit",r.status, r.read().decode()[:120])
except Exception as e:
    print("station submit err",e, getattr(e,"read",lambda:b"")()[:200])
co=login("wlxy","wlxy@2026")
rows=json.loads(get(co,"/api/stations").read().decode())["rows"]; print("college stations",len(rows),[x["tid"] for x in rows])
try:
    r=post(co,"/api/stations/T20260303/reset-password",{}); print("college reset",r.read().decode())
except Exception as e: print("college reset err",e)
try:
    req=urllib.request.Request(BASE+"/api/stations/T20260303",method="DELETE"); co.open(req); print("college delete ALLOWED (bad)")
except Exception as e: print("college delete denied",getattr(e,"code","?"))
try:
    r=post(co,"/api/notices",{"title":"文旅学院本周评教安排","body":"请本院信息员与站长于本周五前完成报送。","audience":"informant"}); print("college notice",r.status)
except Exception as e: print("college notice err",e)
inf=login("260803001","Demo@12345")
nn=json.loads(get(inf,"/api/notices").read().decode())["rows"]; print("informant notices",[(n["title"],n["audience"]) for n in nn])

