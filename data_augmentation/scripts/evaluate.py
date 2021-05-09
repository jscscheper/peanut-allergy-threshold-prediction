#!/usr/bin/env python3

"""
"""

# Information
__author__ = "Dennis Scheper and Martijn van der Werff"
__date__ = "09/05/2021"

# Imports
import data_aug as da
import pandas as pd

# Functions
def write_csv(data, *, name='name.csv'):
    """
    Writes a new csv file containing existing and
    newly generated instances.
    """
    # Check if group column is deleted
    data = data.drop('group', axis=1, errors='ignore')
    # Check if csv extension is used in name
    if not name.endswith('.csv'):
        name = name + '.csv'
    # Write pd dataframe to csv
    data.to_csv(r'/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/new_datasets/{name}',
                index=False, header=True)
    return 0

def main():
    """
    """
    # Load in existing data
    both_types = pd.read_csv("/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/both_types.csv")\
        .replace("?", 0).apply(pd.to_numeric, errors='ignore')
    pos_only = pd.read_csv("/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/positives_only.csv")\
        .replace("?", 0).apply(pd.to_numeric, errors='ignore')
    groups_both, groups_pos = da.shape_groups(both_types), da.shape_groups(groups_pos)
    # Generate new instances
    new_both = da.generate_instances(groups_both.iloc[:, 11:], instances=50)
    new_pos = da.generate_instances(groups_pos, instances=2)
    # Generate new instances by swapping
    new_both = da.swap_attribute_vals(both_types.iloc[:, : 11], instances=50)
    new_pos = da.swap_attribute_vals(pos_only, instances=2)

    ## For future use (as example):
    #arr_class = np.sort(test_posi.ThresholdCumupeanutprotein)

    #gmms = dict()

    #for cls in arr_class:
    #    print("Class: ", cls)
    #    x_train = pos_only[pos_only['ThresholdCumupeanutprotein'] == cls].values[:, :-1]
    #    gmm = GMM(n_components=1, covariance_type = 'full').fit(x_train)
    #    gmms[cls] = (gmm.means_, gmm.covariances_)

if __name__ == "__main__":
    main()
