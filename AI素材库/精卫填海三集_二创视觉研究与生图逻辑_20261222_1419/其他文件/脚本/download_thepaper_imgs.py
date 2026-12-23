import urllib.request,re,os
from lxml import html
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
task=r"D:\AI日志\精卫填海三集_二创视觉研究与生图逻辑_20261222_1419"
out=os.path.join(task,"图片","参考封面","阿盐_穿越山海经"); os.makedirs(out,exist_ok=True)
url="https://m.thepaper.cn/newsDetail_forward_33571519"
b=urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":UA}),timeout=25).read()
doc=html.fromstring(b)
imgs=[]
for i in doc.xpath("//img"):
    src=i.get("src") or i.get("data-src") or ""
    if "imgpai.thepaper.cn" in src:
        imgs.append(src)
print("imgs",len(imgs))
for i,u in enumerate(dict.fromkeys(imgs)):
    try:
        d=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA,"Referer":"https://m.thepaper.cn/"}),timeout=25).read()
        fn=os.path.join(out,f"thepaper_{i+1:02d}.jpg"); open(fn,"wb").write(d); print(fn,len(d))
    except Exception as e: print("ERR",u,e)
