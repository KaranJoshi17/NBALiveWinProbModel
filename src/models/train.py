# TRAINS THE MODEL

import pandas as pd
import torch , torch.nn , torch.optim
from utils.time_utils import timeToSeconds

from sklearn import train_test_split , LogisticRegression , accuracyscore , joblib


# load the data
df = pd.read_csv("dec25_2025_games.csv")


# the feature part

seconds_remaining = timeToSeconds()


# convert to tensors



# create DataLoader



# define the model



# loss function



# optimizer



# training loop



# save model




