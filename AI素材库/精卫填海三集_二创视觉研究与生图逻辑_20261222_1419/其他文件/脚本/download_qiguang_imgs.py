import urllib.request,os
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
out=r"D:\AI日志\精卫填海三集_二创视觉研究与生图逻辑_20261222_1419\图片\参考封面\栖光_天宫之约"; os.makedirs(out,exist_ok=True)
urls={
"qiguang_aitop_01.png":"https://aitop100app-1251510006.cos.ap-shanghai.myqcloud.com/public/2026/08/07/14/15/16/10a7cac5-e116-4366-9f9e-c37e1c9b9025.png",
"qiguang_aitop_02.png":"https://aitop100app-1251510006.cos.ap-shanghai.myqcloud.com/public/2026/08/07/13/42/51/8b32f966-f6b2-4285-ae12-2e5dbd784bfb.png",
"qiguang_aitop_03.png":"https://aitop100app-1251510006.cos.ap-shanghai.myqcloud.com/public/2026/08/07/13/42/37/6d4a3f88-65ed-4f17-b8ad-69d7efa3a6d8.png"}
for fn,u in urls.items():
    try:
        b=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA,"Referer":"https://www.aitop100.cn/"}),timeout=30).read()
        open(os.path.join(out,fn),"wb").write(b); print(fn,len(b))
    except Exception as e: print("ERR",fn,e)
