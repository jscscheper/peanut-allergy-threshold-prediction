# Predicting Response Threshold of Peanut Allergy Provocations

This research is conducted by Martijn van der Werff and Dennis Scheper

---
In this repository, you find an Exploratory Data Analysis (EDA) log on how data regarding predicting the height of the response thresholds of provocations - both negatives and positives - was cleaned, restructured, and visualized to make it ready for machine learning processing. After the EDA process, the number of attributes was significantly reduced, as the number of patients were many times smaller than the amount of attributes. This imbalance cased models to overfit on the small amount of instances. We performed attribute selection in [Weka][weka] (version 3.0). After attribute selection was completed, a varies amount of attributes remained, as a dataset with only positive provocations and another containing both types were made, that performed better with the amount of instances present. Future goals to improve the accuracy and efficiency of our model is, for example, creating more instances via data augmentation.

# Setup
Clinical data was retrieved from the client and used as test and training data regarding machine learning. We used Rstudio (version 4.0.2) to clean, restructure, and visualize data and findings. For that, we used a couple of external packages/libraries:

- [plyr (1.8.6)][plyr]
- [dplyr (1.0.2)][dplyr]
- [tidyr (1.1.2)](https://tidyr.tidyverse.org/)
- [tidyverse (1.3.0)](https://www.tidyverse.org/)
- [grid (3.6.2)](https://www.rdocumentation.org/packages/grid/versions/3.6.2) and [gridExtra (2.3)](https://cran.r-project.org/web/packages/gridExtra/index.html)
- [kableExtra (1.3.1)](https://cran.r-project.org/web/packages/kableExtra/index.html)
- [hexbin (1.29)](https://www.rdocumentation.org/packages/hexbin/versions/1.29.0/topics/hexbin)
- [naniar (0.6.0)](https://cran.r-project.org/web/packages/naniar/index.html)
- [caret (6.0-86)](http://topepo.github.io/caret/index.html)
- [pals (1.6)](https://cran.r-project.org/web/packages/pals/vignettes/pals_examples.html)
- [ggplot2 (3.3.2)](https://ggplot2.tidyverse.org/) and [ggbiplot (0.55)](https://www.rdocumentation.org/packages/ggbiplot/versions/0.55)
- [ggpubr (0.4.0)](http://www.sthda.com/english/articles/24-ggpubr-publication-ready-plots/)

# Layout
In the root of the repository is a progress report located that sums up the findings, which problems came across, and new goals regarding our research. Subdirectories contain logs that go into detail how research was conducted, why certain choices were made with, for example, attribute selection, and more. The log is focused around being reproducible. The subdirectories are setup as follows:

- `EDA/`: contains a log regarding the EDA process with visualizations and explanations about the data structure, our discoveries in the data, and how the data was prepared for machine learning.
- `weka/`: contains a log regarding the attribute selection process which was performed in Weka. Performance of algorithms before and after attribute selection, and which techniques used during attribute selection were reported on.
- `misc/`: contains some figures, codebook(s) and other miscellaneous objects.

# Contact
If any issue or question remains, please contact us at [d.j.scheper@st.hanze.nl](mailto:d.j.scheper@st.hanze.nl) or [m.w.van.der.werff@st.hanze.nl](mailto:m.w.van.der.werff@st.hanze.nl).

[weka]: https://www.cs.waikato.ac.nz/ml/weka/
[plyr]: https://www.rdocumentation.org/packages/plyr/versions/1.8.6
[dplyr]: https://dplyr.tidyverse.org/
[]
[]
[]
[]