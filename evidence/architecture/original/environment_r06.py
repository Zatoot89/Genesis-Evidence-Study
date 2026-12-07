"""R06: vectorized dielectric interfaces, finite thin slabs, procedural wave slopes,
Beer-Lambert medium transport and homogeneous aerial perspective. Z-up, metres.
No external assets. Directions and normals use (...,3) arrays.
"""
import numpy as np

def unit(v):
    v=np.asarray(v,float); return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-15)

def dielectric(d,n,eta_i=1.,eta_t=1.5):
    """Normal faces incident medium. Return reflected, transmitted, Fresnel, TIR.
    TIR rows return zero transmission direction."""
    if eta_i<=0 or eta_t<=0: raise ValueError('positive refractive indices required')
    d,n=unit(d),unit(n); c=np.clip(-np.sum(d*n,axis=-1),0,1)
    ratio=eta_i/eta_t; k=1-ratio**2*(1-c*c); tir=k<0; ct=np.sqrt(np.maximum(k,0))
    r=unit(d+2*c[...,None]*n); t=unit(ratio*d+(ratio*c-ct)[...,None]*n)
    rs=(eta_i*c-eta_t*ct)/np.maximum(eta_i*c+eta_t*ct,1e-15)
    rp=(eta_t*c-eta_i*ct)/np.maximum(eta_t*c+eta_i*ct,1e-15)
    f=np.where(tir,1.,.5*(rs**2+rp**2)); t=np.where(tir[...,None],0,t)
    return r,t,f,tir

def attenuation(distance, sigma):
    sigma=np.asarray(sigma,float); distance=np.asarray(distance,float)
    if np.any(sigma<0) or np.any(distance<0): raise ValueError('nonnegative optical depth required')
    return np.exp(-distance[...,None]*sigma)

def medium(radiance,distance,sigma,asymptotic):
    T=attenuation(distance,sigma);return radiance*T+np.asarray(asymptotic)*(1-T)

def slab(d,n,thickness=.018,ior=1.52,sigma=(.18,.045,.075)):
    """Parallel slab approximation: emergent ray parallel to incident, offset at exit.
    Incoherent internal reflections summed for net energy weights (no interference)."""
    if thickness<=0 or ior<1: raise ValueError('invalid slab')
    r,t,f,_=dielectric(d,n,1.,ior); length=thickness/np.maximum(-np.sum(t*unit(n),axis=-1),1e-8)
    A=attenuation(length,sigma); F=f[...,None]; den=np.maximum(1-F*F*A*A,1e-12)
    transmission=(1-F)**2*A/den
    reflection=F+(1-F)**2*F*A*A/den
    return r,t*length[...,None],reflection,transmission

# Fixed spectrum; each wave is height amplitude, wavelength, azimuth, phase.
SPECTRA={
 'pool':[(.004,1.17,.21,1.4),(.0028,.73,1.95,2.1),(.0017,.37,2.79,.5),(.0011,.19,.83,4.2),(.00065,.105,2.25,5.1)],
 'sea':[(.09,7.4,.35,1.1),(.047,3.3,1.14,2.8),(.024,1.65,2.62,.8),(.009,.73,.70,4.4),(.004,.31,2.07,3.1),(.002,.17,.1,5.3)]}

def wave_field(xy,kind='pool',time=0.,footprint=0.):
    """Analytic height and gradient; Gaussian footprint filtering of high frequencies.
    Height is diagnostic; the scene uses normal perturbation, not displaced geometry."""
    xy=np.asarray(xy,float); height=np.zeros(xy.shape[:-1]); grad=np.zeros_like(xy)
    for amp,wavelength,angle,phase in SPECTRA[kind]:
        k=2*np.pi/wavelength; direction=np.array([np.cos(angle),np.sin(angle)])
        a=amp*np.exp(-.5*(k*np.asarray(footprint))**2)
        p=k*np.sum(xy*direction,axis=-1)-np.sqrt(9.81*k)*time+phase
        height+=a*np.sin(p);grad+=(a*k*np.cos(p))[...,None]*direction
    return height,grad

def water_normal(xy,kind='pool',time=0.,footprint=0.):
    _,g=wave_field(xy,kind,time,footprint);return unit(np.concatenate([-g,np.ones(g.shape[:-1]+(1,))],axis=-1))
