---
title: Financial Mathematics
chapter: 10
summary: Recap of interest, effective rate, present value and annuities, then perpetuity and perpetuity due, sinking funds, valuation of bonds (annual and semi-annual coupons, premium, discount, par), EMI by flat rate and reducing balance methods with amortisation schedules, rate of return, nominal rate of return, CAGR versus average annual growth rate, and the straight-line (linear) method of depreciation. CBSE Applied Mathematics Class 12, Unit VII, every syllabus topic, with worked examples and exercises solved.
---
## Chapter coverage

Every topic of the CBSE 2026-27 syllabus for this unit (Applied Mathematics, code 241), in syllabus order:

- ✅ 10.1 Recap of Class XI tools · simple and compound interest · nominal and effective rate · present value · ordinary annuity and annuity due (amount and present value)
- ✅ 10.2 Perpetuity · meaning · present value P = R/i (with reason) · perpetuity due P = R + R/i · finding R and i · growing perpetuity (extra) (CBSE syllabus 7.1)
- ✅ 10.3 Sinking funds · meaning · periodic payment R = A·i/[(1+i)ⁿ − 1] · accumulation schedule · sinking fund versus savings account · advantages · replacing machinery, redeeming debentures (CBSE syllabus 7.1)
- ✅ 10.4 Valuation of bonds · bond, face value, coupon rate, coupon payment, maturity, redemption value, present value, yield · V = C·[1 − (1+i)⁻ⁿ]/i + F(1+i)⁻ⁿ · semi-annual coupons · bonds at premium, discount and par (CBSE syllabus 7.2)
- ✅ 10.5 Calculation of EMI · flat rate method · reducing balance method with derivation · comparison · amortisation schedule · outstanding balance · home loan, car loan, phone (CBSE syllabus 7.3)
- ✅ 10.6 Calculation of returns · rate of return · nominal rate of return (and real return) · compound annual growth rate · CAGR versus average annual growth rate (CBSE syllabus 7.4)
- ✅ 10.7 Linear method of depreciation · cost, residual (scrap) value, useful life · D = (Cost − Scrap)/Useful life · rate of depreciation · book value schedule · advantages and disadvantages (CBSE syllabus 7.5)
- ✅ Worked exercises with full solutions

> **CBSE 2026-27:** Unit VII Financial Mathematics carries 15 marks in the Class XII Applied Mathematics paper (code 241). The syllabus asks you to explain perpetuity and sinking fund and differentiate a sinking fund from a savings account; value a bond by the present value approach; calculate EMI by the flat rate and reducing balance methods; calculate rate of return, nominal rate of return and CAGR (and distinguish CAGR from average annual growth rate); and calculate depreciation by the linear (straight-line) method only. A calculator or log table value is used for powers such as (1.0075)²⁴⁰. Growing perpetuity is not named in the syllabus and is shown here only as an extra.

**How the numbers in this chapter are written.** Powers such as (1.01)⁶⁰ are found with a calculator (or a log table). We state them to 6 significant figures and round final rupee amounts to the nearest paisa. Throughout, **i** is the interest rate **per payment period** written as a decimal (12% p.a. compounded monthly gives i = 0.12/12 = 0.01) and **n** is the **number of payment periods**.

## 10.1 Recap: the Class XI tools you need

Every topic of this chapter (sinking fund, bond price, EMI) is an annuity problem in disguise. So first we revise the tools.

### 10.1.1 Simple and compound interest

- **Simple interest (SI):** interest is calculated on the original principal only. SI = P × r × t, amount A = P(1 + rt), where r is the annual rate (decimal) and t is time in years.
- **Compound interest (CI):** interest earned is added to the principal at the end of every conversion period and itself earns interest. If the annual rate r is compounded m times a year for t years, the rate per period is i = r/m and the number of periods is n = mt:

  A = P(1 + i)ⁿ, CI = A − P.

**Example 1.** Find (a) the simple interest on ₹20,000 at 8% p.a. for 3 years; (b) the amount of ₹50,000 at 10% p.a. compounded half-yearly for 2 years.

*Solution.* (a) SI = 20,000 × 0.08 × 3 = ₹4,800; amount = ₹24,800.

(b) i = 0.10/2 = 0.05, n = 2 × 2 = 4. Using a calculator, (1.05)⁴ = 1.215506.
A = 50,000 × 1.215506 = ₹60,775.31; CI = ₹10,775.31.

### 10.1.2 Nominal rate and effective rate

A rate such as "12% p.a. compounded monthly" is called the **nominal rate**. Because interest is added every month, the money actually grows by more than 12% in a year. The **effective rate (r_eff)** is the rate which, compounded once a year, gives the same amount:

r_eff = (1 + r/m)ᵐ − 1.

**Example 2.** Find the effective rate equivalent to (a) 12% p.a. compounded monthly; (b) 8% p.a. compounded quarterly.

*Solution.* (a) r_eff = (1.01)¹² − 1 = 1.126825 − 1 = 0.126825, i.e. **12.68%**.
(b) r_eff = (1.02)⁴ − 1 = 1.082432 − 1 = 0.082432, i.e. **8.24%**.

The effective rate is always at least the nominal rate, and equal only when interest is compounded once a year.

### 10.1.3 Present value

The **present value (PV)** of an amount A due after n periods is the sum which, invested today at rate i per period, grows to A:

PV = A/(1 + i)ⁿ = A(1 + i)⁻ⁿ.

The idea "a rupee today is worth more than a rupee tomorrow" (the **time value of money**) is the basis of every topic in this chapter.

**Example 3.** Find the present value of ₹1,00,000 due in 5 years at 8% p.a. compounded annually.

*Solution.* (1.08)⁵ = 1.469328. PV = 1,00,000/1.469328 = **₹68,058.32**.

### 10.1.4 Annuities

An **annuity** is a sequence of equal payments made at equal intervals of time (monthly rent, insurance premium, EMI, pension).

- **Ordinary annuity (annuity immediate):** each payment is made at the **end** of each period.
- **Annuity due:** each payment is made at the **beginning** of each period.
- **Payment interval / period:** the time between two payments. **Term:** the time from the start of the first period to the end of the last.

![Time lines of an ordinary annuity (payments at the end of periods 1 to n), an annuity due (payments at the start, times 0 to n−1) and a perpetuity (payments at the end of every period, never stopping)](diagrams/c12-applied-mathematics/ch10-annuity-timeline.svg)

For an ordinary annuity of R per period, rate i per period, n periods:

| Quantity | Ordinary annuity | Annuity due |
|---|---|---|
| Amount (future value) at the end of the term | A = R[(1+i)ⁿ − 1]/i | A = R[(1+i)ⁿ − 1]/i × (1+i) |
| Present value at the start | P = R[1 − (1+i)⁻ⁿ]/i | P = R[1 − (1+i)⁻ⁿ]/i × (1+i) |

*Why?* The amount of an ordinary annuity is a G.P.: the last payment earns no interest, the one before earns one period's interest, …, the first earns n − 1 periods: A = R + R(1+i) + … + R(1+i)ⁿ⁻¹ = R[(1+i)ⁿ − 1]/i. In an annuity due every payment is one period earlier, so every value is multiplied by (1+i).

**Example 4.** ₹5,000 is deposited at the end of every year for 10 years at 6% p.a. compounded annually. Find (a) the amount after 10 years; (b) the present value. (c) What are they if the deposits are made at the beginning of each year?

*Solution.* i = 0.06, n = 10. Using a calculator, (1.06)¹⁰ = 1.790848 and (1.06)⁻¹⁰ = 0.558395.

(a) A = 5,000 × (1.790848 − 1)/0.06 = 5,000 × 13.180795 = **₹65,903.97**.
(b) P = 5,000 × (1 − 0.558395)/0.06 = 5,000 × 7.360087 = **₹36,800.44**.
(c) Annuity due: A = 65,903.97 × 1.06 = **₹69,858.21**; P = 36,800.44 × 1.06 = **₹39,008.46**.

## 10.2 Perpetuity

### 10.2.1 Meaning

A **perpetuity** is an annuity whose payments continue **for ever** (the number of payments is unlimited). Examples:

- a scholarship or prize funded by an endowment, paid every year without end;
- the rent from a piece of land leased for ever;
- dividends on preference shares that are never redeemed;
- pension of a trust fund that only pays out the interest.

Since the payments never stop, a perpetuity has **no amount (future value)**; only its **present value** is meaningful. The present value is the single sum which, invested today, can pay R every period for ever without ever being used up.

### 10.2.2 Present value of a perpetuity (payments at the end of each period)

**P = R/i**, where R = payment per period and i = rate of interest per period.

*Reason 1 (limit of an annuity).* For n payments, P = R[1 − (1+i)⁻ⁿ]/i. As n → ∞, (1+i)⁻ⁿ = 1/(1+i)ⁿ → 0, because (1+i)ⁿ grows without bound. Hence P = R/i.

*Reason 2 (interest only).* If P is invested at rate i, it earns P·i at the end of each period. If we withdraw exactly this interest, the principal P stays intact and pays P·i again next period, for ever. So R = P·i, i.e. P = R/i.

### 10.2.3 Perpetuity due (payments at the beginning of each period)

The first payment R is made **now** (time 0); after that there remains an ordinary perpetuity starting from the end of the first period. Hence

**P = R + R/i** (equivalently P = R(1 + i)/i).

### 10.2.4 Growing perpetuity (extra, not named in the syllabus)

If the first payment R comes at the end of the first period and each later payment grows at a constant rate g per period (g < i), then P = R/(i − g). This is used for valuing shares whose dividends grow steadily.

### 10.2.5 Worked examples

**Example 5 (scholarship).** A school wants to give a scholarship of ₹24,000 at the end of every year for ever. How much must it invest now if money earns 8% p.a.?

*Solution.* R = 24,000, i = 0.08. P = R/i = 24,000/0.08 = **₹3,00,000**.

**Example 6 (quarterly payments).** Find the present value of a perpetuity of ₹6,000 payable at the end of every quarter, money being worth 12% p.a. compounded quarterly.

*Solution.* i = 0.12/4 = 0.03 per quarter, R = 6,000. P = 6,000/0.03 = **₹2,00,000**.

**Example 7 (perpetuity due).** A trust will give an award of ₹10,000 at the beginning of every year for ever, the first award being given today. Find the fund needed if the rate is 5% p.a.

*Solution.* P = R + R/i = 10,000 + 10,000/0.05 = 10,000 + 2,00,000 = **₹2,10,000**.

**Example 8 (finding the rate).** An endowment of ₹5,00,000 provides ₹2,500 at the end of every month for ever. Find the nominal and effective annual rates of interest.

*Solution.* From P = R/i, i = R/P = 2,500/5,00,000 = 0.005 per month.
Nominal rate = 0.005 × 12 = **6% p.a. compounded monthly**.
Effective rate = (1.005)¹² − 1 = 1.061678 − 1 = **6.17% p.a.** (approx.)

**Example 9 (finding the payment).** A retired teacher invests ₹1,20,000 in a scheme paying 9% p.a. If she withdraws only the interest at the end of every year, what can she receive for ever?

*Solution.* R = P × i = 1,20,000 × 0.09 = **₹10,800 per year**.

**Example 10 (decision).** Mr Arora is offered either ₹1,50,000 now, or ₹10,000 at the end of every year for ever. If money is worth 7% p.a., which should he accept?

*Solution.* PV of the perpetuity = 10,000/0.07 = ₹1,42,857.14. This is less than ₹1,50,000, so he should **accept the lump sum of ₹1,50,000**.

**Example 11 (growing perpetuity, extra).** A share will pay a dividend of ₹50 at the end of this year and the dividend is expected to grow at 4% a year for ever. Find its value to an investor who wants a 10% return.

*Solution.* P = R/(i − g) = 50/(0.10 − 0.04) = 50/0.06 = **₹833.33**.

## 10.3 Sinking funds

### 10.3.1 Meaning

A **sinking fund** is a fund into which a fixed sum is set aside at regular intervals, and invested at compound interest, so that a known amount is available on a future date to meet a liability or replace an asset.

Typical uses:

- **replacing machinery** or other assets at the end of their useful life;
- **redeeming debentures or bonds** (repaying borrowed money) on maturity;
- repaying a loan in one lump sum at the end of its term;
- by individuals: saving for a child's education, a house down payment or a planned purchase.

The periodic deposits form an annuity whose **amount** must equal the target A. For deposits at the end of each period,

A = R[(1+i)ⁿ − 1]/i, so the **periodic payment** is

**R = A·i / [(1+i)ⁿ − 1]**.

If the deposits are made at the beginning of each period (rare in exam questions), divide this R by (1+i).

**Finding the target A for machine replacement.** If an old machine will be sold for scrap when the new one is bought, the fund only needs to provide A = (cost of new machine) − (scrap value of old machine).

### 10.3.2 Sinking fund versus savings account

| Basis | Sinking fund | Savings account |
|---|---|---|
| Purpose | Created for a **specific** future liability or replacement (debentures, machine) | General saving; no specific target |
| Amount and timing of deposits | Fixed amount at fixed intervals, worked out in advance | Any amount, any time |
| Withdrawal | Not withdrawn until the target date / purpose | Money can be withdrawn at any time |
| Who uses it | Mainly companies and governments (also planned by individuals) | Mainly individuals and households |
| Return | Usually invested in securities or deposits giving higher return | Low interest rate |
| Accounting | Shown as a fund/reserve; keeps profit set aside for the liability | Simply a bank balance |

### 10.3.3 Advantages of a sinking fund

- The liability is met on time without a sudden burden on cash in the year of payment.
- Debenture holders and lenders feel safer, so the company can borrow more cheaply (lower risk of default).
- Assets are replaced without borrowing; production does not stop.
- Interest earned on the fund reduces the total amount the company must set aside.
- It brings financial discipline and planning.

### 10.3.4 Worked examples

**Example 12 (replacing machinery).** A machine bought for ₹6,00,000 has a useful life of 10 years, after which its scrap value will be ₹50,000. A new machine is then expected to cost ₹8,00,000. How much should the company deposit at the end of each year in a sinking fund earning 7% p.a. compounded annually?

*Solution.* Money needed: A = 8,00,000 − 50,000 = ₹7,50,000; i = 0.07, n = 10.
Using a calculator, (1.07)¹⁰ = 1.967151.
R = 7,50,000 × 0.07 / (1.967151 − 1) = 52,500/0.967151 = **₹54,283.13 per year**.

(The original cost ₹6,00,000 is not needed: the fund must buy the new machine.)

**Example 13 (redeeming debentures).** A company issues debentures of ₹20,00,000 to be redeemed after 5 years. It sets up a sinking fund with half-yearly deposits earning 8% p.a. compounded half-yearly. Find the half-yearly deposit.

*Solution.* i = 0.08/2 = 0.04, n = 5 × 2 = 10. (1.04)¹⁰ = 1.480244.
R = 20,00,000 × 0.04 / 0.480244 = 80,000/0.480244 = **₹1,66,581.89**.

**Example 14 (personal goal, monthly deposits).** Parents want ₹10,00,000 for their daughter's higher education in 15 years. What should they deposit at the end of every month if the fund earns 9% p.a. compounded monthly?

*Solution.* i = 0.09/12 = 0.0075, n = 15 × 12 = 180. (1.0075)¹⁸⁰ = 3.838043.
R = 10,00,000 × 0.0075 / 2.838043 = 7,500/2.838043 = **₹2,642.67 per month**.

**Example 15 (value of a fund).** A company puts ₹50,000 into a sinking fund at the end of every year. The fund earns 6% p.a. compounded annually. What will the fund be worth after 8 years?

*Solution.* (1.06)⁸ = 1.593848. A = 50,000 × 0.593848/0.06 = 50,000 × 9.897468 = **₹4,94,873.40**.

**Example 16 (sinking fund schedule).** Prepare a schedule for a sinking fund that must accumulate ₹1,00,000 in 4 years through equal deposits at the end of each year at 10% p.a.

*Solution.* (1.1)⁴ = 1.4641. R = 1,00,000 × 0.1/0.4641 = ₹21,547.08.

| End of year | Interest on fund (10%) | Deposit | Increase in fund | Fund at end of year |
|---|---|---|---|---|
| 1 | 0 | 21,547.08 | 21,547.08 | 21,547.08 |
| 2 | 2,154.71 | 21,547.08 | 23,701.79 | 45,248.87 |
| 3 | 4,524.89 | 21,547.08 | 26,071.97 | 71,320.84 |
| 4 | 7,132.08 | 21,547.08 | 28,679.16 | 1,00,000.00 |

The company deposits only 4 × 21,547.08 = ₹86,188.32; the remaining ₹13,811.68 comes from interest.

## 10.4 Valuation of bonds

### 10.4.1 Meaning and terms

A **bond** is a debt instrument: a written promise by a borrower (government, company, bank) to pay the holder a fixed interest at regular intervals and to repay the principal on a fixed date. Buying a bond means lending money to the issuer. Debentures, government securities and treasury bonds are examples.

| Term | Meaning |
|---|---|
| **Face value (par value), F** | The value printed on the bond; coupons are calculated on it |
| **Coupon rate** | The annual interest rate the bond promises, as a % of face value |
| **Coupon payment, C** | Interest paid per period = face value × coupon rate (divided by 2 if paid half-yearly) |
| **Maturity date / term** | The date on which the bond ends and the principal is repaid; n = number of coupon periods left |
| **Redemption value** | The amount repaid at maturity; usually equal to face value ("redeemed at par"), sometimes more ("at a premium", e.g. at 105%) |
| **Yield (yield to maturity, YTM)** | The market rate of return an investor requires on similar bonds; the rate used for discounting, i per period |
| **Present value / fair price / current price, V** | The present value, at the yield rate, of all future coupons and the redemption value |
| **Current yield** | Annual coupon ÷ current market price |
| **Zero-coupon bond** | Pays no coupons; sold at a discount and redeemed at face value |

### 10.4.2 Bond price by the present value approach

A bondholder receives (i) the coupon C at the end of each of the n periods, which is an ordinary annuity, and (ii) the redemption value F at the end of n periods. The fair price is the sum of their present values at the yield rate i:

**V = C·[1 − (1+i)⁻ⁿ]/i + F(1+i)⁻ⁿ**

where C = coupon per period, i = yield per period, n = number of periods to maturity, F = redemption value (face value if redeemed at par).

**Semi-annual coupons.** If coupons are paid twice a year: C = face value × coupon rate/2, i = annual yield/2, n = 2 × years.

### 10.4.3 Premium, discount and par

Compare the coupon rate with the yield (for a bond redeemed at par):

| Situation | Price | Bond trades at |
|---|---|---|
| Coupon rate > yield | V > F | **Premium** (investor pays more because coupons are better than the market) |
| Coupon rate = yield | V = F | **Par** |
| Coupon rate < yield | V < F | **Discount** |

*Proof of the par case.* If the coupon rate equals the yield, then C = F·i, so V = F·i[1 − (1+i)⁻ⁿ]/i + F(1+i)⁻ⁿ = F − F(1+i)⁻ⁿ + F(1+i)⁻ⁿ = F.

**Bond prices and yields move in opposite directions:** when market yields rise, the fixed coupons are worth less, so bond prices fall; when yields fall, prices rise.

### 10.4.4 Worked examples

**Example 17 (discount).** A bond of face value ₹1,000 pays an annual coupon at 8% and is redeemable at par after 5 years. Find its fair price if the yield is 10% p.a.

*Solution.* C = 8% of 1,000 = ₹80, F = 1,000, i = 0.10, n = 5. (1.1)⁻⁵ = 0.620921.
PV of coupons = 80 × (1 − 0.620921)/0.1 = 80 × 3.790787 = ₹303.26.
PV of redemption = 1,000 × 0.620921 = ₹620.92.
V = 303.26 + 620.92 = **₹924.18**. Since V < 1,000 (coupon 8% < yield 10%), the bond sells at a **discount**.

**Example 18 (premium).** Value the same bond if the yield is 6% p.a.

*Solution.* (1.06)⁻⁵ = 0.747258.
PV of coupons = 80 × (1 − 0.747258)/0.06 = 80 × 4.212364 = ₹336.99.
PV of redemption = 1,000 × 0.747258 = ₹747.26.
V = **₹1,084.25** > 1,000, so the bond sells at a **premium** (coupon 8% > yield 6%).

**Example 19 (semi-annual coupons).** A ₹5,000 bond has a coupon rate of 10% p.a. paid half-yearly and matures in 6 years at par. Find its price if the yield is 8% p.a. compounded half-yearly.

*Solution.* C = 5,000 × 0.10/2 = ₹250, i = 0.08/2 = 0.04, n = 12. (1.04)⁻¹² = 0.624597.
PV of coupons = 250 × (1 − 0.624597)/0.04 = 250 × 9.385074 = ₹2,346.27.
PV of redemption = 5,000 × 0.624597 = ₹3,122.99.
V = **₹5,469.25** (premium).

**Example 20 (redeemed above par).** A ₹1,000 bond with a 9% annual coupon is redeemable at ₹1,100 after 10 years. Find its value at a yield of 10% p.a.

*Solution.* C = ₹90 (coupon is on face value), F = 1,100 (redemption value), i = 0.10, n = 10. (1.1)⁻¹⁰ = 0.385543.
PV of coupons = 90 × (1 − 0.385543)/0.1 = 90 × 6.144567 = ₹553.01.
PV of redemption = 1,100 × 0.385543 = ₹424.10.
V = **₹977.11**.

**Example 21 (zero-coupon bond).** Find the price of a zero-coupon bond of face value ₹10,000 maturing in 5 years if the yield is 7% p.a.

*Solution.* There are no coupons, so V = F(1+i)⁻ⁿ = 10,000 × (1.07)⁻⁵ = 10,000 × 0.712986 = **₹7,129.86**.

**Example 22 (should she buy?).** A ₹1,000 bond with a 7% annual coupon, maturing at par in 4 years, is quoted at ₹950. Riya wants a yield of 8%. Should she buy it? Also find its current yield.

*Solution.* C = 70, i = 0.08, n = 4. (1.08)⁻⁴ = 0.735030.
V = 70 × (1 − 0.735030)/0.08 + 1,000 × 0.735030 = 231.85 + 735.03 = ₹966.88.
The bond is worth ₹966.88 to her but costs only ₹950, so it is **underpriced: she should buy** (her yield will be more than 8%).
Current yield = 70/950 = 0.0737 = **7.37%**.

## 10.5 Calculation of EMI

### 10.5.1 Meaning

An **Equated Monthly Instalment (EMI)** is the fixed amount a borrower pays the lender every month until a loan is fully repaid. Each EMI contains two parts: **interest** for the month and **repayment of principal**. Home loans, car loans, education loans and "buy a phone on EMI" schemes all work this way. The EMI depends on the **loan amount (P)**, the **rate of interest** and the **tenure**. There are two methods.

### 10.5.2 Flat rate method

Interest is charged on the **whole original principal for the whole tenure**, even though the principal is being repaid every month.

Total interest I = P × r × n (r = annual flat rate, n = years)

**EMI = (P + P·r·n) / (number of months) = (P + P·r·n)/(12n)**

The method is simple, but costly for the borrower, because interest is paid on money already returned.

### 10.5.3 Reducing balance method

Interest each month is charged only on the **outstanding (unpaid) balance**. The lender's loan P must equal the present value of all the EMIs (an ordinary annuity):

P = E[1 − (1+i)⁻ⁿ]/i ⟹ E = P·i/[1 − (1+i)⁻ⁿ]. Multiplying numerator and denominator by (1+i)ⁿ:

**EMI = P·i(1+i)ⁿ / [(1+i)ⁿ − 1]**

where i = annual rate/12 (monthly rate as a decimal) and n = number of months.

Useful related results:

- Total amount paid = EMI × n; total interest = EMI × n − P.
- **Outstanding balance** after k EMIs = present value of the remaining (n − k) EMIs = E[1 − (1+i)⁻⁽ⁿ⁻ᵏ⁾]/i.
- Maximum loan for an affordable EMI E: P = E[1 − (1+i)⁻ⁿ]/i.
- In month k: interest part = i × (balance at the start of the month); principal part = EMI − interest part; new balance = old balance − principal part.

### 10.5.4 Comparing the two methods

| Basis | Flat rate method | Reducing balance method |
|---|---|---|
| Interest charged on | Original principal throughout | Outstanding balance only |
| Interest each month | Same every month | Falls every month |
| Total interest | Higher | Lower |
| Calculation | Very easy (simple interest) | Needs the annuity formula |
| Effective cost | Much higher than the quoted rate (roughly 1.7 to 1.8 times for usual tenures) | Equal to the quoted rate |
| Used by | Some consumer and vehicle financiers | Banks for home, car, education loans |

### 10.5.5 Worked examples

**Example 23 (phone, flat rate).** Aman buys a phone worth ₹60,000 on a loan at 12% p.a. flat rate for 2 years. Find his EMI.

*Solution.* Interest = 60,000 × 0.12 × 2 = ₹14,400. Total payable = ₹74,400.
EMI = 74,400/24 = **₹3,100**.

**Example 24 (phone, reducing balance).** Find the EMI for the same loan at 12% p.a. on reducing balance, and compare.

*Solution.* i = 0.12/12 = 0.01, n = 24. (1.01)²⁴ = 1.269735.
EMI = 60,000 × 0.01 × 1.269735 / 0.269735 = 761.841/0.269735 = **₹2,824.41**.
Total paid = 2,824.41 × 24 = ₹67,785.84; interest = ₹7,785.84.
Under the flat rate he pays ₹14,400 interest, so the reducing balance method saves him **₹6,614.16**.

**Example 25 (home loan).** Find the EMI on a home loan of ₹30,00,000 at 9% p.a. for 20 years (reducing balance). Also find the total interest.

*Solution.* i = 0.09/12 = 0.0075, n = 240. Using a calculator, (1.0075)²⁴⁰ = 6.009152.
EMI = 30,00,000 × 0.0075 × 6.009152 / 5.009152 = 1,35,205.92/5.009152 = **₹26,991.78**.
Total paid = 26,991.78 × 240 = ₹64,78,027.20; total interest = **₹34,78,027.20**, more than the loan itself.

**Example 26 (outstanding balance).** In Example 25, how much of the loan is still due just after the 60th EMI (5 years)?

*Solution.* Remaining EMIs = 240 − 60 = 180. (1.0075)⁻¹⁸⁰ = 0.260549.
Balance = 26,991.78 × (1 − 0.260549)/0.0075 = 26,991.78 × 98.593408 = **₹26,61,211.60**.
So after paying 60 × 26,991.78 = ₹16,19,506.80, only ₹3,38,788.40 of principal has been repaid: in the early years most of each EMI is interest.

**Example 27 (car loan with amortisation schedule).** Neha takes a car loan of ₹5,00,000 at 12% p.a. for 5 years. Find the EMI and prepare the amortisation schedule for the first four months.

*Solution.* i = 0.01, n = 60. (1.01)⁶⁰ = 1.816697.
EMI = 5,00,000 × 0.01 × 1.816697/0.816697 = 9,083.48/0.816697 = **₹11,122.22**.

| Month | Opening balance | EMI | Interest (1% of balance) | Principal repaid | Closing balance |
|---|---|---|---|---|---|
| 1 | 5,00,000.00 | 11,122.22 | 5,000.00 | 6,122.22 | 4,93,877.78 |
| 2 | 4,93,877.78 | 11,122.22 | 4,938.78 | 6,183.44 | 4,87,694.34 |
| 3 | 4,87,694.34 | 11,122.22 | 4,876.94 | 6,245.28 | 4,81,449.06 |
| 4 | 4,81,449.06 | 11,122.22 | 4,814.49 | 6,307.73 | 4,75,141.33 |

Total interest over 5 years = 11,122.22 × 60 − 5,00,000 = ₹1,67,333.20.

![Stacked bars for each of the 5 years of the ₹5,00,000 car loan at 12%: the yearly EMIs total about ₹1,33,467, of which interest falls from about ₹55,800 in year 1 to about ₹8,300 in year 5 while the principal part rises](diagrams/c12-applied-mathematics/ch10-emi-interest-principal.svg)

**Example 28 (how much can I borrow?).** Karan can afford an EMI of ₹15,000 for 10 years. Banks charge 9% p.a. How large a loan can he take?

*Solution.* i = 0.0075, n = 120. (1.0075)⁻¹²⁰ = 0.407937.
P = 15,000 × (1 − 0.407937)/0.0075 = 15,000 × 78.941693 = **₹11,84,125.39**.

**Example 29 (flat versus reducing).** A dealer offers a car loan of ₹4,00,000 for 3 years at 8% flat; a bank offers 8% on reducing balance. Compare the EMIs.

*Solution.* Flat: interest = 4,00,000 × 0.08 × 3 = ₹96,000; EMI = 4,96,000/36 = ₹13,777.78.
Reducing: i = 0.08/12, n = 36, (1 + 0.08/12)³⁶ = 1.270237; EMI = 4,00,000 × (0.08/12) × 1.270237/0.270237 = **₹12,534.55**; total interest = 12,534.55 × 36 − 4,00,000 = ₹51,243.80.
The flat rate costs ₹44,756 more in interest. In fact, solving numerically, an 8% flat rate here is equivalent to about **14.55% p.a. on reducing balance**, so a "low" flat rate can be misleading.

## 10.6 Calculation of returns, nominal rate of return and CAGR

### 10.6.1 Rate of return

The **rate of return (ROR)** measures the gain or loss on an investment as a percentage of the amount invested:

**ROR = (Final value − Initial value + Income received) / Initial value × 100**

Income means dividends, interest, rent etc. received during the holding period. A negative ROR is a loss. This is the **total (holding-period) return**; it does not by itself say how many years it took.

### 10.6.2 Nominal rate of return and real rate of return

The **nominal rate of return** is the return in plain money terms, **before** adjusting for inflation (and before taxes and fees). It is the rate quoted by banks and funds. The **real rate of return** removes the effect of inflation, showing the gain in purchasing power:

- Approximate: real rate ≈ nominal rate − inflation rate.
- Exact: 1 + real rate = (1 + nominal rate)/(1 + inflation rate).

(Recall that "nominal rate" is also used in Section 10.1.2 for a quoted rate like "12% compounded monthly", as opposed to the effective rate. In both uses it means the stated rate before an adjustment.)

### 10.6.3 Compound annual growth rate (CAGR)

The **CAGR** is the constant yearly rate at which an investment (or sales, profit, population) would have had to grow, compounding each year, to go from its beginning value to its ending value in n years:

**CAGR = (Final value/Initial value)^(1/n) − 1**

It smooths out the ups and downs and gives one "average compound" rate. From the same relation, Final = Initial × (1 + CAGR)ⁿ.

### 10.6.4 CAGR versus average annual growth rate (AAGR)

The **average annual growth rate (AAGR)** is the simple arithmetic mean of the year-by-year growth rates.

| Basis | AAGR | CAGR |
|---|---|---|
| Method | Arithmetic mean of yearly growth rates | Geometric (compound) rate from first and last values |
| Compounding | Ignored | Taken into account |
| Data needed | Every year's value | Only beginning value, ending value and n |
| Effect of ups and downs | Overstates growth when returns fluctuate | Not affected; matches the actual final value |
| Relation | AAGR ≥ CAGR (equal only if every year's growth is the same) | |
| Best use | Seeing typical yearly performance | Comparing investments over a period |

### 10.6.5 Worked examples

**Example 30 (rate of return).** Sunita bought shares for ₹40,000, received dividends of ₹1,200 during the year and sold them for ₹46,000 at the end of the year. Find her rate of return.

*Solution.* ROR = (46,000 − 40,000 + 1,200)/40,000 × 100 = 7,200/40,000 × 100 = **18%**.

**Example 31 (nominal and real).** An investment gives a nominal return of 10% in a year when inflation is 6%. Find the real rate of return.

*Solution.* Approximate real rate ≈ 10% − 6% = 4%.
Exact: (1.10/1.06) − 1 = 1.037736 − 1 = **3.77%**.

**Example 32 (nominal return over several years).** ₹1,00,000 invested in a fund becomes ₹1,33,100 in 3 years. Find the total nominal rate of return and the CAGR.

*Solution.* Total ROR = (1,33,100 − 1,00,000)/1,00,000 × 100 = **33.1%**.
CAGR = (1.331)^(1/3) − 1 = 1.1 − 1 = **10% p.a.** (Note 33.1% ÷ 3 = 11.03% would be wrong: it ignores compounding.)

**Example 33 (CAGR).** An investment of ₹50,000 grew to ₹80,000 in 4 years. Find the CAGR.

*Solution.* CAGR = (80,000/50,000)^(1/4) − 1 = (1.6)^0.25 − 1. Using a calculator, (1.6)^0.25 = 1.124683. CAGR = **12.47% p.a.**

**Example 34 (AAGR versus CAGR).** A firm's sales (₹ lakh) were 100 in 2021, 130 in 2022, 117 in 2023 and 152.1 in 2024. Find the AAGR and the CAGR.

*Solution.* Yearly growth: 2022: 30/100 = 30%; 2023: −13/130 = −10%; 2024: 35.1/117 = 30%.
AAGR = (30 − 10 + 30)/3 = **16.67%**.
CAGR = (152.1/100)^(1/3) − 1 = (1.521)^(1/3) − 1 = 1.150032 − 1 = **15.00%** (n = 3 years from 2021 to 2024).
Check: 100 × (1.15)³ = 152.09 ≈ 152.1. The AAGR overstates growth because of the bad year.

**Example 35 (why AAGR can mislead).** A share price goes from ₹10,000 to ₹20,000 in year 1 and back to ₹10,000 in year 2.

*Solution.* Year 1 growth = +100%, year 2 = −50%. AAGR = (100 − 50)/2 = 25%. But the investor ends where she started: CAGR = (10,000/10,000)^(1/2) − 1 = **0%**. CAGR tells the truth.

**Example 36 (comparing investments).** Investment A: ₹50,000 became ₹62,000 in 2 years. Investment B: ₹40,000 became ₹52,000 in 3 years. Which performed better?

*Solution.* Total returns: A = 12,000/50,000 = 24%; B = 12,000/40,000 = 30%. B looks better, but it took longer.
CAGR(A) = (1.24)^(1/2) − 1 = 11.36%; CAGR(B) = (1.3)^(1/3) − 1 = 9.14%. **A performed better** per year.

**Example 37 (using CAGR to project).** A company's sales are ₹25 lakh. If they grow at a CAGR of 8%, what will they be after 5 years?

*Solution.* (1.08)⁵ = 1.469328. Sales = 25 × 1.469328 = **₹36.73 lakh**.

## 10.7 Linear method of depreciation

### 10.7.1 Meaning and terms

**Depreciation** is the gradual and permanent fall in the value of a fixed asset (machine, vehicle, furniture, computer) due to use, wear and tear, passage of time or obsolescence. Charging depreciation spreads the cost of the asset over the years it helps earn income.

In the **linear method** (also called the **straight-line method** or **fixed instalment method**), the **same amount** of depreciation is charged every year of the asset's useful life, so the book value falls along a straight line.

- **Cost (C):** purchase price **plus** all expenses to bring the asset into working condition (freight, carriage, installation, registration). Not running costs.
- **Residual value / scrap value / salvage value (S):** the estimated amount the asset will fetch when it is discarded at the end of its life.
- **Useful life (n):** the number of years the asset is expected to be used.
- **Depreciable amount:** C − S, the total depreciation over the life.
- **Book value** at the end of year t: C − t × D.

### 10.7.2 Formulas

**Annual depreciation D = (Cost − Scrap value)/Useful life = (C − S)/n**

**Rate of depreciation = (D/C) × 100** (% of original cost per year)

Book value after t years = C − tD; it reaches S at t = n.
Rearranging: S = C − nD and n = (C − S)/D.

### 10.7.3 Advantages and disadvantages

Advantages:

- Simple to understand and calculate.
- The asset can be written down to exactly its scrap value.
- Equal charge every year makes profits comparable from year to year.
- Suitable for assets that give equal service each year (leases, patents, furniture, buildings).

Disadvantages:

- Ignores that repairs rise as the asset ages, so the total charge (depreciation + repairs) is low in early years and high in later years.
- Does not consider interest on money invested in the asset.
- Not realistic for assets whose value falls fast in early years (computers, vehicles, phones).
- Estimating useful life and scrap value is difficult.

### 10.7.4 Worked examples

**Example 38 (depreciation and schedule).** A firm buys a machine for ₹2,40,000, pays ₹6,000 freight and ₹14,000 installation. Its useful life is 8 years and scrap value ₹20,000. Find the annual depreciation, the rate of depreciation and prepare a book value schedule.

*Solution.* Cost C = 2,40,000 + 6,000 + 14,000 = ₹2,60,000.
D = (2,60,000 − 20,000)/8 = 2,40,000/8 = **₹30,000 per year**.
Rate = 30,000/2,60,000 × 100 = **11.54%** of cost.

| Year | Book value at start | Depreciation | Accumulated depreciation | Book value at end |
|---|---|---|---|---|
| 1 | 2,60,000 | 30,000 | 30,000 | 2,30,000 |
| 2 | 2,30,000 | 30,000 | 60,000 | 2,00,000 |
| 3 | 2,00,000 | 30,000 | 90,000 | 1,70,000 |
| 4 | 1,70,000 | 30,000 | 1,20,000 | 1,40,000 |
| 5 | 1,40,000 | 30,000 | 1,50,000 | 1,10,000 |
| 6 | 1,10,000 | 30,000 | 1,80,000 | 80,000 |
| 7 | 80,000 | 30,000 | 2,10,000 | 50,000 |
| 8 | 50,000 | 30,000 | 2,40,000 | 20,000 |

![Book value of the ₹2,60,000 machine falling in a straight line by ₹30,000 each year, from ₹2,60,000 at year 0 to the scrap value ₹20,000 at year 8](diagrams/c12-applied-mathematics/ch10-straight-line-depreciation.svg)

**Example 39 (finding scrap value).** An asset costing ₹5,00,000 is depreciated at ₹45,000 a year by the linear method over 10 years. Find its scrap value.

*Solution.* S = C − nD = 5,00,000 − 10 × 45,000 = **₹50,000**.

**Example 40 (finding useful life).** A machine costs ₹80,000; its scrap value is ₹8,000 and it is depreciated at 15% of cost per year (straight line). Find its useful life.

*Solution.* D = 15% of 80,000 = ₹12,000. n = (C − S)/D = 72,000/12,000 = **6 years**.

**Example 41 (book value after some years).** A taxi costing ₹9,00,000 has a life of 6 years and residual value ₹1,80,000. Find its book value after 4 years.

*Solution.* D = (9,00,000 − 1,80,000)/6 = ₹1,20,000. Book value = 9,00,000 − 4 × 1,20,000 = **₹4,20,000**.

## Summary

- Money has time value: compare amounts only after bringing them to the same date. Present value PV = A(1+i)⁻ⁿ.
- Effective rate = (1 + r/m)ᵐ − 1 is the true annual rate behind a nominal rate compounded m times a year.
- Ordinary annuity: amount R[(1+i)ⁿ − 1]/i, present value R[1 − (1+i)⁻ⁿ]/i; for an annuity due multiply by (1+i).
- A perpetuity pays for ever and has only a present value: P = R/i (end payments), P = R + R/i (perpetuity due).
- A sinking fund collects fixed periodic deposits to meet a known future need: R = A·i/[(1+i)ⁿ − 1]; for machine replacement A = new cost − scrap value.
- A sinking fund has a specific purpose, fixed deposits and no withdrawal before the target; a savings account has none of these restrictions.
- Bond price = PV of coupons + PV of redemption value: V = C[1 − (1+i)⁻ⁿ]/i + F(1+i)⁻ⁿ at the yield rate. Half the coupon, half the yield, double the periods for semi-annual bonds.
- Coupon rate > yield: premium; = yield: par; < yield: discount. Prices fall when yields rise.
- Flat rate EMI = (P + P·r·n)/(12n); reducing balance EMI = P·i(1+i)ⁿ/[(1+i)ⁿ − 1]. The flat rate charges interest on money already repaid, so its true cost is much higher.
- In an amortisation schedule, interest = i × opening balance, principal = EMI − interest; interest share falls and principal share rises over time.
- Rate of return = (final − initial + income)/initial × 100; nominal returns ignore inflation; real ≈ nominal − inflation.
- CAGR = (Final/Initial)^(1/n) − 1 accounts for compounding; AAGR (arithmetic mean of yearly rates) overstates growth when returns fluctuate.
- Straight-line depreciation: D = (C − S)/n each year; book value falls linearly from cost to scrap value.

## Key formulas

| Topic | Formula | Symbols |
|---|---|---|
| Compound amount | A = P(1+i)ⁿ | i = rate per period, n = periods |
| Effective rate | r_eff = (1 + r/m)ᵐ − 1 | r nominal annual rate, m compoundings a year |
| Present value | PV = A(1+i)⁻ⁿ | |
| Amount of ordinary annuity | A = R[(1+i)ⁿ − 1]/i | R = payment per period |
| PV of ordinary annuity | P = R[1 − (1+i)⁻ⁿ]/i | |
| Annuity due | multiply the above by (1+i) | |
| PV of perpetuity | P = R/i | payments at end of each period |
| PV of perpetuity due | P = R + R/i | first payment now |
| Growing perpetuity (extra) | P = R/(i − g) | g growth rate, g < i |
| Sinking fund payment | R = A·i/[(1+i)ⁿ − 1] | A = target amount |
| Bond value | V = C[1 − (1+i)⁻ⁿ]/i + F(1+i)⁻ⁿ | C coupon per period, F redemption value, i yield per period |
| Current yield | Annual coupon ÷ market price | |
| Flat rate EMI | (P + P·r·n)/(12n) | r annual flat rate, n years |
| Reducing balance EMI | P·i(1+i)ⁿ/[(1+i)ⁿ − 1] | i monthly rate, n months |
| Outstanding balance after k EMIs | E[1 − (1+i)⁻⁽ⁿ⁻ᵏ⁾]/i | |
| Rate of return | (Final − Initial + Income)/Initial × 100 | |
| Real rate of return | (1 + nominal)/(1 + inflation) − 1 ≈ nominal − inflation | |
| CAGR | (Final/Initial)^(1/n) − 1 | n years |
| Straight-line depreciation | D = (C − S)/n | C cost, S scrap, n life |
| Rate of depreciation | D/C × 100 | |
| Book value after t years | C − tD | |

## Common mistakes

- Using the annual rate and number of years when payments are monthly or half-yearly. Always convert: i = rate per period, n = number of periods.
- Writing the perpetuity due as R/i: the first payment is made now, so add R.
- Trying to find the "amount" of a perpetuity: it has none; only its present value exists.
- In machine-replacement sinking funds, forgetting to subtract the scrap value of the old machine, or using the old machine's cost instead of the new one.
- In bond valuation, calculating the coupon on the redemption value or the market price. The coupon is always on the **face value**; the redemption value is used only for the final repayment.
- For semi-annual bonds, halving the yield but forgetting to halve the coupon (or to double n).
- Mixing up premium and discount: coupon rate higher than yield means the price is **above** face value.
- Using the annual rate in the EMI formula. In P·i(1+i)ⁿ/[(1+i)ⁿ − 1], i is the **monthly** rate and n the number of **months**.
- In the flat rate method, dividing by the number of years instead of the number of months.
- In the amortisation schedule, charging interest on the original loan every month instead of on the opening balance.
- Finding CAGR by dividing total growth by the number of years. That is simple averaging; CAGR needs the n-th root.
- Counting n wrongly for CAGR: from 2021 to 2024 is 3 years, not 4.
- Leaving out freight and installation from the cost of an asset, or adding repairs and running costs to it.

## Exercise solutions

**1.** Find the effective rate of interest equivalent to 10% p.a. compounded quarterly.

*Solution.* r_eff = (1 + 0.10/4)⁴ − 1 = (1.025)⁴ − 1 = 1.103813 − 1 = 0.103813 = **10.38%**.

**2.** Find the present value of a perpetuity of ₹4,500 payable at the end of every half-year, money being worth 9% p.a. compounded semi-annually.

*Solution.* i = 0.09/2 = 0.045. P = 4,500/0.045 = **₹1,00,000**.

**3.** A trust wishes to award a prize of ₹50,000 every year for ever, the first prize being given today. How much must be invested at 8% p.a.?

*Solution.* Perpetuity due: P = R + R/i = 50,000 + 50,000/0.08 = 50,000 + 6,25,000 = **₹6,75,000**.

**4.** An endowment of ₹2,40,000 pays ₹1,500 at the end of every month for ever. Find the rate of interest.

*Solution.* i = R/P = 1,500/2,40,000 = 0.00625 per month. Annual nominal rate = 0.00625 × 12 = **7.5% p.a. compounded monthly**.

**5.** How much can be paid at the end of every quarter for ever from a fund of ₹3,00,000 invested at 10% p.a. compounded quarterly?

*Solution.* i = 0.10/4 = 0.025. R = P × i = 3,00,000 × 0.025 = **₹7,500 per quarter**.

**6.** A company will need a new machine in 8 years, costing ₹12,00,000. The old machine will then fetch ₹1,00,000 as scrap. Find the annual sinking fund deposit (end of year) if the fund earns 6% p.a. compounded annually.

*Solution.* A = 12,00,000 − 1,00,000 = ₹11,00,000; i = 0.06, n = 8; (1.06)⁸ = 1.593848.
R = 11,00,000 × 0.06/0.593848 = 66,000/0.593848 = **₹1,11,139.54**.

**7.** A company must redeem debentures of ₹50,00,000 after 6 years. Find the quarterly deposit into a sinking fund earning 8% p.a. compounded quarterly.

*Solution.* i = 0.02, n = 24; (1.02)²⁴ = 1.608437.
R = 50,00,000 × 0.02/0.608437 = 1,00,000/0.608437 = **₹1,64,355.49**.

**8.** A firm deposits ₹1,20,000 at the end of every half-year in a sinking fund earning 7% p.a. compounded half-yearly. What will the fund amount to after 5 years?

*Solution.* i = 0.035, n = 10; (1.035)¹⁰ = 1.410599.
A = 1,20,000 × 0.410599/0.035 = 1,20,000 × 11.731393 = **₹14,07,767.18**.

**9.** Distinguish between a sinking fund and a savings account (any three points).

*Solution.* (i) **Purpose:** a sinking fund is created to meet a specific future liability, such as redeeming debentures or replacing a machine; a savings account has no fixed purpose. (ii) **Deposits:** a sinking fund needs a fixed sum at fixed intervals, calculated as R = A·i/[(1+i)ⁿ − 1]; in a savings account any amount may be deposited at any time. (iii) **Withdrawal:** money in a sinking fund is not withdrawn before the target date; a savings account allows withdrawal at any time. (iv) A sinking fund is mainly used by companies and usually earns more; a savings account is used by individuals and earns low interest.

**10.** A bond of face value ₹1,000 carries an annual coupon of 6% and matures at par in 8 years. Find its price if the yield to maturity is 8%. Is it at a premium or discount?

*Solution.* C = 60, i = 0.08, n = 8; (1.08)⁻⁸ = 0.540269.
PV of coupons = 60 × (1 − 0.540269)/0.08 = 60 × 5.746639 = ₹344.80.
PV of face value = 1,000 × 0.540269 = ₹540.27.
V = **₹885.07**: a **discount**, since the coupon (6%) is below the yield (8%).

**11.** A ₹10,000 bond pays a 9% coupon half-yearly and matures at par in 5 years. Find its value if the market yield is 10% p.a. compounded half-yearly.

*Solution.* C = 10,000 × 0.09/2 = ₹450; i = 0.05; n = 10; (1.05)⁻¹⁰ = 0.613913.
PV of coupons = 450 × (1 − 0.613913)/0.05 = 450 × 7.721735 = ₹3,474.78.
PV of face value = 10,000 × 0.613913 = ₹6,139.13.
V = **₹9,613.91**.

**12.** A ₹500 bond with a 10% annual coupon is redeemable at 105% after 4 years. It is quoted at ₹480. Should an investor who requires 12% buy it?

*Solution.* C = 10% of 500 = ₹50; F = 105% of 500 = ₹525; i = 0.12; n = 4; (1.12)⁻⁴ = 0.635518.
PV of coupons = 50 × (1 − 0.635518)/0.12 = 50 × 3.037349 = ₹151.87.
PV of redemption = 525 × 0.635518 = ₹333.65.
V = ₹485.51. Since the bond's value (₹485.51) is more than its price (₹480), **the investor should buy it**.

**13.** Without calculation, state whether a bond with coupon rate 7% will sell at a premium, par or discount when the market yield is (a) 9%; (b) 7%; (c) 5%. Give a reason.

*Solution.* (a) Discount, (b) par, (c) premium. The price is the present value of the fixed coupons and redemption value. When the yield is higher than the coupon rate, buyers can earn more elsewhere, so they pay less than face value; when the yield equals the coupon rate, V = F (proved in 10.4.3); when the yield is lower, the bond's coupons are attractive and it sells above face value.

**14.** Rohit buys a scooter by taking a loan of ₹1,20,000 at 9% p.a. flat rate for 3 years. Find the EMI.

*Solution.* Interest = 1,20,000 × 0.09 × 3 = ₹32,400. EMI = (1,20,000 + 32,400)/36 = 1,52,400/36 = **₹4,233.33**.

**15.** Find the EMI for the loan in Question 14 if interest is 9% p.a. on reducing balance. How much interest does Rohit save?

*Solution.* i = 0.0075, n = 36; (1.0075)³⁶ = 1.308645.
EMI = 1,20,000 × 0.0075 × 1.308645/0.308645 = 1,177.78/0.308645 = **₹3,815.97**.
Total interest = 3,815.97 × 36 − 1,20,000 = ₹17,374.92. Saving = 32,400 − 17,374.92 = **₹15,025.08**.

**16.** A family takes a home loan of ₹40,00,000 at 8.4% p.a. for 20 years. Find the EMI and the total interest paid.

*Solution.* i = 0.084/12 = 0.007, n = 240. Using a calculator, (1.007)²⁴⁰ = 5.334245.
EMI = 40,00,000 × 0.007 × 5.334245/4.334245 = 1,49,358.86/4.334245 = **₹34,460.18**.
Total interest = 34,460.18 × 240 − 40,00,000 = **₹42,70,443.20**.

**17.** A loan of ₹2,00,000 at 12% p.a. is to be repaid in 2 years by EMIs. Find the EMI and prepare the amortisation schedule for the first three months.

*Solution.* i = 0.01, n = 24; (1.01)²⁴ = 1.269735.
EMI = 2,00,000 × 0.01 × 1.269735/0.269735 = **₹9,414.69**.

| Month | Opening balance | Interest | Principal | Closing balance |
|---|---|---|---|---|
| 1 | 2,00,000.00 | 2,000.00 | 7,414.69 | 1,92,585.31 |
| 2 | 1,92,585.31 | 1,925.85 | 7,488.84 | 1,85,096.47 |
| 3 | 1,85,096.47 | 1,850.96 | 7,563.73 | 1,77,532.74 |

**18.** A salaried person can pay at most ₹20,000 a month for 15 years. What is the maximum home loan she can take at 9.6% p.a.?

*Solution.* i = 0.096/12 = 0.008, n = 180; (1.008)⁻¹⁸⁰ = 0.238289.
P = 20,000 × (1 − 0.238289)/0.008 = 20,000 × 95.213861 = **₹19,04,277.19**.

**19.** An investor bought 200 shares at ₹250 each, received a dividend of ₹6 per share and sold them after one year at ₹280 each. Find the nominal rate of return. If inflation was 5%, find the real rate of return.

*Solution.* Initial = 200 × 250 = ₹50,000; final = 200 × 280 = ₹56,000; dividend = 200 × 6 = ₹1,200.
Nominal ROR = (56,000 − 50,000 + 1,200)/50,000 × 100 = **14.4%**.
Real rate = 1.144/1.05 − 1 = 0.089524 ≈ **8.95%** (approximately 14.4% − 5% = 9.4%).

**20.** A company's sales rose from ₹80 lakh in 2020 to ₹125 lakh in 2025. Find the CAGR.

*Solution.* n = 5. CAGR = (125/80)^(1/5) − 1 = (1.5625)^0.2 − 1 = 1.093362 − 1 = **9.34%**.

**21.** The value of a portfolio at the start of each year was ₹2,00,000 (year 0), ₹2,60,000 (year 1), ₹2,34,000 (year 2), ₹2,92,500 (year 3). Find the AAGR and the CAGR and comment.

*Solution.* Growth: year 1 = 60,000/2,00,000 = 30%; year 2 = −26,000/2,60,000 = −10%; year 3 = 58,500/2,34,000 = 25%.
AAGR = (30 − 10 + 25)/3 = **15%**.
CAGR = (2,92,500/2,00,000)^(1/3) − 1 = (1.4625)^(1/3) − 1 = 1.135094 − 1 = **13.51%**.
The AAGR overstates growth; the CAGR is the rate that actually turns ₹2,00,000 into ₹2,92,500 in 3 years.

**22.** A machine is bought for ₹3,60,000; ₹15,000 is spent on installation and ₹5,000 on transport. Its scrap value after 10 years is estimated at ₹30,000. Using the straight-line method, find (a) the annual depreciation, (b) the rate of depreciation, (c) the book value after 6 years.

*Solution.* Cost = 3,60,000 + 15,000 + 5,000 = ₹3,80,000.
(a) D = (3,80,000 − 30,000)/10 = **₹35,000**.
(b) Rate = 35,000/3,80,000 × 100 = **9.21%**.
(c) Book value = 3,80,000 − 6 × 35,000 = **₹1,70,000**.

**23.** (a) An asset costs ₹6,00,000, has scrap value ₹60,000 and is depreciated at ₹54,000 per year by the linear method. Find its useful life. (b) Another asset costs ₹4,50,000, has a life of 8 years and annual depreciation ₹50,000. Find its scrap value.

*Solution.* (a) n = (6,00,000 − 60,000)/54,000 = 5,40,000/54,000 = **10 years**.
(b) S = 4,50,000 − 8 × 50,000 = **₹50,000**.

**24.** A shop buys a computer system for ₹75,000. Its life is 5 years and resale value ₹15,000. Prepare a depreciation schedule by the linear method.

*Solution.* D = (75,000 − 15,000)/5 = ₹12,000 per year (rate = 16% of cost).

| Year | Depreciation | Accumulated depreciation | Book value at end |
|---|---|---|---|
| 1 | 12,000 | 12,000 | 63,000 |
| 2 | 12,000 | 24,000 | 51,000 |
| 3 | 12,000 | 36,000 | 39,000 |
| 4 | 12,000 | 48,000 | 27,000 |
| 5 | 12,000 | 60,000 | 15,000 |

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Ravi wants a loan of ₹36,000 for one year to buy a phone. Dealer A charges 12% p.a. flat; Bank B charges 12% p.a. on reducing balance. Find both EMIs and explain which is cheaper and why. [(1.01)¹² = 1.126825]

::: solve
Step: Flat rate: interest = 36,000 × 0.12 × 1 = ₹4,320; EMI = (36,000 + 4,320)/12 = ₹3,360.
Step: Reducing balance: i = 0.01, n = 12; EMI = 36,000 × 0.01 × 1.126825/0.126825 = ₹3,198.56.
Step: Total interest under B = 3,198.56 × 12 − 36,000 = ₹2,382.72, against ₹4,320 under A.
Step: Reason: the flat rate charges interest on the full ₹36,000 all year, though the balance falls every month.
Answer: Under the flat rate, interest = 36,000 × 0.12 × 1 = ₹4,320 and EMI = 40,320/12 = ₹3,360. Under the reducing balance method, i = 0.01 and n = 12, so EMI = 36,000 × 0.01 × (1.01)¹²/[(1.01)¹² − 1] = ₹3,198.56, and the total interest is ₹2,382.72. Bank B is cheaper by ₹1,937.28 (₹161.44 a month). The flat rate is costlier because interest is charged on the original principal for the whole year, even on the part already repaid, whereas the reducing balance method charges interest only on the amount still outstanding.
:::

**Q2.** The NAV of a mutual fund was ₹100, ₹150, ₹120 and ₹144 at the start of four consecutive years. An advertisement claims "average annual growth of 16.67%". Check the claim and find the CAGR. Which figure should an investor trust?

::: solve
Step: Yearly growth rates: 50/100 = 50%, −30/150 = −20%, 24/120 = 20%.
Step: AAGR = (50 − 20 + 20)/3 = 16.67%, so the arithmetic claim is correct.
Step: CAGR = (144/100)^(1/3) − 1 = 1.129243 − 1 = 12.92% over n = 3 years.
Step: Check: 100 × (1.1667)³ ≈ 158.8, not 144, while 100 × (1.1292)³ ≈ 144.
Answer: The yearly growth rates are 50%, −20% and 20%, so the average annual growth rate is (50 − 20 + 20)/3 = 16.67%, and the advertisement is arithmetically correct. However, CAGR = (144/100)^(1/3) − 1 = 12.92% per year. Growing at 16.67% a year would have taken ₹100 to about ₹158.8, not ₹144, because the simple average ignores compounding and the effect of the fall. The investor should trust the CAGR of 12.92%, as it is the constant compound rate that actually turns ₹100 into ₹144 in three years.
:::

### Long answer question (5 marks)

**Q3.** A company issues bonds of face value ₹1,000 with a coupon rate of 10% p.a. paid half-yearly, redeemable at par after 3 years. (a) Find the fair price of the bond when the market yield is 8% p.a. compounded half-yearly. (b) Find the price if the yield rises to 12% p.a. compounded half-yearly. (c) Interpret the results in terms of premium, discount and the relation between price and yield. [(1.04)⁻⁶ = 0.790315, (1.06)⁻⁶ = 0.704961]

::: solve
Step: Half-yearly data: coupon C = 1,000 × 0.10/2 = ₹50, n = 3 × 2 = 6, F = ₹1,000.
Step: Use V = C[1 − (1+i)⁻ⁿ]/i + F(1+i)⁻ⁿ, with i = 0.04 in (a) and i = 0.06 in (b).
Step: (a) V = 50 × (1 − 0.790315)/0.04 + 1,000 × 0.790315 = 262.11 + 790.31 = ₹1,052.42.
Step: (b) V = 50 × (1 − 0.704961)/0.06 + 1,000 × 0.704961 = 245.87 + 704.96 = ₹950.83.
Step: Coupon 10% > 8% gives a premium; coupon 10% < 12% gives a discount; price falls as yield rises.
Answer: The fair price of a bond is the present value, at the market yield, of all the coupons it will pay and of its redemption value. Since coupons are half-yearly, each coupon is C = 1,000 × 10%/2 = ₹50, the number of periods is n = 6 and F = ₹1,000. So V = 50[1 − (1+i)⁻⁶]/i + 1,000(1+i)⁻⁶.
Answer: (a) At 8% p.a. compounded half-yearly, i = 0.04. The PV of the coupons is 50 × (1 − 0.790315)/0.04 = 50 × 5.242137 = ₹262.11, and the PV of the redemption value is 1,000 × 0.790315 = ₹790.31. Hence V = ₹1,052.42. (b) At 12% p.a. compounded half-yearly, i = 0.06. The PV of the coupons is 50 × (1 − 0.704961)/0.06 = 50 × 4.917324 = ₹245.87, the PV of the redemption value is ₹704.96, and V = ₹950.83.
Answer: In (a) the coupon rate (10%) is higher than the market yield (8%), so the bond's fixed coupons are attractive and it sells at a premium of ₹52.42 over face value. In (b) the coupon rate is below the yield (12%), so buyers will pay only ₹950.83, a discount of ₹49.17. Had the yield been exactly 10%, the price would equal the face value (par). The results show that bond prices and market yields move in opposite directions: a rise in yield from 8% to 12% cut the price from ₹1,052.42 to ₹950.83, because the same fixed payments are discounted at a higher rate.
:::

## Practice questions

1. (1 mark) Find the present value of a perpetuity of ₹1,800 per year at 6% p.a.
2. (1 mark) A bond has a coupon rate of 8% and the market yield is 10%. Will it sell at a premium or a discount?
3. (1 mark) A machine costs ₹50,000, has scrap value ₹5,000 and a life of 9 years. Find the annual depreciation by the straight-line method.
4. (2 marks) An investor put ₹80,000 in an asset worth ₹92,000 after one year, and received income of ₹2,000 during the year. Find the nominal rate of return. If inflation was 6%, find the real rate of return.
5. (3 marks) How much must be set aside at the end of every year to accumulate ₹6,00,000 in 5 years at 10% p.a. compounded annually? [(1.1)⁵ = 1.61051]
6. (3 marks) Find the EMI for a car loan of ₹10,00,000 at 9% p.a. for 5 years on reducing balance. Also find the total interest. [(1.0075)⁶⁰ = 1.565681]
7. (3 marks) An investment of ₹2,50,000 grew to ₹4,00,000 in 6 years. Find the CAGR. [(1.6)^(1/6) = 1.081484]
8. (3 marks) A charitable trust wants to pay ₹12,000 at the beginning of every quarter for ever. Find the amount needed if money earns 8% p.a. compounded quarterly.
9. (5 marks) A bond of face value ₹2,000 with an annual coupon rate of 7% is redeemable at ₹2,100 after 6 years. Find its value if the yield is 9% p.a. Should an investor buy it at ₹1,900? [(1.09)⁻⁶ = 0.596267]
10. (Case-based, 3 sub-parts) A courier firm buys a delivery van for ₹7,50,000 and pays ₹30,000 for registration and delivery. The van will be used for 6 years and then sold for ₹1,20,000. A new van is then expected to cost ₹10,00,000. (a) Find the annual depreciation by the linear method and the rate of depreciation. (b) Find the book value of the van after 4 years. (c) How much should the firm put into a sinking fund at the end of each year, at 8% p.a. compounded annually, to buy the new van (using the sale proceeds of the old one)? [(1.08)⁶ = 1.586874]

### Answers

1. P = R/i = 1,800/0.06 = **₹30,000**.
2. **Discount**, because the coupon rate (8%) is lower than the yield (10%), so the price is below face value.
3. D = (50,000 − 5,000)/9 = **₹5,000 per year**.
4. Nominal ROR = (92,000 − 80,000 + 2,000)/80,000 × 100 = 14,000/80,000 × 100 = **17.5%**. Real rate = 1.175/1.06 − 1 = 0.108491 ≈ **10.85%** (approximately 17.5 − 6 = 11.5%).
5. R = A·i/[(1+i)ⁿ − 1] = 6,00,000 × 0.1/0.61051 = 60,000/0.61051 = **₹98,278.49**.
6. i = 0.0075, n = 60. EMI = 10,00,000 × 0.0075 × 1.565681/0.565681 = 11,742.61/0.565681 = **₹20,758.36**. Total interest = 20,758.36 × 60 − 10,00,000 = **₹2,45,501.60**.
7. CAGR = (4,00,000/2,50,000)^(1/6) − 1 = (1.6)^(1/6) − 1 = 1.081484 − 1 = **8.15% p.a.**
8. Perpetuity due with i = 0.08/4 = 0.02: P = R + R/i = 12,000 + 12,000/0.02 = 12,000 + 6,00,000 = **₹6,12,000**.
9. C = 7% of 2,000 = ₹140, F = ₹2,100, i = 0.09, n = 6. PV of coupons = 140 × (1 − 0.596267)/0.09 = 140 × 4.485919 = ₹628.03. PV of redemption = 2,100 × 0.596267 = ₹1,252.16. V = **₹1,880.19**. Since the price ₹1,900 is more than the value ₹1,880.19, the bond is overpriced for a 9% yield: the investor **should not buy** it at ₹1,900.
10. (a) Cost = 7,50,000 + 30,000 = ₹7,80,000. D = (7,80,000 − 1,20,000)/6 = **₹1,10,000 per year**; rate = 1,10,000/7,80,000 × 100 = **14.10%** of cost.
   (b) Book value after 4 years = 7,80,000 − 4 × 1,10,000 = **₹3,40,000**.
   (c) Money needed = 10,00,000 − 1,20,000 = ₹8,80,000. R = 8,80,000 × 0.08/(1.586874 − 1) = 70,400/0.586874 = **₹1,19,957.54 per year**.
