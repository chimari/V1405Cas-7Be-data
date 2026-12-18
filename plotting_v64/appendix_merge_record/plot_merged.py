from pathlib import Path
import csv,json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
rev=Path(__file__).resolve().parent;root=rev.parent
obs=list(csv.DictReader((rev/'inputs/continuum/FeI_observed.csv').open()));registry=json.loads((rev/'inputs/continuum/uncertainty_registry.json').read_text());model=np.load(rev/'inputs/continuum/curves.npz');v=model['v'];width=list(csv.DictReader((rev/'inputs/width_profile_comparison.csv').open()))
plt.rcParams.update({'font.family':'serif','font.size':8,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
def fit(x,y,blue,red):
 side=((x>=blue[0])&(x<=blue[1]))|((x>=red[0])&(x<=red[1]));mask=side.copy();X=np.column_stack([np.ones_like(x),x/60])
 for _ in range(4):
  coef=np.linalg.lstsq(X[mask],y[mask],rcond=None)[0];res=y-X@coef;sd=max(.0001,1.4826*np.median(abs(res[mask]-np.median(res[mask]))));mask=side&(abs(res-np.median(res[mask]))<=3*sd)
 coef=np.linalg.lstsq(X[mask],y[mask],rcond=None)[0];return y/(X@coef)
fig=plt.figure(figsize=(7.2,4.9));gs=fig.add_gridspec(2,3,hspace=.78,wspace=.53,top=.88,bottom=.11,left=.075,right=.99);aa=[fig.add_subplot(gs[i,j]) for i in range(2) for j in range(3)]
for ax,k,label,tag in zip(aa[:3],['D07','D08','D10'],['Fe I 3581','Fe I 3820','Fe I 4045'],['(a)','(b)','(c)']):
 l=label.replace('4045','4046');rows=[r for r in obs if r['label']==l];x=np.array([float(r['v_relative_kms']) for r in rows]);y=np.array([float(r['normalized_flux']) for r in rows]);r=registry[k]
 for name,blue,red,c,ls in [('Registered',r['blue'],r['red'],'.35','-'),('Distant 1',[-85,-60],[38,60],'.65','--'),('Distant 2',[-85,-65],[45,65],'.15',':')]:ax.step(x,fit(x,y,blue,red),where='mid',color=c,ls=ls,lw=.65,label=name)
 ax.plot(v,model['constant__increasing__'+k+'__absolute'],c='#0072b2',ls='--',lw=1.1,label='Uniform');ax.plot(v,model['strong__increasing__'+k+'__absolute'],c='#d55e00',lw=1.1,label='Peaked');ax.set(xlim=(-57,28),ylim=(.925,1.025),xticks=[-50,-25,0,25],xlabel=r'$v_{\rm helio}+793$ [km s$^{-1}$]',ylabel='Normalized flux',title=tag+' '+label)
handles,labels=aa[0].get_legend_handles_labels();fig.legend(handles,labels,ncol=5,frameon=False,loc='upper center',bbox_to_anchor=(.53,1.0),fontsize=7,handlelength=2,columnspacing=1)
for ax,key,title in zip(aa[3:5],['core_RMS_absolute_percent','core_RMS_EWcore_matched_percent'],['(d) Absolute prediction','(e) Core-EW-matched']):
 for mapping,ls,method in [('fixed_b6','-','fixed bulk'),('refit_per_width','--','refitted bulk')]:
  for shape,col,label in [('constant','#0072b2','Uniform'),('strong','#d55e00','Peaked')]:
   rr=sorted([r for r in width if r['mapping']==mapping and r['shape']==shape and r['direction']=='increasing' and r['group']=='FeI_primary'],key=lambda r:float(r['b_local_kms']));ax.plot([float(r['b_local_kms']) for r in rr],[float(r[key]) for r in rr],c=col,ls=ls,marker='o',ms=3,lw=1,label=label+', '+method)
 ax.set(title=title,xlabel='Local turbulent width [km s$^{-1}$]',ylabel='Mean core rms [%]',xticks=[5,6,7]);ax.grid(axis='y',alpha=.15)
rr=list(csv.DictReader((rev/'inputs/errors/registered_error_comparison.csv').open()));reg=json.loads((rev/'inputs/errors/uncertainty_registry.json').read_text());ids=['NOVA_3D53A7867142','NOVA_E00ACC4829AE','NOVA_535439F166DF','P022','NOVA_AE49A44D46D0','L179']
a=aa[5]
for case,col,dx,label in [('peak_reference','.5',-.17,'Peaked'),('paired_mild','#1d6996',0,'Mild'),('paired_strong','#d95f02',.17,'Stronger')]:
 d={r['ID']:r for r in rr if r['case']==case};a.errorbar(np.arange(6)+dx,[float(d[k]['required_loggf_or_column_shift_dex']) for k in ids],yerr=[float(d[k]['noise_only_logcolumn_halfwidth_dex']) for k in ids],fmt='o',color=col,ms=3,capsize=1.5,label=label)
for j,k in enumerate(ids):
 if reg[k]['sigma_loggf'] is not None:a.errorbar(j,0,yerr=reg[k]['sigma_loggf'],fmt='s',color='black',ms=2,capsize=3)
a.axhline(0,color='k',lw=.6);a.set_xticks(range(6),['4583','4520','4508','4491','6238','6147'],rotation=35);a.set(ylabel='Required log gf or\ncolumn shift [dex]',xlabel=r'Fe II wavelength [$\AA$]',ylim=(-.08,.345));a.legend(fontsize=6,loc='lower right',frameon=False,handletextpad=.3,labelspacing=.2);a.set_title('(f) Fe II error scales');a.grid(axis='y',alpha=.15)

fig.savefig(root/'fig/density_robustness_controls.pdf');fig.savefig(rev/'merged_preview.png',dpi=170);plt.close(fig)
