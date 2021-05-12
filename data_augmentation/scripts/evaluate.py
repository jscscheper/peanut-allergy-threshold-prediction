#!/usr/bin/env python3

"""
"""

# Information
__author__ = "Dennis Scheper and Martijn van der Werff"
__date__ = "09/05/2021"
__type__ = "Script"

# Imports
import os
import data_aug as da
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from math import sqrt
from sklearn.model_selection import cross_validate
from sklearn.model_selection import LeaveOneOut
## Algorithms
from sklearn.ensemble import RandomForestRegressor
from sklearn.gaussian_process import GaussianProcessRegressor as GPR
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor
from sklearn.linear_model import LinearRegression

# Functions
def is_unique(path):
    """
    Check whether a path is unique, otherwise make
    the filename unique by adding a number.
    This way, newly generated data can be recorded
    automatically on every run.
    """
    filename, extension = os.path.splitext(path)
    counter = 1
    while os.path.exists(path):
        path = filename + " (" + str(counter) + ")" + extension
        counter += 1
    return path
    
    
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
    # Check whether path is unique - otherwise make it unique
    path = is_unique("/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/new_datasets/{}".format(name))
    # Write pd dataframe to csv (to commons)
    data.to_csv(path, index=False, header=True)
    return 0


def cross_val(data, model, *, scoring=['neg_mean_squared_error']):
    """
    Cross-validation function (more explanation needed).
    """
    cv = LeaveOneOut()
    scores = cross_validate(model, data.drop('ThresholdCumupeanutprotein', 1),
                            data['ThresholdCumupeanutprotein'], cv=cv,
                            scoring=scoring)
    return scores


def show_distribution(data):
    """
    Function that makes it possible to visualize processes.
    """
    plt.plot(data)
    plt.show()


def main():
    """
    Main function.
    """
    # Work with one variable to handle multiple operations at once
    INSTANCES = 100
    # Load in existing data
    both_types = pd.read_csv("/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/both_types.csv") \
        .replace("?", 0).apply(pd.to_numeric, errors='ignore')
    pos_only = pd.read_csv("/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/positives_only.csv") \
        .replace("?", 0).apply(pd.to_numeric, errors='ignore')
    # Generate new instances
    new_pos = da.generate_instances(pos_only, index=5, instances=INSTANCES)
    new_both = da.generate_instances(both_types, index=11, instances=INSTANCES)
    # Record newly generated instances by writing to a CSV
    write_csv(new_both, name=f'both_{INSTANCES}')
    write_csv(new_pos, name=f'pos_{INSTANCES}')
    # Test on multiple algorithms at once
    models_both = [RandomForestRegressor(), SVR(), GPR()]
    models_pos = [SVR(), GPR(), LinearRegression()]
    eval_both = [cross_val(new_both, model=model) for model in models_both]
    eval_pos = [cross_val(new_pos, model=model) for model in models_pos]
    

if __name__ == "__main__":
    main()
