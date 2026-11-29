import json,urllib.request,http.cookiejar
BASE="http://127.0.0.1:8766"
def op():
    cj=http.cookiejar.CookieJar(); return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
def post(o,p,d):
    r=urllib.request.Request(BASE+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"},method="POST");return o.open(r,timeout=120)
def get(o,p): return o.open(BASE+p,timeout=120)
def login(u,p):
    o=op(); post(o,"/api/auth/login",{"username":u,"password":p}); return o
a=login("admin","Admin@12345")
print(post(a,"/api/settings",{"ui":{"icp":"ICP 备案审核中（证书下发后更新）","tech":"技术支持：四川梵卓文化传媒有限责任公司　技术员：唐皓渝"}}).status)
st=login("T20260303","T20260303")
print("station rules",get(st,"/api/rules").status)
nn=json.loads(get(a,"/api/notices").read().decode())["rows"]
print("order",[(n["title"],n.get("urgent"),n.get("target_college")) for n in nn])
print("cert style",json.loads(get(a,"/api/cert-style").read().decode())["style"])
