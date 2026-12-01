import random, math
random.seed(20261202)
DAYS=730          # length of the matter considered: about two years
GAP=7             # "same week": departures within 7 days of each other
def p_leave(rate, days):   # chance of leaving within `days`, constant annual hazard
    return 1-(1-rate)**(days/365)

print("A. Both of these two leave inside a window fixed in advance")
for r1,r2 in [(0.10,0.10),(0.15,0.15),(0.20,0.20),(0.25,0.15)]:
    for w in (8,14):
        p=p_leave(r1,w)*p_leave(r2,w)
        print(f"  rates {r1:.0%}/{r2:.0%}, window {w:2d} days: {p:.6f}  (1 in {1/p:,.0f})")

print("\nB. These two, within 7 days of each other at any point in a two-year matter")
def sim_pair(r1,r2,n=400000):
    hit=0
    for _ in range(n):
        if random.random()<p_leave(r1,DAYS) and random.random()<p_leave(r2,DAYS):
            if abs(random.uniform(0,DAYS)-random.uniform(0,DAYS))<=GAP: hit+=1
    return hit/n
for r1,r2 in [(0.10,0.10),(0.15,0.15),(0.20,0.20)]:
    p=sim_pair(r1,r2); print(f"  rates {r1:.0%}/{r2:.0%}: {p:.4f}  (1 in {1/p:,.0f})")

print("\nC. Any two of the ~15 Metro South people named in the matter, within 7 days of each other, in two years")
def sim_any(k,r,n=200000):
    hit=0; pl=p_leave(r,DAYS)
    for _ in range(n):
        d=sorted(random.uniform(0,DAYS) for _ in range(k) if random.random()<pl)
        if any(b-a<=GAP for a,b in zip(d,d[1:])): hit+=1
    return hit/n
for k in (12,15,18):
    for r in (0.08,0.12,0.18):
        p=sim_any(k,r); print(f"  {k} people, {r:.0%} a year each: {p:.3f}  (1 in {1/p:,.1f})")
