import json
p=json.load(open("i18n/vscode-language-pack-zh-hans/package.json",encoding="utf-8"))
p["displayName"]="Chinese (Simplified) 简体中文 Language Pack — Grok Build IDE 适配版"
p["description"]="简体中文语言包（基于微软 vscode-loc，MIT）。含 Grok Build IDE 3.33.x 专有词条与术语统一：智能体/对话/仓库/标签页/工作区/工作进程/额度；Cursor 专名保留英文。"
p["engines"]={"vscode":"^1.90.0"}
p["version"]="1.148.1"
p["repository"]={"type":"git","url":"https://github.com/wuwuzhazha/grok-build-ide-zh-hans"}
p["homepage"]="https://github.com/wuwuzhazha/grok-build-ide-zh-hans"
json.dump(p,open("i18n/vscode-language-pack-zh-hans/package.json","w",encoding="utf-8"),ensure_ascii=False,indent="\t")
print("package.json updated")
# quick validate
json.load(open("i18n/vscode-language-pack-zh-hans/package.json",encoding="utf-8"))
json.load(open("i18n/vscode-language-pack-zh-hans/translations/main.i18n.json",encoding="utf-8"))
print("json valid")
