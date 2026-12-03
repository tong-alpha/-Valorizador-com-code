import os, numpy as np, joblib
from paths import DATA
from features import features
KEYS=["area","frac","fill","hullfill","bw","bh","ar","wall","nin","ainfrac","nnb","maxnb","relbig","isbig","zncomp","perim_ratio"]
_m=None
RETREINADO=False
def train(save=None):
    import json
    from sklearn.ensemble import RandomForestClassifier
    R=[r for r in json.load(open(os.path.join(DATA,"feat_train.json"))) if r["n"]!="3S"]
    X=np.array([[r[k] for k in KEYS] for r in R]); y=np.array([r["tipo"] for r in R])
    import collections
    cnt=collections.Counter(r["n"] for r in R); w=np.array([1.0/cnt[r["n"]] for r in R]); w=w/w.mean()   # cada planta pesa igual
    m=RandomForestClassifier(150,min_samples_leaf=2,random_state=0,n_jobs=1).fit(X,y,sample_weight=w)
    if save: joblib.dump(m,save,compress=3)
    return m
def model():
    global _m, RETREINADO
    if _m is None:
        try: _m=joblib.load(os.path.join(DATA,"clf.joblib"))
        except Exception as e:                # versão do scikit-learn diferente: retreina com os mesmos dados e semente
            print("AVISO: clf.joblib não carregou (%s: %s); retreinando. Confira as versões do requirements.txt."%(type(e).__name__,e),flush=True)
            _m=train(); RETREINADO=True
    return _m
def classify_auto(S,thr=0.8):
    m=model(); F=features(S); X=np.array([[f[k] for k in KEYS] for f in F]); P=m.predict_proba(X); cls=m.classes_
    S["uncertain"]=[]
    for c,p in zip(S["comps"],P):
        c["tipo"]=str(cls[p.argmax()]); c["conf"]=float(p.max())
        if c["conf"]<thr and c["area"]>2000: S["uncertain"].append(c["id"])
    for c in S["comps"]: c.pop("_m",None); c.pop("_hm",None); c.pop("_bb",None)
    return S
