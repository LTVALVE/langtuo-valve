import re, json
h = open(r"C:\Users\Admin\Doubao\chats\lt-blog-dec\repo\products.html", encoding="utf-8").read()
# seriesPages 键
m = re.search(r"var seriesPages = \{(.*?)\};", h, re.S)
keys = re.findall(r"'([^']+)'\s*:\s*'([^']+)'", m.group(1))
print("seriesPages:", len(keys))
for k, v in keys: print(f"   {k} -> {v}")
# 找产品数据结构里的系列名
names = re.findall(r"series\s*:\s*'([^']+)'", h) + re.findall(r'name\s*:\s*[^,\n]*系列', h)
print("\ndata series occurrences:", len(names))
