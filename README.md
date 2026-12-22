# Spatial convergence in the quality of public services

Replication resources for [Barcena-Martín, Melchor-Ferrer and Pérez-Moreno (2025), Letters in Spatial and Resource Sciences 18, 10](https://doi.org/10.1007/s12076-025-00406-1). The analysis covers 203 European regions over four waves from 2010 to 2021. Elías Melchor-Ferrer prepared this replication package.

**Start with [the table comparison](reference/Comparison.csv)** for 82 checks against Tables 1–5. It is a semicolon-separated file with Spanish labels and decimal commas. The other CSV files use commas as separators and decimal points. [DATA.md](DATA.md) describes the sources, transformations, variables and output columns.

## Reproduce the analysis

1. Obtain the two regional extracts described in [DATA.md](DATA.md). Source observations, proprietary workbooks, individual survey responses and third-party routines are excluded. Keep your inputs and reconstructed panel outside this repository.
2. Install Python 3.9 or later (standard library only) and MATLAB (tested in R2024b). Obtain the fixed-effects panel routines from [J. Paul Elhorst's software page](https://spatial-panels.com/?page_id=2). See the [JPR distribution](https://spatial-panels.com/wp-content/uploads/2017/11/Matlab-files-JPR.zip) and the static panel routines described in [Elhorst (2014)](https://doi.org/10.1177/0160017612452429). Put the routines and dependencies on the MATLAB path. The local copies used for validation matched the locally archived Matlab-files-JPR versions. [Dependency fingerprints](DEPENDENCIES.md) identify these versions.
3. From the extracted repository root run the following command, adjusting the private directory paths. Use a new output filename to avoid overwriting data.

~~~sh
python prepare.py ../private/eqi.csv ../private/gdp.csv ../private/panel.csv
~~~

4. From the same directory in MATLAB run

~~~matlab
addpath('../Matlab-files-JPR')
which sar_panel_FE
which sem_panel_FE
panel = fullfile('..','private','panel.csv');
replicar(panel,100)
matrices(panel,5)
~~~

5. Run `python check_results.py` from the repository root. This writes results/Comparison.csv, reports the Ward count, counts model-selection matches at 5% and prints differences from the bundled numerical benchmarks. Repeated MATLAB runs overwrite results/ only. Changing the number of draws, data vintage or software version may change the output.

## Findings and scope

Ward clustering on 2021 quality recovers all 203 memberships in the benchmark. Among VC2 to VC9, VC5 (105 regions, SEC) and VC9 (98 regions, NWC) maximize mean SDM log likelihood and minimize mean residual variance in both fixed-effects specifications tested. All eight Moran indices and all four fixed-effects likelihood ratio statistics agree at the printed precision. The four NWC Moran z statistics differ by approximately 0.0011 using the normality variance.

In all 100 runs per group, the 5% tests support a spatial error model with region effects in SEC and a spatial Durbin model with region and time effects in NWC. Mean coefficients for initial quality are −0.3185 and −0.3443. The mean NWC spatial lag coefficient is 0.3447 versus 0.355 in the article. Its observed simulation range is 0.3365–0.3592. The indirect GDP effect in NWC averages −0.00504.

The original random state was unavailable. The reconstruction uses MATLAB twister seed 0, Monte Carlo log determinants (lflag=1) and bias correction (bc=1). The SDM effects calculation follows the approach of Donald J. Lacombe's panel_effects_sdm with 1,000 draws, 50 trace vectors and order 100. Simulation ranges describe numerical variability. They are not sampling confidence intervals. The comparison uses the estimator's squared correlation corr2 for the row labelled adjusted R² in Table 4, as in the archived output. The scope excludes map rendering, the Hausman test and the supplementary pooled-region analysis.

## Rights and citation

Cite the [article](https://doi.org/10.1007/s12076-025-00406-1), this software release and the original source providers when reusing the analysis. Original .m and .py files are covered by [MIT](LICENSE-code.txt). Original documentation, spatial weights, region crosswalk and aggregate results are covered by [CC BY 4.0](LICENSE-materials.md). The Zenodo record-level license describes the materials. The code license is specified separately. Neither license extends to external source datasets, third-party routines or the article.
