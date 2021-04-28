import pandas as pd
import numpy as np
import random
from sklearn.mixture import GaussianMixture as GMM

# Functions

# REDUNDANT
def type_converter(n):
    """
    Converts a value to an int or a float.
    """
    if isinstance(n, str):
        try:
            return int(n)
        except ValueError:
            try:
                return float(n)
            except ValueError:
                return n
    else:
        return n

def generate_instances(data, *, instances=100):
    """

    """
    mu = [np.mean(data[attribute]) for attribute in data]
    sd = [np.std(data[attribute]) for attribute in data]
    new_instances = [[random.gauss(mu[a], sd[a]) + mu[a] for a in range(len(mu))] for i in range(instances)]
    print(new_instances)
    #for i in range(instances):
    #    new_instance = []
    #    for a in range(len(mu)):
    #        noise = random.gauss(mu[a], sd[a])
    #        new_instance.append(mu[a] + noise)
    #    data.append(new_instance, ignore_index=True)
    return data.append(new_instances)

# Read in files; replace ? to 0
both_types = pd.read_csv("/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/both_types.csv")\
    .replace("?", 0).apply(pd.to_numeric, errors='ignore')s
pos_only = pd.read_csv("/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/positives_only.csv")\
    .replace("?", 0).apply(pd.to_numeric, errors='ignore')

# Convert string format to int or float
#both_types = [[type_converter(y) for y in x] for x in both_types]
#pos_only = [[type_converter(y) for y in x] for x in pos_only]

#calculate_sd(both_types)

# Generate new instances
generate_instances(both_types, instances=10)
generate_instances(pos_only, instances=10)

#arr_class = np.sort(pos_only.ThresholdCumupeanutprotein)

#gmms = dict()

#for cls in arr_class:
 #   print("Class: ", cls)
  #  x_train = pos_only[pos_only['ThresholdCumupeanutprotein'] == cls].values[:, :-1]
   # gmm = GMM(n_components=1, covariance_type = 'full').fit(x_train)
    #gmms[cls] = (gmm.means_, gmm.covariances_)