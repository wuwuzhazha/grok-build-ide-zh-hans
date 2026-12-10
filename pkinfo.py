import json
p=json.load(open('i18n/vscode-language-pack-zh-hans/package.json',encoding='utf-8'))
print('pack name:',p['name'],'version:',p['version'],'license:',p.get('license'))
print('engines:',p.get('engines'))
locs=p['contributes']['localizations'][0]
print('loc keys:',list(locs.keys()),'n trans:',len(locs['translations']))
print('translation ids:',[t['id'] for t in locs['translations']][:8])
