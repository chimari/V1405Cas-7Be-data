"""Parent-blackbody consistency calculation; standard library only.

Q(H) values and temperature are rounded manuscript inputs. No Cloudy run.
The sub-Lyman input filter is not included in this parent-BB conversion.
Electron opacity is an illustrative fully ionized H-rich value, not slab opacity.
"""
from math import exp, pi
import json

k = 1.380649e-16           # erg K^-1 (exact SI definition, cgs)
eV = 1.602176634e-12       # erg
G = 6.67430e-8            # cm^3 g^-1 s^-2
c = 2.99792458e10         # cm s^-1
Msun = 1.98847e33         # g
Lsun = 3.828e33           # erg s^-1
T = 10**4.15
x0 = 13.5984*eV/(k*T)
# Integrate x^2/(exp(x)-1) by its convergent exponential series.
I = sum(exp(-n*x0)*(x0*x0/n + 2*x0/n**2 + 2/n**3)
        for n in range(1, 100))
q_per_l = 15*I/(pi**4*k*T)
opacity = .34
Ledd = 4*pi*G*Msun*c/opacity
results = {'temperature_K': T, 'H_threshold_eV': 13.5984,
           'Q_per_L_photons_per_erg': q_per_l,
           'electron_opacity_cm2_g': opacity,
           'L_Edd_1_Msun_erg_s': Ledd}
for name, q in [('reference',6e47), ('optical_normalization',1.8e46)]:
    L = q/q_per_l
    results[name] = {'Q_H_s-1':q, 'L_parent_BB_erg_s':L,
                     'L_parent_BB_Lsun':L/Lsun,
                     'L_over_L_Edd_1_Msun':L/Ledd}
assert 24 < results['reference']['L_over_L_Edd_1_Msun'] < 26
assert .73 < results['optical_normalization']['L_over_L_Edd_1_Msun'] < .75
if __name__ == '__main__':
    print(json.dumps(results, indent=2))
