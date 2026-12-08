"""MRP como MILP (diapositivas 39-40, Modelos Lot-Sizing). Solver: HiGHS via SciPy."""
import json, sys, csv
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

def resolver(data, lotes=True):
    T, M, S = data["T"], data["M"], data["sku"]
    ids = list(S); P = len(ids); n = P*T
    x = lambda i,t: i*T+t          # t = 0..T-1
    d = lambda i,t: n+i*T+t
    R = np.zeros((P,P))
    for comp, padre, q in data["bom"]:
        R[ids.index(comp), ids.index(padre)] = q
    D = np.array([S[k].get("D",[0]*T) for k in ids], float)
    c = np.zeros(2*n); A=[]; lb=[]; ub=[]; xub=np.full(n, np.inf)
    for i,k in enumerate(ids):
        LT, LS, I0 = S[k]["LT"], S[k]["LS"] if lotes else 0, S[k]["I0"]
        for t in range(T):
            c[x(i,t)] = T-(t+1)                      # funcion objetivo
            if t+LT >= T: xub[x(i,t)] = 0            # no liberar lo que llega fuera del horizonte
            r = np.zeros(2*n)                        # (1) balance de materiales
            for tau in range(t-LT+1): r[x(i,tau)] += 1
            for tau in range(t+1):
                for j in range(P): r[x(j,tau)] -= R[i,j]
            A.append(r); lb.append(D[i,:t+1].sum()-I0); ub.append(np.inf)
            r = np.zeros(2*n); r[x(i,t)]=1; r[d(i,t)]=-LS   # (2) lote minimo
            A.append(r); lb.append(0); ub.append(np.inf)
            r = np.zeros(2*n); r[x(i,t)]=1; r[d(i,t)]=-M    # (3) x <= M*delta
            A.append(r); lb.append(-np.inf); ub.append(0)
    res = milp(c, constraints=LinearConstraint(np.array(A),lb,ub),
               integrality=np.r_[np.zeros(n),np.ones(n)],
               bounds=Bounds(np.zeros(2*n), np.r_[xub,np.ones(n)]),
               options={"mip_rel_gap":0, "time_limit":120})
    if res.x is None: sys.exit("Sin solucion: "+res.message)
    X = np.round(res.x[:n].reshape(P,T), 4)
    rec = np.zeros_like(X)
    for i,k in enumerate(ids):
        LT=S[k]["LT"]; rec[i,LT:] = X[i,:T-LT]
    dep = R @ X
    I0 = np.array([S[k]["I0"] for k in ids], float)
    inv = I0[:,None] + np.cumsum(rec-D-dep, axis=1)
    # verificacion
    assert inv.min() >= -1e-4, "inventario negativo"
    for i,k in enumerate(ids):
        assert all(v<1e-4 or v>=(S[k]["LS"] if lotes else 0)-1e-4 for v in X[i]), "viola lote minimo"
    return res, ids, X, rec, D+dep, inv

if __name__ == "__main__":
    data = json.load(open("datos.json"))
    res, ids, X, rec, req, inv = resolver(data)
    print("Estado:", res.status, res.message, "| z =", round(res.fun,2), "| gap =", res.mip_gap)
    with open("resultados.csv","w",newline="") as f:
        w=csv.writer(f); w.writerow(["SKU","Concepto"]+list(range(1,data["T"]+1)))
        for i,k in enumerate(ids):
            print("\n", k, data["sku"][k]["nombre"])
            for nom,M_ in [("Requerimiento bruto",req),("Liberacion",X),("Recepcion",rec),("Inventario final",inv)]:
                v=[int(round(a)) for a in M_[i]]; w.writerow([k,nom]+v); print(f"  {nom:20s}",v)
    base = resolver(data, lotes=False)
    print("\nSin lotes minimos: z =", round(base[0].fun,2))
    for i,k in enumerate(ids):
        print(k, "inv. promedio con/sin lote:", round(inv[i].mean()), round(base[5][i].mean()))
