import json,subprocess,os,time,random
from concurrent.futures import ThreadPoolExecutor
L=json.load(open("list.json"))
jobs=[(k,i,n) for k,v in L.items() if k!="video" for i,n in v]
def g(j):
    k,i,n=j;d=f"img/{k}";os.makedirs(d,exist_ok=True);p=f"{d}/{i}.jpg"
    if os.path.exists(p) and os.path.getsize(p)>5000:return 1
    for a in range(6):
        r=subprocess.run(["curl","-sS","-m","60","-f","-o",p+".t",f"https://lh3.googleusercontent.com/d/{i}=s1600"],capture_output=True,text=True)
        if r.returncode==0 and os.path.getsize(p+".t")>5000:
            os.rename(p+".t",p);return 1
        time.sleep(2**a+random.random())
    print("FAIL",k,i,n,r.stderr[:100],flush=True);return 0
t=time.time();c=0
with ThreadPoolExecutor(24) as ex:
    for x in ex.map(g,jobs):
        c+=x
        if c%500==0:print(c,int(time.time()-t),flush=True)
print("DONE",c,len(jobs))
