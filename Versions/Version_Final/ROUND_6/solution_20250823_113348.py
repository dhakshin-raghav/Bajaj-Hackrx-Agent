import re
text = "Check Whether The Given String is palidrome or Not The String is xyzdedzyx"
m = re.search(r"The\s+String\s+is\s*(.*)", text, re.IGNORECASE)
s = m.group(1).strip() if m else text.strip()
t = ''.join(ch.lower() for ch in s if ch.isalnum())
i, j = 0, len(t) - 1
is_pal = True
while i < j:
    if t[i] != t[j]:
        is_pal = False
        break
    i += 1
    j -= 1
print(is_pal)