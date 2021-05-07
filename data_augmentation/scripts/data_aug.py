# Imports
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
    Calculates mu and sd for each column
    """
    mu = [[np.mean(group[col]) for col in group if col != 'group'] for name, group in data.groupby(by='group')]
    sd = [[np.std(group[col]) for col in group if col != 'group'] for name, group in data.groupby(by='group')]
    return mu, sd

def swap_attribute_vals(data):
    """
    """
    #df.reindex(['a','c','b'])

def shape_groups(data, *, groups=5):
    """
    Determine groups on the class variable. Negatives will be one,
    big group, whereas positive provocations are subdued in an n
    amount of groups (standard is 5).
    """
    data['ThresholdCumupeanutprotein'].describe()
    # Exclude negatives - if present
    distinct_types = data['ThresholdCumupeanutprotein'].eq(9.615805) == False
    # (Still introduces NaN values for negatives!)
    data['group'] = pd.qcut(data['ThresholdCumupeanutprotein'][distinct_types], q=groups)
    return data

def generate_instances(data, *, instances=100):
    """
    Calculates the mean and standard deviation of all attributes,
    creates new instances based on the Gaussian method.
    """
    # Distinction between categorial and numeric
    calculations = calculate_measurements(data)
    mu, sd = calculations[0], calculations[1]
    # Remove group as it served its purpose
    data = data.drop('group', 1)
    for i in range(instances):
        # Pick a random group each time
        n = random.randint(0, len(mu) - 1)
        # Add to a growing dataframe
        data.loc[len(data)] = [random.gauss(mu[n][a], sd[n][a]) for a in range(len(mu[n]))]
    return data

def generate_instances_random(data, *, instances=100):
    """
    """
    calculations = calculate_measurements(data)
    mu, sd = calculations[0], calculations[1]
    data = data.drop('group', 1)
    for in in range(instances):
        n = random.randint(0, len(mu) - 1)
        data.loc[len(data)] = [func(mu[n][a], sd[n][a] for a in range(len(mu[n])]
    return data

def main():
    """
    """
    # Read in data
    both_types = pd.read_csv("~/Desktop/both_types.csv")\
        .replace("?", 0).apply(pd.to_numeric, errors='ignore')
    pos_only = pd.read_csv("~/Desktop/positives_only.csv")\
        .replace("?", 0).apply(pd.to_numeric, errors='ignore')
    # Determine groups
    both_types = shape_groups(both_types)
    pos_only = shape_groups(pos_only)
    # Generate new instances
    new_pos = generate_instances_gaus(pos_only, instances=2)
    new_both = generate_instances_gaus(both_types, instances=2)
    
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
