# -*- coding: utf-8 -*-
import json, urllib.request, http.cookiejar
BASE="http://127.0.0.1:8766"
cj=http.cookiejar.CookieJar(); op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
def post(path,obj):
    r=urllib.request.Request(BASE+path,data=json.dumps(obj).encode(),headers={"Content-Type":"application/json"},method="POST")
    return op.open(r,timeout=120)
def get(path): return op.open(BASE+path,timeout=120)
post("/api/auth/login",{"username":"T20260303","password":"T20260303"})
d={"course":"导游业务","teacher":"罗建平","class_time":"周一第3-4节","class_place":"文旅楼A302","content":"课堂组织有序，案例贴近岗位，建议增加随堂练习与提问互动。","rating":5}
r=post("/api/my/feedback",d); print("submit",r.status,r.read().decode()[:160])
s=json.loads(get("/api/my/summary").read().decode()); print("summary keys",list(s)[:8])
rc=json.loads(get("/api/my/records?size=5").read().decode()); print("records total",rc.get("total"))
