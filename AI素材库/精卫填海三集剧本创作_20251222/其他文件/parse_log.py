# -*- coding: utf-8 -*-
"""解析 DSH session.v4.jsonl，压缩成可读纪要"""
import json, sys, os

SRC = r"D:\AI日志\精卫填海三集剧本创作_20251222\其他文件\session.v4.jsonl"
OUT = r"D:\AI日志\精卫填海三集剧本创作_20251222\md文件\背景_上一轮会话纪要.md"

def shorten(s, n=600):
    s = str(s)
    return s if len(s) <= n else s[:n] + f"…[截断,总长{len(s)}]"

def tool_summary(args):
    if not args:
        return ""
    try:
        a = json.loads(args)
    except Exception:
        return shorten(args, 120)
    parts = []
    for k in ('description', 'file_path', 'path', 'query', 'title', 'prompt'):
        if k in a and a[k]:
            parts.append(f"{k}={shorten(a[k], 90)}")
    return " ; ".join(parts) or "(无关键参数)"

def extract_text(content):
    """从 message content 提取纯文本"""
    out = []
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        for c in content:
            if isinstance(c, str):
                out.append(c)
            elif isinstance(c, dict) and c.get('type') == 'text' and c.get('text'):
                out.append(c['text'])
    return "\n".join(out)

def main():
    stat = {}
    user_count = 0
    with open(SRC, encoding='utf-8') as f, open(OUT, 'w', encoding='utf-8') as w:
        w.write("# 上一轮会话纪要（session.v4.jsonl 压缩解析）\n\n")
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                ev = json.loads(line)
            except Exception:
                continue
            t = ev.get('type', '?')
            stat[t] = stat.get(t, 0) + 1
            if t == 'session':
                w.write(f"## 会话元信息\n- id: {ev.get('id')}\n- cwd: {ev.get('cwd')}\n"
                        f"- 预设: {ev.get('agentPreset')}\n- 时间: {ev.get('createdAt')}\n\n")
                continue
            if t == 'permission/preset':
                continue
            data = ev.get('data') or {}
            if t == 'user/message':
                msg = data.get('message') or {}
                txt = extract_text(msg.get('content'))
                if txt.strip():
                    user_count += 1
                    w.write(f"\n\n{'='*70}\n## 【用户消息 #{user_count}】turn={data.get('turn')}\n{'='*70}\n{txt.strip()}\n")
                continue
            if t == 'assistant/message':
                msg = data.get('message') or {}
                content = msg.get('content') or []
                for c in content:
                    if not isinstance(c, dict):
                        continue
                    if c.get('type') == 'text' and c.get('text'):
                        w.write(f"\n### 📝 助手回复 (turn {data.get('turn')})\n{c['text'].strip()}\n")
                    elif c.get('type') == 'tool-call':
                        w.write(f"\n- 🔧 工具调用: {c.get('name')} | {tool_summary(c.get('arguments',''))}\n")
                continue
            if t == 'tool/result':
                r = data.get('result')
                s = shorten(json.dumps(r, ensure_ascii=False) if not isinstance(r, str) else r, 500)
                w.write(f"  ↳ 结果: {s}\n")
                continue
        w.write(f"\n\n---\n## 事件类型统计\n```\n" + json.dumps(stat, ensure_ascii=False, indent=2) + "\n```\n")
    print("done, lines:", sum(stat.values()))
    print("output:", OUT, os.path.getsize(OUT), "bytes")

if __name__ == '__main__':
    main()
