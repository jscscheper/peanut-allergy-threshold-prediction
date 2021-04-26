import pandas as pd
import numpy as np
import logging
from sklearn.mixture import GaussianMixture as GMM

__name__ = "data_aug"
logger = logging.getLogger(__name__)

# Functions
def generate_new_data(data):
    data = data.to_numpy()
    for attribute in data.T:
        mu = np.mean(attribute)
        sd = np.std(attribute)
        print(f"Attribute {attribute}\n mu: {mu}\n sd: {sd}")
    return "You made it!"

# Read in files; replace ? to 0; convert str to int
both_types = pd.read_csv("/commons/Themas/Thema11/VliegBoerstra/DennisMartijn/final_datasets_csv/both_types.csv")\
    .replace("?", 0).astype(int)
pos_only = pd.read_csv("/commons/Themas/Thema11/VliegBoerstra/DennisMartijn/final_datasets_csv/positives_only.csv")\
    .replace("?", 0).astype(int)


print(generate_new_data(both_types))
print(generate_new_data(pos_only))

arr_class = np.sort(pos_only.ThresholdCumupeanutprotein)

gmms = dict()

for cls in arr_class:
    print("Class: ", cls)
    x_train = pos_only[pos_only['ThresholdCumupeanutprotein'] == cls].values[:, :-1]
    gmm = GMM(n_components=1, covariance_type = 'full').fit(x_train)
    gmms[cls] = (gmm.means_, gmm.covariances_)