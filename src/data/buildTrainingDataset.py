import pandas as pd
# from nba_api.stats.endpoints import leaguegamefinder
from datetime import datetime


# from feature.labels import FinalScoreResult
# from feature.gameStateBuilder import build_game_states
# from utils.time_utils import timeToSeconds
# import fetchGames

games = pd.read_csv('dec25_2025_games.csv')

game_ids = games["GAME_ID"].unique().tolist() # gives you all unique GAME_IDs and is in list form

for i in game_ids:
    print(i)
   














# gameFinder = leaguegamefinder.LeagueGameFinder(date_from_nullable="10/24/2023" , date_to_nullable=datetime.today().strftime('%m/%d/%Y'))
# games = gameFinder.get_data_frames()[0]


# games.to_csv('games.csv')