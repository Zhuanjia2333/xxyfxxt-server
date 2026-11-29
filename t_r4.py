# -*- coding: utf-8 -*-
import json,urllib.request,http.cookiejar
BASE="http://127.0.0.1:8766"
def op():
    cj=http.cookiejar.CookieJar(); return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
def post(o,p,d):
    r=urllib.request.Request(BASE+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"},method="POST");return o.open(r,timeout=180)
def get(o,p): return o.open(BASE+p,timeout=180)
def login(u,p):
    o=op(); post(o,"/api/auth/login",{"username":u,"password":p}); return o

a=login("admin","Admin@12345")
print("style",json.loads(get(a,"/api/cert-style").read().decode())["style"]["title"])
print("save style",json.loads(post(a,"/api/cert-style",{"style":{"title_size":46,"accent":"#8a1f1f"}}).read().decode())["style"]["title_size"])
print("preview cert", get(a,"/api/certificates?batch=4&preview=1").status)
# 公告：督导发给指定学院的信息员
print("notice1",json.loads(post(a,"/api/notices",{"title":"文旅学院信息员本周补报提醒","body":"请文旅学院信息员于本周五前完成补报。","audience":"informant","target_college":"文旅学院","urgent":1}).read().decode()))
print("notice2",json.loads(post(a,"/api/notices",{"title":"全校站长月度例会通知","body":"定于12月3日下午在督导中心会议室召开站长例会。","audience":"station","urgent":0}).read().decode()))
# 可见性
inf=login("260803001","Demo@12345")
print("AI学院信息员可见",[n["title"] for n in json.loads(get(inf,"/api/notices").read().decode())["rows"]])
st=login("T20260303","T20260303")
print("文旅站可见",[n["title"] for n in json.loads(get(st,"/api/notices").read().decode())["rows"]])
co=login("wlxy","wlxy@2026")
print("文旅学院账号可见",[n["title"] for n in json.loads(get(co,"/api/notices").read().decode())["rows"]])
print("学院发公告",json.loads(post(co,"/api/notices",{"title":"文旅学院站长报送要求","body":"请本院站长每周至少报送5条，注意课堂要素完整。","audience":"station"}).read().decode()))
print("college rules", get(co,"/api/rules").status)
print("station rules", get(st,"/api/rules").status)
