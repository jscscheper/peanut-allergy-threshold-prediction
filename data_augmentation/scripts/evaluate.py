#!/usr/bin/env python3

"""
"""

# Information
__author__ = "Dennis Scheper and Martijn van der Werff"
__date__ = "09/05/2021"
__type__ = "Script"

# Imports
import data_aug as da
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.gaussian_process import GaussianProcessRegressor as GPR
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import LeaveOneOut


# Functions
def write_csv(data, *, name='name.csv'):
    """
    Writes a new csv file containing existing and
    newly generated instances.
    """
    # Check if group column is deleted (just to make sure)
    data = data.drop('group', axis=1, errors='ignore')
    # Check if csv extension is used in name
    if not name.endswith('.csv'):
        name = name + '.csv'
    # Write pd dataframe to csv to commons
    data.to_csv(f'/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/new_datasets/{name}',
                index=False, header=True)
    return 0


def cross_val(data, model):
    """

    """
    cv = LeaveOneOut()
    # Missing: n_jobs=-1
    n_scores = cross_val_score(model, data.drop('ThresholdCumupeanutprotein', 1),
                               data['ThresholdCumupeanutprotein'], cv=cv,
                               scoring='neg_mean_absolute_error', error_score='raise')
    return n_scores


def show_distribution(data):
    """

    """
    plt.plot(data)
    plt.show()
    return 0


def main():
    """
    Main
    """
    # Load in existing data
    both_types = pd.read_csv("/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/both_types.csv") \
        .replace("?", 0).apply(pd.to_numeric, errors='ignore')
    pos_only = pd.read_csv("/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/positives_only.csv") \
        .replace("?", 0).apply(pd.to_numeric, errors='ignore')
    new_pos = da.generate_instances(pos_only, index=5, instances=100)
    # new_both = da.generate_instances(both_types, index=11, instances=100)
    ## Test
    models = [RandomForestRegressor(), GPR()]
    for model in models:
        n_scores = cross_val(new_pos, model=model)
        show_distribution(n_scores)


if __name__ == "__main__":
    main()
