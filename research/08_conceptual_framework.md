# Conceptual and technical framework

The pinned CSV checksum precedes schema validation and patient separation. The published train/test split determines all fits. Development records support descriptive plots and training. A shared test frame supplies scores, confusion counts, error analysis and permutation importance. The dashboard consumes saved artifacts and optionally reads verified source sample values and the locally trained logistic model.

Logistic Regression is the standardized linear baseline. Its signed coefficients describe contribution to decision log-odds conditional on other predictors. RBF SVM uses the same scaling and a decision margin. Random Forest uses median imputation and no scaling, a fixed seed and mean positive-class leaf fractions. No model uses a calibrated clinical probability.

See [the Mermaid architecture](../docs/architecture.mmd).
