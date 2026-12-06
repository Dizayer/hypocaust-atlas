import sys, numpy as np, pandas as pd, yaml
J = sys.argv[1]; A = sys.argv[2]
s = pd.read_csv(J + "/data/derived/sites/sites.csv")
ss = pd.read_csv(J + "/data/derived/sites/site_station.csv", dtype=str)
s = s.merge(ss[["set","site","station","km"]], on=["set","site"], how="left")
hubs = [h for h in yaml.safe_load(open(A + "/configs/benchmark_hubs.yaml", encoding="utf-8"))["hubs"] if h["in_paper1"]]  # the 30 hubs
sc = pd.read_csv(A + "/papers/paper1_climate_limits/results/station_check.csv", dtype={"station": str}).set_index("hub")
def hav(la1, lo1, la2, lo2):
    la1, lo1, la2, lo2 = map(np.radians, (la1, lo1, la2, lo2))
    a = np.sin((la2-la1)/2)**2 + np.cos(la1)*np.cos(la2)*np.sin((lo2-lo1)/2)**2
    return 6371*2*np.arcsin(np.sqrt(a))
rows = []
for h in hubs:
    d = hav(h["lat"], h["lon"], s.lat.to_numpy(), s.lon.to_numpy())
    for i in np.flatnonzero(d <= 60):
        our_sta = sc.loc[h["id"], "station"] if h["id"] in sc.index else None
        js = s.station.iloc[i]
        same = None
        if isinstance(our_sta, str) and isinstance(js, str):
            same = (our_sta[:6] == js.split("-")[0])
        rows.append(dict(hub=h["id"], hub_lat=h["lat"], hub_lon=h["lon"], jset=s.set.iloc[i], jsite=s.site.iloc[i],
                         jlat=s.lat.iloc[i], jlon=s.lon.iloc[i], km=round(float(d[i]),1), jstation=js, j_sta_km=s.km.iloc[i],
                         our_station=our_sta, same_station_usaf=same))
r = pd.DataFrame(rows).sort_values(["hub","km"])
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 20)
print(r.to_string())
r.to_csv(sys.argv[3], index=False)
