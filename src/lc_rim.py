"""Aperture for a clamp-in transmitter valve. Estimated profile, not a
drilling template. Wheel coordinates match lc_detail.wheel_shells, with Y
pointing outboard and the valve indexed to the bottom window.
"""
import math
import numpy as np
from lc_year import DR
Y,D=-49,208-DR
A=.635
B=math.sqrt(1-A*A)
N=24
R=5.68

def hub_relief():
    # Clearance in the hidden edge of the spoke casting. The cylindrical
    # valve seat itself is in the barrel and centered on the pitched stem.
    a=np.arange(N)*(2*math.pi/N)
    return np.c_[10.7*np.cos(a),-210.43+DR+14.78*np.sin(a)]

def pierce(points,faces,profile,station=90):
    """Bridge each conic sector to the cylindrical passage. Share every
    original boundary edge with the barrel and connect the two apertures.
    This leaves a real wall even when the valve is removed in the viewer.
    """
    m=len(profile)
    remove={i*m+j for i in (station-1,station) for j in (9,18)}
    q=[f for f in faces if f[0] not in remove]
    def ring(j):
        r1,y1=profile[j]
        r2,y2=profile[j+1]
        slope=(r2-r1)/(y2-y1)
        ids=[]
        for k in range(N):
            a=k*math.tau/N
            x=R*math.sin(a)
            s=R*math.cos(a)
            y=Y+s*B
            r=D+s*A
            # Solve r_cone(y)^2 = radial_distance(stem axis+h)^2
            h=(r-r1-slope*(y-y1))/(B+A*slope)
            for _ in range(3):
                cone=r1+(y+h*A-y1)*slope
                v=r-h*B
                h-=(cone*cone-v*v-x*x)/(2*(cone*A*slope+v*B))
            assert 0<(y+h*A-y1)/(y2-y1)<1
            ids.append(len(points))
            points.append((x,y+h*A,-(r-h*B)))
        high,low=(j,j+1) if y1>y2 else (j+1,j)
        edges=[(0,high),(1,high),(1,low),(0,low),(-1,low),(-1,high),(0,high)]
        ends=[0,3,9,12,15,21,24]
        for (a,z),(b,w),p,t in zip(edges,edges[1:],ends,ends[1:]):
            u=(station+a)*m+z
            v=(station+b)*m+w
            k=(p+t)//2
            q.append((u,v,ids[k]))
            for i in range(p,t):
                q.append((u if i<k else v,ids[(i+1)%N],ids[i]))
        return ids
    outer,inner=ring(9),ring(18)
    for k in range(N):
        j=(k+1)%N
        q.append((outer[k],outer[j],inner[j],inner[k]))
    return q
