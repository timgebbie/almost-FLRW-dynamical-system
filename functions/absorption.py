"""Conditional comparison bounds from Gebbie (2026a), Nonlinear almost-Ehlers–Geren–Sachs limits, Eq. (14). No fitted data."""
from math import sqrt, isfinite
import numpy as np

def radius(x,y):
    """x is the first diagonal entry, y the product of off-diagonals."""
    return (3*x+np.sqrt(x*x+4*y))/2

def comparison(*,d0,ds,V0,VD,VDD,fD,fDD,WDD):
    vals=(d0,ds,V0,VD,VDD,fD,fDD,WDD)
    if d0<=0 or not all(isfinite(i) and i>=0 for i in vals):
        raise ValueError("Require finite nonnegative envelopes and positive d0")
    a=1/(sqrt(2)*d0)
    x,b,c=a*VD,a*V0,ds/d0+a*VDD
    A=np.array([[x,b],[c,2*x]])
    z=a*np.array([fD,fDD+V0*WDD])
    rho=radius(x,b*c)
    bound=None
    if rho<1 and x<0.5 and b*c<(1-x)*(1-2*x):
        bound=np.linalg.solve(np.eye(2)-A,z)
    return A,z,rho,bound
