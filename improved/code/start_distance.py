"""How far are the author's starting values (input/init.mat) from the stored solution? Reads only.
Usage: python3 -I start_distance.py <repo folder>"""
import sys, numpy as np
from scipy.io import loadmat
r=sys.argv[1]
i=loadmat(r+"/input/init.mat"); g=loadmat(r+"/output/geq_NoRobots.mat"); e=loadmat(r+"/input/exper.mat")
w0=i['wages']; w=g['wages']
print("wages, start against stored Baseline: max log gap", np.abs(np.log(w0/w[0])).max(), "sum of gaps", np.abs(w0-w[0])[:3].sum())
print("wages, start against stored No Robots: max log gap", np.abs(np.log(w0/w[1])).max(), "sum of gaps", np.abs(w0-w[1])[:3].sum())
f0=i['frm']['density'][0,0]; F=g['frm']['density'][0,0]; print("firm density, sum of gaps, two runs", np.abs(f0-F[0]).sum(), np.abs(f0-F[1]).sum())
W0=i['wrk']['density'][0,0]; W=g['wrk']['density'][0,0]; print("worker density, sum of gaps, two runs", np.abs(W0-W[0]).sum(), np.abs(W0-W[1]).sum())
print("numeraire wage and input price, max gap to stored", np.abs(w0[0,1]-w[:,0,1]).max(), np.abs(w0[3]-w[:,3]).max())
print("adoption cost by experiment and run, 1990, 2019, 2020, 2048\n", e['cRobot'][:,:,[0,29,30,58]])
