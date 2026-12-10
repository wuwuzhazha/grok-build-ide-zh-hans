import json
p=json.load(open("i18n/vscode-language-pack-zh-hans/package.json",encoding="utf-8"))
p["publisher"]="wuwuzhazha"
json.dump(p,open("i18n/vscode-language-pack-zh-hans/package.json","w",encoding="utf-8"),ensure_ascii=False,indent="\t")
print("publisher:",p["publisher"],"version:",p["version"])
