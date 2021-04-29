import pandas as pd
import numpy as np
import random
from sklearn.mixture import GaussianMixture as GMM

# Notes
# - swap attribute vals (categorial)
# - calculate from +/- sd (per "group")
# - "recognize" "groups"

# Functions
def calculate_measurements(data):
    """
    COULD BE MERGED WITH OTHER FUNCTION
    """
    for row in data.groupby(by='group'):
        print("row: ", row)
        for attribute in row:
            print(attribute)
    mu = [[np.mean(row[attribute]) for attribute in row] for row in data.groupby(by='group')]
    sd = [[np.std(row[attribute]) for attribute in row] for row in data.groupby(by='group')]
    return mu, sd

def swap_attribute_vals(data):
    """
    """
    pass

def shape_groups(data, *, groups=5):
    """
    COULD BE MERGED WITH OTHER FUNCTION
    """
    # Don't forget to remove
    data['ThresholdCumupeanutprotein'].describe()
    data['group'] = pd.qcut(data['ThresholdCumupeanutprotein'], q=groups)
    print(data)
    return data

def generate_instances_gaus(data, *, instances=100):
    """
    Calculates the mean and standard deviation of all attributes,
    creates new instances based on the gaussian method.
    """
    # Distinction between categorial and numeric
    m = calculate_measurements(data)
    new_instances = [[random.gauss(m[0][a], m[1][a]) + m[0][a] for a in range(len(m))] for i in range(instances)]
    return data.append(new_instances)

# Read in files; replace ? to 0
def main():
    """
    """
    both_types = pd.read_csv("/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/both_types.csv")\
        .replace("?", 0).apply(pd.to_numeric, errors='ignore')
    pos_only = pd.read_csv("/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/positives_only.csv")\
        .replace("?", 0).apply(pd.to_numeric, errors='ignore')
    pos_only = shape_groups(pos_only)
    #swap_attribute_vals(pos_only)
    print(generate_instances_gaus(pos_only, instances=5))
    
    # test_both = generate_instances(both_types, instances=10)
    # test_posi = generate_instances(pos_only, instances=10)
    
    ## For future use:
    #arr_class = np.sort(test_posi.ThresholdCumupeanutprotein)

    #gmms = dict()

    #for cls in arr_class:
    #    print("Class: ", cls)
    #    x_train = pos_only[pos_only['ThresholdCumupeanutprotein'] == cls].values[:, :-1]
    #    gmm = GMM(n_components=1, covariance_type = 'full').fit(x_train)
    #    gmms[cls] = (gmm.means_, gmm.covariances_)

if __name__ == "__main__":
    main()
