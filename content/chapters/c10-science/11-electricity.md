---
title: Electricity
chapter: 11
summary: Current, potential difference, Ohm's law, resistance and resistivity, resistors in series and parallel, the heating effect of current, and electric power.
---
## Electric current

- **Current (I)** is the rate of flow of charge: **I = Q/t**. The SI unit is the **ampere (A)**: 1 A = 1 coulomb per second.
- The charge on one electron is **1.6 × 10⁻¹⁹ C**, so 1 C is the charge of about **6.25 × 10¹⁸ electrons**.
- By convention, current flows from the positive terminal to the negative terminal, **opposite** to the flow of electrons.
- An **ammeter** measures current and is connected **in series**.

## Potential difference

- **Potential difference (V)** is the work done to move a unit charge between two points: **V = W/Q**.
- The SI unit is the **volt (V)**: 1 V = 1 joule per coulomb.
- A **voltmeter** measures potential difference and is connected **in parallel**.

## Ohm's law

At constant temperature, the current through a conductor is directly proportional to the potential difference across it: **V = IR**, where R is the **resistance**, measured in **ohms (Ω)**. A graph of V against I for such a conductor is a **straight line through the origin**.

## What resistance depends on

**R = ρ l / A**, where l is the length, A is the cross-sectional area and **ρ (rho)** is the **resistivity** of the material, measured in **Ω m**.
- R increases with **length** and decreases with **area**: a thick wire has less resistance.
- ρ depends on the **material** and the temperature, but not on the size of the wire.
- **Metals** have low ρ and are good conductors; silver and copper have the lowest. **Insulators** such as glass and rubber have very high ρ.
- **Alloys** such as nichrome have high resistivity and do not oxidise easily at high temperatures, so they are used in heating elements.

## Resistors in series and parallel

![Resistors in series and in parallel](diagrams/c10-science/series-parallel.svg)

| | Series | Parallel |
|---|---|---|
| Equivalent resistance | **R = R₁ + R₂ + R₃** (larger than any one) | **1/R = 1/R₁ + 1/R₂ + 1/R₃** (smaller than the smallest) |
| Current | **the same** through each | divides among the branches |
| Potential difference | divides among the resistors | **the same** across each |

**Why homes use parallel circuits:** each appliance gets the full voltage, each can be switched on and off on its own, and if one fails, the others keep working. Parallel wiring also lowers the total resistance.

## Heating effect of electric current (Joule's law)

**H = I²Rt**: the heat produced is proportional to the square of the current, the resistance, and the time.

**Uses:** electric iron, toaster, heater, kettle, the filament of an incandescent bulb (tungsten, melting point 3380 °C; the bulb is filled with nitrogen and argon) and the **fuse**. A fuse is a wire with a low melting point, connected in series, which melts and breaks the circuit when too much current flows.

## Electric power

- **P = VI = I²R = V²/R**. The SI unit is the **watt (W)**.
- **Commercial unit of energy: 1 kilowatt-hour (kWh) = 1 "unit" of electricity = 3.6 × 10⁶ J.**

*Example:* A 1000 W heater runs for 2 hours a day for 30 days. Energy = 1 kW × 60 h = **60 kWh**. At ₹5 per unit, it costs **₹300**.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Two bulbs, of 100 W and 40 W, are both rated for 220 V. Which has the higher resistance? Which glows brighter when they are connected in series across 220 V?

::: solve
Step: R = V² ÷ P. For 100 W: 220 × 220 ÷ 100 = 484 Ω. For 40 W: 220 × 220 ÷ 40 = 1210 Ω.
Step: In series, the same current flows through both bulbs.
Step: Power in each bulb = I²R, so the bulb with the larger resistance uses more power.
Answer: Using R = V²/P, the 100 W bulb has a resistance of 484 Ω and the 40 W bulb has a resistance of 1210 Ω, so the 40 W bulb has the higher resistance. When they are connected in series, the same current flows through both, and the power used by each is I²R. The bulb with the larger resistance therefore uses more power, so the 40 W bulb glows brighter in series.
:::

**Q2.** Why is a fuse connected in series with the live wire? What could happen if a 5 A fuse in a lighting circuit is replaced with a 15 A fuse?

::: solve
Step: A fuse is a wire with a low melting point that melts and breaks the circuit when the current is too high.
Step: It must be in series so that the whole current passes through it.
Step: A 15 A fuse lets up to 15 A flow, but the wiring is designed for about 5 A, so it could overheat and start a fire.
Answer: A fuse is a short piece of wire with a low melting point. When the current becomes too large, the fuse wire heats up, melts and breaks the circuit, protecting the appliances and wiring. It is connected in series with the live wire so that the entire current flows through it. If a 5 A fuse is replaced with a 15 A fuse, currents up to 15 A could flow before it melts. The wires of a lighting circuit are designed for much smaller currents, so they could overheat and cause a fire.
:::

### Long answer question (5 marks)

**Q3.** A 2 Ω resistor and a 4 Ω resistor are connected in parallel, and this combination is connected in series with a 6 Ω resistor and a 12 V battery. Find (a) the total resistance, (b) the current from the battery, (c) the potential difference across the parallel part, and (d) the current through the 4 Ω resistor.

::: solve
Step: Parallel part: 1/R = 1/2 + 1/4 = 3/4, so R = 4/3 Ω ≈ 1.33 Ω.
Step: Total resistance = 4/3 + 6 = 22/3 Ω ≈ 7.33 Ω.
Step: Current from the battery I = V ÷ R = 12 ÷ (22/3) = 36/22 ≈ 1.64 A.
Step: Potential difference across the parallel part = 1.64 × 4/3 ≈ 2.18 V.
Step: Current in the 4 Ω resistor = 2.18 ÷ 4 ≈ 0.55 A.
Answer: (a) For the parallel part, 1/R = 1/2 + 1/4 = 3/4, so its resistance is 4/3 Ω, about 1.33 Ω. This is in series with the 6 Ω resistor, so the total resistance is 4/3 + 6 = 22/3 Ω, about 7.33 Ω.
Answer: (b) Using Ohm's law, the current from the battery is I = V/R = 12 ÷ (22/3) = 36/22 A, about 1.64 A. This whole current flows through the 6 Ω resistor and then divides between the two parallel resistors.
Answer: (c) The potential difference across the parallel part is V = IR = (36/22) × (4/3) = 48/22 V, about 2.18 V. (The 6 Ω resistor takes the rest, about 9.82 V, and the two add up to 12 V.) (d) The current through the 4 Ω resistor is 2.18 ÷ 4, about 0.55 A, and the 2 Ω resistor carries about 1.09 A; together they make the 1.64 A from the battery.
:::

## Practice questions

1. How many electrons flow through a wire carrying a current of 1 A for 1 s?
2. Why is an ammeter connected in series and a voltmeter in parallel?
3. A wire of resistance R is stretched to twice its length (its volume stays the same). What is its new resistance?
4. Find the equivalent resistance when resistors of 5 Ω, 10 Ω and 30 Ω are connected (a) in series and (b) in parallel.
5. An electric iron draws 5 A from a 220 V supply. Find its resistance and power.
6. Why is tungsten used in filament bulbs? Why are heating elements made of nichrome rather than copper?
7. Find the energy used by a 100 W bulb in 10 hours, in kWh and in joules.
8. Two bulbs of 100 W and 60 W are connected in parallel to a 220 V supply. Find the current through each and the total current. *(3 marks)*

### Answers

1. n = Q/e = 1 ÷ (1.6 × 10⁻¹⁹) = 6.25 × 10¹⁸ electrons.
2. An ammeter must carry the full current (low resistance, in series); a voltmeter measures the difference across two points (high resistance, in parallel).
3. Length doubles and area halves, so R becomes **4R**.
4. (a) 5 + 10 + 30 = **45 Ω**. (b) 1/R = 1/5 + 1/10 + 1/30 = (6 + 3 + 1)/30 = 1/3, so **R = 3 Ω**.
5. R = V/I = 220/5 = **44 Ω**; P = VI = 220 × 5 = **1100 W**.
6. Tungsten has a very high melting point and glows at high temperatures. Nichrome has high resistivity and does not oxidise easily when hot.
7. 100 W × 10 h = 1000 Wh = **1 kWh = 3.6 × 10⁶ J**.
8. I₁ = 100/220 ≈ **0.45 A**; I₂ = 60/220 ≈ **0.27 A**; total ≈ **0.73 A** (exactly 160/220 = 0.727 A).
