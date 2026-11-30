# WorldMechanics research reports

The comprehensive technical report and resume brief describe research through WorldMechanics v0.16.0 at commit f0eaa04089cb1f30ee281dfe84165861cd914af7. They accompany the v0.16.1 documentation and tooling release. The research results are unchanged.

## Documents

- [Comprehensive technical report](WorldMechanics_Comprehensive_Technical_Report_EN.pdf)
- [Editable technical report](WorldMechanics_Comprehensive_Technical_Report_EN.docx)
- [Technical report Markdown](WorldMechanics_Comprehensive_Technical_Report_EN.md)
- [Resume brief](WorldMechanics_Resume_Brief_EN.pdf)
- [Editable resume brief](WorldMechanics_Resume_Brief_EN.docx)
- [Resume brief Markdown](WorldMechanics_Resume_Brief_EN.md)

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
