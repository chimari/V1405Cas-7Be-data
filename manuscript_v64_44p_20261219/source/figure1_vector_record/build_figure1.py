"""Render the long and HDS-epoch views of the existing AAVSO light curve."""
from argparse import ArgumentParser
from pathlib import Path
import json, hashlib, csv
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
import pandas as pd

DISCOVERY_JD = 2459291.9236
UNIX_EPOCH_JD = 2440587.5
STYLE = {
    'Johnson B': ('#2878b5', 'B', 'o'),
    'Johnson V': ('#28763d', 'V', 's'),
    'Cousins R': ('#bd4739', 'R', '^'),
    'Cousins I': ('#7a4d9f', 'I', 'D'),
}

def jd(date):
    return datetime.fromisoformat(date).replace(tzinfo=timezone.utc).timestamp()/86400 + UNIX_EPOCH_JD

def main():
    parser = ArgumentParser(description=__doc__)
    root = Path(__file__).resolve().parent
    parser.add_argument('photometry', nargs='?', default=str(root/'photometry.csv'))
    parser.add_argument('output', nargs='?', default=str(root.parent/'fig/V1405Cas_AAVSO_lightcurve.pdf'))
    parser.add_argument('swift_photometry', nargs='?', default=str(root/'swift_uvw1.csv'))
    parser.add_argument('--epochs', default=str(root/'hds_epochs.csv'))
    args = parser.parse_args()
    points = pd.read_csv(args.photometry)
    points['phase'] = points.jd - DISCOVERY_JD
    points = points[(~points.is_limit)&points.phase.between(0,1050)]
    begin = jd('2021-06-26T13:32:00') - DISCOVERY_JD
    end = jd('2021-06-26T14:31:00') - DISCOVERY_JD
    aras = jd('2021-06-27T00:50:00') - DISCOVERY_JD
    lo,hi = 97.5,105.0
    uv = pd.read_csv(args.swift_photometry)
    uv_phase = uv.mjd + 2400000.5 - DISCOVERY_JD
    assert len(uv) == 2 and uv_phase.between(lo, hi).all() and (uv_phase > end).all()

    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9.2,'axes.linewidth':.7,
                         'xtick.direction':'in','ytick.direction':'in','ytick.right':True,
                         'pdf.fonttype':42})
    # Keep the existing final-PDF dimensions and axes boxes, including epoch-label margin.
    width,height = 298.79998779296875,369.8399963378906
    fig = plt.figure(figsize=(width/72,height/72))
    def axes(box):
        x0,y0,x1,y1 = box
        return fig.add_axes([x0/width,1-y1/height,(x1-x0)/width,(y1-y0)/height])
    long = axes([43.32600021362305,40.8748779296875,291.6288146972656,170.97962951660156])
    close = axes([43.32600021362305,199.30064392089844,291.6288146972656,315.4656066894531])
    near = points[points.phase.between(lo,hi)]
    v = points[points.band == 'Johnson V'].copy()
    v['day'] = np.floor(v.phase).astype(int)
    by_observer = v.groupby(['day','observer'])[['phase','mag']].median()
    daily = by_observer.groupby('day')[['phase','mag']].median()
    long.scatter(daily.phase, daily.mag, s=7, c='#28763d', linewidths=0,
                 rasterized=False, zorder=3)
    for band,(color,label,marker) in STYLE.items():
        a = near[near.band==band]
        for transformed, b in a.groupby('transformed'):
            close.scatter(b.phase,b.mag,s=15,marker=marker,edgecolors=color,
                          label=label if transformed == a.transformed.max() else None,
                          facecolors=color if transformed else 'none',
                          linewidths=.6,alpha=.85 if transformed else .58,zorder=3)
    long.axvspan(lo,hi,color='.50',alpha=.18,zorder=1)
    long.set(xlim=(-5,1050),ylim=(16,4),ylabel='Magnitude')
    long.xaxis.set_major_locator(MultipleLocator(200))
    long.xaxis.set_minor_locator(MultipleLocator(50))
    long.text(.047,.11,'Daily $V$',transform=long.transAxes,color='#205c30',fontsize=8.4)
    close.scatter(uv_phase, uv.mag, marker='x', s=34, color='#822455',
                  linewidths=1.2, zorder=5, label='Swift UVW1')
    close.legend(loc='upper center', bbox_to_anchor=(.5,-.24),ncol=5,
                 frameon=False,fontsize=8.3,columnspacing=.85,handletextpad=.25,
                 borderaxespad=0,markerscale=1.15)
    close.axvspan(begin,end,color='.55',alpha=.28,zorder=1)
    close.axvline((begin+end)/2,color='.27',lw=.65,zorder=2)
    close.text((begin+end)/2-.06,5.55,'HDS',ha='right',va='center',fontsize=8.3)
    close.set(xlim=(lo,hi),ylim=(8.6,5.4),xlabel='Days since discovery',ylabel='Magnitude')
    close.xaxis.set_major_locator(MultipleLocator(1))
    close.xaxis.set_minor_locator(MultipleLocator(.25))
    close.yaxis.set_major_locator(MultipleLocator(1))
    close.yaxis.set_minor_locator(MultipleLocator(.25))
    for ax,label in ((long,'(a)'),(close,'(b)')):
        ax.grid(color='.89',lw=.5)
        ax.set_axisbelow(True)
        ax.text(.94 if ax is long else .026,.94,label,transform=ax.transAxes,fontsize=9.2,va='top',
                bbox=dict(facecolor='white',edgecolor='none',pad=1.2),zorder=5)
    # Keep the right-edge 105-day tick fully within the original page width.
    for label in close.get_xticklabels():
        if abs(label.get_position()[0]-hi)<1e-8: label.set_ha('right')
    epochs = pd.read_csv(args.epochs)
    assert len(epochs)==4
    assert abs(float(epochs.loc[epochs.label.eq('Jun 26'),'phase_days'].iloc[0])-(begin+end)/2)<1e-8
    for row in epochs.itertuples(index=False):
        long.axvline(row.phase_days, color=row.color, lw=.55, dashes=(2,2), alpha=.70, zorder=4)
        long.annotate(row.label, xy=(row.phase_days,1), xycoords=('data','axes fraction'),
                      xytext=(2.1,4),textcoords='offset points',rotation=90,
                      ha='left',va='bottom',fontsize=7,color=row.color,annotation_clip=False)
    fig.text((291.6288146972656-47)/width,1-24/height,'HDS 2021 UT',fontsize=7,color='.2')
    # Export exactly the data selected by the original plotting prescription.
    daily.to_csv(root/'daily_V.csv',index=True)
    close_rows = near[near.transformed.notna()].copy()
    close_rows.to_csv(root/'close_optical.csv',index=False)
    pd.DataFrame({'phase_days':uv_phase,'mag':uv.mag,'filter':uv['filter']}).to_csv(root/'swift_display.csv',index=False)
    plt.savefig(args.output)
    fig.savefig(root/'preview.png',dpi=220)
    plt.close(fig)
    meta = {'input_rows':len(pd.read_csv(args.photometry)),'selected_rows':len(points),
            'daily_V_days':len(daily),'close_optical_rows':len(close_rows),
            'unclassified_transformed_rows_omitted_as_in_original':int(near.transformed.isna().sum()),
            'swift_rows':len(uv),'discovery_JD':DISCOVERY_JD,
            'hds_begin_phase_days':begin,'hds_end_phase_days':end,
            'daily_V_aggregation':'median per observer per day, then median across observers',
            'per_band_transformed_counts':{str(k):int(v) for k,v in close_rows.groupby(['band','transformed']).size().items()},
            'rasterized':False,'pdf_fonttype':42,
            'pdf_size_points':[width,height],'new_fit_or_measurement':False,
            'input_sha256':{Path(fn).name:hashlib.sha256(Path(fn).read_bytes()).hexdigest() for fn in [args.photometry,args.swift_photometry,args.epochs]}}
    (root/'data_validation.json').write_text(json.dumps(meta,indent=2))
    print(json.dumps(meta,indent=2))
    assert len(near)>100 and near.transformed.any() and begin<end<aras

if __name__=='__main__':
    main()
