import json,numpy as np,mediapipe as mp
from PIL import Image,ImageOps
from concurrent.futures import ProcessPoolExecutor
D=E=None
def f(x):
    global D,E
    from mediapipe.tasks.python import vision,BaseOptions as B
    if D is None:
        D=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=B(model_asset_path="face.task"),num_faces=5,output_face_blendshapes=True,min_face_detection_confidence=.5))
        E=vision.ImageEmbedder.create_from_options(vision.ImageEmbedderOptions(base_options=B(model_asset_path="emb.tflite"),l2_normalize=True))
    im=ImageOps.exif_transpose(Image.open(f"img/{x['k']}/{x['id']}.jpg")).convert("RGB")
    e=E.embed(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(np.asarray(im.resize((224,224)))))).embeddings[0].embedding
    W,H=im.size;s=int(min(W,H)*.6);o=[]
    xs=[0,(W-s)//2,W-s] if W>H else [0,W-s]; ys=[0,(H-s)//2,H-s] if H>=W else [0,H-s]
    for X in xs:
        for Y in ys:
            a=np.ascontiguousarray(np.asarray(im.crop((X,Y,X+s,Y+s))))
            r=D.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=a))
            for lm,b in zip(r.face_landmarks,r.face_blendshapes):
                c={q.category_name:q.score for q in b}
                px=[p.x for p in lm];py=[p.y for p in lm]
                bx=((X+min(px)*s)/W,(Y+min(py)*s)/H,(X+max(px)*s)/W,(Y+max(py)*s)/H)
                cx,cy=(bx[0]+bx[2])/2,(bx[1]+bx[3])/2
                if any(q[0]<cx<q[2] and q[1]<cy<q[3] for q in o):continue
                o.append([round(float(v),3) for v in (*bx,(c['eyeBlinkLeft']+c['eyeBlinkRight'])/2,(c['mouthSmileLeft']+c['mouthSmileRight'])/2)])
    return x['id'],o,np.round(e,4).tolist()
if __name__=="__main__":
    B=json.load(open("best.json"))
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(f,B,chunksize=30))
    json.dump({a:b for a,b,c in r},open("face2.json","w"));np.save("emb.npy",np.array([c for a,b,c in r],np.float32));print("FIN",len(r),sum(bool(b) for a,b,c in r))
