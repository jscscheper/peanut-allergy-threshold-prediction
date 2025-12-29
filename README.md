# Minor Project: Predicting Response Threshold of Peanut Allergy Provocations

![R](https://img.shields.io/badge/R-4.0-276DC3?logo=r)
![Python](https://img.shields.io/badge/Python-3.7-blue?logo=python)
![Weka](https://img.shields.io/badge/Weka-3.0-orange)
![scikit--learn](https://img.shields.io/badge/sklearn-0.24-F7931E?logo=scikit-learn)
![License](https://img.shields.io/badge/License-Educational-lightgrey)

This research was conducted by Martijn van der Werff and Jamie Scheper.

---

## Sprint period 1 and 2

This repository contains an Exploratory Data Analysis (EDA) log describing how data used to predict provocation response thresholds (both negative and positive) were cleaned, restructured, and visualized in preparation for machine learning. After the EDA, the number of attributes was substantially reduced because the number of patients was much smaller than the number of features. This imbalance caused models to overfit due to the limited number of instances.

We therefore performed attribute selection in [Weka][weka] (version 3.0). After attribute selection, different sets of features remained depending on the dataset: one dataset contained only positive provocations, and another contained both positive and negative provocations. These datasets differed in performance due to the number of available instances.

## Sprint period 3 and 4

Data augmentation was implemented to address the low number of instances. Augmentation was performed in Python, and additional analyses related to augmentation are documented in Jupyter notebooks under `data_aug/` for each sprint period. As a result, model performance improved and produced models with better predictive accuracy. The initial augmentation approach did not account for correlation between attributes; a revised approach did and yielded better results.

Different strategies were also explored to merge the microbiome and peanut datasets using patient IDs. The final merged dataset included mean abundances per bacterial phylum added to the peanut dataset. Patients without microbiome records were removed, and this reduction in sample size decreased predictive performance. Data augmentation was then applied to the merged dataset and produced better results than the other evaluated scenarios. PCA was performed on food intake variables, resulting in a simplified model that performed only slightly worse than other dataset variants. In addition, we assessed the biological relevance of the remaining attributes after feature selection. Finally, results reported by the client were reproduced and included in the report.

## Setup

Clinical data were retrieved from the client and used as training and test data for machine learning. We used [RStudio][r] (version 4.0.2) to clean, restructure, and visualize the data and results. The following external packages/libraries were used:

- [plyr (1.8.6)][plyr]  
- [dplyr (1.0.2)][dplyr]  
- [car (3.0-10)][car]  
- [labelled (2.8.0)][labelled]  
- [tidyverse (1.3.0)][tidyverse]  
- [visdat (0.5.3)][visdat]  
- [haven (2.4.0)][haven]  
- [grid (3.6.2)][grid] and [gridExtra (2.3)][gridExtra]  
- [kableExtra (1.3.1)][kableExtra]  
- [naniar (0.6.0)][naniar]  
- [caret (6.0-86)][caret]  
- [pals (1.6)][pals]  
- [ggplot2 (3.3.2)][ggplot2] and [ggbiplot (0.55)][ggbiplot]  
- [ggpubr (0.4.0)][ggpubr]  
- [readxl (1.3.1)][readxl]  
- [reshape2 (1.4.4)][reshape2]  
- [scatterplot3d (0.3-41)][scatterplot]  
- [waffle (0.7.0)][waffle]  
- [scales (1.1.1)][scales]  

As noted above, [Weka][weka] was used to evaluate the initial datasets across multiple algorithms and to reduce the number of features through attribute selection.

Data augmentation was performed in [Python][python] (version 3.7.9) using the packages listed in `requirements.txt` within each `data_aug` subdirectory. Key packages include [Pandas][pandas] (version 1.2.4), [scikit-learn][sk] (version 0.24), [NumPy][numpy] (version 1.20.0), and [scikit-plot][sciplot] (version 0.3.7).

Installation can be done by optionally creating a virtual environment and running:

```bash
pip install -r requirements.txt
```

## Layout

The root of the repository contains a progress report summarizing the findings, encountered issues, and updated research goals. The subdirectories contain detailed logs describing how the research was conducted and why specific choices were made (for example, during attribute selection). The logs are written with reproducibility in mind. The repository is organized as follows:

- `exploratory_analysis/`: EDA log with visualizations and explanations of the data structure, key findings, and how the data were prepared for machine learning.
- `weka/`: Log describing the attribute selection process performed in Weka, including algorithm performance before and after selection and the techniques used.
- `initial_data_augmentation/`: Log describing augmentation techniques, dataset merging steps, and reproduction of selected client-reported results. Augmentation results are documented in a Jupyter notebook. Code modules for augmentation (`data_aug.py`) and evaluation (`evaluate.py`) are located under `data_aug/`.
- `advanced_augmentation_pca/`: Log describing PCA, the biological relevance of the remaining attributes, and an improved augmentation method that accounts for correlation between attributes. The old and new methods are compared across multiple scenarios. This section is also available as a Jupyter notebook under `data_aug/`.
- `project_assets/`: Figures, codebooks, and other supporting files.

## Contact

If you have any questions or encounter issues, please contact us at [jscscheper@st.hanze.nl](mailto:jscscheper@st.hanze.nl) or [m.w.van.der.werff@st.hanze.nl](mailto:m.w.van.der.werff@st.hanze.nl).

[weka]: https://www.cs.waikato.ac.nz/ml/weka/
[r]: https://www.rstudio.com/
[plyr]: https://www.rdocumentation.org/packages/plyr/versions/1.8.6
[dplyr]: https://dplyr.tidyverse.org/
[car]: https://cran.r-project.org/web/packages/car/index.html
[labelled]: https://cran.r-project.org/web/packages/labelled/index.html
[tidyverse]: https://www.tidyverse.org/
[visdat]: https://cran.r-project.org/web/packages/visdat/index.html
[haven]: https://haven.tidyverse.org/
[grid]: https://www.rdocumentation.org/packages/grid/versions/3.6.2
[gridExtra]: https://cran.r-project.org/web/packages/gridExtra/index.html
[kableExtra]: https://cran.r-project.org/web/packages/kableExtra/index.html
[naniar]: https://cran.r-project.org/web/packages/naniar/index.html
[caret]: http://topepo.github.io/caret/index.html
[pals]: https://cran.r-project.org/web/packages/pals/vignettes/pals_examples.html
[ggplot2]: https://ggplot2.tidyverse.org/
[ggbiplot]: https://www.rdocumentation.org/packages/ggbiplot/versions/0.55
[ggpubr]: http://www.sthda.com/english/articles/24-ggpubr-publication-ready-plots/
[readxl]: https://readxl.tidyverse.org/
[reshape2]: https://www.rdocumentation.org/packages/reshape2/versions/1.4.4
[scatterplot]: https://cran.r-project.org/web/packages/scatterplot3d/scatterplot3d.pdf
[waffle]: https://cran.r-project.org/web/packages/waffle/waffle.pdf
[scales]: https://cran.r-project.org/web/packages/scales/index.html
[python]: https://www.python.org/
[pandas]: https://pandas.pydata.org/
[sk]: https://scikit-learn.org/stable/
[numpy]: https://numpy.org/
[sciplot]: https://scikit-plot.readthedocs.io/en/stable/Quickstart.html
