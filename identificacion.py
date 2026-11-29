import scipy as sp

def fobj(varref,timeref,var,varc=None):
    #si no se ha introducido o es 0 la varcaracterística, la defino como la inicial.
    if varc is None:
        varc=varref[0]
    error = (varref-var)**2
    return sp.integrate.trapezoid(error,timeref)/((varc**2)*(timeref[-1]-timeref[0]))


def derfobj(varref,timeref,var,S1,varc=None):
    #si no se ha introducido o es 0 la varcaracterística, la defino como la inicial.
    if varc is None:
        varc=varref[0]
    t = 2*(var-varref)*S1
    return sp.integrate.trapezoid(t,timeref)/((varc**2)*(timeref[-1]-timeref[0]))

def secdrfobj(varref,timeref,var,S1,T1,varc=None):
        #si no se ha introducido o es 0 la varcaracterística, la defino como la inicial.
    if varc is None:
        varc=varref[0]
        t=2*(S1**2+T1*(var-varref))
    return sp.integrate.trapezoid(t,timeref)/((varc**2)*(timeref[-1]-timeref[0]))

def coef_taylor(resmas,res0,resmenos,h):
    #coeficiendes de la aproximacion de taylor
    b=(resmas - resmenos)/(2*h)
    c=(resmas - 2*res0 + resmenos)/(h**2)
    return b,c

def secdercentrada(derfmas,derfmenos,h):
    return (derfmas-derfmenos)/(2*h)

def secderderecha(derfmas,derf0,h):
    return (derfmas-derf0)/h