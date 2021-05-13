#!/usr/bin/env python3

"""
"""

# Information
__author__ = "Dennis Scheper and Martijn van der Werff"
__date__ = "09/05/2021"
__type__ = "Script"

# Imports
import os
import argparse
import data_aug as da
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from math import sqrt
from sklearn.model_selection import cross_validate, cross_val_predict
from sklearn.model_selection import LeaveOneOut
## Algorithms
from sklearn.ensemble import RandomForestRegressor
from sklearn.gaussian_process import GaussianProcessRegressor as GPR
from sklearn.metrics.pairwise import polynomial_kernel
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
    path = is_unique("C:/Users/Dennis/Desktop/CSVs/{}".format(name))
    # Write pd dataframe to csv (to commons)
    data.to_csv(path, index=False, header=True)
    return 0


def train(data, model):
    """
    Simply trains a model
    """
    # Split class from the dataset
    data_x = data.drop('ThresholdCumupeanutprotein', 1)
    data_y = data['ThresholdCumupeanutprotein']
    np.random.seed(0)
    indices = np.random.permutation(len(data_x))
    x_train, y_train  = data_x.iloc[indices[:-10]], data_y.iloc[indices[:-10]]
    x_test, y_test = data_x.iloc[indices[-10:]], data_y.iloc[indices[-10:]]
    model.fit(x_train, y_train)
    model.predict()
    return 0


def cross_val(data, model, *,
              cv=LeaveOneOut(),
              scoring=['neg_mean_absolute_error',
                       'neg_root_mean_squared_error',
                       'neg_mean_absolute_percentage_error']):
    """
    Cross-validation function (more explanation needed).
    """
    x, y = data.drop('ThresholdCumupeanutprotein', 1), data['ThresholdCumupeanutprotein']
    scores = cross_validate(model, x, y, cv=cv, scoring=scoring)
    predicted = cross_val_predict(model, x, y, cv=cv)
    return scores, predicted


def visualize():
    """
    Function that makes it possible to visualize processes.
    """
    fig, ax = plt.subplots()
    ax.scatter(y, predicted, edgecolors=(0, 0, 0))
    ax.plot([y.min(), y.max()], [y.min(), y.max()], 'k--', lw=4)
    ax.set_xlabel('Measured')
    ax.set_ylabel('Predicted')
    plt.show()

def main():
    """
    Main function.
    """
    # NOTE: This is all test data, look for the Jupyter notebook #
    # for an in-depth explanation and many visualizations!       #
    
    # Declare amount of instances for data augmentation
    parser = argparse.ArgumentParser(description='')
    parser.add_argument('-i', "--instances", required=True, type=int,
                        help="Amount of instances", metavar='')
    args = parser.parse_args()
    # Load in existing data; replace '?' (former NaNs) to zero
    both_types = pd.read_csv("~/Desktop/both_types.csv") \
        .replace("?", 0).apply(pd.to_numeric, errors='ignore')
    pos_only = pd.read_csv("~/Desktop/positives_only.csv") \
        .replace("?", 0).apply(pd.to_numeric, errors='ignore')
    # Generate new instances
    new_pos = da.generate_instances(pos_only, index=5, instances=args.instances)
    new_both = da.generate_instances(both_types, index=11, instances=args.instances)
    # Record newly generated instances by writing to a CSV
    write_csv(new_both, name=f'both_{args.instances}')
    write_csv(new_pos, name=f'pos_{args.instances}')
    # Test on multiple algorithms at once, with the same settings as used in Weka
    models_both = [RandomForestRegressor(), SVR(kernel='poly', epsilon=0.001), GPR()]
    models_pos = [SVR(kernel='poly', epsilon=0.001), GPR(), LinearRegression()]
    # Training
    train_both = [train(new_both, model=model) for model in models_both]
    train_pos = [train(new_pos, model=model) for model in models_pos]
    # Cross-validation
    cross_both = [cross_val(new_both, model=model) for model in models_both]
    cross_pos = [cross_val(new_pos, model=model) for model in models_pos]
    # Basic visualization
    

if __name__ == "__main__":
    main()
