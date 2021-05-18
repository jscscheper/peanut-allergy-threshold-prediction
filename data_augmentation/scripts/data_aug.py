"""
This module contains some data augmentation functions
that generate new instances based on existing ones.
"""

# Information
__author__ = "Martijn van der Werff (345772) and Dennis Scheper (373689)"
__date__ = "07/05/2021"
__type__ = "Module"

# Imports
import pandas as pd
import numpy as np
import random
import warnings

from pandas.core.common import SettingWithCopyWarning

# Functions
def wrapper(data, func, instances):
    """
    Add noise to new numeric instances.
    """
    # Distinction between categorial and numeric
    groups = shape_groups(data, groups=groups)
    # Add group column (last column) to the subset
    categorical_set = pd.concat([groups.iloc[:, : index], groups['group']], axis=1)
    numeric_set = groups.iloc[:, index:]
    # Calculate probability
    perc_unique = [[(group[col].unique(), group[col].value_counts()/len(group)) for col in group if col != 'group']
                   for name, group in categorical_set.groupby(by='group')]
    # Calculate sd and mu
    mu = [[np.mean(group[col]) for col in group if col != 'group'] for name, group in data.groupby(by='group')]
    sd = [[np.std(group[col]) for col in group if col != 'group'] for name, group in data.groupby(by='group')]
    # Drop group
    new_data = pd.DataFrame(columns=data.columns).drop('group', 1)
    for i in range(instances):
        # Pick a random group each time
        n = random.randint(0, len(mu) - 1)
        # Add to a growing dataframe
        new_cat = [random.choices(counts, weights=percentage) for counts, percentage in perc_unique[n]]
        new_cat = [item for sub_list in new_cat for item in sub_list]    
        new_num = [round(func(mu[n][a], sd[n][a]), ndigits=6).clip(min=0) for a in range(len(mu[n]))]
        # Add a growing to dataframe
        new_data.loc[len(new_data)] = pd.concat([new_cat, new_num], axis=0)
    return new_data


def swap_attribute_vals(data, instances):
    """
    Determining the share of the occurance of a valuation
    per group, and using to it to generate new instances
    based on this share.
    """
    # Share per group
    perc_unique = [[(group[col].unique(), group[col].value_counts()/len(group)) for col in group if col != 'group']
                   for name, group in data.groupby(by='group')]
    new_data = pd.DataFrame(columns=data.columns).drop('group', 1)
    for i in range(instances):
        n = random.randint(0, len(perc_unique) - 1)
        # Weigh choices
        part = [random.choices(counts, weights=percentage) for counts, percentage in perc_unique[n]]
        # Remove exta lists as in '[1], [2], ...' and add to a growing dataframe
        new_data.loc[len(new_data)] = [item for sub_list in part for item in sub_list]      
    return new_data
    

def shape_groups(data, groups):
    """
    Determine groups on the class variable. Negatives will be one,
    big group, whereas positive provocations are subdued in an n
    amount of groups (standard is 5).
    """
    # Determine the amount of unique valuations in the class
    distinct_type = data['ThresholdCumupeanutprotein'].unique()
    if len(distinct_type) == 1:
        # Negatives
        data['group'] = '9.6'
    else:
        # Positives
        data['group'] = pd.qcut(data['ThresholdCumupeanutprotein'], q=groups)
    return data
    

def wrapper(data, index, func, instances, groups):
    """
    Calculates the mean and standard deviation of all attributes,
    creates new instances based on a given function; the Gaussian
    method is seen as standard.
    """  
    # Distinction between categorial and numeric
    groups = shape_groups(data, groups=groups)
    # Add group column (last column) to the subset
    categorical_set = pd.concat([groups.iloc[:, : index], groups['group']], axis=1)
    new_numeric = add_noise(groups.iloc[:, index:], instances=instances, func=func)
    new_categorial = swap_attribute_vals(categorical_set, instances=instances)
    # Add back together (randomly) based on the group column
    new_instances = pd.concat([new_categorial, new_numeric], axis=1)
    data = pd.concat([data, new_instances], axis=0)
    # Return extended dataframe without the group column
    return data.drop('group', 1)

def generate_instances(data, index, *, func=random.gauss, instances=100, groups=5):
    """
    A function that generates new instances by directing and calling upon other functions.
    Main focus is on treating dataframes
    Parameters:
        - data: a dataframe
        - index: distinction between categorical and numeric data
        (Optional)
        - func: function that is used for generating new, numeric columns
        - instances: the amount of new instances
        - groups: amount of groups for splitting the class in
    """
    warnings.simplefilter(action="ignore", category=SettingWithCopyWarning)
    if index == 11:
        # Distribute instances over two function calls
        instances = round(instances/2)
        # Split the data over positive and negative provocations
        mask = data['ThresholdCumupeanutprotein'] == 9.615805
        data_neg = wrapper(data[mask], index=index, func=func, instances=instances, groups=groups)
        data_pos = wrapper(data[~mask], index=index, func=func, instances=instances, groups=groups)
        data = pd.concat([data_neg, data_pos], axis=0)    
    else:
        data = wrapper(data, index=index, func=func, instances=instances, groups=groups)
    return data

if __name__ == "__main__":
    # Test data on both types; evaluation in other script
    both_types = pd.read_csv("/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/both_types.csv")\
        .replace("?", 0).apply(pd.to_numeric, errors='ignore')
    # Run with standard settings and ten instances
    new_dataset = generate_instances(both_types, index=11, instances=10)
    print("=== Existing ({} instances) and newly ({} instances) generated instances ===".format(
        len(both_types), len(new_dataset)-len(both_types)))
    print(new_dataset)
