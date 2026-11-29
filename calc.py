import numpy as np
import math as mt
import scipy as sp

_gamma = 0.
_lambda1=0.
_lambda2=0.
_delta=0

_DI = np.zeros((2,2))

def valpendul(L,M,A,rho):
    global _delta
    _delta=rho*A*L/M

def gamma(Cd):
    global _gamma
    _gamma=Cd*_delta

def eigenvalues(theta,w):
    global _lambda1,_lambda2
    a=-_gamma*w
    b=(_gamma*w)**2-4*np.cos(theta)
    if b>1e-5:
        _lambda1=(a+mt.sqrt(b))/2
        _lambda2=a-_lambda1
    elif abs(b)<1e-5:
        _lambda1=a/2
        _lambda2=_lambda1
    else:
        _lambda1=a/2+mt.sqrt(abs(b))/2j

def solhom(time,S0):
    global _D, _DI
    _D = np.zeros((len(time),2,2))
    if not isinstance(_lambda1,complex) :
        for i in range(len(time)):
            _D[i]=np.array([[mt.exp(_lambda1*time[i])     ,   mt.exp(_lambda2*time[i])],[_lambda1*mt.exp(_lambda1*time[i])   ,   _lambda2*mt.exp(_lambda2*time[i])]])
        
        _DI=np.array([[_lambda2/mt.exp(_lambda1*time[0])    ,   -1/mt.exp(_lambda1*time[0])],[-_lambda1/mt.exp(_lambda2*time[0])   ,   1/mt.exp(_lambda2*time[0])]])
        C=1/(_lambda2-_lambda1)*np.matmul(_DI,S0)
        solh=np.matmul(_D,C)
    else:
        _D=np.array
        
    return solh


def solpart(w,time):
    if not isinstance(_lambda1,complex) :
        inte=sp.integrate.trapezoid(time,np.array([[1/mt.exp(_lambda1*time)],[-1/mt.exp(_lambda2*time)]])*w*abs(w)/(2*(_lambda2-_lambda1)))
        solp=np.matmul(_D,inte)
        return solp



if __name__=="__main__":
    valpendul(1,1,1,1)
    gamma(1)
    w=3
    theta=1
    time = np.linspace(0,1,11)
    S0=np.array([[1],[2]])
    eigenvalues(theta,w)
    print(_lambda1,_lambda2)
    solh=solhom(time,S0)
    print(solh)
    solp =solpart(w,time)
    print(solp)
    print(f"Solución homegenea más particular:{solh+solp}")
