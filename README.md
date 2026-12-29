# ICU demand in Tableau

How sick is a group of intensive care patients, and how much care do they use? Five Tableau charts answer that from open hospital data: drug routes, most prescribed drugs, ventilation, and length of stay overall and by unit.

![Three pages of the report](report/preview.png)

**[Read the report (PDF)](report/ICU_Ledger_Tableau.pdf)**

## What I found

- **IV drugs dominate.** 51.1% of 10,398 prescriptions were given IV, and another 8.0% as an IV drip.
- **A few patients use most of the bed time.** 17 of 136 ICU stays (12.5%) lasted 10 days or more and used 51.7% of all ICU days.
- **Common orders are also risky ones.** Potassium chloride, insulin, morphine, magnesium and heparin are all in the 15 most prescribed drugs.

The data covers only 100 patients selected for teaching, so these figures do not describe ICUs in general.

## Rebuild it

1. Download the [MIMIC-III Clinical Database Demo v1.4](https://physionet.org/content/mimiciii-demo/1.4/) and put the CSV files in `data/`.
2. Open `tableau/icu_demand.twb` in Tableau. If it asks for a file, point it to `data/`.
3. To check every number without Tableau:

```bash
pip install -r requirements.txt
python scripts/recalculate.py
```

The totals behind each chart are saved in `results/`. No patient-level data is stored here.

## Corrections

Recalculating the charts turned up three errors in my first version. The report uses the corrected figures. The Tableau workbook is the original, so it still shows the old ones.

| First version | Corrected |
|---|---|
| 52.85% of all prescriptions were IV | 51.1%. The chart was filtered to the ten most used routes. |
| Code 9671 labeled “24–96 hrs” | It means less than 96 hours. |
| Length of stay axis ended at 20 days or less | The longest stay was 35 days. |

## Credits

Data: Johnson A, Pollard T, Mark R. *MIMIC-III Clinical Database Demo* (v1.4). PhysioNet, 2019. [doi:10.13026/C2HM2Q](https://doi.org/10.13026/C2HM2Q). Open Database License.

I built the Tableau workbook. I used an AI assistant (Claude) to design the report, write the checking script and draft this page. Code is under the MIT License.
