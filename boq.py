"""Bill of quantities calculations."""
import csv, io
def average_end_area(a1,a2,distance): return (a1+a2)/2*distance
def prismoidal(a1,amid,a2,distance): return distance/6*(a1+4*amid+a2)
def concrete_volume(length,width,depth): return length*width*depth
def reinforcement_kg(concrete_m3, kg_per_m3=90): return concrete_m3*kg_per_m3
def item_total(quantity,rate,waste_pct=0): return round(quantity*(1+waste_pct/100)*rate,2)
def boq_total(items): return round(sum(item_total(i["quantity"],i["rate"],i.get("waste_pct",0)) for i in items),2)
def to_csv(items):
    out=io.StringIO(); w=csv.writer(out); w.writerow(["item","unit","quantity","rate","waste_pct","total"])
    for i in items: w.writerow([i["item"],i.get("unit",""),i["quantity"],i["rate"],i.get("waste_pct",0),item_total(i["quantity"],i["rate"],i.get("waste_pct",0))])
    return out.getvalue()
