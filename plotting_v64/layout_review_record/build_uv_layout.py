"""Compact two-panel display of the existing UV025 incident spectrum."""
from pathlib import Path
import re,json,hashlib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parent;S=R.parent
source=R/'inputs/UV025_archived_input.in';s=source.read_text();v=np.array(re.findall(r'(?:interpolate|continue)\s*\(([-+\deE.]+)\s+([-+\deE.]+)\)',s),float)
e=v[:,0]*13.605693122994;pick=(e>=7.8)&(e<=21);E=e[pick];T=10**4.15;kT=8.617333262145e-5*T
def window(x):
 w=np.where((x>10)&(x<13.59),1.,0.);lo=(x>10)&(x<10.1);hi=(x>13.49)&(x<13.59);w[lo]=(1-np.cos(np.pi*(x[lo]-10)/.1))/2;w[hi]=(1+np.cos(np.pi*(x[hi]-13.49)/.1))/2;return w
def parent(x):return x**3/np.expm1(x/kT)
offset=v[pick,1]-np.log10(parent(E))+.25*window(E)/np.log(10);err=float(np.ptp(offset));assert err<2e-9
norm=parent(np.array([10.]))[0];tab=10**(v[pick,1]-np.median(offset))/norm;x=np.linspace(7.8,21,4000);b=parent(x)/norm;trans=np.exp(-.25*window(x));filtered=b*trans
relative_error=float(np.max(abs(tab/(parent(E)/norm*np.exp(-.25*window(E)))-1)));assert relative_error<1e-8
np.savetxt(R/'UV025_display_grid.csv',np.column_stack([E,parent(E)/norm,tab,np.exp(-.25*window(E))]),delimiter=',',header='energy_eV,parent_relative_Fnu,tabulated_UV025_relative_Fnu,transmission',comments='')
plt.rcParams.update({'font.family':'serif','font.size':8,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
fig,(a,bx)=plt.subplots(1,2,figsize=(7.15,2.55));thresholds=[(11.872,'Ca II'),(13.598,'H I'),(18.211,'Be II')]
for ax in [a,bx]:
 ax.axvspan(10,13.59,color='#0072B2',alpha=.09,lw=0);ax.set_xlim(7.8,21);ax.set_xticks([8,10,12,14,16,18,20]);ax.tick_params(labelsize=7);ax.set_xlabel('Photon energy [eV]')
 for energy,name in thresholds:ax.axvline(energy,c='.55',lw=.65,ls=':')
a.plot(x,b,color='.5',ls='--',lw=1,label='Parent blackbody');a.plot(x,filtered,c='#0072B2',lw=1.1,label='UV025');a.scatter(E,tab,s=3,c='#0072B2',lw=0,label='Tabulated input');a.set_yscale('log');a.set_ylim(.0008,5);a.set_ylabel(r'$F_\nu/F_{\nu,\rm parent}(10\,\rm eV)$');a.set_title(r'(a) Incident spectrum, $T_{\rm src}=10^{4.15}$ K',fontsize=8);a.legend(loc='upper right',fontsize=6.5,frameon=False,handlelength=1.5)
def wavelength(z):return 1239.841984/np.clip(z,1e-8,None)
sec=a.secondary_xaxis('top',functions=(wavelength,wavelength));sec.set_xticks([60,70,80,100,120,150]);sec.tick_params(labelsize=6.5,length=2);sec.set_xlabel('Wavelength [nm]',fontsize=7)
bx.plot(x,trans,c='#0072B2',lw=1.1);bx.set_ylim(.74,1.055);bx.set_yticks([.75,.8,.9,1]);bx.set_ylabel(r'$F_\nu^{\rm UV025}/F_\nu^{\rm parent}$');bx.set_title('(b) Prescribed transmission',fontsize=8,pad=10)
for energy,name in thresholds:bx.text(energy+.11,1.027,name,fontsize=7,rotation=90,va='top',ha='left')
bx.text(10.28,.795,r'$e^{-0.25}=0.779$',fontsize=7)
fig.subplots_adjust(left=.09,right=.99,bottom=.23,top=.73,wspace=.38);fig.savefig(S/'fig/UV025_incident_spectrum.pdf');fig.savefig(R/'UV025_preview.png',dpi=190);plt.close(fig)
(R/'plot_validation.json').write_text(json.dumps({'input_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'display_grid_rows':int(sum(pick)),'normalization_offset_scatter_dex':err,'max_relative_input_reconstruction_error':relative_error,'temperature_K':T,'plateau_transmission':float(np.exp(-.25)),'native_size_inches':[7.15,2.55],'new_Cloudy_runs':False},indent=2));print('UV025 input table reconstruction max relative difference',relative_error)
