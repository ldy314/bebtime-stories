# -*- coding: utf-8 -*-
"""12 月批次注入：幂等（已存在 id 跳过，绝不改写）+ union 远端自动化内容 + state 对齐 + 合集重生成"""
import json, io, os, re, subprocess, sys

EMB_RE = re.compile(r'const EMBEDDED_STORIES = \[.*?\];', re.S)
LOCS = [r'C:/Users/Administrator/WorkBuddy/Claw/github-bedtime-stories',
        r'C:/Users/Administrator/WorkBuddy/Claw/bedtime-story-app',
        r'D:/code test/睡前故事',
        r'D:/code test/睡前故事/github-pages']
CLOUD = LOCS[0]

sys.path.insert(0, r'D:/code test/睡前故事/scripts')
from dec2_data_1 import D1
from dec2_data_2 import D2
from dec2_data_3 import D3
from dec2_data_4 import D4

NEW = D1 + D2 + D3 + D4
new_ids = [d['id'] for d in NEW]
assert len(new_ids) == len(set(new_ids)), 'NEW 数据内部 id 重复'
print('本次手写新篇:', len(NEW))

# 远端自动化内容
out = subprocess.run(['git', '-C', CLOUD, 'show', 'origin/main:stories.json'],
                     capture_output=True).stdout
remote = {s['id']: s for s in json.loads(out.decode('utf-8'))}
print('远端:', len(remote))

for loc in LOCS:
    sp = os.path.join(loc, 'stories.json')
    ss = json.load(io.open(sp, encoding='utf-8'))
    ids = {s['id'] for s in ss}
    add_new = [d for d in NEW if d['id'] not in ids]
    add_remote = [remote[i] for i in remote if i not in ids]
    ss.extend(add_new)
    ss.extend(add_remote)
    nid = [s['id'] for s in ss]
    assert len(nid) == len(set(nid)), 'DUP in ' + loc
    ss.sort(key=lambda s: s.get('id', ''))
    json.dump(ss, io.open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    html = io.open(os.path.join(loc, 'index.html'), encoding='utf-8').read()
    new_line = 'const EMBEDDED_STORIES = ' + json.dumps(ss, ensure_ascii=False, separators=(',', ':')) + ';'
    io.open(os.path.join(loc, 'index.html'), 'w', encoding='utf-8').write(EMB_RE.sub(new_line, html, count=1))
    print(f'{loc[-25:]}: 新增手写 {len(add_new)} + 远端 {len(add_remote)} -> 总 {len(ss)}')

# state 对齐云端（自动化已推进到 next=43）
state_out = subprocess.run(['git', '-C', CLOUD, 'show', 'origin/main:dangdang-series-state.json'],
                           capture_output=True).stdout
state = json.loads(state_out.decode('utf-8'))
json.dump(state, io.open(os.path.join(CLOUD, 'dangdang-series-state.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
import shutil
for dst in [r'D:/code test/睡前故事/dangdang-series-state.json',
            r'D:/code test/睡前故事/github-pages/dangdang-series-state.json',
            r'C:/Users/Administrator/WorkBuddy/automation-2026-07-16-11-56-46/dangdang-series-state.json']:
    shutil.copyfile(os.path.join(CLOUD, 'dangdang-series-state.json'), dst)
print('state 同步: next =', state['episode'], '| continuity:', len(state['continuity']))
