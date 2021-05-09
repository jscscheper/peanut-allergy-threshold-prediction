#!/usr/bin/env python3

"""
"""

import data_aug as da
import pandas as pd

def write_csv(data, *, name='name.csv'):
    """
    Writes a new csv file containing existing and
    newly generated instances.
    """
    # Check if group column is deleted
    if data['group']:
        # Delete group column
        data.drop('group', axis=1, inplace=True)
    # Check if csv extension is used in name
    if not name.endswith('.csv'):
        name = name + '.csv'
    # Write pd dataframe to csv
    data.to_csv(r'/commons/Themas/Thema11/VliegBoerstra/DennisMartijn/new_instances/{name}',
                index=False, header=True)
    return 0

def main():
    # Load in existing data
    both_types = pd.read_csv("~/Desktop/both_types.csv")\
        .replace("?", 0).apply(pd.to_numeric, errors='ignore')
    pos_only = pd.read_csv("~/Desktop/positives_only.csv")\
        .replace("?", 0).apply(pd.to_numeric, errors='ignore')
    groups_both, groups_pos = da.shape_groups(both_types), da.shape_groups(groups_pos)
    # Generate new instances
    new_pos = da.generate_instances_gaus(pos_only, instances=2)
    new_both = da.generate_instances_gaus(both_types, instances=2)
    # Generate new instances by swapping
    new_pos = da.swap_attribute_vals(pos_only[0:2], instances=2)
    new_both = da.swap_attribute_vals(both_types)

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
