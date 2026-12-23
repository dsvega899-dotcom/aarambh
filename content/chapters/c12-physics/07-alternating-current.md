---
title: Alternating Current
chapter: 7
summary: AC through R, L and C, rms values, phasors, reactance, impedance of a series LCR circuit, resonance, power factor and wattless current, and the transformer. NCERT Class 12 Physics, Chapter 7, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Physics Part I, Class 12, Chapter 7, current rationalised book), in book order:

- ✅ 7.1 Introduction · why mains supply is ac · boxes on Nicola Tesla and George Westinghouse
- ✅ 7.2 AC Voltage Applied to a Resistor · in-phase current · average power · rms (effective) values · Example 7.1
- ✅ 7.3 Representation of AC Current and Voltage by Rotating Vectors — Phasors
- ✅ 7.4 AC Voltage Applied to an Inductor · inductive reactance · current lags by π/2 · zero average power · Example 7.2
- ✅ 7.5 AC Voltage Applied to a Capacitor · capacitive reactance · current leads by π/2 · zero average power · Examples 7.3, 7.4, 7.5
- ✅ 7.6 AC Voltage Applied to a Series LCR Circuit
- ✅ 7.6.1 Phasor-diagram solution · impedance Z · phase angle φ · impedance triangle · steady state and transient
- ✅ 7.6.2 Resonance · ω₀ = 1/√(LC) · effect of R on the peak · radio tuning · Example 7.6
- ✅ 7.7 Power in AC Circuit: The Power Factor · cases (i)–(iv) · wattless current · Examples 7.7, 7.8, 7.9, 7.10
- ✅ 7.8 Transformers · ideal transformer relations · step-up and step-down · energy losses · long-distance transmission
- ✅ Summary · Table of physical quantities · Points to ponder
- ✅ All NCERT exercise questions solved (Exercises 7.1–7.8)

> **CBSE 2026-27:** This chapter belongs to **Unit IV: Electromagnetic Induction and Alternating Currents** (together with Chapter 6). Units III + IV together carry **17 marks** out of 70 in the theory paper (Units I+II 16; III+IV 17; V+VI 18; VII+VIII 12; IX 7). For this chapter the syllabus lists: alternating currents, peak and rms values of alternating current and voltage, reactance and impedance, series LCR circuit (phasors only), resonance, power in ac circuits, power factor, wattless current, and the transformer. LC oscillations are not included. (The ac generator is studied in Chapter 6.) Sharpness of resonance (bandwidth) and the analytical solution of the LCR circuit were removed in rationalisation and are not covered here.

## 7.1 Introduction

So far (Chapters 2 and 3) we dealt with steady, direct currents (dc) driven by cells and batteries, whose direction never changes. The electricity that reaches our homes and offices is different: the voltage of the mains supply changes **sinusoidally with time**. Such a voltage is an **alternating voltage (ac voltage)**, and the current it drives in a circuit is an **alternating current (ac current)**.

Why is the world's power supply ac and not dc? The chapter gives two main reasons:

1. **Easy change of voltage.** With a transformer (Section 7.8), an ac voltage can be raised or lowered with very little loss of energy. A dc voltage cannot be transformed this way.
2. **Cheap long-distance transmission.** Because of transformers, electrical energy can be sent over long lines at very high voltage and small current, which keeps the I²R heating loss in the wires small.

Most electrical appliances work on ac for these reasons. AC circuits also show special behaviour that is very useful — for example, a radio or TV set picks out one station from many using a property of ac circuits (resonance, Section 7.6.2).

The chapter studies how a sinusoidal voltage

**v = vₘ sin ωt**

behaves when applied to a resistor, an inductor, a capacitor and a series combination of all three, and then studies the transformer. Here vₘ is the peak value (amplitude) and ω is the angular frequency (ω = 2πν, ν being the frequency in hertz; in India ν = 50 Hz).

**Box — Nicola Tesla (1856–1943).** A Serbian-American scientist and inventor. He is credited with the idea of the rotating magnetic field, which is the basis of practically all ac machinery. He also invented the induction motor, the polyphase system of ac power, and the high-frequency induction coil (Tesla coil) used in radio and television sets and other electronic equipment. The SI unit of magnetic field (tesla) is named in his honour.

**Box — George Westinghouse (1846–1914).** An American engineer-industrialist who was a leading champion of alternating current over direct current. This brought him into conflict with Thomas Edison, who backed dc. He set up the company named after him, engaged Tesla and others, and developed ac motors and equipment for high-tension (high-voltage) transmission, paving the way for large-scale lighting with ac.

## 7.2 AC Voltage Applied to a Resistor

**Set-up (Fig. 7.1 in words).** A resistor of resistance R is connected across an ac source whose terminal voltage is v = vₘ sin ωt. The source symbol is a circle with a small sine wave inside it.

**Finding the current.** Apply Kirchhoff's loop rule, Σε(t) = 0. Kirchhoff's rules hold for ac circuits at every instant, just as for dc. There is only the source and the resistor, so

vₘ sin ωt = i R  ⟹  **i = (vₘ/R) sin ωt**

Write this as

**i = iₘ sin ωt, with iₘ = vₘ/R**

Since R is a constant, Ohm's law (iₘ = vₘ/R) works for resistors in ac circuits too.

**Phase relation (Fig. 7.2 in words).** Plotting v and i against time gives two sine curves that cross zero together and reach their maxima and minima at the same moments. **For a pure resistor, voltage and current are in phase.**

**Average current is zero.** Over one complete cycle, the sine function spends equal time positive and negative, so the mean value of i is zero:

⟨i⟩ = iₘ ⟨sin ωt⟩ = 0 over a full cycle.

Does this mean no heating? No. The heat (Joule heating) depends on i², which is always positive, whether current flows one way or the other.

**Instantaneous and average power.** The power at any instant is

p = i²R = iₘ² R sin² ωt

Its average over a cycle (written p̄ or ⟨p⟩) is

p̄ = iₘ² R ⟨sin² ωt⟩

Use the identity sin² ωt = ½(1 − cos 2ωt). The average of cos 2ωt over a full cycle is zero, so ⟨sin² ωt⟩ = ½. Therefore

**p̄ = ½ iₘ² R**

**RMS (effective) values.** To write ac power in the same form as dc power (P = I²R), define the **root mean square (rms)** or **effective current**:

**I = √(⟨i²⟩) = √(½ iₘ²) = iₘ/√2 = 0.707 iₘ**

Then p̄ = I²R. In words: **the rms current is the steady (dc) current that would produce the same average heating in the resistor as the alternating current.**

In the same way, the **rms voltage** (effective voltage) is

**V = vₘ/√2 = 0.707 vₘ**

Because vₘ = iₘR, dividing both sides by √2 gives **V = I R**, and the average power can be written in three equivalent ways:

**P = I²R = V²/R = V I**   (P here means average power)

(Fig. 7.3 in words: a sinusoidal current of peak iₘ is drawn along with a horizontal line at height 0.707 iₘ marking the rms value I.)

**Household supply.** When we say "the mains voltage is 220 V", we mean the **rms value**. The peak value is

vₘ = √2 V = 1.414 × 220 V ≈ **311 V**

Similarly, ammeters and voltmeters used for ac are calibrated to read rms values, and the power rating of an appliance is its average power. A key point: the rms current I is the equivalent dc current, so all the dc formulas for power stay valid if we use rms values.

**Example 7.1** — A light bulb has a rating of 100 W at 220 V. Find (a) its resistance, (b) the peak voltage of the supply and (c) the rms current through it.

*Solution.*
(a) Use P = V²/R with V = 220 V (rms) and P = 100 W:
R = V²/P = (220)²/100 = 48400/100 = **484 Ω**.
(b) Peak voltage vₘ = √2 V = 1.414 × 220 ≈ **311 V**.
(c) rms current I = P/V = 100/220 ≈ **0.454 A** (also = V/R = 220/484 = 0.454 A).

## 7.3 Representation of AC Current and Voltage by Rotating Vectors — Phasors

In a resistor, v and i are in phase, but this is not true for inductors and capacitors. To show the phase relation between a voltage and a current neatly, we use **phasors**.

**What is a phasor?** A phasor is a vector (an arrow) that **rotates anticlockwise about the origin with angular speed ω**. Its properties are:

- The **length** of the arrow equals the **amplitude (peak value)** of the quantity — vₘ for the voltage, iₘ for the current.
- The **projection of the arrow on the vertical axis** gives the **instantaneous value** of the quantity. If a voltage phasor makes angle ωt with the horizontal axis, its vertical projection is vₘ sin ωt = v.
- The **angle between two phasors** is the **phase difference** between the two quantities. Both phasors rotate together at the same ω, so the angle between them never changes.

**Fig. 7.4 in words (resistor).** (a) At time t₁, the voltage phasor **V** and the current phasor **I** both point along the same direction, at angle ωt₁ to the horizontal; their projections give v and i at that moment. (b) As the phasors rotate, the projections trace out the two in-phase sine curves of v and i against ωt.

So, for a resistor, **V** and **I** point the same way: the phase angle between them is zero.

**Important caution.** Voltage and current are scalar quantities. Phasors are not real physical vectors; they are a convenient geometric tool for adding sinusoidal quantities that have the same frequency but different phases. The real voltage or current at any instant is the vertical projection.

![Phasor diagrams at one instant for (a) a resistor, where the current phasor points along the voltage phasor; (b) an inductor, where the current phasor is 90° behind (clockwise from) the voltage phasor; (c) a capacitor, where the current phasor is 90° ahead (anticlockwise from) the voltage phasor. All phasors rotate anticlockwise with angular speed ω.](diagrams/c12-physics/ch07-phasors-r-l-c.svg)

## 7.4 AC Voltage Applied to an Inductor

**Set-up (Fig. 7.5 in words).** An ac source v = vₘ sin ωt is connected across an inductor of self-inductance L. We take an **ideal inductor**: its windings have negligible resistance, so the circuit is **purely inductive**.

**Equation of the circuit.** When the current changes, the inductor produces a self-induced emf −L(di/dt) (the minus sign comes from Lenz's law: the induced emf opposes the change of current — see Chapter 6). By Kirchhoff's loop rule, Σε(t) = 0:

v − L (di/dt) = 0

so

**di/dt = v/L = (vₘ/L) sin ωt**

This says the **rate of change** of current follows the voltage: it is greatest when v is greatest.

**Integrating to find i.**

i = (vₘ/L) ∫ sin ωt dt = −(vₘ/(ωL)) cos ωt + constant

The constant of integration has the dimensions of current and does not depend on time. Because the source emf oscillates symmetrically about zero, the current it drives also oscillates symmetrically about zero, so no constant (time-independent) part of current can exist. Hence the constant is **zero**.

Now use −cos ωt = sin(ωt − π/2):

**i = iₘ sin(ωt − π/2), where iₘ = vₘ/(ωL)**

**Inductive reactance.** The quantity ωL plays the role of resistance. It is called **inductive reactance**, X_L:

**X_L = ωL = 2πνL**

so **iₘ = vₘ/X_L** (and, in rms values, I = V/X_L).

- The SI unit of X_L is the **ohm (Ω)** — same dimensions as resistance.
- X_L limits the current in a purely inductive circuit just as R does in a purely resistive circuit.
- X_L is **directly proportional to L and to the frequency** ν. At high frequency an inductor strongly opposes current; for dc (ν = 0), X_L = 0 and an ideal inductor offers no opposition.

**Phase relation.** Comparing v = vₘ sin ωt with i = iₘ sin(ωt − π/2):

**In a pure inductor the current lags the voltage by π/2 (one-quarter of a cycle).**

**Fig. 7.6 in words.** (a) At time t₁ the voltage phasor **V** is at angle ωt₁ to the horizontal; the current phasor **I** is turned 90° clockwise from it (behind it). (b) The graphs show that the current reaches its maximum a quarter-period (T/4 = π/(2ω)) *after* the voltage does.

**Power in a pure inductor.** Instantaneous power supplied:

p_L = i v = iₘ sin(ωt − π/2) × vₘ sin ωt
  = −iₘ vₘ cos ωt sin ωt
  = **−(iₘvₘ/2) sin 2ωt**

The average of sin 2ωt over a full cycle is zero, so

**P_L (average) = 0**

**Physical meaning.** In the first quarter of a cycle, when the current is growing, the source does work against the induced emf; this energy is stored as magnetic energy in the field of the inductor (energy ½Li²). In the next quarter the current falls, the field collapses and the inductor returns the stored energy to the source. Thus energy goes back and forth, and **over a full cycle an ideal inductor consumes no power**. (A real coil has some resistance, so it does dissipate a little power.)

**Example 7.2** — A pure inductor of 25.0 mH is connected to a 220 V source of frequency 50 Hz. Find the inductive reactance and the rms current.

*Solution.*
X_L = 2πνL = 2 × 3.14 × 50 × 25 × 10⁻³ Ω ≈ **7.85 Ω**.
I = V/X_L = 220/7.85 ≈ **28 A**.

## 7.5 AC Voltage Applied to a Capacitor

**Set-up (Fig. 7.7 in words).** An ac source v = vₘ sin ωt is connected across a capacitor of capacitance C (a purely capacitive circuit).

**DC versus AC.** If a capacitor is connected to a battery, current flows only for the short time needed to charge it. As charge collects on the plates, the potential difference across them rises and opposes the battery; when the capacitor is fully charged, the current stops. So a capacitor **blocks steady dc**. With an ac source, the capacitor is charged and discharged again and again, the direction of current reverses every half cycle, and a current keeps flowing in the circuit. The capacitor **limits** (regulates) the ac current but does not stop it.

**Finding the current.** Let q be the charge on the capacitor at time t. The voltage across it is q/C. By Kirchhoff's loop rule:

vₘ sin ωt = q/C  ⟹  q = C vₘ sin ωt

Current is the rate of flow of charge:

i = dq/dt = (d/dt)(C vₘ sin ωt) = ωC vₘ cos ωt

Using cos ωt = sin(ωt + π/2):

**i = iₘ sin(ωt + π/2), where iₘ = ωC vₘ = vₘ/(1/(ωC))**

**Capacitive reactance.** Define

**X_C = 1/(ωC) = 1/(2πνC)**

so that **iₘ = vₘ/X_C** (and I = V/X_C in rms values).

- Unit: **ohm (Ω)**.
- X_C is **inversely proportional to C and to the frequency**. At high frequency a capacitor lets current pass easily; for dc (ν = 0), X_C is infinite, which is why a capacitor blocks dc.

**Phase relation.** Comparing v = vₘ sin ωt with i = iₘ sin(ωt + π/2):

**In a pure capacitor the current leads the voltage by π/2 (one-quarter of a cycle).**

**Fig. 7.8 in words.** (a) At time t₁ the current phasor **I** is turned 90° anticlockwise from (ahead of) the voltage phasor **V**. (b) The graphs show that the current reaches its maximum a quarter-period *before* the voltage does.

**Power in a pure capacitor.**

p_C = i v = iₘ cos ωt × vₘ sin ωt = **(iₘvₘ/2) sin 2ωt**

Average over a cycle: **P_C = 0**.

**Physical meaning.** In one quarter-cycle the capacitor charges and stores energy in its electric field (½Cv²); in the next quarter it discharges and returns this energy to the source. Hence an ideal capacitor also consumes **no average power**.

**Comparison of the three basic circuits**

| Element | Opposition to current | Depends on frequency? | Phase of i relative to v | Average power |
|---|---|---|---|---|
| Resistor R | R | No | In phase | ½ iₘ²R = I²R |
| Inductor L | X_L = ωL | Rises with ω | Lags by π/2 | Zero |
| Capacitor C | X_C = 1/(ωC) | Falls with ω | Leads by π/2 | Zero |

**Example 7.3** — A lamp is joined in series with a capacitor. Predict what you will see when the combination is connected (a) to a dc source and (b) to an ac source. What happens in each case if the capacitance is reduced?

*Solution.*
(a) **DC:** once the capacitor is charged (which takes a very short time), no current flows. The lamp does not glow (at most a momentary flash). Reducing C changes nothing — the lamp still stays off.
(b) **AC:** the capacitor keeps charging and discharging, so a current flows and **the lamp glows**. The current is I = V/√(R² + X_C²), with X_C = 1/(ωC). If C is reduced, X_C increases, the current falls, and the lamp glows **less brightly** than before.

**Example 7.4** — A 15.0 μF capacitor is connected to a 220 V, 50 Hz source. Find the capacitive reactance and the rms and peak currents. What happens to X_C and the current if the frequency is doubled?

*Solution.*
X_C = 1/(2πνC) = 1/(2 × 3.14 × 50 × 15.0 × 10⁻⁶) Ω ≈ **212 Ω**.
rms current I = V/X_C = 220/212 ≈ **1.04 A**.
Peak current iₘ = √2 I = 1.414 × 1.04 ≈ **1.47 A**.
X_C ∝ 1/ν, so doubling the frequency **halves** X_C (to about 106 Ω) and therefore **doubles** the current (rms ≈ 2.08 A).

**Example 7.5** — A light bulb and an open-coil inductor are connected in series to an ac source through a key (Fig. 7.9). The key is closed and, after some time, an iron rod is pushed into the interior of the inductor. Does the bulb glow more brightly, less brightly, or the same? Give reasons.

*Solution.* When the iron rod is inserted, the magnetic field inside the coil magnetises the iron, which greatly increases the field and the flux inside the coil. So the **self-inductance L increases**. The inductive reactance X_L = ωL increases, so the impedance of the circuit increases and the current falls. A larger share of the applied voltage now appears across the inductor and less across the bulb. Hence the bulb **glows less brightly** (it becomes dimmer).

## 7.6 AC Voltage Applied to a Series LCR Circuit

**Set-up (Fig. 7.10 in words).** A resistor R, an inductor L and a capacitor C are connected **in series** across an ac source v = vₘ sin ωt. Because they are in series, **the same current i flows through all three at every instant**. Let q be the charge on the capacitor and i the current at time t.

**Circuit equation.** By Kirchhoff's loop rule, the source voltage equals the sum of the voltages across the three elements:

**L (di/dt) + R i + q/C = v = vₘ sin ωt**

We want the amplitude and phase of i. NCERT solves this using phasor diagrams (the method we use below). The idea is the same as before: find the phasor of each voltage, add them as vectors, and compare with the source phasor.

### 7.6.1 Phasor-diagram solution

**Step 1: assume the current.** Let the current in the circuit be

i = iₘ sin(ωt + φ)

where φ is the (yet unknown) phase difference between the source voltage and the current. Draw the current phasor **I** as the reference.

**Step 2: voltage phasors of the three elements** (from Sections 7.2, 7.4, 7.5):

| Voltage across | Amplitude | Phase relative to current I |
|---|---|---|
| R: **V_R** | v_Rm = iₘ R | In phase with **I** |
| L: **V_L** | v_Lm = iₘ X_L | Leads **I** by π/2 |
| C: **V_C** | v_Cm = iₘ X_C | Lags **I** by π/2 |

So, in the phasor diagram (Fig. 7.11 in words), **V_R** lies along **I**, **V_L** is 90° ahead of **I**, and **V_C** is 90° behind **I**. The vertical projection of each phasor gives the instantaneous voltage across that element.

**Step 3: add the phasors.** At every instant, v = v_R + v_L + v_C (Kirchhoff). Since the projections add, the phasors also add:

**V = V_R + V_L + V_C**  (phasor/vector addition)

**V_L** and **V_C** point in exactly opposite directions, so they combine into one phasor **V_L + V_C** of magnitude |v_Cm − v_Lm| along the same line. This combined phasor is perpendicular to **V_R**. The source phasor **V** (length vₘ) is the hypotenuse of a right triangle with sides v_Rm and (v_Cm − v_Lm):

vₘ² = v_Rm² + (v_Cm − v_Lm)²
  = (iₘR)² + (iₘX_C − iₘX_L)²
  = iₘ² [R² + (X_C − X_L)²]

Therefore

**iₘ = vₘ / √(R² + (X_C − X_L)²)**

**Impedance.** By analogy with Ohm's law, write iₘ = vₘ/Z, where

**Z = √(R² + (X_C − X_L)²)**

Z is called the **impedance** of the circuit. Its unit is the **ohm**. It is the total effective opposition of the circuit to ac, and it depends on R, L, C and the frequency.

**Phase angle.** From the right triangle,

**tan φ = (v_Cm − v_Lm)/v_Rm = (X_C − X_L)/R**

**Impedance diagram (Fig. 7.12 in words).** Divide every side of the voltage triangle by iₘ: we get a right triangle with base R, perpendicular (X_C − X_L) and hypotenuse Z, with φ the angle between R and Z. This is the **impedance triangle**. It also gives cos φ = R/Z.

![(a) Phasor diagram of a series LCR circuit for X_C greater than X_L: V_R is along the current I, V_L is 90° ahead, V_C is 90° behind, and their sum is the source voltage phasor vₘ, which here lies behind the current by φ. (b) The impedance triangle with sides R, (X_C − X_L) and hypotenuse Z.](diagrams/c12-physics/ch07-lcr-phasor-impedance.svg)

**Which leads — current or voltage?**

| Condition | Sign of φ | Nature of circuit | Phase relation |
|---|---|---|---|
| X_C > X_L | φ positive | Mainly **capacitive** | Current **leads** source voltage by φ |
| X_C < X_L | φ negative | Mainly **inductive** | Current **lags** source voltage by |φ| |
| X_C = X_L | φ = 0 | Behaves as purely resistive (resonance) | In phase |

**Fig. 7.13 in words.** For the case X_C > X_L, the phasor diagram shows the voltage phasor **V** behind the current phasor **I** by φ; the graphs of v and i against ωt show i reaching its peak a little (by φ/ω in time) before v.

**What the phasor method gives — and what it does not.** The amplitude and phase of the current found this way form the **steady-state** solution: the current that settles down and repeats regularly after the circuit has run for some time. The full solution of the circuit equation also contains a **transient** part, which exists even when the applied voltage is zero (it depends on how the circuit was switched on). The complete current is the sum of the two. Because of the resistance, the transient part dies away with time, so after a while only the steady-state current — the one given by the phasor method — remains. The phasor method says nothing about the switching-on conditions.

### 7.6.2 Resonance

**Resonance in general.** A system that can oscillate has a **natural frequency**. If it is driven by an external periodic force whose frequency is close to this natural frequency, the amplitude of its oscillations becomes very large. This is **resonance**. A familiar example is a child on a swing: the swing has a natural frequency like a pendulum; if the child pulls on the ropes at regular intervals that match this frequency, the swing goes higher and higher.

**Resonance in a series LCR circuit.** The current amplitude is

iₘ = vₘ/Z = vₘ / √(R² + (X_C − X_L)²)

If ω is varied (keeping vₘ, R, L, C fixed): at low ω, X_C = 1/(ωC) is large; at high ω, X_L = ωL is large. At one particular frequency ω₀ they are equal:

X_C = X_L  ⟹  1/(ω₀C) = ω₀L  ⟹  **ω₀ = 1/√(LC)**, i.e. ν₀ = 1/(2π√(LC))

At this frequency:
- The term (X_C − X_L) is zero, so **Z = R, its minimum possible value**.
- The current amplitude is **maximum**: **iₘ(max) = vₘ/R**.
- φ = 0, so the current is **in phase** with the source voltage.
- The voltages across L and C are equal in size and opposite in phase, so they cancel each other at every instant. Each of them separately can be much bigger than the source voltage (see Exercise 7.8).

ω₀ is called the **resonant frequency**, and the circuit is said to be in **(electrical) resonance**.

**Fig. 7.14 in words.** It plots iₘ against ω for a series LCR circuit with L = 1.00 mH, C = 1.00 nF and vₘ = 100 V, for two resistances: R = 100 Ω and R = 200 Ω. For both, ω₀ = 1/√(LC) = 1/√(10⁻³ × 10⁻⁹) = 1.00 × 10⁶ rad/s. The peak current vₘ/R is 1.0 A for R = 100 Ω and 0.5 A for R = 200 Ω. So the smaller the resistance, the taller (and narrower) the resonance peak; far from ω₀ the two curves almost coincide because there the reactances, not R, decide the current.

![Current amplitude against angular frequency for a series LCR circuit with L = 1.00 mH, C = 1.00 nF and vₘ = 100 V. Both curves peak at the resonant frequency ω₀ = 1.00 × 10⁶ rad/s; with R = 100 Ω the peak current is 1.0 A, twice the 0.5 A peak for R = 200 Ω.](diagrams/c12-physics/ch07-resonance-curve.svg)

**Both L and C are needed.** Resonance happens only because the voltages across L and C are opposite in phase and can cancel. An RL circuit or an RC circuit has only one kind of reactance, nothing can cancel it, and so such circuits **cannot show resonance**.

**Application — tuning a radio or TV.** The antenna receives signals from many broadcasting stations at the same time, each at its own frequency, and each produces a small current in the receiver's tuning circuit (an LCR circuit). Turning the tuning knob changes the **capacitance** C, and hence the resonant frequency of the circuit. When ω₀ is made equal to the frequency of a particular station, the current due to that station becomes very large (resonance) while currents due to other stations stay small. Thus we "tune in" to the desired station.

**Example 7.6** — A 200 Ω resistor and a 15.0 μF capacitor are connected in series to a 220 V, 50 Hz ac source. (a) Find the current in the circuit. (b) Find the rms voltage across the resistor and across the capacitor. Is the algebraic sum of these voltages more than the source voltage? If so, resolve the paradox.

*Solution.*
X_C = 1/(2πνC) = 1/(2 × 3.14 × 50 × 15 × 10⁻⁶) ≈ 212.3 Ω (taking π = 3.14).
Z = √(R² + X_C²) = √(200² + 212.3²) = √(40000 + 45071) ≈ 291.67 Ω.
(a) I = V/Z = 220/291.67 ≈ **0.755 A**.
(b) V_R = IR = 0.755 × 200 ≈ **151 V**; V_C = I X_C = 0.755 × 212.3 ≈ **160.3 V**.
Algebraic sum V_R + V_C ≈ 151 + 160.3 = 311.3 V, which is **more than 220 V**.
*Resolving the paradox:* the two voltages are not in phase — V_C lags V_R by 90°. So they cannot be added like ordinary numbers; they must be added as phasors (at right angles):
V = √(V_R² + V_C²) = √(151² + 160.3²) ≈ **220 V**, exactly the source voltage. (The rms values never occur at the same instant, so there is no contradiction.)

## 7.7 Power in AC Circuit: The Power Factor

Consider a general series LCR circuit with

v = vₘ sin ωt  and  i = iₘ sin(ωt + φ)

**Instantaneous power.**

p = v i = vₘ iₘ sin ωt sin(ωt + φ)

Use 2 sin A sin B = cos(A − B) − cos(A + B):

p = (vₘiₘ/2) [cos φ − cos(2ωt + φ)]

**Average power.** The first term is constant. The second term, cos(2ωt + φ), averages to zero over a cycle. So

P = (vₘiₘ/2) cos φ = (vₘ/√2)(iₘ/√2) cos φ

**P = V I cos φ**

Since V = I Z, this can also be written **P = I² Z cos φ**.

The average power depends not only on V and I but also on **cos φ**, called the **power factor**. From the impedance triangle, **cos φ = R/Z**.

**Four important cases**

**Case (i) — Resistive circuit.** Only R is present: φ = 0, cos φ = 1. Power dissipation is the **maximum** possible for given V and I: P = VI = I²R.

**Case (ii) — Purely inductive or purely capacitive circuit.** φ = ±π/2, cos φ = 0. **No power is dissipated**, even though a current flows. Such a current is called a **wattless current**.

**Case (iii) — LCR series circuit.** P = VI cos φ with φ = tan⁻¹[(X_C − X_L)/R]. In general φ is not zero in RL, RC or RLC circuits. **Power is dissipated only in the resistor** (P = I²R, since I²Z cos φ = I²Z × R/Z = I²R); L and C only exchange energy with the source.

**Case (iv) — Power at resonance in an LCR circuit.** At resonance X_C − X_L = 0, so φ = 0 and cos φ = 1. Then P = I²Z = I²R. For a given source, the current and hence the power are **maximum** at resonance.

**Why a low power factor is bad (in short).** For a given power P to be delivered at voltage V, the current needed is I = P/(V cos φ). A low power factor means a large current, and hence a large I²R loss in the transmission line. (See Example 7.7.)

**Example 7.7** — (a) For circuits that carry electric power, a low power factor means a large power loss in transmission. Explain. (b) The power factor can often be improved by using a capacitor of suitable capacitance in the circuit. Explain.

*Solution.*
(a) Power delivered P = VI cos φ, so the current needed is I = P/(V cos φ). For fixed P and V, if cos φ is small, I must be large. The loss in the line wires (resistance R_line) is I²R_line, which is then large. Hence a low power factor wastes a lot of power in transmission.
(b) Suppose a load is inductive, so the current **I** lags the voltage **V** by φ (Fig. 7.15 in words). Resolve **I** into two components: **I_p** = I cos φ along **V** (the **active component** — it alone delivers power), and **I_q** = I sin φ perpendicular to **V** (the **reactive** or **wattless component**, which delivers no power). Now connect a capacitor of suitable value in parallel with the load. The capacitor draws a current **I_c** that **leads** **V** by π/2, i.e. opposite to I_q. Choosing C so that I_c = I_q cancels the wattless component. The net current from the source becomes I_p, in phase with V: φ becomes (nearly) zero and the power factor becomes (nearly) 1. The same power is now delivered with a smaller line current, and losses fall.

**Example 7.8** — A sinusoidal voltage of peak value 283 V and frequency 50 Hz is applied to a series LCR circuit with R = 3 Ω, L = 25.48 mH and C = 796 μF. Find (a) the impedance, (b) the phase difference between the voltage and the current, (c) the power dissipated and (d) the power factor.

*Solution.*
X_L = 2πνL = 2 × 3.14 × 50 × 25.48 × 10⁻³ ≈ **8 Ω**.
X_C = 1/(2πνC) = 1/(2 × 3.14 × 50 × 796 × 10⁻⁶) ≈ **4 Ω**.
(a) Z = √(R² + (X_L − X_C)²) = √(3² + (8 − 4)²) = √(9 + 16) = **5 Ω**.
(b) tan φ = (X_C − X_L)/R = (4 − 8)/3 = −4/3, so φ = tan⁻¹(−4/3) ≈ **−53.1°**. The negative sign means the current **lags** the voltage by 53.1° (the circuit is inductive, X_L > X_C).
(c) rms voltage V = 283/√2 ≈ 200 V; rms current I = V/Z = 200/5 = 40 A.
Power P = I²R = (40)² × 3 = **4800 W**.
(d) Power factor = cos φ = cos 53.1° = R/Z = 3/5 = **0.6**.

**Example 7.9** — Suppose the frequency of the source in Example 7.8 can be varied. (a) At what frequency does resonance occur? (b) At resonance, find the impedance, the rms current and the power dissipated.

*Solution.*
(a) ω₀ = 1/√(LC) = 1/√(25.48 × 10⁻³ × 796 × 10⁻⁶) = 1/√(2.028 × 10⁻⁵) = 1/(4.50 × 10⁻³) ≈ **222.1 rad/s**.
ν₀ = ω₀/2π = 222.1/(2 × 3.14) ≈ **35.4 Hz**.
(b) At resonance Z = R = **3 Ω**.
I = V/Z = 200/3 ≈ **66.7 A** (V = 283/√2 ≈ 200 V).
P = I²R = (66.7)² × 3 ≈ **13.35 kW**.
(Notice how much bigger this is than the 4.8 kW at 50 Hz — at resonance the power factor is 1.)

**Example 7.10** — At an airport, a person walks through the doorway of a metal detector for security reasons. If she carries anything made of metal, the detector beeps. On what principle does it work?

*Solution.* The detector works on **resonance in ac circuits**. The doorway contains a coil of many turns, connected to a capacitor, and the circuit is **tuned to resonance** at the operating frequency. When someone walks through with metal, the metal changes the effective inductance (and hence the impedance) of the circuit. The circuit goes off resonance, so the current changes noticeably. This change in current is detected, and the electronics sound an alarm.

## 7.8 Transformers

Very often we need to change an ac voltage from one value to another — for example, raise it for transmission or lower it for household use. A **transformer** does this using **mutual induction** (Chapter 6).

**Construction (Fig. 7.16 in words).** A transformer has two coils with insulated windings, called the **primary** (input side, N_p turns) and the **secondary** (output side, N_s turns), both wound on a common **soft-iron core**. The two coils may be wound on separate limbs of the core (Fig. 7.16a), or one coil may be wound on top of the other on the same limb (Fig. 7.16b). The core is made of thin, insulated sheets (laminations).

![A step-up transformer: the primary coil (Nₚ turns) is connected to an ac source and the secondary coil (Nₛ turns, more than Nₚ) feeds a load; both are wound on one laminated soft-iron core that carries a common alternating magnetic flux φ.](diagrams/c12-physics/ch07-transformer.svg)

**Working.** An alternating voltage applied to the primary drives an alternating current through it. This produces an **alternating magnetic flux** in the core, which also passes through the secondary. The changing flux induces an emf in the secondary (mutual induction). The size of this emf depends on the number of turns of the secondary.

**Ideal transformer — assumptions.**
1. The primary has negligible resistance.
2. All the flux in the core links both coils (no flux leakage): the flux through each turn of primary and of secondary is the same, φ.
3. The secondary current is small (or the secondary is on open circuit).
4. There are no energy losses (efficiency 100%).

**Derivation of the voltage ratio.** With flux φ per turn, the emf induced in the secondary is

ε_s = −N_s (dφ/dt)

The alternating flux also induces an emf in the primary itself, called the **back emf**:

ε_p = −N_p (dφ/dt)

Since the primary resistance is negligible, the back emf equals the applied primary voltage: v_p = ε_p. If the secondary current is small, the secondary terminal voltage equals the induced emf: v_s = ε_s. So

v_s = −N_s (dφ/dt),  v_p = −N_p (dφ/dt)

Dividing:

**v_s/v_p = N_s/N_p**

**Current ratio.** If the transformer is ideal (no losses), input power = output power:

i_p v_p = i_s v_s  ⟹  **i_s/i_p = v_p/v_s = N_p/N_s**

The same relations hold for amplitudes and rms values, because i and v oscillate at the same frequency. Combining:

**V_s/V_p = N_s/N_p = I_p/I_s**

**Step-up and step-down.**
- **Step-up transformer:** N_s > N_p, so V_s > V_p and I_s < I_p — voltage raised, current lowered.
- **Step-down transformer:** N_s < N_p, so V_s < V_p and I_s > I_p — voltage lowered, current raised.

*Illustration (from the text).* Primary 100 turns, secondary 200 turns, so N_s/N_p = 2. With 220 V and 10 A at the input (2200 W): V_s = 2 × 220 = **440 V**, I_s = 10/2 = **5.0 A** (power out = 440 × 5 = 2200 W, same as input).

Note: a transformer raises voltage at the cost of current (or vice versa); it does not create energy (see Points to ponder).

**Energy losses in a real transformer**

| Loss | Cause | How it is reduced |
|---|---|---|
| Flux leakage | Some flux of the primary does not pass through the secondary (poor core design, air gaps) | Wind the primary and secondary coils **one over the other** |
| Resistance of windings (copper loss) | Wires have resistance, so I²R heat is produced | Use **thick wire**, especially in the high-current, low-voltage winding |
| Eddy currents | The alternating flux induces eddy currents in the iron core, which heat it | Use a **laminated core** (thin insulated sheets) |
| Hysteresis | The core is magnetised and demagnetised repeatedly each cycle; energy is lost as heat | Use a core material with **low hysteresis loss** (soft iron) |

Well-designed large transformers reach efficiencies above 95%.

**Large-scale transmission and distribution.** The output voltage of the generator at a power station is **stepped up** by a transformer. This reduces the current in the long transmission lines and hence the I²R loss (P = VI fixed; higher V means lower I, and loss ∝ I²). The power is carried over long distances at high voltage. At regional sub-stations the voltage is **stepped down**, and it is stepped down again at local distribution sub-stations before reaching our homes (about 240 V, nominally 220 V).

## Summary

1. **Resistor on ac.** For v = vₘ sin ωt across R, the current is i = iₘ sin ωt with iₘ = vₘ/R. Current and voltage are **in phase**.
2. **Power and rms values.** The average power in R is ½iₘ²R. Defining the rms current I = iₘ/√2 and rms voltage V = vₘ/√2 lets us write P = I²R = VI, exactly as for dc. The rms value is the dc value that gives the same average heating. Mains "220 V" is an rms value (peak ≈ 311 V).
3. **Inductor on ac.** For a pure inductor, i = iₘ sin(ωt − π/2) with iₘ = vₘ/X_L and **X_L = ωL** (inductive reactance). The current **lags** the voltage by π/2, and the average power over a cycle is **zero**.
4. **Capacitor on ac.** For a pure capacitor, i = iₘ sin(ωt + π/2) with iₘ = vₘ/X_C and **X_C = 1/(ωC)** (capacitive reactance). The current **leads** the voltage by π/2, and the average power is **zero**.
5. **Series LCR circuit.** With v = vₘ sin ωt, the current is i = iₘ sin(ωt + φ), where iₘ = vₘ/Z, **Z = √(R² + (X_C − X_L)²)** and **tan φ = (X_C − X_L)/R**. Resonance occurs at **ω₀ = 1/√(LC)**, where Z = R and the current is largest. The average power is **P = VI cos φ**, and cos φ is the **power factor**.
6. **Wattless current.** In a purely inductive or purely capacitive circuit, cos φ = 0, so no power is consumed even though current flows. Such a current is called wattless current.
7. **Phasors.** A phasor is an arrow rotating anticlockwise at angular speed ω. Its length is the amplitude of the quantity and its vertical projection is the instantaneous value. The angle between phasors shows the phase difference, and phasors let us add sinusoidal voltages of the same frequency.
8. **Transformer.** An iron core carries a primary of N_p turns and a secondary of N_s turns. For an ideal transformer, **V_s/V_p = N_s/N_p** and **I_s/I_p = N_p/N_s**. It is a step-up transformer if N_s > N_p and a step-down transformer if N_s < N_p.

### Table of physical quantities (end of chapter)

| Quantity | Symbol | Dimensions | Unit | Remarks |
|---|---|---|---|---|
| rms voltage | V | [M L² T⁻³ A⁻¹] | V | V = vₘ/√2, vₘ the amplitude |
| rms current | I | [A] | A | I = iₘ/√2, iₘ the amplitude |
| Inductive reactance | X_L | [M L² T⁻³ A⁻²] | Ω | X_L = ωL |
| Capacitive reactance | X_C | [M L² T⁻³ A⁻²] | Ω | X_C = 1/(ωC) |
| Impedance | Z | [M L² T⁻³ A⁻²] | Ω | Value depends on which elements are in the circuit |
| Resonant frequency | ω₀ or ν₀ | [T⁻¹] | Hz | ω₀ = 1/√(LC) for a series LCR circuit |
| Quality factor | Q | Dimensionless | — | Q = ω₀L/R = 1/(ω₀CR) for series LCR |
| Power factor | cos φ | Dimensionless | — | φ is the phase difference between applied voltage and current |

(The quality factor Q is listed in the table only. The sharpness-of-resonance discussion that used it was removed from the rationalised book, so you only need to know its definition. A higher Q means a sharper resonance peak.)

### Points to ponder

1. When an ac voltage or current is quoted (for example "220 V mains"), it almost always means the **rms value**. The peak is √2 times larger (about 311 V for 220 V).
2. The **power rating** of an ac appliance, such as a 100 W bulb, is its **average** power.
3. The power used up in an ac circuit is never negative.
4. The ampere is defined using the force between two current-carrying wires. For ac this force averages to zero over a cycle, so for ac the ampere is defined through **heating**: an rms current of 1 A produces the same average heat as a steady 1 A dc current.
5. Voltages across different elements in series are generally **not in phase**, so they cannot be added arithmetically. In an RC circuit, for example, V = √(V_R² + V_C²), not V_R + V_C (see Example 7.6).
6. Phasors are only a convenient way to represent and add sinusoidal quantities. Voltage and current are scalars, not true vectors.
7. In an ac circuit, energy is dissipated only in the **resistance**. Pure inductors and capacitors take energy and give it back, so they dissipate none.
8. Resonance needs **both L and C**. It occurs when X_L = X_C, which gives ω₀ = 1/√(LC). An RL or RC circuit cannot resonate.
9. The **power factor** cos φ tells you how close the circuit comes to taking the maximum power VI that its voltage and current could give.
10. A **generator** and a **motor** are basically the same kind of machine working in opposite directions. A generator turns mechanical energy into electrical energy, and a motor turns electrical energy into mechanical energy.
11. A **step-up transformer** increases voltage but reduces current by the same factor. Power, and therefore energy, is not increased, so energy conservation is not violated.

## Key formulas

| Quantity | Formula |
|---|---|
| Applied voltage | v = vₘ sin ωt, ω = 2πν |
| rms current and voltage | I = iₘ/√2 = 0.707 iₘ; V = vₘ/√2 = 0.707 vₘ |
| Resistor | iₘ = vₘ/R; in phase; P = I²R = V²/R = VI |
| Inductive reactance | X_L = ωL = 2πνL; current lags by π/2 |
| Capacitive reactance | X_C = 1/(ωC) = 1/(2πνC); current leads by π/2 |
| Instantaneous power in L / C | p_L = −(iₘvₘ/2) sin 2ωt; p_C = (iₘvₘ/2) sin 2ωt; average 0 |
| Series LCR current | i = iₘ sin(ωt + φ), iₘ = vₘ/Z |
| Impedance | Z = √(R² + (X_C − X_L)²) |
| Phase angle | tan φ = (X_C − X_L)/R |
| Resonance | ω₀ = 1/√(LC); ν₀ = 1/(2π√(LC)); Z = R; iₘ = vₘ/R |
| Average power | P = VI cos φ = I²Z cos φ = I²R |
| Power factor | cos φ = R/Z |
| Active and wattless current | I cos φ (in phase with V); I sin φ (90° to V) |
| Ideal transformer | V_s/V_p = N_s/N_p = I_p/I_s; V_pI_p = V_sI_s |
| Quality factor | Q = ω₀L/R = 1/(ω₀CR) |

## Common mistakes

- **Mixing peak and rms values.** "220 V" is the rms value. Use V = vₘ/√2 before using P = VI or P = V²/R. Meters read rms values.
- **Adding voltages arithmetically in series ac circuits.** V ≠ V_R + V_L + V_C. Use V = √(V_R² + (V_L − V_C)²).
- **Getting lead/lag backwards.** In an inductor the current lags (think "ELI": E before I in L). In a capacitor the current leads ("ICE": I before E in C).
- **Forgetting that reactance depends on frequency.** X_L grows with ν, and X_C falls with ν. For dc (ν = 0), X_L = 0 and X_C = ∞.
- **Using ν instead of ω.** X_L = ωL = 2πνL, not νL. Put L in henry and C in farad (μF = 10⁻⁶ F, mH = 10⁻³ H).
- **Thinking an inductor or capacitor "uses up" power.** Ideal L and C consume zero average power. Only R dissipates power.
- **Using P = VI for any ac circuit.** In general P = VI cos φ. P = VI holds only when φ = 0 (pure R, or at resonance).
- **Saying a transformer increases power.** A step-up transformer raises voltage but lowers current, and output power ≤ input power.
- **Thinking a transformer works on dc.** A steady current gives a constant flux, so no emf is induced in the secondary. A transformer needs ac.
- **Expecting resonance in an RL or RC circuit.** Resonance needs both L and C.

## NCERT exercise solutions

**7.1** A 100 Ω resistor is connected to a 220 V, 50 Hz ac supply. (a) What is the rms value of the current? (b) What is the net power consumed over a full cycle?

(a) I = V/R = 220/100 = **2.20 A**.
(b) P = VI = 220 × 2.2 = **484 W** (or I²R = 2.2² × 100 = 484 W).

**7.2** (a) The peak voltage of an ac supply is 300 V. What is its rms voltage? (b) The rms current in an ac circuit is 10 A. What is the peak current?

(a) V = vₘ/√2 = 300/1.414 ≈ **212.1 V**.
(b) iₘ = √2 I = 1.414 × 10 ≈ **14.1 A**.

**7.3** A 44 mH inductor is connected to a 220 V, 50 Hz ac supply. Find the rms current.

X_L = 2πνL = 2 × 3.14 × 50 × 44 × 10⁻³ ≈ 13.82 Ω.
I = V/X_L = 220/13.82 ≈ **15.9 A**.

**7.4** A 60 μF capacitor is connected to a 110 V, 60 Hz ac supply. Find the rms current.

X_C = 1/(2πνC) = 1/(2 × 3.14 × 60 × 60 × 10⁻⁶) ≈ 44.2 Ω.
I = V/X_C = 110/44.2 ≈ **2.49 A**.

**7.5** In Exercises 7.3 and 7.4, what is the net power absorbed by each circuit over a complete cycle? Explain.

In both circuits the net power absorbed over a full cycle is **zero**.
- *Inductor (7.3):* the current lags the voltage by π/2, so φ = π/2 and P = VI cos(π/2) = 0. In one quarter-cycle the inductor stores energy in its magnetic field, and in the next it returns that energy to the source.
- *Capacitor (7.4):* the current leads by π/2, so again cos φ = 0 and P = 0. Energy stored in the electric field while charging is returned while discharging.
The currents of 15.9 A and 2.49 A are therefore **wattless currents**.

**7.6** A charged 30 μF capacitor is connected to a 27 mH inductor. What is the angular frequency of free oscillations of the circuit?

The natural (free-oscillation) angular frequency is ω₀ = 1/√(LC):
LC = 27 × 10⁻³ × 30 × 10⁻⁶ = 8.1 × 10⁻⁷ s².
√(LC) = 9.0 × 10⁻⁴ s.
ω₀ = 1/(9.0 × 10⁻⁴) ≈ **1.1 × 10³ rad/s** (1111 rad/s).

**7.7** A series LCR circuit with R = 20 Ω, L = 1.5 H and C = 35 μF is connected to a variable-frequency 200 V ac supply. When the supply frequency equals the natural frequency of the circuit, what is the average power transferred to the circuit in one complete cycle?

When the supply frequency equals the natural frequency, the circuit is at resonance: X_L = X_C, so Z = R = 20 Ω and cos φ = 1.
I = V/Z = 200/20 = 10 A.
P = I²R = 10² × 20 = **2000 W** (= VI cos φ = 200 × 10 × 1).
(L and C only fix the resonant frequency, ω₀ = 1/√(1.5 × 35 × 10⁻⁶) ≈ 138 rad/s. They do not affect the power at resonance.)

**7.8** A series LCR circuit is connected to a 230 V variable-frequency supply, with L = 5.0 H, C = 80 μF and R = 40 Ω (Fig. 7.17). (a) Find the source frequency that drives the circuit at resonance. (b) Find the impedance of the circuit and the amplitude of the current at resonance. (c) Find the rms potential drops across the three elements, and show that the potential drop across the LC combination is zero at the resonating frequency.

(a) ω₀ = 1/√(LC) = 1/√(5.0 × 80 × 10⁻⁶) = 1/√(4 × 10⁻⁴) = 1/(2 × 10⁻²) = **50 rad/s**.
ν₀ = ω₀/2π = 50/(2 × 3.14) ≈ **7.96 Hz**.

(b) At resonance Z = R = **40 Ω**.
rms current I = V/Z = 230/40 = 5.75 A.
Current amplitude iₘ = √2 I = 1.414 × 5.75 ≈ **8.13 A**.

(c) rms voltage drops:
- V_R = IR = 5.75 × 40 = **230 V**.
- V_L = I X_L = I ω₀L = 5.75 × 50 × 5.0 = **1437.5 V**.
- V_C = I X_C = I/(ω₀C) = 5.75/(50 × 80 × 10⁻⁶) = 5.75 × 250 = **1437.5 V**.
The voltages across L and C are equal in size but opposite in phase (V_L leads I by π/2, and V_C lags I by π/2), so the drop across the LC combination is
V_LC = I(X_L − X_C) = 5.75 × (250 − 250) = **0**.
The whole source voltage of 230 V appears across R. The very large voltages across L and C (each more than 6 times the supply) cancel each other at every instant.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** An ideal inductor carries a large alternating current, yet the ac source supplies it no net energy. Show this mathematically and explain it physically.

::: solve
Step: With v = vₘ sin ωt, the current is i = iₘ sin(ωt − π/2) = −iₘ cos ωt, which lags the voltage by a quarter cycle.
Step: Instantaneous power p = vi = −vₘiₘ sin ωt cos ωt = −(vₘiₘ/2) sin 2ωt.
Step: sin 2ωt is positive for half the time and negative for the other half, so its average over a cycle is zero. Hence P = 0, which is the same as VI cos 90° = 0.
Answer: For a pure inductor, p = −(vₘiₘ/2) sin 2ωt, and this averages to zero over a complete cycle, so the net power is zero even though the rms current I = V/(ωL) may be large. Physically, while the current is building up, the source does work against the self-induced emf, and the energy is stored in the magnetic field as ½Li². While the current falls, the field collapses and the inductor returns this energy to the source. Energy only moves back and forth. The current is therefore a wattless current, and only a resistance could turn it into heat.
:::

**Q2.** A lamp rated 60 W, 120 V must be run from a 240 V, 50 Hz supply. Find the inductance of the choke (pure inductor) that should be connected in series with it. Why is a choke better than a series resistor here?

::: solve
Step: Lamp resistance R = V²/P = 120²/60 = 240 Ω; rated current I = P/V = 60/120 = 0.5 A.
Step: Required impedance Z = 240/0.5 = 480 Ω. Then X_L = √(Z² − R²) = √(480² − 240²) ≈ 415.7 Ω.
Step: L = X_L/(2πν) = 415.7/(2 × 3.14 × 50) ≈ 1.32 H.
Step: A series resistor would need 240 Ω and would waste I²R = 0.5² × 240 = 60 W as heat. An ideal choke wastes nothing.
Answer: The lamp has R = 240 Ω and needs 0.5 A. On a 240 V supply the total impedance must be 480 Ω, so the inductor must provide X_L = √(480² − 240²) ≈ 416 Ω, which gives L = 416/(2π × 50) ≈ 1.32 H. A choke is preferred because an ideal inductor consumes no average power: the current through it is wattless. A series resistor would do the same job but would turn another 60 W into heat, doubling the energy taken from the mains.
:::

### Long answer question (5 marks)

**Q3.** Using a phasor diagram, obtain the impedance of a series LCR circuit and the phase difference between the current and the source voltage. Hence derive the condition for resonance and the resonant frequency, and show that the power factor is 1 at resonance. Why is resonance used in radio receivers?

::: solve
Step: Same current i = iₘ sin(ωt + φ) through R, L, C; take the current phasor I as reference.
Step: V_R (amplitude iₘR) is along I; V_L (iₘX_L) leads I by 90°; V_C (iₘX_C) lags I by 90°.
Step: V_L and V_C are opposite, giving a net (v_Cm − v_Lm) perpendicular to V_R. Pythagoras: vₘ² = iₘ²[R² + (X_C − X_L)²], so Z = √(R² + (X_C − X_L)²).
Step: From the right triangle, tan φ = (X_C − X_L)/R. Current leads if X_C > X_L and lags if X_L > X_C.
Step: iₘ = vₘ/Z is largest when Z is smallest, i.e. X_L = X_C: ω₀L = 1/(ω₀C), so ω₀ = 1/√(LC). Then Z = R, φ = 0, and cos φ = R/Z = 1.
Answer: In a series LCR circuit driven by v = vₘ sin ωt, the same current flows through every element. Draw the current phasor as reference. The resistor's voltage phasor (length iₘR) lies along it, the inductor's (iₘX_L) points 90° ahead and the capacitor's (iₘX_C) points 90° behind. Kirchhoff's rule holds at every instant, so the source phasor is the vector sum of these three. Because the L and C phasors are opposite, they reduce to a single phasor of length iₘ|X_C − X_L| at right angles to the resistor's phasor.
Answer: The right triangle gives vₘ² = iₘ²[R² + (X_C − X_L)²]. So iₘ = vₘ/Z with impedance Z = √(R² + (X_C − X_L)²), and the phase angle is given by tan φ = (X_C − X_L)/R. If X_C > X_L the circuit is capacitive and the current leads the voltage. If X_L > X_C it is inductive and the current lags. Dividing the voltage triangle by iₘ gives the impedance triangle with sides R, X_C − X_L and Z, which shows that cos φ = R/Z.
Answer: As ω changes, X_L = ωL rises and X_C = 1/(ωC) falls, so at one frequency they are equal. There Z has its minimum value R, the current amplitude reaches its maximum vₘ/R, and this is resonance: ω₀L = 1/(ω₀C), or ω₀ = 1/√(LC). Since φ = 0, the power factor cos φ = R/Z = 1 and the power VI = I²R is the largest possible. A radio's tuning circuit uses this. By changing C, we set ω₀ equal to one station's frequency. That station then produces a large current, while stations at other frequencies produce only very small currents.
:::

## Practice questions

1. (1 mark) An alternating current has an rms value of 5 A. What is its peak value?
2. (1 mark) Why does a capacitor allow ac to flow but block steady dc?
3. (2 marks) A 0.2 H pure inductor is connected to a 220 V, 50 Hz supply. Find its reactance and the rms current.
4. (2 marks) At what frequency will a 0.1 H inductor and a 10 μF capacitor have equal reactances? What is this frequency called when they are connected in series with a resistor?
5. (2 marks) The voltage across a 100 Ω resistor is v = 311 sin(314t) volt. Find the frequency, the rms voltage and the average power.
6. (3 marks) A series circuit has R = 30 Ω, X_L = 80 Ω and X_C = 40 Ω, and it is connected to a 250 V (rms) ac source. Find the impedance, the current, the phase angle (say whether the current leads or lags), the power factor and the average power.
7. (3 marks) An inductive load draws 10 A from a 220 V, 50 Hz supply at a power factor of 0.8 (lagging). (a) Find the active and wattless components of the current. (b) What capacitance connected in parallel with the load would make the power factor 1?
8. (3 marks) A step-down transformer converts 2200 V to 220 V. Its primary has 3000 turns. (a) How many turns does the secondary have? (b) If it delivers 4.4 kW to a load, find the secondary current and the primary current, assuming it is ideal. (c) What would the primary current be if the efficiency were 90%?
9. (5 marks) Derive the expression for the average power in a series LCR circuit, P = VI cos φ. Discuss the power for (i) a purely resistive circuit, (ii) a purely inductive or capacitive circuit, and (iii) an LCR circuit at resonance. What is meant by wattless current?
10. (Case-based, 4 marks) *Tuning a radio.* A radio receiver's tuning circuit is a series LCR circuit with a fixed inductor of 2.0 μH and a variable capacitor. The listener turns the knob to change C until the wanted station sounds loud and clear. (a) What value of C tunes the set to a station broadcasting at 1.0 MHz? (b) To receive a station at a higher frequency, should C be increased or decreased? (c) Why does the wanted station become loud while the others stay faint? (d) If the resistance of the circuit were larger, how would the selection of stations be affected?

### Answers

1. iₘ = √2 I = 1.414 × 5 ≈ **7.07 A**.
2. X_C = 1/(2πνC). For dc, ν = 0, so X_C is infinite: once the capacitor is charged, no current flows. For ac, the capacitor charges and discharges every half cycle, and X_C is finite, so current flows.
3. X_L = 2πνL = 2 × 3.14 × 50 × 0.2 ≈ **62.8 Ω**. I = V/X_L = 220/62.8 ≈ **3.50 A**.
4. Equal reactances mean 2πνL = 1/(2πνC), so ν = 1/(2π√(LC)) = 1/(2π√(0.1 × 10 × 10⁻⁶)) = 1/(2π × 10⁻³) ≈ **159 Hz**. This is the **resonant frequency** of the series LCR circuit.
5. ω = 314 rad/s, so ν = 314/(2π) = **50 Hz**. V = 311/√2 ≈ **220 V**. P = V²/R = 220²/100 ≈ **484 W**.
6. Z = √(30² + (40 − 80)²) = √(900 + 1600) = **50 Ω**. I = 250/50 = **5 A**. tan φ = (X_C − X_L)/R = −40/30, so |φ| ≈ **53.1°** and the current **lags** (inductive). Power factor = R/Z = 30/50 = **0.6**. P = I²R = 25 × 30 = **750 W** (check: VI cos φ = 250 × 5 × 0.6 = 750 W).
7. (a) Active component I cos φ = 10 × 0.8 = **8 A**. Since sin φ = 0.6, the wattless component is I sin φ = 10 × 0.6 = **6 A**. (b) The capacitor must draw I_C = 6 A, leading V by 90°, to cancel the wattless part. I_C = V ωC gives C = 6/(220 × 2π × 50) ≈ 8.68 × 10⁻⁵ F ≈ **86.8 μF**.
8. (a) N_s = N_p × V_s/V_p = 3000 × 220/2200 = **300 turns**. (b) I_s = P/V_s = 4400/220 = **20 A**. I_p = P/V_p = 4400/2200 = **2 A** (check: I_p = I_s × N_s/N_p = 20 × 0.1 = 2 A). (c) Input power = 4400/0.9 ≈ 4889 W, so I_p = 4889/2200 ≈ **2.22 A**.
9. Take v = vₘ sin ωt and i = iₘ sin(ωt + φ). Then p = vi = vₘiₘ sin ωt sin(ωt + φ) = (vₘiₘ/2)[cos φ − cos(2ωt + φ)]. The second term averages to zero over a cycle, so P = (vₘiₘ/2) cos φ = (vₘ/√2)(iₘ/√2) cos φ = **VI cos φ**. (i) Pure R: φ = 0, so P = VI = I²R, the maximum. (ii) Pure L or pure C: φ = ±π/2, so P = 0. (iii) At resonance X_L = X_C and φ = 0, so P = VI = I²R, the maximum for that circuit. **Wattless current** is a current that flows in a circuit without any average power being consumed. It flows when the current is 90° out of phase with the voltage, like the component I sin φ.
10. (a) C = 1/(4π²ν²L) = 1/(4 × 9.87 × (10⁶)² × 2.0 × 10⁻⁶) ≈ 1.27 × 10⁻⁸ F ≈ **12.7 nF**. (b) Since ν₀ = 1/(2π√(LC)), a higher frequency needs a **smaller** C, so C must be **decreased**. (c) At resonance Z = R is smallest for the wanted station's frequency, so its current is largest. For other frequencies, X_L − X_C is large, so their currents are tiny. (d) With larger R, the resonance peak would be lower and broader (as in the R = 200 Ω curve of Fig. 7.14). The wanted station would be weaker and nearby stations would be harder to reject, so selection would be poorer.
