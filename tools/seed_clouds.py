"""Puts the two clouds into the app the APK workflows build (www/index.html), so a new phone connects by itself:
billing (the reworked POS's own Firebase) and the shop (customer app, orders, stock). Filled in once per phone
(alpna_cfg_seeded): "Use Local Only" or unlinking on that phone stays as chosen. Web configs are not secret.
Usage: python3 tools/seed_clouds.py www/index.html"""
import json,sys
c=json.load(open('tools/clouds.json'));p=sys.argv[1];s=open(p,encoding='utf-8').read()
js=('if(!localStorage.getItem("alpna_cfg_seeded")){'
  'if(!localStorage.getItem("alpna_webshop_cfg"))localStorage.setItem("alpna_webshop_cfg",'+json.dumps(json.dumps(c['shop']))+');'
  'if(!localStorage.getItem("fruit_pos_firebase_cfg_v5"))localStorage.setItem("fruit_pos_firebase_cfg_v5",'+json.dumps(json.dumps(c['billing']))+');'
  'localStorage.setItem("alpna_cfg_seeded","1")}')
assert s.count('<head>\n')==1;s=s.replace('<head>\n','<head>\n    <script>try{'+js+'}catch(e){}</script>\n',1)
open(p,'w',encoding='utf-8').write(s);print('clouds filled in:',c['billing']['projectId'],c['shop']['projectId'])
