# Data dictionary and reconstruction

## Local inputs

Prepare UTF-8 comma-separated files with one header row, decimal points and unmodified case-sensitive region codes. Unrelated regions and years are ignored. Use regional aggregates only. The workflow never needs individual survey records.

- [European Quality of Government Index, University of Gothenburg](https://datafinder.qog.gu.se/download/eqi). Obtain the regional time series covering 2010, 2013, 2017 and 2021. The benchmark uses the 2021 vintage (eqi_data_long21), column qualityp, the public service quality pillar, distinct from the composite EQI. Export columns `region_code,year,qualityp` to eqi.csv at full numeric precision. Retain the original codes in regions.csv. For the nine missing 2013 observations ITG2, ITI1, ITI2, ITI3 and ITH1–ITH5, prepare.py applies the simple mean of the corresponding 2010 and 2017 observations, as in the study panel. Cite the wave-specific references listed by the provider. See the [QoG conditions of use](https://www.gu.se/node/85719).
- [Eurostat, nama_10r_2gdp](https://ec.europa.eu/eurostat/databrowser/view/nama_10r_2gdp/default/table?lang=en). Select annual GDP at current market prices per inhabitant in euros (EUR_HAB) for 2010, 2013 and 2017. Include the EU27_2020 aggregate and each geo code in regions.csv. Export in long form as `geo,year,eur_hab` to gdp.csv, removing flags and digit grouping. Match the historical territorial definitions first. The EU-27 reference values were EUR 24,900, 26,000 and 29,300 per inhabitant, respectively. Relative indices and statistical calculations are the author's transformations. Eurostat does not accept responsibility for them. See [Eurostat reuse conditions](https://ec.europa.eu/eurostat/help/copyright-notice).

Time series and territorial boundaries can change. The public EQI portal now lists a retrospectively updated series. Request historical extracts from the providers if needed. The test used the archived regional EQI extract and the study's archived Eurostat values, not a fresh download. A missing required key stops reconstruction. Do not silently substitute a different region or fill missing values with zero.

## Geography and private panel

- regions.csv contains an integer study id (1–203), region_code (EQI), geo (Eurostat) and group_size (105 for SEC, 98 for NWC). The crosswalk preserves the coding differences between providers.
- weights.csv contains the nonzero entries of 16 study matrices as group_size, k, origin, destination and raw weight. Origin and destination refer to study id. Zero entries are implicit. Filter on group_size and k, order by ascending id and normalize by row sum, preserving zero rows. The k value refers to the source neighbor specification. Subsetting leaves some regions with fewer links. The selected graphs have zero rows at IDs 1 and 89 in SEC and 38 in NWC.
- The private panel has 812 rows ordered by year then id. quality is the initial QPSI for each interval. gdp_relative is 100 times regional EUR_HAB divided by EU27_2020 EUR_HAB in the initial year. It is empty in 2021. The response is the change in quality divided by 3, 4 and 4 years respectively, giving 315 SEC and 294 NWC observations.

## Output schemas

Numerical CSV files have no header except Comparison.csv. The suffix identifies the group size.

| File stem | Row and column order |
|---|---|
| moran | Year, Moran I, normal z, group mean and sample standard deviation of quality |
| fijos | Regional then temporal effects. LR statistic, degrees of freedom, upper-tail probability |
| pesos | k, mean log likelihood for one-way then two-way fixed effects, followed by mean residual variances in the same order |
| modelos | One row per simulation. LR versus SAR, LR versus SEM, corresponding two probabilities, log likelihood, R², corr2, residual variance. Next come estimates and then their t statistics in the order below |
| ward_summary | Number of regions, number matching archived group assignments. Generated locally |
| Comparison | Table, group, term, published value, reconstructed value or mean, difference, minimum, maximum, run count |

SEC coefficient order is initial QPSI, GDP per capita and spatial error coefficient. NWC order is initial QPSI, GDP per capita, their two spatial lags and the spatial autoregressive coefficient. NWC adds direct, indirect and total effects, each in QPSI then GDP order, followed by their six t statistics.
