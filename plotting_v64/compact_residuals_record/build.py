"""Re-layout archived CoG residuals only; no fit or Cloudy execution."""
from pathlib import Path
import json,hashlib
import numpy as np,pandas as pd
from scipy.stats import spearmanr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parent;S=R.parent;p=pd.read_csv(R/'inputs/primary_predictions.csv')
assert len(p)==118 and not p.ID.duplicated().any()
assert np.max(abs(p.residual_dex-np.log10(p.EW_rest_mA/p.predicted_EW_mA)))<1e-12
plt.rcParams.update({'font.family':'serif','font.size':7.5,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
fig,aa=plt.subplots(2,3,figsize=(7.15,2.65),sharey=True);stats={}
for j,(ion,col) in enumerate(zip(['Fe II','Ti II','Cr II'],['#0072B2','#D55E00','#009E73'])):
 d=p[p.ion.eq(ion)];stats[ion]={'n':len(d),'rms_dex':float(np.sqrt(np.mean(d.residual_dex**2)))}
 for k,xcol in enumerate(['Elow_eV','predicted_log_W_over_lambda']):
  a=aa[k,j];x=d[xcol].to_numpy();y=d.residual_dex.to_numpy();rho=float(spearmanr(x,y).statistic);stats[ion]['rho_energy' if k==0 else 'rho_strength']=rho
  assert y.min()>-.32 and y.max()<.32
  a.axhline(0,color='.60',lw=.5,zorder=0);a.scatter(x,y,s=7,color=col,alpha=.8,lw=0)
  xx=np.array([x.min(),x.max()]);a.plot(xx,np.polyval(np.polyfit(x,y,1),xx),color=col,ls='--',lw=.7)
  a.text(.035,.93,r'$\rho_{\rm S}=$'+f'{rho:+.2f}',transform=a.transAxes,va='top',fontsize=7)
  a.set_ylim(-.32,.32);a.set_yticks([-.2,0,.2]);a.tick_params(labelsize=7,length=2.5,pad=2)
  if k==0:a.set_title(f'{ion} ({len(d)} lines)',fontsize=8,pad=4)
fig.subplots_adjust(left=.085,right=.99,top=.87,bottom=.18,wspace=.18,hspace=.78)
fig.text(.015,.54,r'$\log_{10}(W_{\rm obs}/W_{\rm model})$',rotation=90,ha='center',va='center',fontsize=8)
fig.text(.535,.505,'Lower-level energy [eV]',ha='center',va='center',fontsize=7.5)
fig.text(.535,.035,r'$\log_{10}(W_{\rm model}/\lambda)$',ha='center',va='center',fontsize=7.5)
fig.savefig(S/'fig/empirical_cog_residual_diagnostics.pdf');fig.savefig(R/'preview.png',dpi=200);plt.close(fig)
(R/'plot_validation.json').write_text(json.dumps({'statistics':stats,'inputs_sha256':hashlib.sha256((R/'inputs/primary_predictions.csv').read_bytes()).hexdigest(),'native_size_inches':[7.15,2.65],'same_residual_definition':True,'new_abundance_fits_or_Cloudy_runs':False},indent=2))
print(json.dumps(stats,indent=2))
