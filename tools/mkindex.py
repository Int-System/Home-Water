# light/page.html -> light/index.html (standalone page for GitHub Pages)
import sys
d=sys.argv[1] if len(sys.argv)>1 else 'light'
page=open(d+'/page.html',encoding='utf8').read()
k0=page.index('<header class="topbar">')
full='<!doctype html>\n<html lang="th">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'+page[:k0]+'\n</head>\n<body>\n'+page[k0:]+'\n</body>\n</html>\n'
open(d+'/index.html','w',encoding='utf8').write(full); print('index.html',len(full.encode())//1024,'KB')
