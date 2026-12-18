import numpy as np
from scipy.optimize import least_squares
rng=np.random.default_rng(42)
p=np.array([(x,y) for x in np.linspace(-1000,1000,5) for y in np.linspace(-750,750,5)])/1000
q=np.vstack([np.column_stack([-.4+np.arange(7)*.1*np.cos(1.95),np.arange(7)*.1*np.sin(1.95)]),np.column_stack([np.linspace(-.4,.4,9),np.zeros(9)]),np.column_stack([.4+np.arange(7)*.1*np.cos(1.05),np.arange(7)*.1*np.sin(1.05)])])
def project(q):
 return (q@np.array([[1,.12],[.08,.95]]).T+np.array([.1,.2]))/(1+q@np.array([.12,-.08]))[:,None]
def mapping(a,h):
 return (a@h[:4].reshape(2,2).T+h[4:6])/(1+a@h[6:8])[:,None]
def target(t):
 r=q.copy(); s=np.arange(7)*.1
 r[:7]=np.column_stack([-.4+s*np.cos(t[0]),s*np.sin(t[0])]);r[-7:]=np.column_stack([.4+s*np.cos(t[1]),s*np.sin(t[1])]);return r
for sd in [0,.25,.5,1]:
 errors=[]
 for i in range(100):
  a=project(q)+rng.normal(0,sd/2000,q.shape)
  fit=least_squares(lambda h:(mapping(a,h)-target(h[8:])).ravel(),[1,0,0,1,-.1,-.2,0,0,1.9,1.1],max_nfev=100)
  errors.extend(np.linalg.norm(mapping(project(p),fit.x)-p,axis=1)*1000)
 print(sd,np.percentile(errors,95),max(errors))
# Executed output (SD px, P95 mm, max mm):
# 0 7.79348553382185e-13 8.082545620880531e-13
# .25 1.9394408192358423 4.3063344249460895
# .5 3.971232721629306 8.616883586325653
# 1 8.18443870283591 19.744238886125384
# One fixed geometry and projective camera, 23 observations including duplicated
# hinge coordinates with independent noise (optimistic if same detected mark).
# No lens distortion, depth error, detection or physical validation.
# Optimizer initialization near true angles; robustness not established.
