"""
This module contains some data augmentation functions
that generate new instances based on existing ones.
"""

# Information
__author__ = "Dennis Scheper and Martijn van der Werff"
__date__ = "07/05/2021"
__type__ = "Module"

# Imports
import pandas as pd
import numpy as np
import random

# Functions
def calculate_measurements(data):
    """
    Calculates mu and sd for each column per group.
    """
    mu = [[np.mean(group[col]) for col in group if col != 'group'] for name, group in data.groupby(by='group')]
    sd = [[np.std(group[col]) for col in group if col != 'group'] for name, group in data.groupby(by='group')]
    return mu, sd


def swap_attribute_vals(data, *, instances=100):
    """
    """
    # Determine the share of each (unique) value
    ## Extend to per group! (negative and positive)
    # If group exists, remove it from the dataframe
    data = data.drop('group', axis=1, errors='ignore')
    perc_unique = [(data[col].unique(), data[col].value_counts()/len(data)) for col in data if col != 'group']
    for i in range(instances):
        part = [random.choices(counts, weights=percentage) for counts, percentage in perc_unique]
        data.loc[len(data)] = [item for sub_list in part for item in sub_list]
    return data
    

def shape_groups(data, *, groups=5):
    """
    Determine groups on the class variable. Negatives will be one,
    big group, whereas positive provocations are subdued in an n
    amount of groups (standard is 5).
    """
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


def generate_instances_alternative(data, *, func=random.gauss, instances=100):
    """
    Calculates the mean and standard deviation of all attributes,
    creates new instances based on a given function;the Gaussian
    method is seen as standard.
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
        data.loc[len(data)] = [func(mu[n][a], sd[n][a]) for a in range(len(mu[n]))]
    return data


if __name__ == "__main__":
    # Test data; evaluation in other script
    both_types = pd.read_csv("/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/both_types.csv")\
        .replace("?", 0).apply(pd.to_numeric, errors='ignore')
    groups = shape_groups(both_types)
    ## Combine?
    new_numeric = generate_instances(groups.iloc[:, 11:], instances=10)
    new_categorial = swap_attribute_vals(groups.iloc[:, : 11], instances=10)
    # Merge both
    new_instances = pd.concat([new_categorial, new_numeric], axis=1, ignore_index=True)
    print("=== Existing ({}) and newly ({}) generated instances ===".format(
        len(both_types), len(new_instances)-len(both_types)))
    print(new_instances)
