import re
text = "Question Input:\nThe value of with 9 Characters with Allowed Characters x,y,z,d,e,f"
m_num = re.search(r'\d+', text)
n = int(m_num.group()) if m_num else 1
m_allowed = re.search(r'Allowed Characters\s*([a-zA-Z, ]+)', text)
if m_allowed:
    allowed_raw = m_allowed.group(1)
    allowed = re.findall(r'[a-z]', allowed_raw.lower())
else:
    allowed = re.findall(r'[a-z]', text.lower())
if not allowed:
    allowed = ['a']
half_len = (n + 1) // 2
half = ''.join(allowed[i % len(allowed)] for i in range(half_len))
if n % 2 == 0:
    pal = half + half[::-1]
else:
    pal = half + half[:-1][::-1]
print(pal)