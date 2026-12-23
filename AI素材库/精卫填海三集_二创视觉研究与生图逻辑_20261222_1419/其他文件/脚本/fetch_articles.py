import urllib.request
from lxml import html
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
out=r"D:\AI日志\精卫填海三集_二创视觉研究与生图逻辑_20261222_1419\其他文件\原始响应\网页"
for name,url in [("aitop_qiguang","https://www.aitop100.cn/infomation/details/34417.html"),("toutiao_qiguang","https://www.toutiao.com/article/7680857645997998601/"),("toutiao_bubaichi","https://www.toutiao.com/article/7256192370117886521/")]:
    try:
        req=urllib.request.Request(url,headers={"User-Agent":UA,"Accept-Language":"zh-CN,zh;q=0.9"})
        b=urllib.request.urlopen(req,timeout=25).read()
        print("====",name,len(b))
        doc=html.fromstring(b)
        for bad in doc.xpath('//script|//style|//noscript'): bad.drop_tree()
        t="\n".join(x.strip() for x in doc.text_content().splitlines() if x.strip())
        open(out+"\\"+name+".txt","w",encoding="utf-8").write(t)
        print(t[:1500].replace("\n"," | "))
    except Exception as e: print("ERR",name,e)
