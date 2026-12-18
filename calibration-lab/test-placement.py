import numpy as np
rng=np.random.default_rng(42)
q=np.array([[-900.,-650],[900,-650],[900,650],[-900,650]])
p=np.array([(x,y) for x in np.linspace(-1000,1000,5) for y in np.linspace(-750,750,5)])
for sd in [.5,1,2,3,5]:
    errors=[]
    for _ in range(1000):
        actual=q+rng.normal(0,sd,q.shape)
        A=[]; b=[]
        for (x,y),(u,v) in zip(actual,q):
            A.extend([[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]);b.extend([u,v])
        h=np.linalg.solve(A,b)
        z=np.c_[p,np.ones(len(p))]@np.r_[h,1].reshape(3,3).T
        errors.extend(np.linalg.norm(z[:,:2]/z[:,2:]-p,axis=1))
    print(sd, np.percentile(errors,95),max(errors))
# Executed results: SD, P95, max (mm)
# 0.5 1.138479 2.587426
# 1 2.255538 5.253035
# 2 4.456030 9.269505
# 3 6.850422 15.296130
# 5 11.326568 25.572859
# Ideal frontal camera; independent Gaussian physical placement errors.
# No image marking noise, lens distortion or measurement error.
# Next: compare arbitrary quadrilateral reconstructed from five distances
# plus sixth independent check, against simpler wall corner calibration.
