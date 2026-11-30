# Physics-Guided Learning and Decision Systems research reports

Physical Modeling, Counterfactual Prediction, and Risk-Aware Decision-Making

The comprehensive technical report and resume brief describe research through v0.16.0 at commit f0eaa04089cb1f30ee281dfe84165861cd914af7. These editions use the project name introduced in v0.16.3. The research results are unchanged. The project was previously called WorldMechanics; original source titles, archive filenames and frozen evidence records retain that historical name.

## Documents

- [Comprehensive technical report](Physics_Guided_Learning_and_Decision_Systems_Comprehensive_Technical_Report_EN.pdf)
- [Editable technical report](Physics_Guided_Learning_and_Decision_Systems_Comprehensive_Technical_Report_EN.docx)
- [Technical report Markdown](Physics_Guided_Learning_and_Decision_Systems_Comprehensive_Technical_Report_EN.md)
- [Resume brief](Physics_Guided_Learning_and_Decision_Systems_Resume_Brief_EN.pdf)
- [Editable resume brief](Physics_Guided_Learning_and_Decision_Systems_Resume_Brief_EN.docx)
- [Resume brief Markdown](Physics_Guided_Learning_and_Decision_Systems_Resume_Brief_EN.md)

The report retains its 14 chapters, eight appendices, 45 tables, 12 figures, 134 claim records and 22-estimator inventory. Results retain their specific comparator, cohort, unit, uncertainty and acceptance decision. Recorded replay and same-host restoration remain distinct from independent reproduction or field deployment.

## Supporting files

The figures directory contains quantitative and conceptual figures with their exact retained data and source metadata. The supporting directory contains scientific ledgers, implementation contracts, source identities and archive-verification records. Original research datasets, model archives and the portable runtime are identified by hash and are not duplicated here.

## Rebuild the documents

With Python, python-docx and Pandoc available, run from this directory:

```bash
python source/assemble_report.py
python source/build_document.py
python source/build_brief.py
```

A compatible LibreOffice installation can export each DOCX to PDF. The report uses Liberation Serif, Liberation Sans, DejaVu Sans Mono and Latin Modern Math. Renderer or font changes can affect pagination; update the resume reference pages against the resulting report PDF.

Numerical figures can be reconstructed without rerunning experiments:

```bash
python figures/build_figures.py --from-metadata figures/figure_metadata.json --output-dir rebuilt_figures
```

Full experiment regeneration is described in the frozen repository and Appendix F. Document and figure builds do not fit models or create new evaluation scenarios.
