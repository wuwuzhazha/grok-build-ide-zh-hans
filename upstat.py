import json,re
p="i18n/vscode-language-pack-zh-hans/translations/main.i18n.json"
d=json.load(open(p,encoding="utf-8"))
cnt={"存储库":0,"聊天":0,"您的":0,"分叉":0,"选项卡":0,"锁屏提醒":0,"邮箱":0,"暂存":0,"水合":0}
for mod,m in d["contents"].items():
    for k,v in m.items():
        if isinstance(v,str):
            for t in cnt:
                if t in v: cnt[t]+=1
print(cnt)
total=sum(len(m) for m in d["contents"].values())
print("total keys:",total)
