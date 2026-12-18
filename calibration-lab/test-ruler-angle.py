import numpy as np
p=np.array([(x,y) for x in np.linspace(-1000,1000,5) for y in np.linspace(-750,750,5)])
q=np.array([(-400,y) for y in np.linspace(-300,300,7)]+[(x,300) for x in np.linspace(-300,400,8)]+[(400,y) for y in np.linspace(200,-300,6)])
for deg in [0,.25,.5,1,2,5]:
 a=q.copy().astype(float); t=np.deg2rad(deg)
 for mask,sgn in [(a[:,0]==-400,-1),(a[:,0]==400,1)]:
  d=300-a[mask,1];a[mask,0]+=sgn*d*np.sin(t);a[mask,1]=300-d*np.cos(t)
 x,y=a.T;u,v=q.T;z=np.zeros(len(q));o=np.ones(len(q))
 A=np.vstack([np.column_stack([x,y,o,z,z,z,-u*x,-u*y]),np.column_stack([z,z,z,x,y,o,-v*x,-v*y])])
 h=np.linalg.lstsq(A,np.r_[u,v],rcond=None)[0]
 r=np.c_[p,np.ones(len(p))]@np.r_[h,1].reshape(3,3).T
 e=np.linalg.norm(r[:,:2]/r[:,2:]-p,axis=1)
 print(deg,round(np.percentile(e,95),3),round(max(e),3))
# Executed locally: 0 0 0; .25 10.286 11.092; .5 20.364 21.962;
# 1 39.92 43.059; 2 76.791 82.857; 5 172.693 186.058.
# Ideal frontal projection, exact marks, symmetric outward hinge error.
# Next: jointly estimate metric rectification and unknown hinge angles using
# known distances along three nonparallel ruler segments; assess degeneracy,
# conditioning and independent check distances. No physical validation.
