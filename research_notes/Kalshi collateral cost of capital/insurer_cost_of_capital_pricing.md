# How insurers, reinsurers and US crop insurers hold capital and charge for it (baseline for comparing Kalshi's full collateralization)

Research date: 2026-11-28. Verification tags used below:

- **[opened]** = the page or PDF text was read in this session.
- **[snippet]** = taken from a search-result summary only; the page itself was not opened. Treat as unverified until checked.
- **[calc]** = my arithmetic on cited numbers.

Dollar figures are US dollars. "CoC" = cost of capital, "CoE" = cost of equity, "EL" = expected loss, "NPW" = net premiums written, "AIP" = Approved Insurance Provider, "SRA" = Standard Reinsurance Agreement.

---

## 1. How a premium is built up, and the cost-of-capital method (regulatory and actuarial standards)

### Takeaway
Actuarial pricing is premium = expected loss + expenses + a profit or risk margin, and the standard way to size the margin is cost-of-capital rate x capital the contract ties up x time held. The regulatory cost-of-capital rates are spreads over risk-free: 6% under Solvency II and the Swiss Solvency Test, cut to 4.75% in the EU from 30 January 2027 and to 4% in the UK from 31 December 2023.

### Cited Findings

**The basic build-up**

- The Casualty Actuarial Society ratemaking text states the "fundamental insurance equation": Premium = Losses + LAE + UW Expenses + UW Profit. It says rates should be set "so that the premium is expected to cover all costs and achieve the target underwriting profit", and that deriving the profit provision from investment income and a target return on equity is outside the text's scope. [opened] — [Werner and Modlin, Basic Ratemaking, CAS, ch. 1](https://www.casact.org/sites/default/files/old/studynotes_werner_modlin_ratemaking.pdf)
- The World Bank's index-insurance guide uses the same structure for weather contracts: "Premium = Expected Loss + Risk Margin + Administrative Costs". The risk margin "corresponds to a capital reserve charge required to underwrite the risk at a target level for the business", and a "sensible pricing methodology uses a risk measure such as the value at risk (VaR)", "often set at 99 percent". (2011, Box 5.3) [opened] — [World Bank, Weather Index Insurance for Agriculture, 2011](https://documents1.worldbank.org/curated/en/590721468155130451/pdf/662740NWP0Box30or0Ag020110final0web.pdf)

**Cost-of-capital method in regulation**

- Solvency II (EU): the risk margin cost-of-capital rate is cut from 6% to 4.75% by Directive (EU) 2025/2. The Directive took effect 28 January 2025, must be transposed by 29 January 2027, and applies from 30 January 2027. (Article dated 7 October 2026.) [opened] — [William Fry, Solvency II reform key changes](https://www.williamfry.com/knowledge/solvency-ii-reform-key-changes/); transposition by end of January 2027 also in [Arthur Cox](https://arthurcox.com/insights/eu-publishes-amendments-to-solvency-ii-and-irrd) [opened]; primary text at [EUR-Lex, Directive (EU) 2025/2](https://eur-lex.europa.eu/eli/dir/2025/2/oj) (page returned empty to my fetch, so the article number and wording are not quoted here).
- The 6% rate is a spread above the risk-free rate, set in Delegated Regulation (EU) 2015/35 Article 39; the risk margin formula in Article 37 is RM = CoC x sum over future years t of SCR(t) / (1 + r(t+1))^(t+1), where SCR(t) is the capital required to run off the liabilities. Not re-fetched this session; stated from the regulation as I know it, so verify before quoting. — [EUR-Lex, Delegated Regulation (EU) 2015/35](https://eur-lex.europa.eu/eli/reg_del/2015/35/oj)
- The EU reform also adds a time-dependent "lambda" factor of 97.5% per year, and S&P estimated a roughly 30% fall in the risk margin from the rate cut and lambda together. [snippet] — [S&P Global Ratings, 10 June 2024](https://spglobal.com/ratings/en/research/articles/240610-solvency-ii-update-offers-eu-insurers-80-billion-in-capital-relief-13134461). The rate cut alone lowers the margin by 1 - 4.75/6 = 21%. [calc]
- The European Commission adopted amendments to the Solvency II Delegated Regulation, reported in a March 2026 update. [snippet] — [Debevoise, March 2026](https://www.debevoise.com/insights/publications/2026/03/european-commission-adopts-amendments-to-the-solve)
- UK (Solvency UK): the cost-of-capital rate fell from 6% to 4% for life and non-life business, with a risk-tapering factor of 0.9 and a 0.25 floor for life business, in force 31 December 2023. The PRA expected the risk margin to fall about 60-65% for life insurers and about 30% for non-life insurers. [snippet] — [Norton Rose Fulbright, Ten things you need to know about Solvency UK](https://www.nortonrosefulbright.com/en/knowledge/publications/8dc84382/ten-things-you-need-to-know-about-solvency-uk)
- Swiss Solvency Test: the market value margin is the present value of future required capital multiplied by a cost-of-capital factor "currently set to 6%" (2006 regulator paper); the IMF's 2019 review describes it as 6 percent above the risk-free rate. [snippet] — [Swiss regulator, SST cost of capital paper, 2006](https://finma.ch/FinmaArchiv/bpv/download/f/SST_SwissCostofCapital_20060328.pdf); [IMF, 2019](https://www.imf.org/-/media/files/publications/cr/2019/1cheea2019005.pdf.md)
- IFRS 17 risk adjustment in practice: an international general-insurance survey (launched early 2024, final report July 2025, 34 jurisdictions) found close to 90% of respondents used a confidence-level approach and about 10% a cost-of-capital approach. The average gross risk adjustment was 7.9% of discounted cash flows, with a range of 0% to 35%. Smaller Australian insurers typically chose a 75% confidence level; larger listed ones favoured cost of capital. No cost-of-capital rates are stated. [opened] — [Actuaries Institute Australia, 29 August 2025](https://www.actuaries.asn.au/research-analysis/australian-perspective-astin-ifrs-17-actuarial-best-practice-survey)

**Casualty Actuarial Society literature**

- Kreps (1990) derives a reinsurer's risk load from the return required on the extra ("marginal") surplus a contract needs. Surplus supporting a book is V = zS - R (z = a tail percentile multiple, S = standard deviation, R = expected return); "if the distribution is Normal, then a z of 3.1 is a 1/1000 probability". The risk load is r = [yz/(1+y)](S' - S), where y is the required yield on marginal surplus, and the premium is P = mean loss + reluctance x standard deviation + expenses. The yield y "must be (at least) equal to the rate in the capital markets, otherwise management might as well simply invest this surplus". For high excess layers "the mean loss will be a small part of the premium, and the contribution from the risk load will be the most significant". (Proceedings of the CAS LXXVII, pp. 196-199) [opened] — [Kreps 1990](https://www.casact.org/sites/default/files/database/proceed_proceed90_90196.pdf)
- Goldfarb's CAS study note defines RAROC = income / risk-adjusted capital and works a pricing example with a 15% RAROC target: treat allocated capital as "required capital" and the 15% target as the "per unit cost of capital", so the dollar cost of capital (15% x $4,255,340 in the example) "is the amount of expected economic profit that would have to be incorporated into the premium". (Revised October 2010, section 6) [opened] — [Goldfarb, Risk-Adjusted Performance Measurement for P&C Insurers](https://www.casact.org/sites/default/files/database/studynotes_goldfarb8.2.pdf)
- Mango (1998) applies Kreps's marginal-surplus method to property catastrophe risk loads and notes order-dependency problems when it is applied contract by contract at renewal. [snippet] — [Mango, PCAS 1998](https://www.casact.org/pubs/proceed/proceed98/980157.pdf)
- Myers and Read (2001, Journal of Risk and Insurance 68(4)) allocate capital across lines using option pricing, so that each line's marginal contribution to the value of the insurer's default option is equal; a later note found the allocation unstable for a realistically sized P&C portfolio. [snippet] — [CAS abstract, Myers and Read](https://www.casact.org/abstract/capital-allocation-insurance-companies-0); [CAS abstract, note on the formula](https://casact.org/abstract/note-myers-and-read-capital-allocation-formula-0)
- Zanjani (2002, Journal of Financial Economics 65(2)): when capital is costly and solvency matters to buyers, price differences across markets trace to differences in the capital required at the margin, and "capital costs have significant effects on catastrophe insurance markets because of high marginal capital requirements". [snippet] — [CAS abstract, Zanjani](https://www.casact.org/abstract/pricing-and-capital-allocation-catastrophe-insurance)
- Robbin, "The Underwriting Profit Provision" (CAS study note) and Mango, "Insurance Capital as a Shared Asset" (2005) exist at the URLs given; their text was not machine-readable or not opened in this session, so no content is cited from them. — [Robbin](https://www.casact.org/sites/default/files/database/studynotes_robbin9.pdf); [Mango 2005, CAS abstract](https://www.casact.org/abstract/insurance-capital-shared-asset)

### Inferences
- Every framework above prices capital as a spread over risk-free multiplied by capital held multiplied by time. The capital itself is assumed to be invested and to earn the risk-free rate; only the spread is a cost. This matters for the Kalshi comparison: if posted collateral earns interest, the cost of full collateralization is the spread, not the whole hurdle rate.
- The regulatory spread has moved down, not up: 6% (2015), 4% in the UK (end 2023), 4.75% in the EU (from 30 January 2027). A defensible "regulatory" range for the spread over risk-free is 4% to 6%.
- Kreps's formula shows why capital charges are contract-specific: the load rises with the contract's correlation to the existing book. A weather contract that is uncorrelated with an insurer's other business needs little marginal capital; one that duplicates existing exposure needs a lot.

### Gaps
- Could not open the EUR-Lex text of Directive (EU) 2025/2 to quote the amended Article 77 wording, the lambda parameters, or any review clause for the 4.75% rate.
- No source found for the cost-of-capital rates insurers actually use in IFRS 17 risk adjustments (the 6% Solvency II rate is often reused, but I found no survey figure).
- Content of Robbin's and Mango's (2005) papers not verified in this session.

---

## 2. Empirical cost of equity, WACC and ROE targets for P&C insurers and reinsurers, 2024-2026

### Takeaway
Estimates of what insurer capital must earn run from about 6% (Damodaran's CAPM figure for US P&C, January 2026) through 7-8% (Swiss Re, AM Best) to 9.7-10.5% (Guy Carpenter for reinsurers), which is roughly 2 to 6 percentage points over risk-free. Achieved returns in 2023-2025 were far higher (reinsurers 16-22%, US P&C return on surplus 12.6-15.2%), and stated targets sit in the low-to-mid teens.

### Cited Findings

**Risk-free benchmarks (primary, US Treasury daily par yield curve)**

- 3-month Treasury: average 5.18% in 2024, 4.21% in 2025, 3.87% in 2026 through 27 November; 4.35% on 27 November 2026. 10-year Treasury: average 4.21% in 2024, 4.29% in 2025, 4.56% in 2026 through 27 November; 4.94% on 27 November 2026. Year-end values: 31 December 2024, 3-month 4.37% and 10-year 4.58%; 31 December 2025, 3-month 3.67% and 10-year 4.18%. [opened; averages are calc from the daily CSVs] — [US Treasury daily par yield curve rates, 2026 CSV](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/2026/all?type=daily_treasury_yield_curve&field_tdr_date_value=2026&page&_format=csv) (2024 and 2025 from the same endpoint with the year changed)

**Cost of equity and WACC estimates**

- Damodaran, US data as of January 2026: Insurance (Prop/Cas.), 57 firms, beta 0.48, cost of equity 6.11%, equity share of capital 87.09%, cost of capital 5.78%. Insurance (General), 21 firms, beta 0.67, cost of equity 6.95%, cost of capital 6.34%. Reinsurance, 1 firm only, beta 0.58, cost of equity 6.54%. Total market, beta 0.91, cost of equity 8.02%, cost of capital 6.96%. The page does not state the risk-free rate or equity risk premium. [opened] — [Damodaran, Cost of Equity and Capital (US)](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/wacc.html)
- Guy Carpenter reinsurance composite (July 2026 renewal report, via trade press): ROE 21.9% (2023), 16.4% (2024), 18.9% (2025), 16.6% (2026 estimate), 15.6% (2027 estimate). Cost of equity 10.6% (2023), 10.2% (2024), 9.7% (2025), 10.5% (2026). [opened] — [Reinsurance News, 30 June 2026](https://www.reinsurancene.ws/guy-carpenter-expects-reinsurance-industry-to-generate-roe-of-16-6-in-2026/)
- Guy Carpenter's own chart a year earlier (estimates at 16 June 2025) showed ROE 21.9% (2023), 16.4% (2024), 15.3% (2025 estimate) against cost of equity 10.2% (2024) and 9.0% (2025 estimate). The 2025 ROE estimate was revised up over the following year. [opened] — [Guy Carpenter, Reinsurer Returns Projected to Remain Strong](https://www.guycarp.com/content/dam/guycarp-rebrand/insights-images/renewal-hub/7-1-25/ROE-COE-Mid-Year-7-2025.pdf)
- Aon (April 2026 Reinsurance Market Dynamics, via trade press): global reinsurer capital a record $785 billion at end-2025 ($649 billion traditional, $136 billion alternative); average reinsurer ROE 17% in 2025, "roughly double the cost of equity"; combined ratio 88.5% in 2025 for 18 reinsurers (90.1% in 2024). [opened] — [Reinsurance News, 1 April 2026](https://www.reinsurancene.ws/new-highs-for-traditional-alternative-takes-global-reinsurer-capital-to-record-785bn-aon/)
- AM Best: reinsurers' weighted average cost of capital 8.1% in 2023, 7.66% in 2024, 6.66% in the first quarter of 2025. Median cost of capital 7.5% under CAPM versus 16.0% under AM Best's more conservative market-derived model. [snippet] — [Insurance Journal, 8 September 2025](https://www.insurancejournal.com/news/international/2025/09/08/838195.htm); [Carrier Management, 5 September 2025](https://www.carriermanagement.com/features/2025/09/05/279159.htm)
- Swiss Re Institute (sigma, July 2026): global P&C ROE about 14% in 2025 against a cost of capital of 7.5%; 2015-2024 average ROE 7.1%; ROE forecast 11.4% in 2026 and 7.7% by 2028. A separate sigma puts non-life cost of capital at about 7.3%. [snippet] — [Insurance Business, sigma coverage](https://www.insurancebusinessmag.com/reinsurance/news/breaking-news/swiss-re-sigma-flags-growth-recovery-but-tighter-reinsurer-margins-597829.aspx); [Artemis, sigma coverage](https://www.artemis.bm/news/pc-soft-market-deepens-but-profitability-cushion-will-gradually-erode-swiss-re/)
- GAO's "market-based" return on equity for crop insurers (average of CAPM and discounted cash flow, the method of a 2009 USDA-commissioned Milliman study): 10.2% for 2003-2022 and for 2016-2022; single-year values over 2009-2022 ranged from 8.8% (2013 and 2015) to about 11.5% (the report's text is inconsistent on whether the high was 11.5% or 11.6%). The 2009 study found 12.8% for 1989-2008; GAO's 2017 update found 11.0% for 1996-2015. [opened] — [GAO-24-106086, published late 2023, Table 1 and notes](https://www.gao.gov/assets/d24106086.pdf)
- Cummins and Phillips (2005): Fama-French three-factor estimates of P&C insurers' cost of equity are "significantly higher" than CAPM estimates, and cost of equity differs significantly across lines. [snippet] — [Journal of Risk and Insurance 72(3)](https://ideas.repec.org/a/bla/jrinsu/v72y2005i3p441-478.html)

**Achieved returns and targets**

- US P&C industry return on surplus: 5.9% (2021), 3.7% (2022), 8.5% (2023), 15.2% (2024), 12.6% (2025). [opened] — [NAIC, 2025 Full Year Results, p. 1](https://content.naic.org/sites/default/files/2025-annual-property-and-casualty-and-title-insurance-industries-analysis-report.pdf)
- Swiss Re keeps a multi-year IFRS ROE target of more than 14% (targets announced 5 December 2025); its 2025 ROE was 19.6%. Munich Re's 2025 ROE was 18.3%; Travelers reported a 21% ROE for 2025. [snippet] — [Swiss Re press release, 5 December 2025](https://www.swissre.com/media/press-release/pr-20251205-swiss-re-targets-2026.html); [Insurance Business, European reinsurers](https://www.insurancebusinessmag.com/reinsurance/news/breaking-news/europes-top-reinsurers-hit-196-roe-while-conditions-weaken-in-2026-569306.aspx)
- The federal crop program's negotiated target is 14.5% on retained premium (see section 5). [opened] — [GAO-24-106086](https://www.gao.gov/assets/d24106086.pdf)

### Inferences
- Damodaran's rows imply a risk-free rate of about 4.0% and an equity risk premium of about 4.4% (solving the CAPM line through the P&C and total-market rows; the general-insurance and reinsurance rows fit the same line). On that basis the P&C cost of equity is about 2.1 points over risk-free and general insurance about 3.0 points. [calc]
- Guy Carpenter's 9.7-10.5% cost of equity against a 10-year Treasury of 4.2-4.9% is a spread of roughly 5 to 6 points. The regulatory spread is 4-6 points (section 1). GAO's 10.2% against Treasury yields of the period is similar.
- A defensible range for the required return on insurer equity in 2024-2026 is therefore about 6% to 10.5% in total, or about 2 to 6 points over risk-free. The low end is a pure CAPM number for diversified shareholders; the high end is what brokers and regulators use. AM Best's 16% market-derived figure is an outlier on the high side.
- Realized ROEs of 13-22% in 2023-2025 are a hard-market peak, not the required return. Swiss Re's own ten-year average of 7.1% (2015-2024) is close to its 7.5% cost-of-capital estimate.

### Gaps
- No numeric cost-of-equity estimates from Cummins and Phillips (2005) were retrieved; only the qualitative result.
- Aon's own numeric cost-of-equity estimate was not confirmed (only "roughly double").
- Swiss Re sigma, AM Best and company ROE figures are from search summaries of trade press; the underlying reports were not opened.
- Damodaran's page does not state the risk-free rate and equity risk premium behind the table; the implied values above are my back-solve.

---

## 3. How much capital insurers hold: versus premium, versus limits, and the diversification effect

### Takeaway
US P&C insurers hold about $1.30 of surplus per $1 of annual net premium (net writings leverage 77.3% in 2025), sized to a portfolio tail percentile (99.5% to 99.99% over one year), not to the sum of policy limits. I found no published industry figure for capital as a percent of aggregate limit; the only clean benchmarks are 100% for collateralized reinsurance and catastrophe bonds, and group-level diversification benefits of roughly 25-35%.

### Cited Findings

**Capital versus premium**

- US P&C industry, 2025: net premiums written $976.8 billion; policyholders' surplus $1,266 billion (a record); net writings leverage 77.3%, and it "has been near or below 80% for over fifteen years". Loss and LAE reserves $1.03 trillion; reserve leverage 81.5%. [opened] — [NAIC, 2025 Full Year Results, pp. 1, 4, 9](https://content.naic.org/sites/default/files/2025-annual-property-and-casualty-and-title-insurance-industries-analysis-report.pdf)
- AM Best's count for 2025 (about 96% of the industry): net premiums written $940.7 billion, surplus $1.19 trillion. [snippet] — [Captive.com, AM Best 2025 results](https://www.captive.com/news/us-pandc-underwriting-income-surges-to-609-billion-in-2025)
- US professional reinsurers (21 companies), 2025: surplus $66.5 billion; return on surplus 7.9%. [opened] — [NAIC, 2025 Full Year Results, pp. 10-12](https://content.naic.org/sites/default/files/2025-annual-property-and-casualty-and-title-insurance-industries-analysis-report.pdf)
- Regulatory outer bounds used by USDA for crop insurers (NAIC IRIS ratios): gross premium written to surplus below 900%, net premium written to surplus below 300%, risk-based capital ratio above 200%. [opened] — [7 CFR 400.162(b), 2025 edition](https://www.govinfo.gov/content/pkg/CFR-2025-title7-vol6/pdf/CFR-2025-title7-vol6-part400-subpartL.pdf)
- A 2009 USDA-commissioned study found the P&C industry premium-to-equity ratio averaged 130% over 1989-2009 and 121% over 2001-2009. [opened] — [GAO-24-106086, Appendix III](https://www.gao.gov/assets/d24106086.pdf)

**How required capital is set**

- NAIC risk-based capital is "a statutory minimum level of capital", not a target. With total adjusted capital at 300% or more of authorized control level there is no intervention; 200-300% triggers a trend test; below 200% brings interventions; below 70% the regulator must take control. The P&C formula allows for diversification and includes catastrophe risk. (Page updated 30 June 2026.) [opened] — [NAIC, Risk-Based Capital](https://content.naic.org/insurance-topics/risk-based-capital)
- Solvency II sets the Solvency Capital Requirement as a value-at-risk at 99.5% confidence over one year. [snippet] — [Skadden, Guide to Solvency II, ch. 8, June 2024](https://skadden.com/insights/publications/2024/06/the-standard-formula-a-guide-to-solvency-ii-chapter-8)
- S&P's insurer capital model (criteria finalized 15 November 2023) calibrates to 99.5%, 99.8%, 99.95% and 99.99% confidence levels; 99.5% corresponds to a 1-in-200-year loss over one year. S&P says rated European insurers in aggregate are capitalized at the 99.99% level. [snippet] — [S&P, Insurer Risk-Based Capital Adequacy criteria](https://spglobal.com/ratings/en/research/articles/231115-criteria-insurance-general-insurer-risk-based-capital-adequacy-methodology-and-assumptions-12862217); [S&P, April 2025 implementation review](https://spglobal.com/ratings/en/research/articles/250422-insurance-capital-adequacy-criteria-implementation-resulted-in-further-buffers-against-market-volatility-13451780)
- AM Best's BCAR compares available capital with required capital at 95%, 99%, 99.5% and 99.6% value-at-risk; "strongest" requires a BCAR above 25 at the 99.6% level. [snippet] — [AM Best rating report example (Hannover Re)](https://corporate-design.hannover-re.com/509792/a-m-best-rating-report-hannover-re.pdf)

**Diversification**

- Hannover Re cites an average 34% diversification benefit across its main risk categories (investor day, 9 October 2025). [snippet] — [Hannover Re, Insights into P&C reinsurance](https://assets.hannover-re.com/asset/533267266226/document_nmumcq3uq56mh30c1gibuuj426)
- Swiss Re management said combining its three businesses lets the group hold "around 25%-30% less capital than individual components would require". [snippet, from a conference transcript summary] — [Investing.com transcript summary](https://www.investing.com/news/transcripts/swiss-re-at-deutsche-bank-virtual-investor-conference-capital-strength-in-focus-93CH-5022752)
- The World Bank's Indian weather-insurance study recommends pricing the capital charge at portfolio level: estimate "the total cost of acquiring risk capital to withstand, for example a 1-in-200 year event, and then spread that cost across products", because a per-product charge "does not allow for the level of diversification in the portfolio". [opened] — [World Bank Policy Research Working Paper 5985, 2012, pp. 12-13](https://documents1.worldbank.org/curated/en/693741468269445619/pdf/WPS5985.pdf)

**The fully collateralized end of the reinsurance market**

- Alternative (third-party, largely collateralized) capital was $136 billion of $785 billion global reinsurer capital at end-2025, about 17%. [opened; share is calc] — [Reinsurance News, 1 April 2026](https://www.reinsurancene.ws/new-highs-for-traditional-alternative-takes-global-reinsurer-capital-to-record-785bn-aon/)
- Collateralized reinsurers that use a rated "fronting" insurer pay fronting fees of 5-15% of premium, depending on the leverage sought. [snippet] — [AM Best, Rating Collateralized Reinsurers](https://news.ambest.com/articlecontent.aspx?refnum=287708&altsrc=43)
- Catastrophe bond market at 30 October 2026 (Plenum, via Artemis): risk spread 4.33%, expected loss 2.55%, total yield 8.41%, implying a collateral yield of about 4.08%. [opened] — [Artemis, 5 November 2026](https://www.artemis.bm/news/cat-bond-risk-spreads-fall-to-lowest-level-since-2017-as-tightening-continued-in-october-plenum/)

### Inferences
- Surplus per dollar of annual net premium is 1/0.773 = about $1.29 for the US P&C industry in 2025. [calc]
- Capital relative to limits is much smaller than capital relative to premium for an ordinary book, because premium is a small fraction of limit. For a contract with premium rate q (premium per $1 of limit), surplus of 1.29 x premium is 1.29q of limit: about 1.3% of limit at a 1% rate, about 13% at a 10% rate. This is my arithmetic on the industry-average leverage, not a published statistic. [calc]
- Illustrative statistics of diversification (my calculation, normal approximation, not from a source): for n independent contracts each paying $1 with probability p, capital at a 99.5% level is about 2.58 x sqrt(n x p x (1-p)), so capital per dollar of aggregate limit is 2.58 x sqrt(p(1-p)/n). With p = 0.2 that is about 10% of limit for n = 100 and about 1% for n = 10,000. For n contracts on the same event (perfect correlation), required capital is the full limit less premium, regardless of n.
- This is the crux for weather cover. Contracts on the same city and month are one event. Capital relief comes only from spreading across months, regions and unrelated lines, which is why reinsurers and catastrophe-bond investors, not single-line carriers, hold weather and catastrophe risk.
- Full collateralization is already a normal form of capital for catastrophe risk (about 17% of reinsurer capital). Its investors accept it because collateral sits in money-market assets and earns the short rate; their compensation for risk is the spread.

### Gaps
- No published figure found for insurer capital as a percent of total policy limits written, for either a diversified book or a catastrophe or weather book.
- No EIOPA statistic retrieved for the standard-formula diversification benefit as a share of SCR.
- No quantified comparison found of capital per dollar of limit for a rated reinsurer versus a collateralized vehicle; sources agree only qualitatively that a rated balance sheet supports more limit per dollar.
- NAIC industry-aggregate RBC ratio for P&C not retrieved.

---

## 4. Float and timing: what is true and false in "traditional insurers do not tie up capital"

### Takeaway
The claim is half right. An insurer does not post the full limit of each policy, it collects premium up front, and both capital and float stay invested (US P&C yield about 3.6% in 2025). But it does hold capital (about 1.3x annual premium), that capital must earn its cost, and for short-tail weather and crop business the float is small or absent.

### Cited Findings
- US P&C investment yield (NAIC summary table): 2.58% (2021), 3.23% (2022), 3.20% (2023), 3.65% (2024), 3.56% (2025). The report's text says the 2025 yield was "0.1-points lower at 3.7%", which does not match the table to one decimal; the table values are used here. [opened] — [NAIC, 2025 Full Year Results, pp. 1, 7](https://content.naic.org/sites/default/files/2025-annual-property-and-casualty-and-title-insurance-industries-analysis-report.pdf)
- Net investment income earned was $88.9 billion in 2025 ($85.3 billion in 2024), 58.3% of it from bonds. Bonds were about half of cash and invested assets at end-2025, "nearly all investment grade". [opened] — [NAIC, 2025 Full Year Results, p. 7](https://content.naic.org/sites/default/files/2025-annual-property-and-casualty-and-title-insurance-industries-analysis-report.pdf)
- Underwriting result: gains of $68.7 billion (2025) and $25.3 billion (2024), losses of $19.7 billion (2023) and $24.7 billion (2022). Combined ratios 99.6% (2021), 102.5% (2022), 101.7% (2023), 96.9% (2024), 92.9% (2025). Net income $150.6 billion in 2025. [opened] — [NAIC, 2025 Full Year Results, p. 1](https://content.naic.org/sites/default/files/2025-annual-property-and-casualty-and-title-insurance-industries-analysis-report.pdf)
- The federal funds target range was 3.50% to 3.75% from 10 December 2025, and the Fed held at its April 2026 meeting. [opened] — [NAIC, 2025 Full Year Results, p. 7](https://content.naic.org/sites/default/files/2025-annual-property-and-casualty-and-title-insurance-industries-analysis-report.pdf)
- Short-term risk-free yields available on cash collateral: 3-month Treasury averaged 5.18% (2024), 4.21% (2025), 3.87% (2026 to 27 November). [opened; calc] — [US Treasury daily par yield curve rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/2026/all?type=daily_treasury_yield_curve&field_tdr_date_value=2026&page&_format=csv)
- Crop insurers get little float: "Since premiums for MPCI are not due until the end of the insurance period, AIPs are significantly constrained in their ability to generate investment income as an additional source of revenue". (AM Best, July 2025) [opened] — [AM Best, US Crop Insurance Writers Benefit as Weather Impacts Ease, p. 7](https://web.ambest.com/docs/default-source/events/market-segment-report---us-crop-insurance-writers-benefit-as-weather-impacts-ease.pdf?sfvrsn=d22a909_1)
- GAO makes the same point from the other side: crop insurers earned operating ratios comparable to P&C insurers "with much less investment profit, an indication of lower capital requirements". [opened] — [GAO-24-106086, Appendix III](https://www.gao.gov/assets/d24106086.pdf)
- Catastrophe-bond collateral earned about 4.08% at 30 October 2026, on top of which investors received a 4.33% risk spread. [opened] — [Artemis, 5 November 2026](https://www.artemis.bm/news/cat-bond-risk-spreads-fall-to-lowest-level-since-2017-as-tightening-continued-in-october-plenum/)

### Inferences
- Size of the invested pool: net investment income of $88.9 billion at a 3.56% yield implies roughly $2.5 trillion of invested assets, about twice surplus ($1.27 trillion). So roughly half of what the industry invests is policyholder money (reserves and unearned premium), which is the float. [calc]
- Investment income was 9.3% of earned premium in 2025 ($88.9 billion / $958.7 billion). The five-year average combined ratio for 2021-2025 is 98.7%, an average underwriting margin of only 1.3% of premium. Over a cycle, US P&C insurers have paid for their capital mostly out of investment income on float and surplus, not out of underwriting margin. [calc]
- Required profit per dollar of premium: at $1.29 of surplus per $1 of premium and a required return of 6.1% to 10%, shareholders need 7.9% to 12.9% of premium per year after tax. The five-year average return on surplus (2021-2025) was 9.2%. [calc]
- What is true in the teammate's claim: (a) no policy-by-policy posting of the full limit; (b) premium arrives before claims, so the insurer is funded by customers for part of the period; (c) the capital that is held is invested freely, in bonds and equities, not frozen in cash.
- What is false or incomplete: (a) capital is held, at more than a year's premium on average; (b) it is not free, and its cost is in the premium; (c) the float advantage is large only for long-tail lines. A one-month rainfall contract or a crop policy billed after the season generates almost none; (d) for a single correlated weather event, the tail the capital must cover approaches the full limit, so the gap between "insurer capital" and "full collateral" narrows unless the risk sits inside a much larger diversified book.
- Whether Kalshi collateral earns interest for the party posting it is outside this note; it decides whether the cost of full collateral is the spread (2-6 points a year) or the whole required return (6-10.5% a year).

### Gaps
- No source retrieved for the split of invested assets between surplus and policyholder float, or for float duration by line; the "about half" figure is my back-of-envelope.
- No 2026 full-year investment yield yet (2026 statutory data not published at the research date).

---

## 5. US federal crop insurance: AIP capital rules, federal reinsurance, target and actual returns, premium timing

### Takeaway
AIPs must hold surplus of at least twice their maximum possible underwriting loss after federal and private reinsurance, and the SRA caps their share of losses so tightly that this is a small fraction of the liability they write. The 2011 SRA targets a 14.5% return on retained premium; GAO measured 16.8% actual for 2011-2022 against a 10.2% market-based benchmark. Farmers pay late (for PRF the bill date is 1 September, with premium netted against indemnities), so AIPs get essentially no float.

### Cited Findings

**Capital and surplus rules**

- To hold a reinsurance agreement a company must "have surplus, as reported in its most recent Annual or Quarterly Statutory Financial Statement, that is at least equal to twice the MPUL amount for the Company's estimated retained premium submitted in its plan of operation". [opened] — [7 CFR 400.164(c), 2025 edition](https://www.govinfo.gov/content/pkg/CFR-2025-title7-vol6/pdf/CFR-2025-title7-vol6-part400-subpartL.pdf)
- "MPUL means the maximum possible underwriting loss that a Company can sustain on policies it intends to reinsure after adjusting for the effect of any Reinsurance Agreement and any private reinsurance, as evaluated by FCIC." [opened] — [7 CFR 400.161](https://www.govinfo.gov/content/pkg/CFR-2025-title7-vol6/pdf/CFR-2025-title7-vol6-part400-subpartL.pdf)
- Eighteen qualification ratios must be explained if breached, including gross premium to surplus below 900%, net premium to surplus below 300%, investment yield 3.0% to 6.5%, combined ratio below 115%, return on surplus above -5%, and risk-based capital ratio above 200%. The subpart applies to the 2019 and later reinsurance years (83 FR 51302, 11 October 2018). [opened] — [7 CFR 400.162](https://www.govinfo.gov/content/pkg/CFR-2025-title7-vol6/pdf/CFR-2025-title7-vol6-part400-subpartL.pdf); also [Cornell LII](https://www.law.cornell.edu/cfr/text/7/400.162)
- GAO: "crop insurance has a relatively low capital requirement in comparison to other property and casualty insurance", because of "the reinsurance arrangement with the federal government". Current equity data are not public; earlier RMA analyses found the crop premium-to-equity ratio averaged 131% over 1989-2008 and 115% over 2001-2008. [opened] — [GAO-24-106086, pp. on capital requirements and footnote 50](https://www.gao.gov/assets/d24106086.pdf)

**How federal reinsurance cuts the capital need**

- Companies place each policy in the Assigned Risk Fund (they keep a 20% interest; at most 75% of a company's premium in a state; includes stop-loss cover) or the Commercial Fund (they must keep at least 35%). Commercial Fund terms are less generous in the five historically most profitable states (Illinois, Indiana, Iowa, Minnesota, Nebraska). A net book quota share cedes a further 6.5% of premium and gains or losses to USDA. [opened] — [GAO-24-106086, footnotes 20-21](https://www.gao.gov/assets/d24106086.pdf)
- Gain and loss sharing by state loss ratio, as shown in AM Best's appendix chart of the 2025 SRA. The text extraction of the chart was jumbled; the mapping of percentages to bands below is my reading and should be checked against the chart (p. 19) or SRA Section II before use. [opened, mapping unverified] — [AM Best, US Crop Insurance market segment report, Appendix](https://web.ambest.com/docs/default-source/events/market-segment-report---us-crop-insurance-writers-benefit-as-weather-impacts-ease.pdf?sfvrsn=d22a909_1)

| State loss ratio | Company share, Commercial Fund Group 1 | Company share, Commercial Fund Groups 2 and 3 | Company share, Assigned Risk Fund |
|---|---|---|---|
| Losses, 100% to 160% | 65% | 42.5% | 7.5% |
| Losses, 160% to 220% | 45% | 20% | 6% |
| Losses, 220% to 500% | 10% | 5% | 3% |
| Losses above 500% | 0% | 0% | 0% |
| Gains, 65% to 100% | 75% | 97.5% | 22.5% |
| Gains, 50% to 65% | 40% | 40% | 13.5% |
| Gains, below 50% | 5% | 5% | 3% |

- From 2011 through 2022 companies retained about 79% of total premiums and earned a net underwriting gain of $17.2 billion on them, while the government had a net underwriting loss of $1.2 billion on the premiums ceded to it. [opened] — [GAO-24-106086](https://www.gao.gov/assets/d24106086.pdf)
- Private reinsurance on top: in 2022 documents, 11 of 13 companies ceded part of their retained premium to private reinsurers and were paid for it; for six companies the payments were 9.5% to 20.0% of the premium ceded. [opened] — [GAO-24-106086, footnote 48](https://www.gao.gov/assets/d24106086.pdf)
- AIPs also buy "quota share, excess of loss, stop-loss, and parametric" private reinsurance; there were 12 AIPs for crop year 2025. [opened] — [AM Best, US Crop Insurance market segment report](https://web.ambest.com/docs/default-source/events/market-segment-report---us-crop-insurance-writers-benefit-as-weather-impacts-ease.pdf?sfvrsn=d22a909_1)

**Target and actual returns**

- "The 2011 standard reinsurance agreement set the target rate of return on retained premiums at 14.5 percent." RMA informed the negotiation with a 2009 USDA-commissioned Milliman study that estimated a market-based return on equity of 12.8% for 1989-2008. Rate of return here means underwriting gain divided by retained premium, used as a proxy for equity because equity data are not public. [opened] — [GAO-24-106086](https://www.gao.gov/assets/d24106086.pdf)
- Actual: 16.8% average on retained premium for 2011-2022 (about $1.4 billion a year), 6.6 points above GAO's 10.2% market-based rate. [opened] — [GAO-24-106086, Highlights and Table 2](https://www.gao.gov/assets/d24106086.pdf); [GAO product page](https://www.gao.gov/products/gao-24-106086)
- By year (GAO Table 2), retained premium in $ billion, company underwriting gain in $ billion, rate of return: 2011: 9.56, 1.70, 17.8%. 2012: 8.65, -1.32, -15.3%. 2013: 9.24, 0.64, 6.9%. 2014: 7.91, 1.04, 13.1%. 2015: 7.40, 1.81, 24.5%. 2016: 7.55, 2.61, 34.6%. 2017: 8.32, 2.61, 31.4%. 2018: 7.95, 2.12, 26.7%. 2019: 8.47, 0.51, 6.0%. 2020: 8.40, 1.32, 22.1%. 2021: 11.15, 2.67, 24.0%. 2022: 14.99, 1.49, 10.0%. [opened] — [GAO-24-106086, Table 2](https://www.gao.gov/assets/d24106086.pdf)
- GAO savings estimates for 2024-2033: about $251 million a year if companies earned 14.5% instead of 16.8%, and about $720 million a year at 10.2%. The 2014 farm bill requires SRA renegotiations to be budget neutral. [opened; budget-neutral point is snippet] — [GAO-24-106086](https://www.gao.gov/assets/d24106086.pdf)
- GAO's 2017 report had put the reasonable rate at 9.6% for 2009-2015 and estimated $364 million a year in lower gains at 2015 premium levels. [snippet] — [GAO-17-501](https://www.gao.gov/products/gao-17-501)
- 2024: $2.31 billion was paid as underwriting gains to AIPs and program delivery cost $2.34 billion; liabilities insured were more than $192 billion and premium subsidy $10.4 billion. Long-run program loss ratio averaged 0.85 for 1997-2024. (Page updated 23 September 2025.) [opened] — [USDA ERS, Crop Insurance at a Glance](https://www.ers.usda.gov/topics/farm-practices-management/risk-management/crop-insurance-at-a-glance)
- Whole-program gross results, premium minus indemnity, before any sharing with AIPs (NCIS, data as of 14 May 2025): 2019: -$481 million, loss ratio 1.05. 2020: $1,356 million, 0.87. 2021: $4,108 million, 0.70. 2022: -$1,030 million, 1.06. 2023: $373 million, 0.98. 2024: $2,573 million, 0.84. In 2024 liability was $158.7 billion, total premium $15.9 billion, and farmer-paid premium $6.0 billion. This liability figure is lower than ERS's "more than $192 billion" for 2024; the two sources appear to cover different sets of policies (the NCIS table is headed crop policies), and I did not reconcile them. [opened] — [NCIS, 2024 Year in Review, Table 2](https://cropinsuranceinamerica.org/wp-content/uploads/2026/05/FINAL-2024-YEAR-IN-REVIEW.pdf)
- Statutory (calendar-year, net of all reinsurance) results for multi-peril crop writers: 2024 combined ratio 92.1 and net underwriting gain $793 million; five-year average combined ratio 99.8 with a cumulative net underwriting loss of $231 million; ten-year average 95.8 with a total gain of $1.4 billion; net underwriting gains in only five of the last ten calendar years. The 2023 combined ratio was 107.3, about a $750 million loss. [opened; 2023 figure is snippet] — [AM Best, US Crop Insurance market segment report, July 2025](https://web.ambest.com/docs/default-source/events/market-segment-report---us-crop-insurance-writers-benefit-as-weather-impacts-ease.pdf?sfvrsn=d22a909_1)
- Delivery subsidy is paid on top of premium: A&O reimbursement runs 12% to 21.9% of premium by policy type, and averaged about $1.5 billion a year, roughly 15% of total premium, over 2007-2016. Net underwriting gains to AIPs were $13.4 billion (19% of program cost) over crop years 2007-2016. [opened] — [CRS R45291, Federal Crop Insurance: Delivery Subsidies in Brief, 2018](https://www.everycrsreport.com/files/20180820_R45291_3095b79d313bc14861605834b89a5ff5194cb4fb.html)

**Premium timing and float (Rainfall Index, including PRF)**

- Rainfall Index policy: "The annual premium is earned and payable, as specified in the Crop Provisions. You will be billed for the premium and administrative fee not earlier than the premium billing date." The billing date is set in the actuarial documents. [opened] — [RMA, Rainfall Index Plan Common Policy 25.1-RI, section 11(a) and definitions](https://www.rma.usda.gov/sites/default/files/2025-02/Rainfall%20Index%20Plan%20Common%20Policy%2025.1-RI.pdf)
- "Your premium and administrative fees will be offset from any indemnity or prevented planting payment due you even if it is prior to the premium billing date." [opened] — [RMA, Rainfall Index Plan Common Policy 25.1-RI, section 3(f)(3)](https://www.rma.usda.gov/sites/default/files/2025-02/Rainfall%20Index%20Plan%20Common%20Policy%2025.1-RI.pdf)
- The insurer owes interest on an indemnity only from the 61st day after the final grid index is published. [opened] — [RMA, Rainfall Index Plan Common Policy 25.1-RI, section 21](https://www.rma.usda.gov/sites/default/files/2025-02/Rainfall%20Index%20Plan%20Common%20Policy%2025.1-RI.pdf)
- PRF dates as listed by an AIP: sales closing, cancellation and acreage reporting 1 December; contract change 31 August; premium billing 1 September. [opened; secondary source] — [Farmers Mutual Hail, PRF page](https://fmh.com/insurance/mpci-products/pasture-protection/pasture-rangeland-forage)
- Interest on unpaid premium starts the first day of the month after the notice of premium due, provided at least 30 days have passed since the billing date; an AIP notice cites a policy with a 9/1/2026 billing date and 12/01/2026 termination date. [snippet] — [AgriSompo, Deferral of interest charges](https://www.agrisompo.com/stories/posts/deferral-of-interest-charges/)
- RMA's notices of final grid indices say payments owed are to be issued no later than 60 days from the notice. [snippet] — [RMA PM-26-028](https://www.rma.usda.gov/policy-procedure/bulletins-memos/product-management-bulletin/pm-26-028-2026-crop-year-rainfall)
- A revision to the Rainfall Index Annual Forage crop provisions moves the premium billing date to "the first day of the third month after the end date" and the termination date to 31 January. This is the Annual Forage form (27-RI-AF); I did not confirm whether the same change applies to PRF. [snippet] — [RMA, Rainfall Index Plan Annual Forage Crop Provisions 27-RI-AF, summary of changes](https://www.rma.usda.gov/sites/default/files/2026-04/Rainfall-Index-Plan-Annual-Forage-Crop-Provisions-27-RI-AF.pdf)
- Older reference: for the 2007 crop year the PRF premium billing date was 1 October. [snippet] — [RMA PM-06-033](https://legacy.rma.usda.gov/bulletins/rd/2006/PDF/pm06-033-1.pdf)

### Inferences
- Maximum loss under the SRA, using the table above (my arithmetic on the unverified mapping): a Commercial Fund book in Group 2 or 3 states loses at most 60 x 42.5% + 60 x 20% + 280 x 5% = 51.5% of retained premium however bad the year; Group 1 states, 94%; Assigned Risk Fund, 16.5% of the 20% retained. The 6.5% quota share trims each further. So before private reinsurance the worst case is roughly half to just under one times retained premium, and the "twice MPUL" surplus test works out to roughly 1 to 1.9 times retained premium. [calc]
- Against liability, that is small. In 2024 total premium was 10.0% of liability ($15.9 billion on $158.7 billion). A maximum loss of 0.5 to 0.94 times retained premium is therefore roughly 5% to 9% of the liability behind the retained premium (about 4% to 7.5% of total program liability at 79% retention), against 100% under full collateralization. [calc]
- A rough capital-to-limit figure for AIPs: retained premium of about 79% of $15.9 billion, divided by the old premium-to-equity ratios of 1.15 to 1.31, gives equity of roughly $9.6 to $10.9 billion, or about 6% to 7% of 2024 liability. The ratios are from 1989-2008 and GAO says current equity data are not available, so treat this as an order of magnitude only. [calc]
- The worst realized year in 2011-2022 cost AIPs 15.3% of retained premium (2012). Returns are skewed: six of twelve years exceeded 20%.
- The 14.5% target and 16.8% actual are returns on retained premium, with no float income and with expenses paid separately by the government through A&O. If AIP equity is below retained premium, as GAO suggests, the return on equity is higher than these figures.
- The 2022 comparison shows the asymmetry: the program as a whole paid out more than it collected (gross loss ratio 1.06), yet AIPs earned a $1.49 billion gain (10.0% on retained premium), because results are shared state by state and the worst business sits with the government. This combines an NCIS crop-year figure and a GAO reinsurance-year figure, so the match is approximate.
- PRF float is close to zero or negative. A rancher signs up by 1 December, coverage intervals run through the following calendar year, the bill is dated 1 September, and indemnities for early intervals are due within about 60 days of each final index. The insurer can be paying January-February and March-April claims before it has billed any premium; it recovers premium only by netting it against those claims.
- So federal crop insurance supports the teammate's claim only because the US Treasury is the capital provider of last resort, and it contradicts the float half of the claim.

### Gaps
- AIP underwriting gains for reinsurance years 2023 and 2025 on the GAO basis (company share, retained premium) were not found. ERS gives $2.31 billion for 2024; the 2025 crop year was not yet reported in any source I reached, and AM Best's 2026 crop report was not found.
- The SRA text itself (gain and loss sharing table, quota share, MPUL methodology in Appendix II) was not opened; the sharing table above is read from a garbled chart extraction.
- eCFR blocked automated access; the regulation text is from the govinfo 1 January 2025 edition, so any amendment after that date is not reflected.
- The current PRF premium billing date is from an AIP's web page, not from RMA's actuarial documents, and I could not confirm whether the 2026 billing-date change to Annual Forage applies to PRF.
- Whether the 2025 budget legislation changed A&O or SRA terms was not researched.
- No public data on actual AIP surplus or equity allocated to crop business.

---

## 6. Weather index insurance, parametric cover and weather derivatives: premium multiples and loads

### Takeaway
Documented index-insurance pricing implies premiums of about 1.5 to 3.3 times expected payouts (payout ratios of 30% to 65%), and weather-derivative texts load expected payoff by about 20-25% of the payoff's standard deviation. Fully collateralized catastrophe bonds, the closest capital-market analogue, were issued at 2.4 to 3.7 times expected loss in 2024-2026.

### Cited Findings

**Index insurance**

- Indian rainfall insurance: expected payouts were about 30% of premiums on average across 11 weather stations (Giné, Townsend and Vickery 2007, as restated by the authors), attributed to lack of scale and limited competition. Later realized payouts were much higher and "better than actuarially fair" over the years studied, helped by the 2009 drought. [opened] — [Giné, Menand, Townsend and Vickery, Microinsurance: A Case Study of the Indian Rainfall Index Insurance Market](https://economics.mit.edu/sites/default/files/2022-09/Microinsurance%20%20-%20A%20Case%20Study%20of%20the%20Indian%20Rainfall%20Index%20Insurance%20Market%20-%20WP_0.pdf)
- An IMF working paper on Indian rainfall insurance gives expected payouts of 33% to 57% of premiums, averaging 46%. [snippet; PDF blocked] — [IMF Working Paper 12/195](https://www.imf.org/external/pubs/ft/wp/2012/wp12195.pdf)
- India's Weather Based Crop Insurance Scheme, 2007-2010: unweighted average loss ratio (claims to commercial premium) 65%. The authors caution that four years cannot separate "favorable weather experience" from "expensive products". [opened] — [World Bank Policy Research Working Paper 5985, 2012](https://documents1.worldbank.org/curated/en/693741468269445619/pdf/WPS5985.pdf)
- The same paper describes the standard stand-alone pricing rule (Syroka 2007): historical burn rate, plus a data uncertainty factor, plus a catastrophe load that "accounts for the cost of acquiring risk capital" and is computed from "the insurer's cost of capital" applied to the capital needed to withstand the worst historical year, plus an administrative load. One of the loads is "often chosen to be between 10% and 20%" (the symbol was lost in text extraction, so which load is not confirmed). [opened] — [World Bank Policy Research Working Paper 5985, pp. 12-13](https://documents1.worldbank.org/curated/en/693741468269445619/pdf/WPS5985.pdf)
- World Bank guidance: with only 25-30 years of data insurers "add an ambiguity load", and "often ambiguity loads can be significant". International reinsurers "are likely to reduce the portion of the premium charged for uncertainty ('loading') when the insurance is based on independently measured weather events". [opened] — [World Bank, Weather Index Insurance for Agriculture, 2011, section 5.6](https://documents1.worldbank.org/curated/en/590721468155130451/pdf/662740NWP0Box30or0Ag020110final0web.pdf)
- A facility backed by the World Bank's Global Index Insurance Facility and Africa Re reimburses insurers whose annual loss ratio exceeds 75%. [snippet] — [Artemis](https://www.artemis.bm/news/world-bank-africa-re-to-cap-weather-index-insurance-loss-ratios/)

**Weather derivatives**

- "A premium is added to account for the risk of writing the contract, as much as 20%-25% of its standard deviation in practice"; the paper's burn-analysis price is discounted (mean historical payoff + 0.25 x standard deviation of payoff). It gives no citation for the convention. (2024) [opened] — [arXiv 2411.12013, section 5](https://arxiv.org/html/2411.12013v1)
- A 2013 agricultural study sets the risk loading at 20% of the standard deviation of the payoff. [snippet] — [Spicka, Advances in Meteorology, 2013](https://onlinelibrary.wiley.com/doi/10.1155/2013/146036)
- The "standard deviation principle" (price = expected payoff + loading x standard deviation) is described as the actuarial rule used for weather derivatives, with the loading read as a risk premium. [snippet] — [Roustant, Laurent, Bay and Carraro](https://hal-emse.ccsd.cnrs.fr/emse-00699607/document)
- Jewson and Brix (2005) is the standard reference; a search summary attributes to it an example using a risk premium of 20% of the payout standard deviation, but I could not open the book to confirm. Unverified. — [Jewson and Brix, Weather Derivative Valuation, Cambridge University Press](https://www.cambridge.org/core/books/weather-derivative-valuation/AE08A07961FD7548ED796D33D9E250DE)

**Catastrophe bonds and reinsurance (fully collateralized or capital-intensive comparators)**

- Average catastrophe-bond issuance multiple (spread divided by expected loss), per AM Best using Artemis data: 3.71x in 2024, 3.0x in 2025, 2.4x in 2026 year to date; 2.5x for the first half of 2026 against 3.28x a year earlier. [snippet] — [Artemis, AM Best on loss multiples](https://www.artemis.bm/news/as-cat-bond-loss-multiples-tighten-am-best-urges-investors-towards-greater-selectivity/)
- Outstanding catastrophe-bond market at 30 October 2026 (Plenum): risk spread 4.33% on expected loss 2.55%, a multiple of 1.70x; risk spreads about 13% lower than a year earlier; expected loss up from 2.25% on 31 October 2025. [opened; multiple is calc] — [Artemis, 5 November 2026](https://www.artemis.bm/news/cat-bond-risk-spreads-fall-to-lowest-level-since-2017-as-tightening-continued-in-october-plenum/)
- Froot (2001): catastrophe reinsurance "premiums are a multiple of expected loss"; in his case study USAA paid "9.1 times the actuarially fair premium". He attributes high prices mainly to capital-market imperfections that restrict supply and to reinsurer market power, and finds brokerage and underwriting costs cannot explain them. (1990s data.) [opened: NBER digest and working-paper text] — [NBER Digest](https://www.nber.org/digest/dec99/market-catastrophe-risk); [NBER Working Paper 8110](https://www.nber.org/papers/w8110)

### Inferences
- Converting payout ratios to multiples: 30% is 3.3x, 46% is 2.2x, 65% is 1.5x. The commonly quoted 1.3x to 3x range for index insurance is consistent with these, but I did not find a single source that states that range. [calc]
- These multiples bundle four things: expenses and distribution, cost of capital, an uncertainty or ambiguity load for short data records, and lack of scale or competition. The sources name all four but none splits the load numerically.
- The standard-deviation load is large for rare events. For a binary $1 payout with probability p, the standard deviation is sqrt(p(1-p)); a 25% load is 0.10 at p = 0.2 (premium 0.30, 1.5x expected payout) and 0.054 at p = 0.05 (premium 0.104, 2.1x). So the weather-derivative convention reproduces the 1.5x-2x range without any explicit collateral cost. [calc]
- Catastrophe-bond multiples of 1.7x to 3.7x are for instruments that are fully collateralized for one to three years. They show that full collateral is compatible with multiples no worse than those of index insurance written on leveraged insurer balance sheets.

### Gaps
- No source found that states the "1.3x to 3x" index-insurance multiple directly, and no source that breaks an index-insurance load into expenses, cost of capital and uncertainty in numbers.
- Jewson and Brix's own statement of dealer risk loading was not confirmed from the book.
- No current (2024-2026) loss-ratio data found for commercial weather index or parametric programs; the Indian figures are from 2003-2010.
- No dealer-quoted loads for over-the-counter weather derivatives found.

---

## 7. Published premium-dollar breakdowns and formulas linking capital, hurdle rate and holding period to a load

### Takeaway
Published breakdowns exist for the whole US P&C industry (2025: 66.5 cents loss, 25.8 cents expense, 7.1 cents underwriting margin per premium dollar) and for catastrophe bonds (expected loss is 27% to 59% of the spread), but I found no published split of a weather or catastrophe insurance premium into loss, expense and cost of capital. The formulas agree on one form: load = hurdle spread x capital held x time; applied to a one-month fully collateralized contract this gives a capital cost well under 1% of the limit.

### Cited Findings

**Breakdowns**

- US P&C industry, 2025: net loss ratio 66.5%, expense ratio 25.8%, combined ratio 92.9%. For 2024: 71.2%, 25.3%, 96.9%. For 2023: 76.3%, 24.9%, 101.7%. [opened] — [NAIC, 2025 Full Year Results, p. 1](https://content.naic.org/sites/default/files/2025-annual-property-and-casualty-and-title-insurance-industries-analysis-report.pdf)
- Federal crop insurance: long-run loss ratio 0.85 (1997-2024); AIP underwriting gains 16.8% of retained premium (2011-2022) with about 79% of premium retained; delivery costs of about 15% of premium paid separately by the government. [opened] — [USDA ERS](https://www.ers.usda.gov/topics/farm-practices-management/risk-management/crop-insurance-at-a-glance); [GAO-24-106086](https://www.gao.gov/assets/d24106086.pdf); [CRS R45291](https://www.everycrsreport.com/files/20180820_R45291_3095b79d313bc14861605834b89a5ff5194cb4fb.html)
- Catastrophe bonds, 30 October 2026: of a 4.33% risk spread, 2.55 points are expected loss and 1.78 points are return above expected loss; the collateral separately earns about 4.08%. [opened; split is calc] — [Artemis, 5 November 2026](https://www.artemis.bm/news/cat-bond-risk-spreads-fall-to-lowest-level-since-2017-as-tightening-continued-in-october-plenum/)
- Catastrophe reinsurance in the 1990s: at 9.1 times actuarially fair, expected loss was about 11% of USAA's premium. [opened; share is calc] — [NBER Digest on Froot](https://www.nber.org/digest/dec99/market-catastrophe-risk)

**Formulas**

- Regulatory risk margin: cost-of-capital rate (4% UK, 4.75% EU from 2027, 6% Swiss and EU until 2027) x projected required capital for each future year, discounted. (Sources in section 1.)
- Kreps: premium = mean loss + [yz/(1+y)] x (increase in the book's standard deviation) + expenses, where y is the required yield on marginal surplus and z the tail multiple. [opened] — [Kreps 1990](https://www.casact.org/sites/default/files/database/proceed_proceed90_90196.pdf)
- RAROC or economic-value-added pricing: required risk margin = target return x allocated risk capital, with the premium and capital assumed to earn investment income meanwhile. [opened] — [Goldfarb, CAS study note, section 6](https://www.casact.org/sites/default/files/database/studynotes_goldfarb8.2.pdf)
- Index insurance: premium = expected loss + risk margin based on 99% value-at-risk + administrative costs; or burn rate + data-uncertainty load + (insurer's cost of capital x capital to survive the worst historical year) + administrative load. [opened] — [World Bank 2011](https://documents1.worldbank.org/curated/en/590721468155130451/pdf/662740NWP0Box30or0Ag020110final0web.pdf); [World Bank WPS 5985](https://documents1.worldbank.org/curated/en/693741468269445619/pdf/WPS5985.pdf)
- Catastrophe-bond pricing models: premium spread = expected loss + a multiple of tail value-at-risk, the multiple reflecting the expected return on capital. [snippet] — [arXiv 2405.00697](https://arxiv.org/pdf/2405.00697)
- Weather derivatives: price = discounted (expected payoff + 0.20 to 0.25 x standard deviation of payoff). [opened] — [arXiv 2411.12013](https://arxiv.org/html/2411.12013v1)

### Inferences
- Shares of the premium dollar: for US P&C the average underwriting margin over 2021-2025 was 1.3% of premium, with investment income adding 9.3% of earned premium in 2025. For federal crop insurance, AIP gains of 16.8% of retained premium are about 13% of total premium (16.8% x 0.79), so a program premium dollar is roughly 85 cents expected loss and 13 cents company margin, with about 15 cents of delivery cost paid outside the premium. For catastrophe bonds, expected loss is 59% of the spread at the October 2026 market level and 27% at the 2024 issuance multiple of 3.71x (1/3.71). [calc]
- A common formula for the baseline comparison (my synthesis of the cited methods): cost-of-capital load per $1 of limit = (k - y) x c x T, where k is the required return on capital, y is what the capital earns while it is held, c is capital held per $1 of limit, and T is years held. Full collateralization sets c = 1 (less the premium received). A diversified insurer has c well below 1.
- Applying it to a one-month fully collateralized contract (T = 1/12, c = 1). If collateral earns the risk-free rate, k - y is the spread of 2.1 to 6 points, and the load is 0.18% to 0.50% of the limit. If collateral earns nothing, k is 6.1% to 10.5% and the load is 0.51% to 0.88% of the limit. [calc]
- As a share of expected payout, for a contract paying $1 with probability p: at p = 0.25 the load is 0.7% to 2% of expected payout if collateral earns interest and 2% to 3.5% if it does not; at p = 0.05 it is 3.5% to 10%, or 10% to 17.5%. Rare-event contracts carry proportionally more capital cost because the collateral is large relative to the expected payout. [calc]
- For an insurer holding c = 10% of limit the same loads are one-tenth as large. So the cost-of-capital saving a diversified insurer has over full collateral, on a one-month contract, is at most a fraction of a percent of the limit. That is small next to the 1.5x-3.3x total multiples in section 6, which are driven by expenses, uncertainty loads and risk premia, not by capital lock-up over a month.
- The comparison changes with holding period. If collateral must sit for a year (an annual policy, or contracts bought many months ahead), the same arithmetic gives 2% to 10.5% of the limit, which is the same order as the expected payout of a low-probability contract.
- Check against the capital market: catastrophe-bond investors, who are fully collateralized, earned 1.78% a year above expected loss at October 2026 prices. At the 2.4x to 3.7x issuance multiples of 2024-2026 with an expected loss of 2.5%, the excess is 3.5% to 6.8% a year. Per month that is 0.15% to 0.57% of the limit, the same range as the calculation above. [calc]
- Bottom line for the teammate's claim: a traditional insurer ties up on the order of 1% to 15% of limit (my illustrative range from the leverage and diversification arithmetic in section 3, not a published figure) where Kalshi's counterparty ties up 100%, but capital is priced at only a few points a year over what it earns, so over one month the difference is small. The insurer's real advantages are diversification across uncorrelated risks, an invested balance sheet, and in the crop case a federal backstop and expense subsidy; its float advantage does not exist for PRF-style billing.

### Gaps
- No published breakdown of a catastrophe, weather or parametric insurance premium dollar into loss, expense and cost of capital was found; the splits above are my arithmetic on market multiples.
- No source gives an explicit "rate on line = expected loss + cost-of-capital rate x capital" formula in those words; Kreps, Goldfarb and the catastrophe-bond models are the closest published forms.
- Froot's (2001) industry-wide series of premium-to-expected-loss multiples by year could not be read (the PDF's numerals did not extract); only the 9.1x USAA figure is confirmed.
- The one-month load calculation assumes capital is priced at an annual rate pro rata. Whether Kalshi market makers price capital that way, whether their collateral earns interest, and how long collateral is actually locked are outside this note and need the Kalshi-side research.
