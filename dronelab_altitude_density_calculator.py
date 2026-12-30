"""ISA atmosphere and altitude performance derating."""
import math
R=287.05; G=9.80665; LAPSE=0.0065; T0=288.15; P0=101325.0

def isa(alt_m):
    temp=T0-LAPSE*alt_m
    pressure=P0*(temp/T0)**(G/(R*LAPSE))
    density=pressure/(R*temp)
    return temp-273.15, pressure, density

def main():
    _,_,rho0=isa(0)
    print("DroneLab Altitude Density Calculator (ISA)"); print("="*72)
    print(f"{'Alt (m)':>8}{'Temp (C)':>10}{'Press (hPa)':>13}{'Density':>10}{'Hover Pwr':>11}{'Thrust':>9}")
    for alt in range(0,5001,500):
        temp,pressure,rho=isa(alt)
        power_factor=math.sqrt(rho0/rho)   # induced power ~ 1/sqrt(rho)
        thrust_factor=rho/rho0             # fixed-RPM thrust ~ rho
        print(f"{alt:>8}{temp:>10.1f}{pressure/100:>13.0f}{rho:>10.3f}"
              f"{(power_factor-1)*100:>+10.1f}%{(thrust_factor-1)*100:>+8.1f}%")
    print("\nHot-day example: 1,500 m field elevation, 35 C")
    temp,pressure,rho=isa(1500)
    rho_hot=pressure/(R*(35+273.15))
    # density altitude: invert ISA density relation numerically
    lo,hi=0,8000
    for _ in range(60):
        mid=(lo+hi)/2
        if isa(mid)[2]>rho_hot: lo=mid
        else: hi=mid
    print(f"  Density {rho_hot:.3f} kg/m3 -> density altitude ~{(lo+hi)/2:.0f} m "
          f"(hover power +{(math.sqrt(rho0/rho_hot)-1)*100:.1f}%)")

if __name__ == "__main__":
    main()
