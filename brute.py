import requests, time, sys, os, json
B='https://cergif-skins.studentiknn.workers.dev'
EP='/api/admin/login'
try:
    ip=requests.get('https://api.ipify.org?format=text',timeout=15).text.strip()
except Exception as e:
    ip='?'+str(e)
print('egress ip',ip,flush=True)
N=int(os.environ.get('N','24'))
for i in range(N):
    pw='zzprobe%d'%i
    t=time.time()
    try:
        r=requests.post(B+EP,json={'password':pw},timeout=20,headers={'User-Agent':'Mozilla/5.0'})
        print('%2d %s %.2fs %s'%(i,r.status_code,time.time()-t,r.text[:70]),flush=True)
    except Exception as e:
        print('%2d ERR %s'%(i,e),flush=True)
    time.sleep(1)
print('done',flush=True)
