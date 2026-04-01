with open('cdpilot.py', 'r') as f:
    lines = f.readlines()

# 找到第2045行（索引2044）并修复
for i, line in enumerate(lines):
    if 'cmd_new_tab' in line and i > 2030 and i < 2050:
        print(f"Found at line {i+1}: {line.rstrip()}")
        # 找到包含safe的下一行
        if i+1 < len(lines) and 'safe=' in lines[i+1]:
            print(f"Next line {i+2}: {lines[i+1].rstrip()}")
            # 在import urllib.parse后面添加SAFE_CHARS
            if i+2 < len(lines):
                safe_chars_line = '    SAFE_CHARS = ":/?#[]@!$&\'()*+,;="\n'
                lines.insert(i+2, safe_chars_line)
                # 修改safe行
                lines[i+3] = lines[i+3].replace('safe=":/?#[]@!$&\'()*+,;=")', 'safe=SAFE_CHARS)')
                print(f"Modified line {i+4}: {lines[i+3].rstrip()}")
                break

with open('cdpilot.py', 'w') as f:
    f.writelines(lines)

print("修复完成")
