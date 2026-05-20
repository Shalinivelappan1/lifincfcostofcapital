import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from scipy.optimize import brentq
import random

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Cost of Capital & WACC Lab",
    page_icon="💰",
    layout="wide"
)

# =========================================================
# HELPERS
# =========================================================

def pct(x, d=4):
    return f"{round(x, d)}%"

def currency(x):
    return f"₹{x:,.2f}"

# =========================================================
# TITLE
# =========================================================

st.title("💰 Experiential Learning Lab: Cost of Capital & WACC")

st.markdown("""
Welcome to the **Cost of Capital & WACC Learning Platform**.

This app covers:

- Introduction to Cost of Capital
- Cost of Debt (Kd) — before and after tax
- Cost of Preference Shares (Kp)
- Cost of Equity (Ke):
  - CAPM Approach
  - Gordon Growth Model (Dividend Growth)
  - Bond Yield Plus Risk Premium
- Weighted Average Cost of Capital (WACC)
- Book Value vs Market Value Weights
- Marginal vs Historical WACC
- WACC and Capital Structure Decisions
- MM Theorem (with and without taxes)
- Optimal Capital Structure
- WACC in Investment Decisions (Hurdle Rate)
- Adjusted Present Value (APV)
- Sensitivity Analysis of WACC

through:

✅ Interactive calculators  
✅ Real Indian corporate examples  
✅ Step-by-step solvers  
✅ Quiz engine with hints  
✅ Common mistakes  
✅ Formula cheat sheet  
✅ Case-based learning (Reliance Industries)
""")

# =========================================================
# SIDEBAR
# =========================================================

menu = st.sidebar.radio(
    "Choose Module",
    [
        "Introduction",
        # ── COMPONENT COSTS ──────────────────────────────
        "Cost of Debt (Kd)",
        "Cost of Preference Shares (Kp)",
        "Cost of Equity — CAPM",
        "Cost of Equity — Gordon Growth Model",
        "Cost of Equity — Bond Yield + Risk Premium",
        # ── WACC ─────────────────────────────────────────
        "WACC: Weighted Average Cost of Capital",
        "Book Value vs Market Value Weights",
        "Marginal vs Historical WACC",
        # ── CAPITAL STRUCTURE ────────────────────────────
        "Capital Structure & WACC",
        "MM Theorem (No Taxes)",
        "MM Theorem (With Taxes)",
        "Optimal Capital Structure",
        "Financial Leverage & EPS",
        # ── APPLICATIONS ─────────────────────────────────
        "WACC as Hurdle Rate",
        "Adjusted Present Value (APV)",
        "Sensitivity Analysis of WACC",
        # ── TOOLS ────────────────────────────────────────
        "Decision Tool",
        "Step-by-Step Solver",
        "AI Hint System",
        "Quiz Engine",
        "Excel Formula Trainer",
        "Formula Cheat Sheet",
        "Common Student Mistakes",
        "Advanced Quiz Bank",
        "Progress Tracker",
        "Case-Based Learning",
    ]
)

# =========================================================
# INTRODUCTION
# =========================================================

if menu == "Introduction":

    st.header("📘 Introduction to Cost of Capital")

    st.markdown("""
## What is Cost of Capital?

The **cost of capital** is the minimum rate of return a firm must earn on its investments
to satisfy all its investors — debt holders, preference shareholders, and equity shareholders.

It represents the **opportunity cost** of using funds — what investors could earn
in alternative investments of similar risk.

---

## Why Does It Matter?

| Decision | Role of Cost of Capital |
|---|---|
| Capital Budgeting | Used as discount rate / hurdle rate in NPV |
| Capital Structure | Helps find the mix that minimises WACC |
| Firm Valuation | DCF valuation uses WACC to discount free cash flows |
| Performance Evaluation | EVA = NOPAT − (WACC × Capital Employed) |
| Dividend Policy | Affects retained earnings vs external finance cost |

---

## Components of Cost of Capital
""")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("""
**Cost of Debt (Kd)**
- Interest paid on borrowings
- Tax-deductible → after-tax cost
- Kd (after-tax) = Kd × (1 − t)
- Cheapest source (due to tax shield)
        """)

    with col2:
        st.warning("""
**Cost of Preference (Kp)**
- Fixed dividend on preference shares
- NOT tax-deductible
- Kp = Dividend / Net Proceeds
- Between debt and equity in cost
        """)

    with col3:
        st.success("""
**Cost of Equity (Ke)**
- Return required by equity shareholders
- Highest cost (highest risk)
- CAPM, Gordon Model, or Bond + RP
- Includes implicit opportunity cost
        """)

    st.markdown("""
---

## The WACC Formula

$$WACC = K_d(1-t)\\frac{D}{V} + K_p\\frac{P}{V} + K_e\\frac{E}{V}$$

Where **V = D + P + E** (total firm value)

---

## Indian Market Context

| Parameter | Typical Value |
|---|---|
| Corporate Tax Rate | 25.17% (new regime) or 34.94% |
| 10-yr G-Sec (Rf) | 6.5 – 7.5% |
| Bank Lending Rate (PLR) | 9 – 14% |
| Equity Risk Premium (ERP) | 5 – 7% |
| Nifty 50 Historical Return | 12 – 14% CAGR |
""")

# =========================================================
# COST OF DEBT
# =========================================================

elif menu == "Cost of Debt (Kd)":

    st.header("🏦 Cost of Debt (Kd)")

    st.markdown("""
## Why is Debt the Cheapest Source?

1. Debt holders have **priority** over equity in claims → lower risk → lower required return
2. Interest is **tax-deductible** → government subsidises debt financing
3. **After-tax cost of debt** = Pre-tax cost × (1 − Tax rate)

$$K_d \\text{ (after-tax)} = K_d \\text{ (pre-tax)} \\times (1 - t)$$
""")

    method = st.radio("Choose Method",
                      ["Simple Interest Rate Method",
                       "YTM Method (Bond Pricing)",
                       "Approximation Method"])

    if method == "Simple Interest Rate Method":

        st.markdown("""
Use when the coupon rate is the stated interest rate and bond is issued at par.
""")
        col1, col2 = st.columns(2)
        with col1:
            kd_pre = st.number_input("Pre-tax Cost of Debt (%)", value=10.0)
        with col2:
            tax_rate = st.number_input("Corporate Tax Rate (%)", value=30.0)

        kd_post = kd_pre * (1 - tax_rate / 100)

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Pre-tax Cost of Debt", pct(kd_pre))
        with col2:
            st.metric("After-tax Cost of Debt", pct(kd_post))

        st.success(f"Kd (after-tax) = {kd_pre}% × (1 − {tax_rate}%) = **{pct(kd_post)}**")

        st.info(f"""
**Tax Shield:** On ₹100 of interest paid, the government effectively bears
₹{round(kd_pre*tax_rate/100, 2)} (= {kd_pre}% × {tax_rate}%).
The firm's effective borrowing cost is only ₹{round(kd_post, 2)} per ₹100.
""")

    elif method == "YTM Method (Bond Pricing)":

        st.markdown("""
Use when bond is issued at a discount or premium.
YTM = exact cost of debt (solve by trial and error or Excel RATE function).
""")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            face = st.number_input("Face Value (₹)", value=1000.0)
        with col2:
            coupon_rate = st.number_input("Coupon Rate (%)", value=10.0)
        with col3:
            price = st.number_input("Net Issue Price / Market Price (₹)", value=950.0)
        with col4:
            n = int(st.number_input("Years to Maturity", value=5, min_value=1, step=1))

        tax_ytm = st.number_input("Tax Rate (%)", value=30.0, key="ytm_tax")

        coupon = face * coupon_rate / 100

        # Exact YTM
        try:
            ytm = brentq(
                lambda r: sum([coupon/(1+r)**t for t in range(1, n+1)]) + face/(1+r)**n - price,
                0.001, 0.999
            ) * 100
        except:
            ytm = coupon_rate

        kd_ytm = ytm * (1 - tax_ytm / 100)

        # Approximation
        approx_ytm = (coupon + (face - price) / n) / ((face + price) / 2) * 100
        approx_kd = approx_ytm * (1 - tax_ytm / 100)

        col1, col2 = st.columns(2)
        with col1:
            st.metric("YTM (Pre-tax Kd)", pct(ytm))
            st.metric("After-tax Kd (YTM)", pct(kd_ytm))
        with col2:
            st.metric("Approx YTM", pct(approx_ytm))
            st.metric("After-tax Kd (Approx)", pct(approx_kd))

        st.subheader("📘 Excel Formula")
        st.code(f"=RATE({n}, -{coupon}, {price}, -{face}) * (1 - {tax_ytm/100})", language="excel")

    elif method == "Approximation Method":

        st.markdown("""
$$K_d \\text{ (pre-tax)} \\approx \\frac{I + (RV - NP)/n}{(RV + NP)/2} \\times 100$$

Where **I** = Annual interest, **RV** = Redemption value, **NP** = Net proceeds, **n** = years
""")

        col1, col2, col3, col4, col5 = st.columns(5)
        with col1:
            annual_int = st.number_input("Annual Interest I (₹)", value=100.0)
        with col2:
            rv = st.number_input("Redemption Value RV (₹)", value=1000.0)
        with col3:
            np_val = st.number_input("Net Proceeds NP (₹)", value=960.0)
        with col4:
            n_a = st.number_input("Years n", value=5)
        with col5:
            t_a = st.number_input("Tax Rate (%)", value=30.0, key="approx_tax")

        kd_approx_pre = (annual_int + (rv - np_val) / n_a) / ((rv + np_val) / 2) * 100
        kd_approx_post = kd_approx_pre * (1 - t_a / 100)

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Pre-tax Kd (Approx)", pct(kd_approx_pre))
        with col2:
            st.metric("After-tax Kd", pct(kd_approx_post))

        st.latex(f"K_d = \\frac{{{annual_int} + ({rv}-{np_val})/{n_a}}}{{({rv}+{np_val})/2}} \\times 100 = {round(kd_approx_pre,4)}\\%")

    st.subheader("🔑 Key Points about Cost of Debt")
    pts = [
        "Always use AFTER-TAX cost of debt in WACC",
        "Higher tax rate → lower after-tax Kd (bigger tax shield)",
        "If bond issued at discount: Kd > coupon rate",
        "If bond issued at premium: Kd < coupon rate",
        "Floating rate debt: use current market rate, not historical",
    ]
    for p in pts:
        st.markdown(f"- {p}")

# =========================================================
# COST OF PREFERENCE SHARES
# =========================================================

elif menu == "Cost of Preference Shares (Kp)":

    st.header("📊 Cost of Preference Shares (Kp)")

    st.markdown("""
## Key Characteristics

- **Fixed dividend** — known in advance
- **NOT tax-deductible** — unlike interest on debt
- Hence Kp > Kd (after-tax) for same stated rate
- Two types: **Redeemable** and **Irredeemable**

## Formula
""")

    pref_type = st.radio("Type of Preference Share",
                         ["Irredeemable (Perpetual)", "Redeemable"])

    if pref_type == "Irredeemable (Perpetual)":

        st.markdown("""
$$K_p = \\frac{D_p}{P_0} \\times 100 = \\frac{D_p}{NP} \\times 100$$

Where **Dp** = Preference dividend, **NP** = Net proceeds after flotation costs
""")

        col1, col2 = st.columns(2)
        with col1:
            div_p = st.number_input("Annual Preference Dividend (₹)", value=12.0)
        with col2:
            np_p = st.number_input("Net Issue Price / Market Price (₹)", value=100.0)

        kp = div_p / np_p * 100
        st.success(f"Kp = {div_p} / {np_p} × 100 = **{pct(kp)}**")

    else:

        st.markdown("""
$$K_p \\approx \\frac{D_p + (RV - NP)/n}{(RV + NP)/2} \\times 100$$
""")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            div_pr = st.number_input("Annual Preference Dividend (₹)", value=12.0, key="kp_div")
        with col2:
            rv_p = st.number_input("Redemption Value (₹)", value=100.0, key="kp_rv")
        with col3:
            np_pr = st.number_input("Net Proceeds (₹)", value=95.0, key="kp_np")
        with col4:
            n_p = st.number_input("Years to Redemption", value=5.0, key="kp_n")

        kp_red = (div_pr + (rv_p - np_pr) / n_p) / ((rv_p + np_pr) / 2) * 100
        st.success(f"Kp = {pct(kp_red)}")

    st.subheader("⚠️ Why No Tax Adjustment for Preference?")
    st.info("""
Preference dividends are paid from **after-tax profits** (unlike debt interest which is paid before tax).
Therefore, there is NO tax shield on preference dividends.
Kp is used directly in WACC without any tax adjustment.
""")

    st.subheader("📊 Comparison: Kd vs Kp")
    comp = pd.DataFrame({
        "Feature": ["Tax Treatment", "Claim Priority", "Required Return", "WACC Treatment"],
        "Cost of Debt (Kd)": [
            "Interest is tax-deductible → use after-tax",
            "Highest priority (paid first)",
            "Lowest (most secure)",
            "Kd × (1−t)"
        ],
        "Cost of Preference (Kp)": [
            "Dividend NOT tax-deductible → use as-is",
            "After debt, before equity",
            "Middle (fixed but junior to debt)",
            "Kp (no adjustment)"
        ]
    })
    st.table(comp)

# =========================================================
# COST OF EQUITY — CAPM
# =========================================================

elif menu == "Cost of Equity — CAPM":

    st.header("📈 Cost of Equity — CAPM Approach")

    st.markdown("""
## CAPM Formula

$$K_e = R_f + \\beta_i \\times (R_m - R_f) = R_f + \\beta_i \\times ERP$$

This is the most theoretically sound approach for estimating cost of equity.

## Inputs Required
| Input | Source in India |
|---|---|
| Rf (Risk-free rate) | 10-yr Government Security yield |
| β (Beta) | NSE/BSE regression vs Nifty 50 |
| Rm (Market return) | Nifty 50 historical average CAGR |
| ERP = Rm − Rf | Damodaran estimates for India: ~5–7% |
""")

    col1, col2, col3 = st.columns(3)
    with col1:
        rf = st.number_input("Risk-Free Rate Rf (%)", value=7.0)
    with col2:
        beta = st.number_input("Beta (β)", value=1.1, min_value=0.0, max_value=5.0, step=0.05)
    with col3:
        erp = st.number_input("Equity Risk Premium ERP = Rm−Rf (%)", value=6.0)

    ke_capm = rf + beta * erp

    st.success(f"**Ke (CAPM) = {rf} + {beta} × {erp} = {pct(ke_capm)}**")
    st.latex(f"K_e = {rf}\\% + {beta} \\times {erp}\\% = {round(ke_capm,4)}\\%")

    # Sensitivity to beta
    st.subheader("📊 Sensitivity: Ke vs Beta")

    beta_range = np.arange(0, 2.5, 0.1)
    ke_range = rf + beta_range * erp

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=beta_range, y=ke_range, mode='lines',
                             name='Security Market Line', line=dict(color='#174EA6', width=2)))
    fig.add_trace(go.Scatter(x=[beta], y=[ke_capm], mode='markers',
                             name=f'Your Stock (β={beta})',
                             marker=dict(size=12, color='red')))
    fig.add_trace(go.Scatter(x=[0, 1.0], y=[rf, rf+erp],
                             mode='markers+text',
                             text=["Rf", "Market"],
                             textposition='top center',
                             marker=dict(size=10, color='green')))
    fig.update_layout(title="Security Market Line (SML) — Ke vs Beta",
                      xaxis_title="Beta (β)", yaxis_title="Cost of Equity Ke (%)")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("⚠️ Limitations of CAPM Approach")
    lims = [
        "Requires reliable beta estimate (historical may not reflect future)",
        "ERP estimates vary — Damodaran vs historical differ significantly",
        "Assumes CAPM holds — empirically questioned for small-cap stocks",
        "Single-factor model — ignores size, value, momentum effects",
    ]
    for l in lims:
        st.markdown(f"- {l}")

# =========================================================
# COST OF EQUITY — GORDON GROWTH MODEL
# =========================================================

elif menu == "Cost of Equity — Gordon Growth Model":

    st.header("📊 Cost of Equity — Gordon Growth Model")

    st.markdown("""
## Formula (Rearranging Gordon's Model)

$$K_e = \\frac{D_1}{P_0} + g = \\frac{D_0(1+g)}{P_0} + g$$

Where:
- **D₁** = Expected dividend next year = D₀ × (1+g)
- **P₀** = Current market price of equity share
- **g** = Constant growth rate in dividends

Also called the **Dividend Discount Model (DDM)** or **Dividend Growth Approach**
""")

    col1, col2, col3 = st.columns(3)
    with col1:
        d0 = st.number_input("Last Dividend D₀ (₹)", value=5.0)
        g = st.number_input("Expected Growth Rate g (%)", value=8.0)
    with col2:
        p0 = st.number_input("Current Market Price P₀ (₹)", value=120.0)
    with col3:
        flotation = st.number_input("Flotation Cost (%)", value=5.0,
                                     help="Issue costs as % of issue price. Use 0 for existing equity.")

    d1 = d0 * (1 + g / 100)
    net_price = p0 * (1 - flotation / 100)

    ke_gordon = (d1 / net_price + g / 100) * 100

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("D₁ (Next Dividend)", f"₹{round(d1,4)}")
    with col2:
        st.metric("Net Issue Price", f"₹{round(net_price,2)}")
    with col3:
        st.metric("Ke (Gordon Growth)", pct(ke_gordon))

    st.success(f"**Ke = D₁/P₀ + g = {round(d1,4)}/{round(net_price,2)} + {g}% = {pct(ke_gordon)}**")

    # Decomposition
    div_yield = d1 / net_price * 100
    st.markdown(f"""
**Ke Decomposition:**
- Dividend Yield Component = D₁/P₀ = **{pct(div_yield)}**
- Capital Gain Component = g = **{pct(g)}**
- Total Ke = **{pct(ke_gordon)}**
""")

    st.subheader("📊 Sensitivity: Ke vs Growth Rate")

    g_range = np.arange(0, min(ke_gordon - 1, 20), 0.5)
    ke_g_range = [(d1 / net_price + gg / 100) * 100 for gg in g_range]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=g_range, y=ke_g_range, mode='lines',
                             name='Ke', line=dict(color='#174EA6', width=2)))
    fig.add_vline(x=g, line_dash="dash", line_color="green",
                  annotation_text=f"Current g={g}%")
    fig.update_layout(title="Ke vs Growth Rate g",
                      xaxis_title="Growth Rate g (%)", yaxis_title="Cost of Equity Ke (%)")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("⚠️ Limitations")
    lims = [
        "Only applicable to dividend-paying firms",
        "Assumes constant dividend growth forever (unrealistic)",
        "Very sensitive to growth rate assumption",
        "Does not account for non-dividend income (buybacks)",
        "g must be < Ke for formula to be valid",
    ]
    for l in lims:
        st.markdown(f"- {l}")

# =========================================================
# COST OF EQUITY — BOND YIELD + RISK PREMIUM
# =========================================================

elif menu == "Cost of Equity — Bond Yield + Risk Premium":

    st.header("📐 Cost of Equity — Bond Yield + Risk Premium Approach")

    st.markdown("""
## Formula

$$K_e = K_d \\text{ (pre-tax)} + \\text{Risk Premium}$$

This is a simple, intuitive approach:
- Start with the firm's own **pre-tax cost of debt** (YTM on its bonds)
- Add a **risk premium** to compensate equity holders for additional risk
- Risk premium over debt = typically **3–5%** for Indian companies

## Rationale

Equity is riskier than debt → equity holders demand extra return above what debt holders get.
""")

    col1, col2 = st.columns(2)
    with col1:
        kd_pretax = st.number_input("Pre-tax Cost of Debt (YTM) (%)", value=10.0)
    with col2:
        rp = st.number_input("Risk Premium over Debt (%)", value=4.0,
                              help="Typically 3-5% for Indian companies")

    ke_bond = kd_pretax + rp

    st.success(f"**Ke = {kd_pretax}% + {rp}% = {pct(ke_bond)}**")

    st.subheader("Comparison of All Three Ke Methods")

    # Allow quick comparison
    ke_capm_c = st.number_input("Ke from CAPM (%)", value=13.5)
    ke_gordon_c = st.number_input("Ke from Gordon Growth (%)", value=12.8)

    comp_df = pd.DataFrame({
        "Method": ["CAPM", "Gordon Growth Model", "Bond Yield + Risk Premium"],
        "Ke Estimate (%)": [ke_capm_c, ke_gordon_c, ke_bond],
        "Data Required": [
            "Beta, Rf, ERP",
            "Dividend, Price, Growth rate",
            "Bond YTM, Risk premium estimate"
        ],
        "Best When": [
            "Market data available, listed firm",
            "Stable dividend-paying firm",
            "No dividend history, unlisted firm"
        ]
    })

    st.table(comp_df)

    avg_ke = np.mean([ke_capm_c, ke_gordon_c, ke_bond])
    st.info(f"**Average Ke across three methods = {pct(avg_ke)}** — using average reduces estimation error")

# =========================================================
# WACC
# =========================================================

elif menu == "WACC: Weighted Average Cost of Capital":

    st.header("⚖️ WACC: Weighted Average Cost of Capital")

    st.markdown("""
## Formula

$$WACC = K_d(1-t)\\frac{D}{V} + K_p\\frac{P}{V} + K_e\\frac{E}{V}$$

Where **V = D + P + E** (Total capital employed)
""")

    st.subheader("🔢 WACC Calculator")

    n_sources = int(st.number_input("Number of Capital Sources", value=3, min_value=1, max_value=5, step=1))

    sources = []
    col_headers = st.columns(5)
    col_headers[0].write("**Source**")
    col_headers[1].write("**Amount (₹)**")
    col_headers[2].write("**Cost (%)**")
    col_headers[3].write("**Tax Adj?**")
    col_headers[4].write("**After-tax Cost**")

    tax_wacc = st.number_input("Corporate Tax Rate (%)", value=30.0, key="wacc_tax")

    default_sources = [
        ("Equity", 6000000, 14.0, False),
        ("Debt (Bonds)", 3000000, 10.0, True),
        ("Preference Shares", 1000000, 12.0, False),
        ("Bank Loan", 2000000, 11.0, True),
        ("Retained Earnings", 1000000, 13.0, False),
    ]

    for i in range(n_sources):
        cols = st.columns(5)
        name = cols[0].text_input("Source", value=default_sources[i % len(default_sources)][0], key=f"wacc_name_{i}")
        amt = cols[1].number_input("Amount (₹)", value=float(default_sources[i % len(default_sources)][1]), key=f"wacc_amt_{i}", min_value=0.0)
        cost = cols[2].number_input("Cost (%)", value=default_sources[i % len(default_sources)][2], key=f"wacc_cost_{i}")
        is_debt = cols[3].checkbox("Tax Adj", value=default_sources[i % len(default_sources)][3], key=f"wacc_tax_{i}")
        after_tax = cost * (1 - tax_wacc/100) if is_debt else cost
        cols[4].metric("After-tax %", pct(after_tax))
        sources.append({"Source": name, "Amount": amt, "Cost (%)": cost, "Tax Adjusted": is_debt, "After-tax Cost (%)": after_tax})

    df_wacc = pd.DataFrame(sources)
    total_value = df_wacc["Amount"].sum()

    if total_value > 0:
        df_wacc["Weight"] = df_wacc["Amount"] / total_value
        df_wacc["Weighted Cost (%)"] = df_wacc["Weight"] * df_wacc["After-tax Cost (%)"]
        wacc = df_wacc["Weighted Cost (%)"].sum()

        df_wacc["Weight (%)"] = (df_wacc["Weight"] * 100).round(4)

        st.subheader("📊 WACC Calculation Table")
        display_cols = ["Source", "Amount", "Weight (%)", "After-tax Cost (%)", "Weighted Cost (%)"]
        df_display = df_wacc[display_cols].copy()
        df_display["Amount"] = df_display["Amount"].apply(lambda x: f"₹{x:,.0f}")
        st.dataframe(df_display, use_container_width=True)

        st.success(f"**WACC = {pct(wacc)}**")

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Capital", f"₹{total_value:,.0f}")
        with col2:
            st.metric("WACC", pct(wacc))
        with col3:
            highest_wt = df_wacc.loc[df_wacc["Weight"].idxmax(), "Source"]
            st.metric("Largest Source", highest_wt)

        # Pie chart
        fig = go.Figure(go.Pie(
            labels=df_wacc["Source"],
            values=df_wacc["Amount"],
            hole=0.4
        ))
        fig.update_layout(title="Capital Structure — Source Mix")
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("📘 Excel Formula")
    st.code("=SUMPRODUCT(weights_array, after_tax_costs_array)\nor use: =SUMPRODUCT({w1,w2,w3},{Kd*(1-t), Kp, Ke})", language="excel")

# =========================================================
# BOOK VALUE VS MARKET VALUE WEIGHTS
# =========================================================

elif menu == "Book Value vs Market Value Weights":

    st.header("📚 Book Value vs Market Value Weights")

    st.markdown("""
## Which Weights to Use in WACC?

| | Book Value Weights | Market Value Weights |
|---|---|---|
| **Basis** | Historical cost from balance sheet | Current market prices |
| **Stability** | More stable, doesn't change daily | Fluctuates with market |
| **Relevance** | Reflects historical financing | Reflects true economic value |
| **Recommended?** | ❌ Less preferred | ✅ Theoretically superior |
| **Practical use** | When market data unavailable | Listed firms with active market |

**Recommendation: Always prefer Market Value weights** (Modigliani-Miller, Copeland et al.)
""")

    st.subheader("🔢 Side-by-Side Comparison")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Book Values (₹)**")
        equity_bv = st.number_input("Equity (Book)", value=5000000.0, key="bv_eq")
        debt_bv = st.number_input("Debt (Book)", value=3000000.0, key="bv_d")
        pref_bv = st.number_input("Preference (Book)", value=1000000.0, key="bv_p")

    with col2:
        st.markdown("**Market Values (₹)**")
        equity_mv = st.number_input("Equity (Market)", value=8000000.0, key="mv_eq")
        debt_mv = st.number_input("Debt (Market)", value=2800000.0, key="mv_d")
        pref_mv = st.number_input("Preference (Market)", value=900000.0, key="mv_p")

    ke_bvm = st.number_input("Cost of Equity Ke (%)", value=14.0, key="bvm_ke")
    kd_bvm = st.number_input("After-tax Cost of Debt (%)", value=7.0, key="bvm_kd")
    kp_bvm = st.number_input("Cost of Preference (%)", value=12.0, key="bvm_kp")

    # Book Value WACC
    total_bv = equity_bv + debt_bv + pref_bv
    wacc_bv = (equity_bv/total_bv*ke_bvm + debt_bv/total_bv*kd_bvm + pref_bv/total_bv*kp_bvm)

    # Market Value WACC
    total_mv = equity_mv + debt_mv + pref_mv
    wacc_mv = (equity_mv/total_mv*ke_bvm + debt_mv/total_mv*kd_bvm + pref_mv/total_mv*kp_bvm)

    comparison = pd.DataFrame({
        "Source": ["Equity", "Debt", "Preference", "Total / WACC"],
        "Book Weight %": [
            pct(equity_bv/total_bv*100), pct(debt_bv/total_bv*100),
            pct(pref_bv/total_bv*100), pct(wacc_bv)
        ],
        "Market Weight %": [
            pct(equity_mv/total_mv*100), pct(debt_mv/total_mv*100),
            pct(pref_mv/total_mv*100), pct(wacc_mv)
        ]
    })
    st.table(comparison)

    col1, col2 = st.columns(2)
    with col1:
        st.metric("WACC (Book Value Weights)", pct(wacc_bv))
    with col2:
        st.metric("WACC (Market Value Weights)", pct(wacc_mv))

    if wacc_mv > wacc_bv:
        st.warning(f"Market value WACC is higher ({pct(wacc_mv)} vs {pct(wacc_bv)}) — equity has appreciated, increasing its weight.")
    else:
        st.info(f"Book value WACC is higher — market value of debt may be below book due to interest rate changes.")

# =========================================================
# MARGINAL VS HISTORICAL WACC
# =========================================================

elif menu == "Marginal vs Historical WACC":

    st.header("📊 Marginal vs Historical WACC")

    st.markdown("""
## The Key Distinction

| | Historical WACC | Marginal WACC |
|---|---|---|
| **Basis** | Past financing decisions | Cost of raising NEW funds |
| **Use** | Benchmarking, reporting | Capital budgeting decisions |
| **Relevance for new investments** | ❌ Sunk cost | ✅ Relevant — opportunity cost |
| **Changes with?** | Rarely | Market conditions, capital structure |

> **Rule: For evaluating NEW projects, ALWAYS use the MARGINAL WACC**

The marginal WACC increases as a firm raises more capital (due to flotation costs and higher risk at higher leverage).
""")

    st.subheader("📈 Marginal Cost of Capital (MCC) Schedule")

    st.markdown("""
The **MCC Schedule** shows how WACC rises as total new financing increases.
Each time the firm exhausts a cheaper source, it must use a more expensive one.
""")

    n_breaks = int(st.number_input("Number of Financing Ranges", value=3, min_value=2, max_value=5, step=1))

    breaks = []
    for i in range(n_breaks):
        col1, col2, col3 = st.columns(3)
        with col1:
            upper = col1.number_input(f"Range {i+1}: Up to (₹ Cr)", value=float([10, 20, 50][i % 3]), key=f"mcc_up_{i}")
        with col2:
            wacc_r = col2.number_input(f"WACC in this range (%)", value=float([10.5, 11.2, 12.8][i % 3]), key=f"mcc_w_{i}")
        breaks.append({"Range End (₹ Cr)": upper, "WACC (%)": wacc_r})

    df_mcc = pd.DataFrame(breaks)
    st.dataframe(df_mcc, use_container_width=True)

    # Plot MCC
    x_vals = [0] + [b["Range End (₹ Cr)"] for b in breaks]
    y_vals = [breaks[0]["WACC (%)"] ] + [b["WACC (%)"] for b in breaks]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x_vals, y=y_vals, mode='lines+markers',
                             name='MCC Schedule', line=dict(color='#174EA6', width=2, shape='hv')))
    fig.update_layout(title="Marginal Cost of Capital (MCC) Schedule",
                      xaxis_title="Total New Financing (₹ Crore)",
                      yaxis_title="WACC (%)")
    st.plotly_chart(fig, use_container_width=True)

    st.info("""
**Investment Opportunity Schedule (IOS):** Projects are ranked by IRR descending.
Optimal investment = point where IOS intersects MCC schedule.
At this point: IRR of last project = WACC → NPV = 0 (marginal project).
""")

# =========================================================
# CAPITAL STRUCTURE & WACC
# =========================================================

elif menu == "Capital Structure & WACC":

    st.header("🏗️ Capital Structure & WACC")

    st.markdown("""
## How Capital Structure Affects WACC

- **More debt** → lowers WACC initially (debt is cheaper + tax shield)
- **Too much debt** → raises WACC (financial distress costs, higher Ke and Kd)
- **Optimal structure** → minimises WACC, maximises firm value

$$V_{Firm} = \\frac{EBIT(1-t)}{WACC}$$
""")

    st.subheader("🔢 WACC at Different Debt Levels")

    col1, col2 = st.columns(2)
    with col1:
        ebit = st.number_input("EBIT (₹ Lakh)", value=500.0)
        tax_cs = st.number_input("Tax Rate (%)", value=30.0, key="cs_tax")
        ke_base = st.number_input("Ke at zero debt (%)", value=12.0)
    with col2:
        kd_base = st.number_input("Kd at low leverage (%)", value=8.0)

    # Simulate WACC across D/E ratios
    de_ratios = np.arange(0, 2.1, 0.1)
    wacc_vals = []
    ke_vals = []
    kd_vals = []

    for de in de_ratios:
        # Ke rises with leverage (financial risk)
        ke = ke_base + de * 2.5
        ke_vals.append(ke)
        # Kd rises sharply at high leverage
        kd = kd_base + de * 1.5 + max(0, (de - 1.0) * 3)
        kd_vals.append(kd)

        weight_d = de / (1 + de)
        weight_e = 1 / (1 + de)
        wacc_v = weight_d * kd * (1 - tax_cs/100) + weight_e * ke
        wacc_vals.append(wacc_v)

    min_wacc_idx = np.argmin(wacc_vals)
    optimal_de = de_ratios[min_wacc_idx]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=de_ratios, y=wacc_vals, name="WACC",
                             line=dict(color='blue', width=2)))
    fig.add_trace(go.Scatter(x=de_ratios, y=ke_vals, name="Ke",
                             line=dict(color='red', dash='dash')))
    fig.add_trace(go.Scatter(x=de_ratios, y=[kd*(1-tax_cs/100) for kd in kd_vals],
                             name="Kd (after-tax)", line=dict(color='green', dash='dot')))
    fig.add_vline(x=optimal_de, line_dash="dash", line_color="purple",
                  annotation_text=f"Optimal D/E = {round(optimal_de,1)}")
    fig.update_layout(title="WACC, Ke, Kd vs Debt-Equity Ratio",
                      xaxis_title="D/E Ratio", yaxis_title="Cost (%)")
    st.plotly_chart(fig, use_container_width=True)

    st.metric("Optimal D/E Ratio (min WACC)", round(optimal_de, 1))
    st.metric("Minimum WACC", pct(min(wacc_vals)))

# =========================================================
# MM THEOREM — NO TAXES
# =========================================================

elif menu == "MM Theorem (No Taxes)":

    st.header("🎓 Modigliani-Miller Theorem — No Taxes (1958)")

    st.markdown("""
## MM Proposition I (No Taxes)

> **In a perfect capital market with no taxes, the value of a firm is independent
> of its capital structure.**

$$V_L = V_U$$

The firm value = PV of EBIT ÷ Ke (unlevered), regardless of debt.

## MM Proposition II (No Taxes)

> **As debt increases, Ke rises exactly to offset the cheaper debt cost.**
> WACC remains constant.

$$K_e^L = K_e^U + (K_e^U - K_d) \\times \\frac{D}{E}$$
""")

    col1, col2, col3 = st.columns(3)
    with col1:
        ke_u = st.number_input("Ke (Unlevered / all-equity) %", value=12.0)
    with col2:
        kd_mm = st.number_input("Cost of Debt Kd %", value=8.0)
    with col3:
        de_mm = st.number_input("D/E Ratio", value=0.5, min_value=0.0, step=0.1)

    ke_l = ke_u + (ke_u - kd_mm) * de_mm
    weight_d = de_mm / (1 + de_mm)
    weight_e = 1 / (1 + de_mm)
    wacc_mm = weight_d * kd_mm + weight_e * ke_l

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Ke (Levered)", pct(ke_l))
    with col2:
        st.metric("WACC", pct(wacc_mm))
    with col3:
        st.metric("Same as Ke (Unlevered)?", "✅ Yes" if abs(wacc_mm - ke_u) < 0.01 else "❌ Check inputs")

    st.success(f"WACC = {pct(wacc_mm)} = Ke(Unlevered) = {pct(ke_u)} — Capital structure is irrelevant!")

    st.subheader("MM Assumptions (Why it doesn't hold in practice)")
    assmpt = [
        "No corporate taxes (unrealistic — tax shield exists)",
        "No bankruptcy / financial distress costs",
        "Perfect capital markets (no transaction costs)",
        "Symmetric information between managers and investors",
        "No agency costs (debt covenants, monitoring)",
    ]
    for a in assmpt:
        st.markdown(f"- {a}")

# =========================================================
# MM THEOREM — WITH TAXES
# =========================================================

elif menu == "MM Theorem (With Taxes)":

    st.header("🏛️ Modigliani-Miller Theorem — With Corporate Taxes (1963)")

    st.markdown("""
## MM Proposition I (With Taxes)

> **With corporate taxes, the value of a levered firm exceeds the unlevered firm
> by the present value of the tax shield on debt.**

$$V_L = V_U + t \\times D$$

The **Tax Shield** = t × D (government effectively subsidises debt financing).

## MM Proposition II (With Taxes)

$$K_e^L = K_e^U + (K_e^U - K_d)(1-t)\\frac{D}{E}$$

WACC **falls** as debt increases (unlike no-tax case).
""")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        vu = st.number_input("Unlevered Firm Value Vu (₹ Cr)", value=100.0)
    with col2:
        debt_mm = st.number_input("Debt D (₹ Cr)", value=40.0)
    with col3:
        tax_mm = st.number_input("Tax Rate t (%)", value=30.0)
    with col4:
        kd_mm2 = st.number_input("Kd (%)", value=8.0, key="mm2_kd")

    vl = vu + (tax_mm / 100) * debt_mm
    tax_shield = (tax_mm / 100) * debt_mm

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Unlevered Firm Value (Vu)", f"₹{vu} Cr")
    with col2:
        st.metric("Tax Shield (t × D)", f"₹{round(tax_shield,2)} Cr")
    with col3:
        st.metric("Levered Firm Value (VL)", f"₹{round(vl,2)} Cr")

    st.success(f"VL = {vu} + {round(tax_shield,2)} = **₹{round(vl,2)} Crore**")

    # Show WACC declining with debt
    ke_u_mm = st.number_input("Ke (Unlevered) %", value=12.0, key="mm2_ke")
    de_vals = np.arange(0, 2.0, 0.1)
    ke_l_vals = [ke_u_mm + (ke_u_mm - kd_mm2) * (1 - tax_mm/100) * de for de in de_vals]
    wacc_tax_vals = []
    for de, ke_l in zip(de_vals, ke_l_vals):
        wd = de/(1+de); we = 1/(1+de)
        wacc_tax_vals.append(wd*kd_mm2*(1-tax_mm/100) + we*ke_l)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=de_vals, y=wacc_tax_vals, name="WACC (with taxes)",
                             line=dict(color='green', width=2)))
    fig.add_trace(go.Scatter(x=de_vals, y=[ke_u_mm]*len(de_vals),
                             name="WACC (no taxes — flat)", line=dict(color='red', dash='dash')))
    fig.update_layout(title="MM With Taxes: WACC Declines with Debt",
                      xaxis_title="D/E Ratio", yaxis_title="WACC (%)")
    st.plotly_chart(fig, use_container_width=True)

    st.warning("""
**MM With Taxes implies 100% debt is optimal** — which is unrealistic.
This is why the **Trade-off Theory** adds financial distress costs to MM.
""")

# =========================================================
# OPTIMAL CAPITAL STRUCTURE
# =========================================================

elif menu == "Optimal Capital Structure":

    st.header("🎯 Optimal Capital Structure")

    st.markdown("""
## Trade-off Theory

The optimal capital structure **balances tax benefits of debt against financial distress costs**.

$$V_L = V_U + PV(\\text{Tax Shield}) - PV(\\text{Financial Distress Costs})$$

At the optimal point:
- **Marginal tax benefit** of additional debt = **Marginal cost of financial distress**
- Firm value is **maximised** / WACC is **minimised**

## Other Theories

| Theory | Core Prediction |
|---|---|
| **Trade-off Theory** | Optimal D/E exists; balance tax benefit vs distress cost |
| **Pecking Order** | Firms prefer internal > debt > equity (info asymmetry) |
| **Market Timing** | Firms issue equity when overvalued, debt when undervalued |
| **Agency Theory** | Debt disciplines managers; but creates conflict with creditors |
""")

    # Visual: Trade-off theory
    de_range = np.arange(0, 1.0, 0.01)
    vu_val = 100
    max_tax_shield = 30
    distress_base = 0.5

    firm_values = []
    for de in de_range:
        tax_s = max_tax_shield * (1 - np.exp(-3*de))
        distress = distress_base * np.exp(5*(de-0.5)) if de > 0.5 else 0
        v = vu_val + tax_s - distress
        firm_values.append(v)

    optimal_idx = np.argmax(firm_values)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=de_range, y=firm_values, name="VL (Trade-off)",
                             line=dict(color='blue', width=2)))
    fig.add_trace(go.Scatter(x=de_range, y=[vu_val]*len(de_range),
                             name="VU (No debt)", line=dict(color='gray', dash='dash')))
    fig.add_vline(x=de_range[optimal_idx], line_dash="dash", line_color="green",
                  annotation_text=f"Optimal D/V = {round(de_range[optimal_idx]*100,0)}%")
    fig.update_layout(title="Trade-off Theory: Firm Value vs Leverage",
                      xaxis_title="Debt Ratio (D/V)", yaxis_title="Firm Value (₹)")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Practical Determinants of Capital Structure")

    determinants = pd.DataFrame({
        "Factor": ["Asset tangibility", "Profitability", "Business risk", "Growth opportunities",
                   "Tax rate", "Firm size", "Financial flexibility"],
        "Effect on Debt": ["+ (more collateral)", "− (prefer internal funds)", "− (more distress risk)",
                           "− (asymmetric info)", "+ (larger shield)", "+ (easier access)", "− (need slack)"],
        "Indian Examples": [
            "Manufacturing firms (Tata Steel) borrow more",
            "TCS/Infosys use little debt (high cash generation)",
            "Cyclical sectors (metals) use less debt",
            "IT startups avoid debt (high growth options)",
            "High-tax firms benefit more from debt",
            "Large PSUs have easier debt access",
            "Firms maintain credit lines for flexibility"
        ]
    })
    st.table(determinants)

# =========================================================
# FINANCIAL LEVERAGE & EPS
# =========================================================

elif menu == "Financial Leverage & EPS":

    st.header("📊 Financial Leverage & EPS Analysis")

    st.markdown("""
## EBIT-EPS Analysis

Compares EPS across different capital structures at various EBIT levels.
Helps identify the **indifference point** — where EPS is equal under both plans.

## Degree of Financial Leverage (DFL)

$$DFL = \\frac{EBIT}{EBIT - Interest} = \\frac{\\% \\Delta EPS}{\\% \\Delta EBIT}$$
""")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Plan A — All Equity**")
        equity_a = st.number_input("Total Equity (₹)", value=1000000.0, key="fl_ea")
        shares_a = st.number_input("Number of Shares", value=100000.0, key="fl_sa")
        interest_a = st.number_input("Interest (₹)", value=0.0, key="fl_ia")

    with col2:
        st.markdown("**Plan B — Levered**")
        equity_b = st.number_input("Total Equity (₹)", value=500000.0, key="fl_eb")
        debt_b = st.number_input("Debt (₹)", value=500000.0, key="fl_db")
        interest_b = st.number_input("Interest (₹)", value=50000.0, key="fl_ib")
        shares_b = st.number_input("Number of Shares", value=50000.0, key="fl_sb")

    tax_fl = st.number_input("Tax Rate (%)", value=30.0, key="fl_tax")

    ebit_range = np.arange(0, 300001, 10000)

    eps_a = [(max(ebit - interest_a, 0)) * (1 - tax_fl/100) / shares_a for ebit in ebit_range]
    eps_b = [(max(ebit - interest_b, 0)) * (1 - tax_fl/100) / shares_b for ebit in ebit_range]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=ebit_range/1000, y=eps_a, name="Plan A (All Equity)",
                             line=dict(color='blue', width=2)))
    fig.add_trace(go.Scatter(x=ebit_range/1000, y=eps_b, name="Plan B (Levered)",
                             line=dict(color='red', width=2)))

    # Find indifference point
    try:
        indiff = brentq(
            lambda e: (e - interest_a)*(1-tax_fl/100)/shares_a - (e-interest_b)*(1-tax_fl/100)/shares_b,
            interest_b, 500000
        )
        fig.add_vline(x=indiff/1000, line_dash="dash", line_color="green",
                      annotation_text=f"Indifference EBIT = ₹{indiff/1000:.0f}K")
    except:
        pass

    fig.add_hline(y=0, line_color="black", line_width=0.5)
    fig.update_layout(title="EBIT-EPS Analysis",
                      xaxis_title="EBIT (₹ Thousands)", yaxis_title="EPS (₹)")
    st.plotly_chart(fig, use_container_width=True)

    # DFL at current EBIT
    ebit_current = st.number_input("Current EBIT (₹) for DFL calculation", value=150000.0)

    if ebit_current > interest_b:
        dfl_a = ebit_current / (ebit_current - interest_a) if ebit_current > interest_a else float('inf')
        dfl_b = ebit_current / (ebit_current - interest_b)
        col1, col2 = st.columns(2)
        with col1:
            st.metric("DFL — Plan A", round(dfl_a, 4))
        with col2:
            st.metric("DFL — Plan B", round(dfl_b, 4))
        st.info(f"DFL of {round(dfl_b,2)} means a 1% change in EBIT leads to a {round(dfl_b,2)}% change in EPS for Plan B.")

# =========================================================
# WACC AS HURDLE RATE
# =========================================================

elif menu == "WACC as Hurdle Rate":

    st.header("🎯 WACC as Hurdle Rate in Capital Budgeting")

    st.markdown("""
## WACC as the Discount Rate

When evaluating a project, WACC serves as the **minimum required return** (hurdle rate):

$$NPV = \\sum_{t=0}^{n} \\frac{FCF_t}{(1+WACC)^t}$$

**Accept project if NPV ≥ 0** (project earns at least WACC)

## When to Use WACC

| Situation | Use |
|---|---|
| Project has same risk as firm | Firm's WACC |
| Project has different risk | Adjust WACC (add/subtract risk premium) |
| Purely equity-financed project | Ke (unlevered) |
| APV approach | Ke (unlevered) + PV(tax shield) |
""")

    st.subheader("🔢 Project Evaluation Using WACC")

    wacc_hr = st.number_input("Firm's WACC (%)", value=12.0)
    init_hr = st.number_input("Initial Investment (₹)", value=1000000.0)
    n_hr = int(st.number_input("Project Life (Years)", value=5, min_value=1, step=1))

    fcfs = []
    cols = st.columns(min(n_hr, 5))
    for i in range(n_hr):
        with cols[i % len(cols)]:
            fcf = st.number_input(f"FCF Year {i+1} (₹)", value=250000.0 + i*20000, key=f"hr_fcf_{i}")
            fcfs.append(fcf)

    r = wacc_hr / 100
    npv_hr = -init_hr + sum(fcf/(1+r)**t for t, fcf in enumerate(fcfs, 1))
    irr_hr = None
    try:
        irr_hr = brentq(
            lambda r: -init_hr + sum(fcf/(1+r)**t for t, fcf in enumerate(fcfs, 1)),
            0.001, 99.0
        ) * 100
    except:
        pass

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("NPV", currency(npv_hr))
    with col2:
        st.metric("IRR", pct(irr_hr) if irr_hr else "N/A")
    with col3:
        st.metric("WACC (Hurdle Rate)", pct(wacc_hr))

    if npv_hr >= 0:
        st.success(f"✅ ACCEPT — NPV = {currency(npv_hr)} ≥ 0. Project earns more than WACC.")
    else:
        st.error(f"❌ REJECT — NPV = {currency(npv_hr)} < 0. Project fails to earn WACC.")

    if irr_hr:
        if irr_hr >= wacc_hr:
            st.success(f"✅ IRR ({pct(irr_hr)}) ≥ WACC ({pct(wacc_hr)}) — Accept")
        else:
            st.error(f"❌ IRR ({pct(irr_hr)}) < WACC ({pct(wacc_hr)}) — Reject")

# =========================================================
# APV
# =========================================================

elif menu == "Adjusted Present Value (APV)":

    st.header("📐 Adjusted Present Value (APV)")

    st.markdown("""
## APV Formula

$$APV = NPV_{base} + PV(\\text{Financing Side Effects})$$

$$APV = NPV_{unlevered} + PV(\\text{Tax Shield})$$

## When to Use APV vs WACC?

| Situation | Preferred Method |
|---|---|
| Constant D/E ratio | WACC |
| Changing debt levels over time | APV |
| LBO / Leveraged acquisitions | APV |
| Project with special financing | APV |
""")

    st.subheader("🔢 APV Calculator")

    col1, col2 = st.columns(2)
    with col1:
        ke_u_apv = st.number_input("Unlevered Cost of Equity Ke(U) %", value=12.0)
        init_apv = st.number_input("Initial Investment (₹)", value=1000000.0)
        n_apv = int(st.number_input("Project Life (Years)", value=5, min_value=1, step=1))
    with col2:
        debt_apv = st.number_input("Amount of Debt (₹)", value=500000.0)
        kd_apv = st.number_input("Cost of Debt (%)", value=10.0)
        tax_apv = st.number_input("Tax Rate (%)", value=30.0)

    fcfs_apv = []
    for i in range(n_apv):
        fcf = st.number_input(f"Unlevered FCF Year {i+1} (₹)", value=250000.0, key=f"apv_fcf_{i}")
        fcfs_apv.append(fcf)

    r_u = ke_u_apv / 100
    base_npv = -init_apv + sum(fcf/(1+r_u)**t for t, fcf in enumerate(fcfs_apv, 1))

    # Annual interest tax shield
    annual_int = debt_apv * kd_apv / 100
    annual_ts = annual_int * tax_apv / 100
    r_d = kd_apv / 100
    pv_ts = annual_ts * (1 - (1+r_d)**(-n_apv)) / r_d

    apv = base_npv + pv_ts

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Base-case NPV (Unlevered)", currency(base_npv))
    with col2:
        st.metric("PV of Tax Shield", currency(pv_ts))
    with col3:
        st.metric("APV", currency(apv))

    if apv >= 0:
        st.success(f"✅ ACCEPT — APV = {currency(apv)} ≥ 0")
    else:
        st.error(f"❌ REJECT — APV = {currency(apv)} < 0")

    st.latex(f"APV = {round(base_npv,0)} + {round(pv_ts,0)} = {round(apv,0)}")

# =========================================================
# SENSITIVITY ANALYSIS OF WACC
# =========================================================

elif menu == "Sensitivity Analysis of WACC":

    st.header("📉 Sensitivity Analysis of WACC")

    st.markdown("""
Understand how WACC changes when individual inputs change.
""")

    # Base case
    st.subheader("Base Case Inputs")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        ke_s = st.number_input("Ke (%)", value=14.0)
        w_e = st.number_input("Weight of Equity (%)", value=60.0)
    with col2:
        kd_s = st.number_input("Pre-tax Kd (%)", value=10.0)
        w_d = st.number_input("Weight of Debt (%)", value=30.0)
    with col3:
        kp_s = st.number_input("Kp (%)", value=12.0)
        w_p = st.number_input("Weight of Preference (%)", value=10.0)
    with col4:
        tax_s = st.number_input("Tax Rate (%)", value=30.0, key="sens_tax")

    base_wacc = (w_e/100*ke_s + w_d/100*kd_s*(1-tax_s/100) + w_p/100*kp_s)

    st.success(f"**Base WACC = {pct(base_wacc)}**")

    st.subheader("📊 Sensitivity Table (±1%, ±2% change)")

    variables = {"Ke": ke_s, "Kd (pre-tax)": kd_s, "Kp": kp_s, "Tax Rate": tax_s}
    sens_rows = []

    for var, base_val in variables.items():
        row = {"Variable": var, "Base Value (%)": base_val}
        for delta in [-2, -1, 0, 1, 2]:
            new_val = base_val + delta
            if var == "Ke":
                w = w_e/100*new_val + w_d/100*kd_s*(1-tax_s/100) + w_p/100*kp_s
            elif var == "Kd (pre-tax)":
                w = w_e/100*ke_s + w_d/100*new_val*(1-tax_s/100) + w_p/100*kp_s
            elif var == "Kp":
                w = w_e/100*ke_s + w_d/100*kd_s*(1-tax_s/100) + w_p/100*new_val
            else:
                w = w_e/100*ke_s + w_d/100*kd_s*(1-new_val/100) + w_p/100*kp_s
            row[f"{delta:+d}%"] = round(w, 4)
        sens_rows.append(row)

    df_sens = pd.DataFrame(sens_rows)
    st.dataframe(df_sens, use_container_width=True)

    # Impact bar chart
    impact = {var: abs(df_sens.loc[df_sens["Variable"]==var, "+2%"].values[0] -
                       df_sens.loc[df_sens["Variable"]==var, "-2%"].values[0])
              for var in variables}

    fig = go.Figure(go.Bar(
        x=list(impact.values()),
        y=list(impact.keys()),
        orientation='h',
        marker_color=['#174EA6', '#1A5C38', '#F5A623', '#C03B3B']
    ))
    fig.update_layout(title="Tornado Chart: Impact of ±2% Change on WACC",
                      xaxis_title="Change in WACC (%)")
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
# DECISION TOOL
# =========================================================

elif menu == "Decision Tool":

    st.header("🧮 Cost of Capital Decision Tool")

    q1 = st.radio("What do you need to find?",
                  ["WACC for the firm",
                   "Cost of Debt (Kd)",
                   "Cost of Preference (Kp)",
                   "Cost of Equity (Ke)",
                   "Optimal Capital Structure"])

    if q1 == "WACC for the firm":
        st.success("Use the WACC module. Formula: WACC = Kd(1-t)×wd + Kp×wp + Ke×we")
        st.info("Use Market Value weights if the firm is listed.")

    elif q1 == "Cost of Debt (Kd)":
        q2 = st.radio("Bond issued at par?", ["Yes — at par", "No — at discount/premium"])
        if q2 == "Yes — at par":
            st.success("Kd (after-tax) = Coupon Rate × (1 − t)")
        else:
            st.success("Use YTM method: =RATE(n, -coupon, price, -face) × (1−t)")

    elif q1 == "Cost of Preference (Kp)":
        q3 = st.radio("Redeemable?", ["Yes", "No (Perpetual)"])
        if q3 == "No (Perpetual)":
            st.success("Kp = Dividend / Net Proceeds × 100 (NO tax adjustment)")
        else:
            st.success("Kp = [D + (RV−NP)/n] / [(RV+NP)/2] × 100 (NO tax adjustment)")

    elif q1 == "Cost of Equity (Ke)":
        q4 = st.radio("Which approach?",
                      ["CAPM (has market data)", "Gordon Growth (pays dividends)", "Bond Yield + RP"])
        if q4 == "CAPM (has market data)":
            st.success("Ke = Rf + β × ERP. Use CAPM module.")
        elif q4 == "Gordon Growth (pays dividends)":
            st.success("Ke = D₁/P₀ + g. Use Gordon Growth module.")
        else:
            st.success("Ke = Pre-tax Kd + Risk Premium (3–5%). Use Bond Yield + RP module.")

    else:
        st.success("Use Capital Structure module. Optimal = point where WACC is minimised.")
        st.info("Practically: use Trade-off Theory — balance tax shield vs financial distress costs.")

# =========================================================
# STEP-BY-STEP SOLVER
# =========================================================

elif menu == "Step-by-Step Solver":

    st.header("🧠 Step-by-Step Solver")

    problem = st.selectbox("Choose Problem", [
        "WACC Calculation",
        "Cost of Debt (Approximation)",
        "Cost of Preference (Redeemable)",
        "Cost of Equity (CAPM)",
        "Cost of Equity (Gordon Growth)",
        "APV Calculation",
    ])

    if problem == "WACC Calculation":
        ke_sbs = st.number_input("Ke (%)", value=14.0, key="sbs_w_ke")
        kd_sbs = st.number_input("Kd pre-tax (%)", value=10.0, key="sbs_w_kd")
        kp_sbs = st.number_input("Kp (%)", value=12.0, key="sbs_w_kp")
        equity_sbs = st.number_input("Equity (₹)", value=6000000.0)
        debt_sbs = st.number_input("Debt (₹)", value=3000000.0)
        pref_sbs = st.number_input("Preference (₹)", value=1000000.0)
        tax_sbs = st.number_input("Tax Rate (%)", value=30.0, key="sbs_w_t")

        total = equity_sbs + debt_sbs + pref_sbs
        we = equity_sbs/total; wd = debt_sbs/total; wp = pref_sbs/total

        st.write("**Step 1: Compute weights**")
        st.latex(f"w_E = {round(we*100,2)}\\%, w_D = {round(wd*100,2)}\\%, w_P = {round(wp*100,2)}\\%")

        st.write("**Step 2: After-tax Kd**")
        kd_at = kd_sbs * (1-tax_sbs/100)
        st.latex(f"K_d(1-t) = {kd_sbs} \\times (1-{tax_sbs/100}) = {round(kd_at,4)}\\%")

        st.write("**Step 3: WACC**")
        wacc_sbs = we*ke_sbs + wd*kd_at + wp*kp_sbs
        st.latex(f"WACC = {round(we,4)}×{ke_sbs} + {round(wd,4)}×{round(kd_at,4)} + {round(wp,4)}×{kp_sbs}")
        st.success(f"WACC = {pct(wacc_sbs)}")

    elif problem == "Cost of Debt (Approximation)":
        I = st.number_input("Annual Interest I (₹)", value=100.0)
        RV = st.number_input("Redemption Value (₹)", value=1000.0)
        NP = st.number_input("Net Proceeds (₹)", value=950.0)
        n = st.number_input("Years", value=5.0)
        t = st.number_input("Tax Rate (%)", value=30.0, key="sbs_kd_t")

        st.write("**Step 1: Formula**")
        st.latex(r"K_d = \frac{I + (RV-NP)/n}{(RV+NP)/2} \times 100")

        st.write("**Step 2: Numerator**")
        num = I + (RV-NP)/n
        st.latex(f"Numerator = {I} + ({RV}-{NP})/{n} = {round(num,4)}")

        st.write("**Step 3: Denominator**")
        denom = (RV+NP)/2
        st.latex(f"Denominator = ({RV}+{NP})/2 = {denom}")

        kd_pre = num/denom*100
        kd_post = kd_pre*(1-t/100)
        st.write("**Step 4: After-tax Kd**")
        st.success(f"Kd(pre) = {round(kd_pre,4)}% → Kd(after-tax) = {round(kd_pre,4)} × (1−{t/100}) = {pct(kd_post)}")

    elif problem == "Cost of Preference (Redeemable)":
        D = st.number_input("Preference Dividend (₹)", value=12.0)
        RV = st.number_input("Redemption Value (₹)", value=100.0, key="sbs_kp_rv")
        NP = st.number_input("Net Proceeds (₹)", value=95.0, key="sbs_kp_np")
        n = st.number_input("Years", value=5.0, key="sbs_kp_n")

        st.write("**Step 1: Formula (NO tax adjustment)**")
        st.latex(r"K_p = \frac{D + (RV-NP)/n}{(RV+NP)/2} \times 100")

        num = D + (RV-NP)/n
        denom = (RV+NP)/2
        kp = num/denom*100
        st.success(f"Kp = {round(num,4)}/{denom} × 100 = {pct(kp)}")

    elif problem == "Cost of Equity (CAPM)":
        rf = st.number_input("Rf (%)", value=7.0, key="sbs_capm_rf")
        b = st.number_input("Beta", value=1.2, key="sbs_capm_b")
        rm = st.number_input("Rm (%)", value=13.0, key="sbs_capm_rm")

        st.write("**Step 1: Formula**")
        st.latex(r"K_e = R_f + \beta \times (R_m - R_f)")
        erp = rm - rf
        ke = rf + b * erp
        st.write(f"**Step 2:** ERP = {rm} − {rf} = {erp}%")
        st.success(f"Ke = {rf} + {b} × {erp} = {pct(ke)}")

    elif problem == "Cost of Equity (Gordon Growth)":
        d0 = st.number_input("D₀ (₹)", value=5.0, key="sbs_gg_d0")
        g = st.number_input("g (%)", value=8.0, key="sbs_gg_g")
        p0 = st.number_input("P₀ (₹)", value=100.0, key="sbs_gg_p0")

        d1 = d0*(1+g/100)
        st.write("**Step 1:** D₁ = D₀(1+g)")
        st.latex(f"D_1 = {d0} \\times (1+{g/100}) = {round(d1,4)}")

        ke = d1/p0*100 + g
        st.write("**Step 2:** Ke = D₁/P₀ + g")
        st.success(f"Ke = {round(d1,4)}/{p0}×100 + {g} = {pct(ke)}")

    elif problem == "APV Calculation":
        base_npv = st.number_input("Base-case NPV (unlevered) (₹)", value=-50000.0)
        debt = st.number_input("Debt (₹)", value=500000.0)
        kd = st.number_input("Kd (%)", value=10.0)
        tax = st.number_input("Tax Rate (%)", value=30.0)
        n = st.number_input("Years", value=5.0)

        annual_int = debt * kd/100
        ts = annual_int * tax/100
        pv_ts = ts * (1-(1+kd/100)**(-n))/(kd/100)
        apv = base_npv + pv_ts

        st.write("**Step 1:** Annual Tax Shield = Interest × Tax Rate")
        st.latex(f"TS = {annual_int} \\times {tax/100} = {round(ts,2)}")

        st.write("**Step 2:** PV of Tax Shield")
        st.latex(f"PV(TS) = {round(ts,2)} \\times PVIFA({kd}\\%, {n}) = {round(pv_ts,2)}")

        st.write("**Step 3:** APV = Base NPV + PV(Tax Shield)")
        st.success(f"APV = {base_npv} + {round(pv_ts,2)} = {currency(apv)}")

# =========================================================
# AI HINT SYSTEM
# =========================================================

elif menu == "AI Hint System":

    st.header("🤖 AI Hint System")

    problems = {
        "WACC": {
            "q": "A firm has: Equity=₹60L (Ke=14%), Debt=₹30L (Kd=10%, t=30%), Preference=₹10L (Kp=12%). Find WACC.",
            "correct": (60/100)*14 + (30/100)*10*(1-0.3) + (10/100)*12,
            "hints": [
                "WACC = Ke×we + Kd(1-t)×wd + Kp×wp",
                "Weights: Equity=60%, Debt=30%, Preference=10%",
                "Kd after-tax = 10% × (1-30%) = 7%. Then: 14×0.6 + 7×0.3 + 12×0.1"
            ],
            "formula": r"WACC = 14\times0.6 + 10(1-0.3)\times0.3 + 12\times0.1 = 8.4+2.1+1.2 = 11.7\%"
        },
        "Cost of Debt": {
            "q": "A bond: Face=₹1,000, Coupon=9%, Net Proceeds=₹950, Redeemable at par in 5 years, Tax=30%.",
            "correct": ((90+(1000-950)/5)/((1000+950)/2))*(1-0.3)*100,
            "hints": [
                "Use approximation: Kd = [I + (RV-NP)/n] / [(RV+NP)/2]",
                "I=90, RV=1000, NP=950, n=5",
                "Then multiply by (1-t) = (1-0.30)"
            ],
            "formula": r"K_d = \frac{90+(1000-950)/5}{(1000+950)/2} \times (1-0.3) \times 100"
        },
        "Cost of Equity": {
            "q": "Rf=7%, Beta=1.2, Rm=13%. Also: D₀=₹5, P₀=₹100, g=8%. Find Ke by both CAPM and Gordon.",
            "correct": 7 + 1.2*(13-7),
            "hints": [
                "CAPM: Ke = Rf + β×(Rm-Rf) = 7 + 1.2×6",
                "Gordon: Ke = D₁/P₀ + g = (5×1.08)/100 + 8%",
                "Average both for a robust estimate"
            ],
            "formula": r"K_e(CAPM) = 7+1.2\times6 = 14.2\% \quad K_e(Gordon) = \frac{5\times1.08}{100}+8 = 13.4\%"
        }
    }

    sel = st.selectbox("Choose Problem", list(problems.keys()))
    prob = problems[sel]
    st.markdown(f"**Problem:** {prob['q']}")

    ans = st.number_input("Your Answer (%)", value=0.0, key="hint_wacc_ans")
    if st.button("Check Answer"):
        if abs(ans - prob["correct"]) < 0.1:
            st.success(f"✅ Correct! Answer = {round(prob['correct'],4)}%")
            st.balloons()
        else:
            st.error(f"❌ Off by {round(abs(ans-prob['correct']),4)}. Use hints.")

    for i, h in enumerate(prob["hints"], 1):
        if st.checkbox(f"Hint {i}", key=f"wh_{sel}_{i}"):
            st.info(f"💡 {h}")

    if st.checkbox("Show Solution", key=f"ws_{sel}"):
        st.latex(prob["formula"])
        st.success(f"Answer = {round(prob['correct'],4)}%")

# =========================================================
# QUIZ ENGINE
# =========================================================

elif menu == "Quiz Engine":

    st.header("📝 Cost of Capital Quiz Engine")

    difficulty = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])

    if "wc_quiz_gen" not in st.session_state or st.button("🔄 New Question"):
        if difficulty == "Beginner":
            st.session_state.wc_kd = random.choice([8.0, 9.0, 10.0, 11.0])
            st.session_state.wc_tax = random.choice([25.0, 30.0, 35.0])
            st.session_state.wc_type = "kd"
        elif difficulty == "Intermediate":
            st.session_state.wc_ke = random.choice([13.0, 14.0, 15.0])
            st.session_state.wc_kd2 = random.choice([8.0, 9.0, 10.0])
            st.session_state.wc_kp = random.choice([11.0, 12.0])
            st.session_state.wc_we = random.choice([50.0, 60.0, 55.0])
            st.session_state.wc_wd = random.choice([30.0, 35.0])
            st.session_state.wc_tax2 = 30.0
            st.session_state.wc_type = "wacc"
        else:
            st.session_state.wc_d0 = random.choice([4.0, 5.0, 6.0])
            st.session_state.wc_p0 = random.choice([80.0, 100.0, 120.0])
            st.session_state.wc_g = random.choice([7.0, 8.0, 9.0])
            st.session_state.wc_type = "gordon"
        st.session_state.wc_quiz_gen = True

    qtype = st.session_state.wc_type

    if qtype == "kd":
        kd = st.session_state.wc_kd; tax = st.session_state.wc_tax
        correct = kd*(1-tax/100)
        st.markdown(f"**Find after-tax cost of debt:**\n- Pre-tax Kd = {kd}%, Tax Rate = {tax}%")

    elif qtype == "wacc":
        ke = st.session_state.wc_ke; kd2 = st.session_state.wc_kd2
        kp = st.session_state.wc_kp; we = st.session_state.wc_we
        wd = st.session_state.wc_wd; tax2 = st.session_state.wc_tax2
        wp = 100 - we - wd
        correct = we/100*ke + wd/100*kd2*(1-tax2/100) + wp/100*kp
        st.markdown(f"**Find WACC:**\n- Ke={ke}%, Kd={kd2}%, Kp={kp}%, Tax={tax2}%\n- Weights: Equity={we}%, Debt={wd}%, Preference={wp}%")

    else:
        d0 = st.session_state.wc_d0; p0 = st.session_state.wc_p0; g = st.session_state.wc_g
        d1 = d0*(1+g/100)
        correct = d1/p0*100 + g
        st.markdown(f"**Find Cost of Equity (Gordon Growth):**\n- D₀=₹{d0}, P₀=₹{p0}, g={g}%")

    ans = st.number_input("Your Answer (%)", value=0.0, key="wc_quiz_ans")
    if st.button("Submit"):
        if abs(ans - correct) < 0.1:
            st.success(f"✅ Correct! Answer = {round(correct,4)}%")
            st.balloons()
        else:
            st.error(f"❌ Incorrect. Answer = {round(correct,4)}%")

# =========================================================
# EXCEL FORMULA TRAINER
# =========================================================

elif menu == "Excel Formula Trainer":

    st.header("📊 Excel Formula Trainer — Cost of Capital")

    problems = {
        "After-tax Cost of Debt": {
            "desc": "Pre-tax Kd=10%, Tax Rate=30%. Find after-tax Kd.",
            "fn": "=", "answer": "=10%*(1-30%)",
            "hint": "Direct formula: =Kd*(1-tax_rate)"
        },
        "WACC": {
            "desc": "Ke=14%, Kd=10%, Kp=12%, t=30%, We=60%, Wd=30%, Wp=10%",
            "fn": "SUMPRODUCT",
            "answer": "=SUMPRODUCT({0.6,0.3,0.1},{14%,10%*(1-30%),12%})",
            "hint": "=SUMPRODUCT(weights_array, after_tax_costs_array)"
        },
        "YTM (Cost of Debt)": {
            "desc": "Bond: Face=₹1000, Coupon=₹90/yr, 5yr, Price=₹950. Find Kd.",
            "fn": "RATE",
            "answer": "=RATE(5,-90,950,-1000) * (1-30%)",
            "hint": "=RATE(nper, -coupon, price, -face) × (1-tax)"
        },
        "Cost of Equity (Gordon)": {
            "desc": "D₀=₹5, P₀=₹100, g=8%. Find Ke.",
            "fn": "=",
            "answer": "=(5*1.08/100)+8%",
            "hint": "=D1/P0 + g  where D1=D0*(1+g)"
        },
        "CAPM Cost of Equity": {
            "desc": "Rf=7%, Beta=1.2, Rm=13%. Find Ke.",
            "fn": "=",
            "answer": "=7% + 1.2*(13%-7%)",
            "hint": "=Rf + Beta*(Rm-Rf)  — direct formula, no built-in function"
        },
        "MM With Taxes (VL)": {
            "desc": "VU=₹100Cr, Debt=₹40Cr, Tax=30%. Find VL.",
            "fn": "=",
            "answer": "=100 + 30%*40",
            "hint": "VL = VU + t×D"
        }
    }

    sel = st.selectbox("Choose Problem", list(problems.keys()))
    prob = problems[sel]
    st.subheader("Problem"); st.markdown(prob["desc"])
    st.info(f"💡 Hint: `{prob['hint']}`")

    user_inp = st.text_input("Enter Excel Formula")
    if st.button("Validate"):
        if prob["fn"].upper() in user_inp.upper() or (prob["fn"]=="=" and user_inp.startswith("=")):
            st.success(f"✅ Correct! Reference: `{prob['answer']}`")
        else:
            st.error(f"❌ Try using {prob['fn']}")
    if st.checkbox("Show Answer"):
        st.code(prob["answer"], language="excel")

# =========================================================
# FORMULA CHEAT SHEET
# =========================================================

elif menu == "Formula Cheat Sheet":

    st.header("📘 Cost of Capital & WACC — Formula Cheat Sheet")

    formulas = """
COST OF CAPITAL & WACC — COMPLETE FORMULA REFERENCE
=====================================================

──────────────────────────────────────────────────
COST OF DEBT (Kd)
──────────────────────────────────────────────────
1. Simple (at par)
   Kd (after-tax) = Coupon Rate × (1 − t)

2. Approximation Method
   Kd (pre-tax) = [I + (RV−NP)/n] / [(RV+NP)/2] × 100
   Kd (after-tax) = Kd (pre-tax) × (1 − t)
   Excel: =RATE(n, -coupon, NP, -RV) × (1−t)

3. YTM Method (Exact)
   Solve: NP = Σ[I/(1+Kd)^t] + RV/(1+Kd)^n
   Excel: =RATE(n, -I, NP, -RV)

   Where: I = Annual interest, RV = Redemption value
          NP = Net proceeds, n = years, t = tax rate

──────────────────────────────────────────────────
COST OF PREFERENCE SHARES (Kp)
──────────────────────────────────────────────────
4. Irredeemable (Perpetual)
   Kp = Dp / NP × 100
   (NO tax adjustment — dividend is post-tax)

5. Redeemable
   Kp = [Dp + (RV−NP)/n] / [(RV+NP)/2] × 100

──────────────────────────────────────────────────
COST OF EQUITY (Ke)
──────────────────────────────────────────────────
6. CAPM Approach
   Ke = Rf + β × (Rm − Rf) = Rf + β × ERP

7. Gordon Growth Model (DDM)
   Ke = D₁/P₀ + g = D₀(1+g)/P₀ + g
   For new issue: use Net Proceeds instead of P₀

8. Bond Yield + Risk Premium
   Ke = Pre-tax Kd + Risk Premium (3–5%)

9. Retained Earnings Cost
   Same as Ke (opportunity cost of equity)
   Ke(RE) = D₁/P₀ + g  (no flotation cost)
   Ke(new) = D₁/NP + g  (with flotation cost)

──────────────────────────────────────────────────
WACC
──────────────────────────────────────────────────
10. WACC Formula
    WACC = Kd(1−t)×(D/V) + Kp×(P/V) + Ke×(E/V)
    V = D + P + E
    Excel: =SUMPRODUCT(weights, after_tax_costs)

11. Firm Value (Gordon's Perpetuity)
    V = EBIT(1−t) / WACC

──────────────────────────────────────────────────
MODIGLIANI-MILLER THEOREMS
──────────────────────────────────────────────────
12. MM Prop I (No Taxes)
    VL = VU  (capital structure irrelevant)

13. MM Prop II (No Taxes)
    Ke^L = Ke^U + (Ke^U − Kd) × (D/E)
    WACC = Ke^U (constant, unchanged by leverage)

14. MM Prop I (With Taxes)
    VL = VU + t×D  (tax shield has value)

15. MM Prop II (With Taxes)
    Ke^L = Ke^U + (Ke^U − Kd)(1−t) × (D/E)
    WACC falls as debt increases

──────────────────────────────────────────────────
LEVERAGE MEASURES
──────────────────────────────────────────────────
16. Degree of Financial Leverage (DFL)
    DFL = EBIT / (EBIT − Interest)
        = % Change in EPS / % Change in EBIT

17. EBIT-EPS Indifference Point
    (EBIT−I₁)(1−t)/n₁ = (EBIT−I₂)(1−t)/n₂

──────────────────────────────────────────────────
ADJUSTED PRESENT VALUE (APV)
──────────────────────────────────────────────────
18. APV = Base-case NPV (unlevered) + PV(Tax Shield)
    Base NPV: discount FCFs at Ke^U
    PV(TS) = (t × Kd × D) × PVIFA(Kd, n)

──────────────────────────────────────────────────
BETA ADJUSTMENT FOR LEVERAGE
──────────────────────────────────────────────────
19. Unlevered Beta (Hamada)
    βU = βL / [1 + (1−t) × D/E]

20. Re-levered Beta
    βL = βU × [1 + (1−t) × D/E]

──────────────────────────────────────────────────
COMMON RULES TO REMEMBER
──────────────────────────────────────────────────
- Kd < Kp < Ke (always, for same firm)
- After-tax Kd = pre-tax Kd × (1−t)
- Kp has NO tax adjustment (post-tax dividend)
- Use Market Value weights (not Book Value)
- WACC is for firm-level risk projects only
- New equity issue: use Net Proceeds (after flotation)
- Retained earnings: use current market price (no flotation)
- MM (no tax): WACC is constant = Ke^U
- MM (with tax): WACC falls with debt; VL > VU
- Trade-off theory: optimal D/E exists (min WACC)
=====================================================
"""

    st.text_area("Formula Reference", formulas, height=800)
    st.download_button("📥 Download Formula Sheet", data=formulas,
                       file_name="Cost_of_Capital_WACC_Formulas.txt")

# =========================================================
# COMMON MISTAKES
# =========================================================

elif menu == "Common Student Mistakes":

    st.header("⚠️ Common Student Mistakes in Cost of Capital")

    mistakes = pd.DataFrame({
        "Mistake": [
            "Using pre-tax Kd in WACC",
            "Applying tax adjustment to Kp",
            "Using book value weights",
            "Using same Ke for new issue and retained earnings",
            "Forgetting flotation costs in Ke for new issue",
            "Using Rm as ERP in CAPM",
            "Confusing Kd and WACC as project hurdle rate",
            "Not adjusting beta for new project's risk",
            "Using WACC to discount tax shields in APV",
            "Ignoring preference shares in WACC",
            "g ≥ Ke in Gordon Growth Model",
            "Using coupon rate as Kd when bond is at discount/premium",
        ],
        "Correct Approach": [
            "WACC uses Kd × (1−t). Tax deductibility reduces effective debt cost.",
            "Preference dividends are post-tax — Kp has NO tax adjustment.",
            "Use Market Value weights — they reflect true economic proportions.",
            "Retained earnings: Ke=D₁/P₀+g. New issue: Ke=D₁/NP+g (lower NP after flotation).",
            "NP = Issue Price × (1 − Flotation cost %). Use NP, not P₀, for new equity.",
            "ERP = Rm − Rf (excess market return). Never use Rm directly in CAPM.",
            "WACC is the hurdle rate for average-risk projects. Adjust for different risk projects.",
            "Unlever comparable firm's beta, then relever at project D/E. Use pure-play method.",
            "In APV: discount base FCFs at Ke(unlevered). Tax shields discounted at Kd.",
            "If firm has preference shares, their cost must be included with appropriate weight.",
            "Gordon model requires g < Ke strictly. Verify before applying.",
            "When bond is not at par, use YTM method or approximation, not the coupon rate.",
        ]
    })

    st.table(mistakes)

    st.warning("""
**Top 5 Most Tested Mistakes:**
1. Pre-tax vs after-tax Kd — WACC uses after-tax
2. No tax on Kp — preference dividend is post-tax
3. Book value vs market value weights
4. ERP = Rm − Rf (not just Rm)
5. Gordon Growth — g must be strictly less than Ke
""")

# =========================================================
# ADVANCED QUIZ BANK
# =========================================================

elif menu == "Advanced Quiz Bank":

    st.header("📝 Advanced Quiz Bank — Cost of Capital")

    level = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])

    if level == "Beginner":
        st.markdown("""
**Problem:** A firm issues debentures at 12% coupon, face value ₹1,000, at a discount of 5%.
Corporate tax rate = 30%. Redeemable at par after 5 years. Calculate after-tax cost of debt.
""")
        I=120; RV=1000; NP=950; n=5; t=0.30
        kd_pre = (I+(RV-NP)/n)/((RV+NP)/2)*100
        correct = kd_pre*(1-t)

        ans = st.number_input("After-tax Kd (%)", value=0.0, step=0.01, key="aqb_beg_kd")
        if st.button("Evaluate", key="beg_btn"):
            if abs(ans - correct) < 0.1:
                st.success(f"✅ Kd(pre) = {round(kd_pre,4)}% → Kd(after-tax) = {round(correct,4)}%")
                st.balloons()
            else:
                st.error(f"Answer = {round(correct,4)}%")

    elif level == "Intermediate":
        st.markdown("""
**Problem:** Find WACC for a firm with:
- Equity ₹50L (Ke=15%), Debt ₹30L (Kd=11%, t=30%), Preference ₹20L (Kp=13%)
- All at market values.
""")
        we=50/100; wd=30/100; wp=20/100
        correct = we*15 + wd*11*(1-0.3) + wp*13

        ans = st.number_input("WACC (%)", value=0.0, step=0.01, key="aqb_int_wacc")
        if st.button("Evaluate", key="int_btn"):
            if abs(ans-correct) < 0.1:
                st.success(f"✅ WACC = {round(correct,4)}%")
                st.balloons()
            else:
                st.error(f"WACC = {round(correct,4)}%")
                st.info(f"= 0.5×15 + 0.3×11×0.7 + 0.2×13 = {we*15} + {round(wd*11*0.7,4)} + {wp*13}")

    elif level == "Advanced":
        st.markdown("""
**Problem:** A firm (Vu=₹200Cr, all-equity Ke=13%) is considering adding ₹80Cr debt at 9% (tax=30%).
- (a) Find VL using MM with taxes
- (b) Find new Ke for levered firm
- (c) Find WACC of levered firm
- (d) Verify: WACC×VL = EBIT(1-t)
""")
        vu=200; D=80; kd=9; ke_u=13; t=30
        VL = vu + (t/100)*D
        E = VL - D
        ke_l = ke_u + (ke_u-kd)*(1-t/100)*(D/E)
        wacc_l = (D/VL)*kd*(1-t/100) + (E/VL)*ke_l
        ebit_t = wacc_l * VL  # EBIT(1-t) = WACC × VL

        c1,c2,c3,c4 = st.columns(4)
        c1.number_input("(a) VL (₹Cr)", value=0.0, step=0.1, key="aqb_adv_vl")
        c2.number_input("(b) Ke^L (%)", value=0.0, step=0.01, key="aqb_adv_ke")
        c3.number_input("(c) WACC (%)", value=0.0, step=0.01, key="aqb_adv_wacc")
        c4.number_input("(d) EBIT(1-t) (₹Cr)", value=0.0, step=0.1, key="aqb_adv_ebit")

        if st.button("Evaluate", key="adv_btn"):
            a1=st.session_state.aqb_adv_vl; a2=st.session_state.aqb_adv_ke
            a3=st.session_state.aqb_adv_wacc; a4=st.session_state.aqb_adv_ebit
            if all([abs(a1-VL)<0.1, abs(a2-ke_l)<0.1, abs(a3-wacc_l)<0.1, abs(a4-ebit_t)<0.1]):
                st.success(f"✅ VL={round(VL,2)}Cr, Ke^L={round(ke_l,4)}%, WACC={round(wacc_l,4)}%, EBIT(1-t)={round(ebit_t,2)}Cr")
                st.balloons()
            else:
                st.error(f"VL={round(VL,2)}, Ke^L={round(ke_l,4)}%, WACC={round(wacc_l,4)}%, EBIT(1-t)={round(ebit_t,2)}")

# =========================================================
# PROGRESS TRACKER
# =========================================================

elif menu == "Progress Tracker":

    st.header("📈 Student Progress Tracker")

    if "wc_completed" not in st.session_state:
        st.session_state.wc_completed = []
    if "wc_scores" not in st.session_state:
        st.session_state.wc_scores = []

    all_modules = [
        "Cost of Debt (Kd)",
        "Cost of Preference Shares (Kp)",
        "Cost of Equity — CAPM",
        "Cost of Equity — Gordon Growth Model",
        "Cost of Equity — Bond Yield + Risk Premium",
        "WACC: Weighted Average Cost of Capital",
        "Book Value vs Market Value Weights",
        "Marginal vs Historical WACC",
        "Capital Structure & WACC",
        "MM Theorem (No Taxes)",
        "MM Theorem (With Taxes)",
        "Optimal Capital Structure",
        "Financial Leverage & EPS",
        "WACC as Hurdle Rate",
        "Adjusted Present Value (APV)",
        "Sensitivity Analysis of WACC",
    ]

    selected = st.multiselect("Mark completed:", all_modules,
                              default=st.session_state.wc_completed)
    st.session_state.wc_completed = selected

    col1, col2 = st.columns(2)
    with col1:
        topic = st.selectbox("Quiz Topic", ["Kd", "Kp", "Ke (CAPM)", "Ke (Gordon)",
                                             "WACC", "MM Theory", "APV"])
    with col2:
        score = st.number_input("Score (%)", 0, 100, 75, key="wc_score_inp")

    if st.button("Log Score"):
        st.session_state.wc_scores.append({"topic": topic, "score": score})
        st.success("Score logged!")

    st.divider()
    n_done = len(selected); n_total = len(all_modules)
    st.metric("Modules Completed", f"{n_done}/{n_total}")
    st.progress(n_done / n_total)

    # Section progress
    comp_mods = [m for m in selected if "Cost" in m]
    wacc_mods = [m for m in selected if "WACC" in m or "Weight" in m or "Marginal" in m]
    struct_mods = [m for m in selected if "Capital Structure" in m or "MM" in m or "Optimal" in m or "Leverage" in m]
    app_mods = [m for m in selected if "Hurdle" in m or "APV" in m or "Sensitivity" in m]

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Component Costs (5)", f"{len(comp_mods)}/5")
    col2.metric("WACC (3)", f"{len(wacc_mods)}/3")
    col3.metric("Capital Structure (4)", f"{len(struct_mods)}/4")
    col4.metric("Applications (3)", f"{len(app_mods)}/3")

    if st.session_state.wc_scores:
        avg = sum(s["score"] for s in st.session_state.wc_scores) / len(st.session_state.wc_scores)
        st.metric("Average Score", f"{round(avg,1)}%")
        st.dataframe(pd.DataFrame(st.session_state.wc_scores), use_container_width=True)

    if n_done == n_total:
        st.success("🏆 All modules complete!")
        st.balloons()

# =========================================================
# CASE-BASED LEARNING
# =========================================================

elif menu == "Case-Based Learning":

    st.header("📚 Case Study: Reliance Industries — WACC Estimation")

    st.markdown("""
## Background

You are a financial analyst at a Mumbai-based investment bank.
Your task is to estimate the **WACC for Reliance Industries (RIL)**
for use in a DCF valuation model.

---

## Given Data (Approximate — FY2024)

| Parameter | Value |
|---|---|
| Market Cap (Equity) | ₹19,00,000 Crore |
| Total Debt (Market Value) | ₹3,00,000 Crore |
| Preference Share Capital | ₹500 Crore |
| Corporate Tax Rate | 25.17% |
| Beta (5-yr monthly, vs Nifty 50) | 1.05 |
| 10-yr G-Sec Yield | 7.1% |
| Equity Risk Premium (ERP) | 6.0% |
| Average Cost of Debt (pre-tax) | 8.5% |
| Preference Dividend Rate | 11% |
""")

    st.subheader("Step 1: Cost of Equity (CAPM)")

    rf_ril = 7.1; beta_ril = 1.05; erp_ril = 6.0
    ke_ril = rf_ril + beta_ril * erp_ril

    st.info(f"Ke = {rf_ril} + {beta_ril} × {erp_ril} = **{round(ke_ril,4)}%**")

    st.subheader("Step 2: After-tax Cost of Debt")

    kd_ril = 8.5; tax_ril = 25.17
    kd_at_ril = kd_ril * (1 - tax_ril/100)
    st.info(f"Kd(after-tax) = {kd_ril} × (1 − {tax_ril}%) = **{round(kd_at_ril,4)}%**")

    st.subheader("Step 3: Cost of Preference")

    kp_ril = 11.0
    st.info(f"Kp = {kp_ril}% (no tax adjustment)")

    st.subheader("Step 4: Capital Structure Weights")

    eq_ril = 1900000; d_ril = 300000; p_ril = 500
    v_ril = eq_ril + d_ril + p_ril
    we_ril = eq_ril/v_ril; wd_ril = d_ril/v_ril; wp_ril = p_ril/v_ril

    weights_df = pd.DataFrame({
        "Source": ["Equity", "Debt", "Preference"],
        "Market Value (₹ Cr)": [f"{eq_ril:,}", f"{d_ril:,}", f"{p_ril:,}"],
        "Weight (%)": [pct(we_ril*100), pct(wd_ril*100), pct(wp_ril*100)],
        "After-tax Cost (%)": [pct(ke_ril), pct(kd_at_ril), pct(kp_ril)]
    })
    st.table(weights_df)

    st.subheader("Step 5: WACC")

    wacc_ril = we_ril*ke_ril + wd_ril*kd_at_ril + wp_ril*kp_ril

    st.success(f"**WACC = {pct(wacc_ril)}**")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Ke Contribution", pct(we_ril*ke_ril))
    with col2:
        st.metric("Kd Contribution", pct(wd_ril*kd_at_ril))
    with col3:
        st.metric("Kp Contribution", pct(wp_ril*kp_ril))

    st.subheader("Step 6: WACC in Valuation")

    ebit_ril = st.number_input("Estimated EBIT (₹ Cr)", value=150000.0)
    nopat = ebit_ril * (1 - tax_ril/100)
    firm_value = nopat / (wacc_ril/100)

    col1, col2 = st.columns(2)
    with col1:
        st.metric("NOPAT = EBIT(1-t)", f"₹{round(nopat,0):,.0f} Cr")
    with col2:
        st.metric("Implied Firm Value = NOPAT/WACC", f"₹{round(firm_value,0):,.0f} Cr")

    st.info(f"""
**Interpretation:**
- WACC = {round(wacc_ril,4)}% is the minimum return Reliance must earn on all its assets
- Any project earning > {round(wacc_ril,2)}% adds value to shareholders
- This WACC is used as the discount rate in RIL's DCF model
""")
