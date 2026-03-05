import pandas as pd
from utils.config import *


def load_dataset(path_to_dataset):
    return pd.read_csv(path_to_dataset, index_col = 0)

