# 03. Bridgman 1912 — Ice Phase Diagram & Ice III

- **Citation**: Bridgman, P. W. *Water, in the liquid and five solid forms, under pressure*.
  **Proc. Am. Acad. Arts Sci.** 47, 441–558 (1912). DOI: 10.2307/20022754.
- **Access status**: Public domain; full PDF widely available (e.g., JSTOR archive).

## 关键结论

Bridgman mapped the high-pressure phase diagram of H₂O up to ~2 GPa using a piston
displacement-measuring system at 0°C to 80°C. He discovered ices II, III, V, VI and
established the triple-point line structure.

**Ice Ih ↔ ice III ↔ liquid water triple point** (modern IAPWS values, originally
Bridgman):
- Temperature: $T_t = 251.165$ K = $-22.00$°C
- Pressure: $P_t = 209.9$ MPa = 2070 atm
- All three phases coexist exactly here.

**Slope of Ih/liquid coexistence** (Clausius-Clapeyron):
$$\frac{dP}{dT}\bigg|_{Ih/L} = \frac{\Delta s}{\Delta v} = \frac{L_{\text{fus}}}{T \Delta V}$$

With $L_{\text{fus}} = 333.55$ kJ/kg, $T = 273.15$ K, $\Delta V = V_L - V_{Ih} =
(1/999.84 - 1/916.7) \cdot 10^{-3}$ m³/kg = $-9.07 \times 10^{-5}$ m³/kg (negative because
liquid is denser):

$$\frac{dP}{dT} = \frac{333550}{273.15 \times (-9.07 \times 10^{-5})} = -1.347 \times 10^{7}
\ \text{Pa/K} = -13.5 \ \text{MPa/K}.$$

**Physical interpretation**: Compressing ice Ih lowers its melting point. Bridgman traced
this from 1 atm (T = 273.15 K) down to the Ih/III/L triple point at 209.9 MPa /
251.165 K — a temperature drop of 22 K over a pressure rise of ~210 MPa, consistent with
$-13.5$ MPa/K.

## 物理含义 for Layer 3 branch D

Beyond 210 MPa, ice Ih is no longer the stable solid phase; it converts to ice III,
which is **denser** than liquid water. So if you confine water in a sealed pipe and
cool it, the pressure rises as expansion forces work against the walls, but once the
internal pressure reaches ~210 MPa the system can find a lower free-energy state by
transitioning to ice III. **This caps the maximum freezing-induced pressure at ~210 MPa**
in pure water — regardless of pipe stiffness. Above 210 MPa the geometric expansion
shuts off.

## Used for

- Layer 3 branch D: max-pressure derivation via Clausius-Clapeyron + ice III triple point
- Layer 4: phase diagram figure (P-T plane, showing Ih/II/III/V/VI/VII regions + Ih/L slope)
- Layer 5 experiment: frozen-pipe experiment, expected burst pressure ~210 MPa
