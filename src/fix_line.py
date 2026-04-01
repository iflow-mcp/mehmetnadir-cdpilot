with open('cdpilot.py', 'r') as f:
    lines = f.readlines()

# 第2046行（索引2045）
old_text = 'safe=":/?#[]@!$&\'()*+,;="'
new_text = 'safe=SAFE_CHARS'
lines[2045] = lines[2045].replace(old_text, new_text)

with open('cdpilot.py', 'w') as f:
    f.writelines(lines)

print(f"修改完成")
print(f"第2046行: {lines[2045].rstrip()}")
