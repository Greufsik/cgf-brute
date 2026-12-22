import urllib.request, urllib.error, time, sys, json

TGT = "https://cergif-skins.studentiknn.workers.dev/api/admin/login"
N = int(sys.argv[1]) if len(sys.argv) > 1 else 24

def egress():
    try:
        return urllib.request.urlopen("https://api.ipify.org", timeout=15).read().decode().strip()
    except Exception as e:
        return "ERR " + str(e)

print("egress ip", egress(), flush=True)

for i in range(N):
    body = json.dumps({"password": "zzprobe%d" % i}).encode()
    req = urllib.request.Request(TGT, data=body, headers={
        "content-type": "application/json",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "origin": "https://cergif-skins.studentiknn.workers.dev",
        "referer": "https://cergif-skins.studentiknn.workers.dev/admin",
    })
    t0 = time.time()
    try:
        r = urllib.request.urlopen(req, timeout=25)
        st, txt = r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        st, txt = e.code, e.read().decode("utf-8", "replace")
    except Exception as e:
        st, txt = 0, repr(e)
    print("%2d %s %.2fs %s" % (i, st, time.time() - t0, txt[:70]), flush=True)
    time.sleep(1)
print("done", flush=True)
