# Ethan Segvich
# September 11, 2025
# Python Homework Assignment 2

import sympy as sp

# Define symbols for voltages, currents, and resistances.
vr1, vr2, vr3, vr4, i1, i2, i3, i4 = sp.symbols('vr1 vr2 vr3 vr4 i1 i2 i3 i4')
R1, R2, R3, R4, Is = sp.symbols('R1 R2 R3 R4 Is')

# Equations
eqs = [
    sp.Eq(vr1 - i1*R1, 0),      # Ohm's law for R1: Vr1 = I1*R1
    sp.Eq(vr2 - i2*R2, 0),      # Ohm's law for R2: Vr2 = I2*R2 '
    sp.Eq(vr3 - i3*R3, 0),      # Ohm's law for R3: Vr3 = I3*R3
    sp.Eq(vr4 - i4*R4, 0),      # Ohm's law for R4: Vr4 = I4*R4'
    sp.Eq(Is - i1, 0),          # KCL @ node 1: Source current = i1
    sp.Eq(-i1 + i2 +i4, 0),     # KCL @ node 2: i1 splits into i2 and i4
    sp.Eq(-i2 - i4 +i3, 0),     # KCL @ node 3: i2 + i4 combines to i3
    sp.Eq(vr2 - vr4, 0)         # Parallel connection Vr2 = Vr4
]

# Symbolic solve
solution = sp.solve(eqs, [vr1, vr2, vr3, vr4, i1, i2, i3, i4], dict=True)[0]

print("Symbolic solution:")
for k, v in solution.items():
    print(f"  {k} = {sp.simplify(v)}")

# Helper function: plug in numeric values for resistors and source current
# The function solves the circuit numerically for the given values of R1, R2, R3, R4, Is
# It returns a dictionary with the values of the voltages and currents
def solve_circuit_numeric(R1_val, R2_val, R3_val, R4_val, Is_val):
    subs = {R1:R1_val, R2:R2_val, R3:R3_val, R4:R4_val, Is:Is_val}
    return {str(k): float(sp.N(v.subs(subs))) for k, v in solution.items()}

if __name__ == "__main__":
    base_case = solve_circuit_numeric(R1_val=3, R2_val=4, R3_val=3, R4_val=6, Is_val=20.0)
    print("\nSolved circuit when R1=3Ω, R2=4Ω, R3=3Ω, R4=6Ω, Is=20 A:")
    for k, v in base_case.items():
        unit = " A" if k.startswith('i') else " V"
        print(f"  {k} = {v:.6g}{unit}")

    # voltage drop across Vr4 and Vr2 when R4 = 20Ω
    results_R4_20 = solve_circuit_numeric(R1_val=3, R2_val=4, R3_val=3, R4_val=20, Is_val=20.0)
    print("\nCase with R4=20Ω:")
    print(f"  Vr2 + Vr4 = {results_R4_20['vr2'] + results_R4_20['vr4']:.6g} V")

    # voltage drop across Vr4 and Vr2 when R4 = 100Ω
    results_R4_100 = solve_circuit_numeric(R1_val=3, R2_val=4, R3_val=3, R4_val=100, Is_val=20.0)
    print("\nCase with R4=100Ω:")
    print(f"  Vr2 + Vr4 = {results_R4_100['vr2'] + results_R4_100['vr4']:.6g} V")

    # voltage drop across Vr4 and Vr2 when R4 = 50Ω
    results_R4_50 = solve_circuit_numeric(R1_val=3, R2_val=4, R3_val=3, R4_val=50, Is_val=20.0)
    print("\nCase with R4=50Ω:")
    print(f"  Vr2 + Vr4 = {results_R4_50['vr2'] + results_R4_50['vr4']:.6g} V")
