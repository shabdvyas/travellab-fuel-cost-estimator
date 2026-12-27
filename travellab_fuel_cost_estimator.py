"""Fuel Cost Estimator - trip fuel, tolls and per-person split."""
FUELS={"petrol":{"price":105.0,"unit":"litre"},"diesel":{"price":92.0,"unit":"litre"},
       "cng":{"price":76.0,"unit":"kg"},"electric":{"price":9.0,"unit":"kWh"}}

def estimate(distance_km, efficiency, fuel="petrol", passengers=1, tolls=0, round_trip=False):
    """efficiency = km per litre/kg/kWh"""
    if distance_km<=0 or efficiency<=0: raise ValueError("positive values required")
    dist=distance_km*2 if round_trip else distance_km
    qty=dist/efficiency; price=FUELS[fuel]["price"]; fuel_cost=qty*price
    total=fuel_cost+tolls
    return {"distance_km":dist,"quantity":round(qty,2),"unit":FUELS[fuel]["unit"],
            "fuel_cost":round(fuel_cost,2),"tolls":tolls,"total":round(total,2),
            "per_person":round(total/max(1,passengers),2),"per_km":round(total/dist,2)}

def compare(distance_km, options, passengers=4):
    return {name: estimate(distance_km,eff,fuel,passengers) for name,(eff,fuel) in options.items()}

def main():
    print("Fuel Cost Estimator Demo - Delhi to Jaipur (280 km one way)")
    r=estimate(280,18,"petrol",passengers=4,tolls=600,round_trip=True)
    print(r)
    print("\nVehicle comparison (560 km round trip, 4 people):")
    opts={"Petrol hatchback (18 km/l)":(18,"petrol"),"Diesel SUV (14 km/l)":(14,"diesel"),
          "CNG sedan (26 km/kg)":(26,"cng"),"EV (6 km/kWh)":(6,"electric")}
    for name,res in compare(280,opts).items():
        # compare uses one-way; scale display to round trip by doubling total
        print(f"  {name:<28} one-way total INR {res['total']:.0f}  per person INR {res['per_person']:.0f}")

if __name__=="__main__": main()
