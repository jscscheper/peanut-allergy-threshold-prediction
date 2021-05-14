"""
A module that contains training, cross-validation and
visualization functions used in the Jupyter notebook.
"""

# Information
__author__ = "Dennis Scheper and Martijn van der Werff"
__date__ = "09/05/2021"
__type__ = "Module"

# Imports
import os
import argparse
import data_aug as da
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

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


def train(data, model):
    """
    A function that trains a model and returns
    the prediction and the actual class values.
    """
    if model == "SVR":
        model = SVR(kernel='poly', epsilon=0.001)
    # Split class from the dataset
    x = data.drop('ThresholdCumupeanutprotein', 1)
    y = data['ThresholdCumupeanutprotein']
    # Define parameters for splitting the data
    np.random.seed(0)
    indices = np.random.permutation(len(data_x))
    perc_split = int(len(data_x) * 0.2)
    # Split up in training- and testset
    x_train, y_train = x.iloc[indices[:-perc_split]], y.iloc[indices[:-perc_split]]
    x_test, y_test = x.iloc[indices[-perc_split:]], y.iloc[indices[-perc_split:]]
    # Define the model
    model = model()
    # Fit the model with training data
    model.fit(x_train, y_train)
    # Make predictions based on testdata
    prediction = model.predict(x_test)
    return prediction, y_test


def cross_val(data, model, *,
              cv=LeaveOneOut(),
              scoring=['neg_mean_absolute_error',
                       'neg_root_mean_squared_error',
                       'neg_mean_absolute_percentage_error']):
    """
    Cross-validation function (more explanation needed).
    """
    # Split data up
    x, y = data.drop('ThresholdCumupeanutprotein', 1), data['ThresholdCumupeanutprotein']
    # Cross-validate with resulting scoring metrics and predictions
    scores = cross_validate(model, x, y, cv=cv, scoring=scoring)
    predicted = cross_val_predict(model, x, y, cv=cv)
    return scores, predicted


def visualize_dis_class(data, bins, *, type="plt"):
    """
    """
    cls = data['ThresholdCumupeanutprotein']
    if type == "plt":
        plt.hist(cls, color = 'blue', edgecolor = 'black', bins=bins)
        # Add labels
        plt.title('Histogram of class variable, ThresholdCumupeanutprotein')
        plt.xlabel('Response threshold in pinda miligrams')
        plt.ylabel('Amount')
    if type == "sns":
        sns.distplot(cls, hist=True, kde=True, 
                 bins=bins, color = 'darkblue', 
                 hist_kws={'edgecolor':'black'},
                 kde_kws={'linewidth': 3})
    

def visualize_training(data, model):
    """
    Function that makes it possible to visualize processes.
    """
    predicted, y = data[0], data[1]
    fig, ax = plt.subplots()
    ax.scatter(y, predicted, edgecolors=(0, 0, 0))
    ax.plot([y.min(), y.max()], [y.min(), y.max()], 'k--', lw=4)
    ax.set_title(f'Training results gathered from the {model} function')
    ax.set_xlabel('Measured')
    ax.set_ylabel('Predicted')
    plt.show()

def visualize_cross(data):
    """
    """
    pass
    

def main():
    """
    Main function. Only for testing purposes!
    """
    # NOTE: This is all test data, look for the Jupyter notebook
    # for an in-depth explanation and many visualizations!
    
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
    models_both = [RandomForestRegressor, SVR, GPR]
    models_pos = [SVR, GPR, LinearRegression]
    models_both_cross = [RandomForestRegressor(), SVR(kernel='poly', epsilon=0.001), GPR()]
    models_pos_cross = [SVR(kernel='poly', epsilon=0.001), GPR(), LinearRegression()]
    # Training
    train_both = [train(new_both, model=model) for model in models_both]
    train_pos = [train(new_pos, model=model) for model in models_pos]
    # Cross-validation
    cross_both = [cross_val(new_both, model=model) for model in models_both_cross]
    cross_pos = [cross_val(new_pos, model=model) for model in models_pos_cross]
    # Basic visualization (training only)
    visualize_training(train_both[0])
    visualize_training(train_pos[0])
    return 0

if __name__ == "__main__":
    main()
