# regenerates the displacement plot with the closed form u(r) = A/E [(1-2nu) r + (1+nu) b^3/(2 r^2)]
import os
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
os.makedirs("figs", exist_ok=True)
E=210e9; nu=0.3; P=10e6; a=0.5
cols=['#0072BD','#D95319','#EDB120','#7E2F8E','#77AC30','#4DBEEE']
fig,ax=plt.subplots(figsize=(6.4,5.2))
for t,c in zip([0.015,0.028,0.041,0.054,0.067,0.080],cols):
    b=a+t; r=np.linspace(a,b,200); A=P*a**3/(b**3-a**3)
    u=A/E*((1-2*nu)*r+(1+nu)*b**3/(2*r**2))*1e3
    ax.plot(r,u,color=c,lw=1.8,label=f"t = {t:.3f} m")
ax.set_xlabel("r (m)"); ax.set_ylabel("Displacement u (mm)"); ax.set_title("Displacement u (mm)",fontweight="bold")
ax.grid(alpha=.3); ax.legend(); fig.tight_layout(); fig.savefig("figs/disp.png",dpi=150)
