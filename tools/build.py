#!/usr/bin/env python3
"""Build the offline web-app copy of the game from its index.html.
Usage: python3 build.py <path to game index.html> <site folder>
Adds: local fonts, web-app manifest, home-screen icon tags and the offline service worker.
The game file itself is not changed."""
import sys,re,hashlib,pathlib
src=pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
site=pathlib.Path(sys.argv[2])
# keep the surprise: neutral page title, and no description of the game in the page head
html,n=re.subn(r'<title>[^<]*</title>','<title>Xmas BFI Quiz</title>',src,count=1);assert n==1
html=re.sub(r'<meta name="claude:search"[^>]*>\s*','',html)
html=re.sub(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*','',html)
html,n=re.subn(r'<link href="https://fonts\.googleapis\.com/css2[^"]*" rel="stylesheet">','<link href="fonts.css" rel="stylesheet">',html)
assert n==1,'font link not found'
head='''<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#120c1f">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black">
<meta name="apple-mobile-web-app-title" content="Xmas Quiz">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" href="icon-192.png">
'''
html=html.replace('</head>',head+'</head>',1)
reg='''<script>
/* offline support: keeps a copy of the game on the phone after the first visit */
if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));
</script>
'''
i=html.rindex('</body>');html=html[:i]+reg+html[i:]
(site/'index.html').write_text(html,encoding='utf-8')
ver=hashlib.sha1(html.encode()).hexdigest()[:10]
sw=(site/'tools'/'sw.template.js').read_text().replace('__VERSION__',ver)
(site/'sw.js').write_text(sw)
print('built version',ver)
