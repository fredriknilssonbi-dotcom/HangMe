import numpy as np
rng=np.random.default_rng(42)
p=np.array([(x,y) for x in np.linspace(-1000,1000,5) for y in np.linspace(-750,750,5)])
L=np.array([(-500,y) for y in np.linspace(-500,500,11)]+[(x,500) for x in np.linspace(-400,500,10)])
U=np.array([(-400,y) for y in np.linspace(-300,300,7)]+[(x,300) for x in np.linspace(-300,400,8)]+[(400,y) for y in np.linspace(200,-300,6)])
for name,q in [('L',L),('U',U)]:
 for sd in [.25,.5,1]:
  errors=[]
  for _ in range(500):
   a=q+rng.normal(0,sd/2,q.shape); x,y=a.T;u,v=q.T; z=np.zeros(len(q));o=np.ones(len(q))
   A=np.vstack([np.column_stack([x,y,o,z,z,z,-u*x,-u*y]),np.column_stack([z,z,z,x,y,o,-v*x,-v*y])]);h=np.linalg.lstsq(A,np.r_[u,v],rcond=None)[0];r=np.c_[p,np.ones(len(p))]@np.r_[h,1].reshape(3,3).T;errors.extend(np.linalg.norm(r[:,:2]/r[:,2:]-p,axis=1))
  print(name,sd,round(np.percentile(errors,95),3),round(max(errors),3))
# Executed output: shape, pixel SD, P95 mm, max mm
# L 0.25 0.909 3.155
# L 0.5 1.747 5.008
# L 1 3.607 11.112
# U 0.25 0.637 1.646
# U 0.5 1.276 3.741
# U 1 2.523 6.58
# Ideal frontal camera, 2 px/mm, exact planar ruler geometry.
# Independent Gaussian noise on 21 marks at 100 mm spacing.
# Next: hinge angle, depth, real image detection and correlated errors.
