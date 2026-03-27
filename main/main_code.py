
def compression_ratio(V1, V2):
    return V1 / V2

def cutoff_ratio(V3, V2):
    return V3 / V2

def diesel_efficiency(r, rho, gamma):
    return 1 - (1 / (r ** (gamma - 1))) * ((rho ** gamma - 1) / (gamma * (rho - 1)))

def heat_added(Cp, T2, T3):
    return Cp * (T3 - T2)

def heat_rejected(Cv, T4, T1):
    return Cv * (T4 - T1)

def net_work(Qin, Qout):
    return Qin - Qout

def mean_effective_pressure(W_net, Vs):
    return W_net / Vs



print("=== Diesel Cycle Calculator ===")

V1 = float(input("Enter V1 (initial volume): "))
V2 = float(input("Enter V2 (compressed volume): "))
V3 = float(input("Enter V3 (cut-off volume): "))

gamma = float(input("Enter gamma (Cp/Cv): "))

Cp = float(input("Enter Cp: "))
Cv = float(input("Enter Cv: "))

T1 = float(input("Enter T1: "))
T2 = float(input("Enter T2: "))
T3 = float(input("Enter T3: "))
T4 = float(input("Enter T4: "))

Vs = float(input("Enter swept volume (Vs): "))



r = compression_ratio(V1, V2)
rho = cutoff_ratio(V3, V2)

eff = diesel_efficiency(r, rho, gamma)

Qin = heat_added(Cp, T2, T3)
Qout = heat_rejected(Cv, T4, T1)

W_net = net_work(Qin, Qout)

MEP = mean_effective_pressure(W_net, Vs)



print("\n=== Results ===")
print(f"Compression Ratio (r): {r}")
print(f"Cut-off Ratio (rho): {rho}")
print(f"Efficiency: {eff * 100:.2f}%")
print(f"Heat Added (Qin): {Qin}")
print(f"Heat Rejected (Qout): {Qout}")
print(f"Net Work Done: {W_net}")
print(f"Mean Effective Pressure (MEP): {MEP}")