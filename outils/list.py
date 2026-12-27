import subprocess,re,json,html,time
F={"preparation":"1mlB1Zgc8IpNFcxXSjZN0MePqldgOMpWq","coiffure":"1nZ3oitCpOpSA2OqlaM_lhZ3Zpqkt0ot-","maquillage":"1Wpy_QV8_-V5-REqSbZ7rJe6VuBrZtBK-","decouverte":"1nPRmQNboHMCzZMYjI6El2aXfWYR8pw_e","bouquet":"1Mf1puQr6Ch3ly40ldJuycTMFFfvuNSOj","mairie":"13HZeseQPd6pQPbbUtH77pXTVt3XJoFE5","ceremonie":"1YpKxP5bbVdENiNYzrqpHqxvyZ4LdlevX","invites":"1n1YLIbqMMkcCdSdUrRh6goZz39qhOKwR","exterieur":"1HHxIBHhJIqrVxoc9FgrIU9EP1cTSdpDI","salle":"1QHC0VgZ3eX0c_LyoM3jVJO8GpV6BRCa6","discours":"1UkeZhDCvd0nzVtN9HMsN-PuCvhv6zYKH","plat":"15Yey4ABdqve3xoj-93xLw35GHmEpuFVU","bal":"1IWeaig6YAd73EQ4Dv1JZakqwayZAPgSa","soiree":"1odcaRahv-T5Rkccx0fZaxEfmadml0QQq","soiree_brut":"1lFab5ue0ehc2ElB2gv9ahrxIOEjFRlmq","video":"1tOaUUIcShjtqJn1eVrMQ7f1bwJKD0d2a","avos":"1QHco3guUXfJ4YZDgJxPyyBPECWokyKKw"}
out={}
for k,i in F.items():
    t=subprocess.run(["curl","-sSL","-m","120",f"https://drive.google.com/embeddedfolderview?id={i}#list"],capture_output=True,text=True)
    h=t.stdout
    e=re.findall(r'id="entry-([\w-]+)".*?class="flip-entry-title">(.*?)</div>',h,re.S)
    out[k]=[(a,html.unescape(b)) for a,b in e]
    print(k,len(h),len(e),t.stderr[:200],[b for a,b in e[:3]])
json.dump(out,open("list.json","w"))
print(sum(map(len,out.values())))
