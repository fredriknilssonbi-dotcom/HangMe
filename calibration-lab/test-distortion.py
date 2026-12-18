import numpy as np
p=np.array([(x,y) for x in np.linspace(-1000,1000,5) for y in np.linspace(-750,750,5)])
q=np.array([[-900,-650],[900,-650],[900,650],[-900,650]])
# Ideal frontal camera, exact reference marks, centered radial distortion.
# k is fractional radial displacement at radius 1250 mm.
for k in [0,.001,.0025,.005,.01,.02]:
    def distort(a):
        return a*(1+k*np.sum(a*a,axis=1)[:,None]/1250**2)
    A=[]; b=[]
    for (x,y),(u,v) in zip(distort(q),q):
        A.extend([[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]])
        b.extend([u,v])
    h=np.linalg.solve(A,b)
    z=np.c_[distort(p),np.ones(len(p))]@np.r_[h,1].reshape(3,3).T
    e=np.linalg.norm(z[:,:2]/z[:,2:]-p,axis=1)
    print(k,np.percentile(e,95),max(e))
# Executed results k, P95 mm, max mm (rounded):
# 0, 0, 0
# .001, .336485, .336485
# .0025, .840218, .840218
# .005, 1.677135, 1.677135
# .01, 3.341145, 3.341145
# .02, 6.630399, 6.630399
# Not physical validation; no combined noise, tangential distortion or camera tilt.
