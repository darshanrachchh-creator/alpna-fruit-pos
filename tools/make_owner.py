"""Makes owner.html, the Alpna Owner app, from index.html (the POS). Same engine and billing cloud; the shop block
sees window.ALPNA_APP='owner', hides the billing screens and shows only the backend.
Run after every change to index.html:  python3 tools/make_owner.py   (--check: fail if owner.html is out of date)"""
import sys
s=open('index.html',encoding='utf-8').read()
def rp(a,b):
    global s
    assert s.count(a)==1,a;s=s.replace(a,b)
rp('<head>\n',"<head>\n    <script>window.ALPNA_APP='owner'</script>\n")
rp('<meta name="apple-mobile-web-app-title" content="Alpna Fruit POS">','<meta name="apple-mobile-web-app-title" content="Alpna Owner">')
rp('<title>Alpna Fruit POS — 8-Device Mobile Billing App</title>','<title>Alpna Owner</title>')
if '--check' in sys.argv:
    ok=open('owner.html',encoding='utf-8').read()==s
    print('owner.html is up to date' if ok else 'owner.html is OUT OF DATE: run python3 tools/make_owner.py');sys.exit(0 if ok else 1)
open('owner.html','w',encoding='utf-8').write(s);print('owner.html written')
