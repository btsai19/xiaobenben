import json,re
from opencc import OpenCC
cc=OpenCC('tw2sp')
R=[('纪录','记录'),('帐','账'),('主画面','主屏幕'),('这支手机','这部手机'),('这支设备','这台设备'),('资料','数据'),('预设','默认'),('软体','软件'),('网路','网络'),('档案','文件'),('讯息','消息'),('萤幕','屏幕'),('点选','点击'),('登入','登录'),('伺服器','服务器')]
def cn(k):
    v=cc.convert(k)
    for a,b in R:v=v.replace(a,b)
    return v
def load(s,name):
    i=s.index('const '+name+'=')+len('const '+name+'=');d,end=json.JSONDecoder().raw_decode(s,i);return d,i,end
def put(s,name,d):
    _,i,end=load(s,name);return s[:i]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[end:]
def add(s,entries):
    """entries: zh key -> [en,ko,es,fr,hi,ja]"""
    D,_,_=load(s,'DICT');J,_,_=load(s,'DJA');C,_,_=load(s,'DCN')
    for k,v in entries.items():
        assert len(v)==6,k
        D[k]=v[:5];J[k]=v[5]
        c=cn(k)
        if c!=k:C[k]=c
    s=put(s,'DICT',D);s=put(s,'DJA',J);s=put(s,'DCN',C);return s
