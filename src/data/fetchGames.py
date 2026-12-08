# fetches the game ids and stuff 

import pandas as pd
from nba_api.stats.endpoints import leaguegamefinder
from datetime import datetime


gameFinder = leaguegamefinder.LeagueGameFinder(date_from_nullable="10/24/2023" , date_to_nullable=datetime.today().strftime('%m/%d/%Y'))
games = gameFinder.get_data_frames()[0]


games.to_csv('games.csv')
# gamelog_tatum = playergamelog.PlayerGameLog(player_id = '1628369', season='2026') 
# gamelog_tatum_df = gamelog_tatum.get_data_frames()[0]
# print(gamelog_tatum_df)

