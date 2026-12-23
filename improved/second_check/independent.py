"""Second check: prices, demand and market clearing written again in Python, with none of the author's functions. Solves nothing.
Usage: python3 -I independent.py <input folder of the author's repository> <solved geq_NoRobots.mat>"""
import sys,numpy as np
from scipy.io import loadmat
inp,sol=sys.argv[1:3]
P=loadmat(inp+'/par.mat',simplify_cells=True); I=loadmat(inp+'/init.mat',simplify_cells=True); g=loadmat(sol,simplify_cells=True)
f=P['frm']; e=f['epsilon']; s=f['sigma']; mu=P['mu']; al=P['alpha']; T=29
W=g['wages']; D=g['frm']['density']; M=g['wrk']['density']; H=P['wrk']['hcap']
cpi=[];res=[];L=[]
for k in (0,1):
    w=W[k]; F=D[k]
    B=np.stack([np.exp(f['phiOcc']+r*f['gammaOcc'][:,None])*w[:3,0]**(1-s) for r in (0,1)])  # r,occ,t
    X=w[3,0]**(1-s); den=B.sum(1)+X
    A=np.exp(f['zGrid'][:,None,None]+np.array([0,1])[None,:,None]*f['gammaProd'][None,None,:])
    c=P['costAdj'][0]*den[None]**(1/(1-s))/A
    p=(e/(e-1))*c; agg=(p**(1-e)*F).sum((0,1)); PM=agg**(1/(1-e))
    sh=(p**(1-e)*F).sum(0)/agg                       # sales share by robot status
    lab=(sh[:,None]*B/den[:,None]).sum(0); xs=(sh*X/den).sum(0)  # cost shares
    PS=P['costAdj'][1]*np.prod((w[:,1]/al[:,1])**al[:,1],axis=0)
    q=(PM/mu)**mu*(PS/(1-mu))**(1-mu); cpi.append(q/q[0])
    ls=(M[k]*H).sum((0,1,2))*I['wrk']['mass']; L.append(ls)
    # wages must be proportional to wage bills over labour supply; relative sector demand is mu:(1-mu) of final use + inputs
    inc=(w[:3]*ls).sum((0,1))
    r=np.zeros((3,2,59))
    for t in range(59):
        a=np.array([[mu*xs[t],mu*al[3,1,t]],[(1-mu)*xs[t],(1-mu)*al[3,1,t]]]); d=np.linalg.solve(np.eye(2)-a,[mu,1-mu])
        wb=np.stack([lab[:,t]*d[0]*(e-1)/e, al[:3,1,t]*d[1]],1); rel=wb/ls[:,:,t]; rel/=rel[0,1]
        r[:,:,t]=np.log(rel*w[0,1,t]/w[:3,:,t])
    res.append(np.abs(r[:,:,1:]).max()); print('run',k+1,'largest log gap between market-clearing and solved wages, all years after 1990: %.2e; mass of workers %.12f %.12f, firms %.12f %.12f'%(res[-1],M[k].sum((0,1,2,3,4)).min(),M[k].sum((0,1,2,3,4)).max(),F.sum((0,1)).min(),F.sum((0,1)).max()))
rw=[W[k][:3]/cpi[k] for k in (0,1)]; wt=M[0][...,T].sum((0,1,2))
print('average real wage effect 2019, own price index: %.6f'%(100*np.log((rw[0][...,T]*wt).sum()/(rw[1][...,T]*wt).sum())))
print('six groups',np.round(100*np.log(rw[0][...,T]/rw[1][...,T]),4).tolist()); print('cpi gap to file %.1e'%np.abs(np.array(cpi)-g['cpi']).max())
