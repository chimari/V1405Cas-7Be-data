"""Reproduce absolute profiles from archived b=6 Cloudy populations; no fitting."""
from pathlib import Path
import csv,json
import numpy as np
from scipy.special import ndtr
from scipy.ndimage import gaussian_filter1d
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent.parent;inp=root/'revision_material/profile_inputs'
lines=json.loads((inp/'lines.json').read_text());fits=json.loads((inp/'reference_fits.json').read_text());data=np.load(inp/'depth_populations.npz')
assert len(fits)==1 and fits[0]['b_local']==6
C=299792.458;DV=.25;v=np.arange(-150,100.001,DV);edges=np.r_[v-DV/2,v[-1]+DV/2];K=1.497e-15*np.sqrt(np.pi)
obs={}
for r in csv.DictReader((inp/'FeII_observed.csv').open()):
 k=r['ID'];obs.setdefault(k,[[],[]]);obs[k][0].append(float(r['heliocentric_velocity_kms'])+793);obs[k][1].append(float(r['normalized_flux']))
fi=list(csv.DictReader((inp/'FeI_observed.csv').open()))
for k,l in lines.items():
 if l['ion']=='Fe I':
  rr=[r for r in fi if r['label']=='Fe I '+str(round(l['lambda_A']))];obs[k]=[[float(r['v_relative_kms']) for r in rr],[float(r['normalized_flux']) for r in rr]]
obs={k:tuple(map(np.array,xy)) for k,xy in obs.items()}
mu,sc,mb,sb,fb=fits[0]['parameters'][:5]
def cdf(x):return (1-fb)*ndtr((x-mu)/sc)+fb*ndtr((x-mb)/sb)
F=np.clip((cdf(edges)-cdf(-70))/(cdf(25)-cdf(-70)),0,1)
curves={};rows=[];maxerr=0
for shape in ['constant','strong']:
 rad=data[shape+'_forbidden_radius'];ov=data[shape+'_ovr'];FeI=data[shape+'_diag_fe1_levels'][:,1:];FeII=data[shape+'_diag_fe2_levels'][:,1:];dr=rad[:,3]
 ref=FeII[:,33]*dr;cum=np.r_[0,np.cumsum(ref)];cum/=cum[-1]
 M=np.maximum(0,np.minimum(cum[1:,None],F[1:])-np.maximum(cum[:-1,None],F[:-1]))/np.diff(cum)[:,None]
 assert np.max(abs(M.sum(axis=1)-1))<1e-7
 assert np.max(abs(ref@M/ref.sum()-np.diff(F)))<1e-10
 for k,l in lines.items():
  col=(FeI if l['ion']=='Fe I' else FeII)[:,l['level']-1]*dr;nv=col@M;err=abs(nv.sum()/col.sum()-1);maxerr=max(maxerr,err);assert err<1e-7
  q=np.zeros_like(v);groups=np.rint(ov[:,1]/250).astype(int)
  for tg in np.unique(groups):
   mask=groups==tg;local_col=col[mask]@M[mask];bt=np.sqrt(2*1.380649e-16*max(1,tg*250)/(55.845*1.66053906660e-24))/1e5
   q+=gaussian_filter1d(local_col/nv.sum()/DV,np.sqrt(bt*bt+6**2)/np.sqrt(2)/DV,mode='constant')
  assert abs(q.sum()*DV-1)<1e-7
  area=K*col.sum()*10**l['loggf']/l['g']*l['lambda_A'];lam=l['lambda_A'];R=62700 if lam<3770 else(61500 if lam<4650 else(62000 if lam<5480 else 61900))
  model=1-gaussian_filter1d(.8*(-np.expm1(-area*q)),C/R/2.354820045/DV,mode='constant');curves[(shape,k)]=model
  x,y=obs[k];core=(x>=-12)&(x<=12);rms=float(np.sqrt(np.mean((np.interp(x[core],v,model)-y[core])**2)))
  xx=np.r_[-57,x[(x>-57)&(x<28)],28];fac=lam*1000/C
  rows.append(dict(shape=shape,ID=k,ion=l['ion'],lambda_A=lam,core_RMS_flux=rms,window_model_EW_mA=float(np.trapezoid(1-np.interp(xx,v,model),xx)*fac),window_observed_EW_mA=float(np.trapezoid(1-np.interp(xx,x,y),xx)*fac),column_cm2=float(col.sum()),amplitude_fitted=False))
with (inp/'profile_metrics.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
with (inp/'synthetic_profiles.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['relative_velocity_kms']+[s+'__'+k for s,k in curves]);w.writerows(zip(v,*curves.values()))
plt.rcParams.update({'font.family':'serif','font.size':8,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
fig,aa=plt.subplots(2,3,figsize=(7.15,4.35));axes=aa.ravel();blue='#0072b2';red='#d55e00'
x=np.linspace(0,1,1001);a=.5*np.log(10);y=np.exp(-a*np.cos(2*np.pi*x));y/=np.trapezoid(y,x)
axes[0].plot(x,np.ones_like(x),'--',c=blue,lw=1.2,label='Uniform');axes[0].plot(x,y,c=red,lw=1.3,label='Peaked');axes[0].set(xlabel='Fractional depth z/L',ylabel=r'$n_{\rm H}/\overline{n}_{\rm H}$',ylim=(0,2.7),title='(a) Prescribed density');axes[0].legend(frameon=False,fontsize=7,loc='upper right')
keys=['NOVA_68FB59A14A24','NOVA_AE49A44D46D0','D07','D08','D10'];titles=['(b) Fe II 4515: anchor','(c) Fe II 6238: check','(d) Fe I 3581','(e) Fe I 3820','(f) Fe I 4045']
for ax,k,title in zip(axes[1:],keys,titles):
 xx,yy=obs[k];ax.step(xx,yy,where='mid',color='.35',lw=.65,label='Observed',zorder=1)
 for shape,col,ls,label in [('constant',blue,'--','Uniform'),('strong',red,'-','Peaked')]:ax.plot(v,curves[shape,k],color=col,ls=ls,lw=1.2,label=label,zorder=3)
 ax.axhline(1,color='.6',lw=.45);ax.axvline(0,color='.7',lw=.5,ls=':');ax.set(xlim=(-57,28),xticks=[-50,-25,0,25],ylabel='Normalized flux',xlabel=r'$v_{\rm helio}+793$ [km s$^{-1}$]',title=title)
 if k.startswith('D'):ax.set_ylim(.925,1.025)
 else:ax.set_ylim(.85,1.025)
 if k==keys[0]:ax.legend(frameon=False,fontsize=6.5,loc='lower left',ncol=1)
fig.tight_layout(w_pad=1.1,h_pad=1.4)
fig.savefig(root/'fig/prescribed_density_profiles.pdf');fig.savefig(root/'fig/prescribed_density_profiles.png',dpi=220);plt.close(fig)
(inp/'synthesis_validation.json').write_text(json.dumps({'max_column_conservation_error':maxerr,'number_profiles':len(curves),'per_line_amplitude_fitted':False,'velocity_distribution_refitted':False,'local_turbulence_kms':6,'profile_anchor':'Fe II 4515/4576; 4515 shown','new_Cloudy_run':False},indent=2))
print('Rendered 10 absolute profiles:',rows)
