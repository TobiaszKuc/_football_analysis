from statsbombpy import sb
import pandas as pd

#returns keys of the 2015/2016 seasons for the big 5 leagues

def load_comp_keys():
    comps = sb.competitions()
    season_keys = comps[(comps["season_name"] == "2015/2016") 
                        & (comps["competition_id"].isin((9, 11, 7, 2, 12)))][["competition_id", "season_id"]]
    return season_keys

#returns matches data, ids, scores, coaches and so on

def load_matches():
    one_league_matches = []
    leagues = load_comp_keys()

    for row in leagues.itertuples():
        league = sb.matches(competition_id = row.competition_id, season_id = row.season_id)

        one_league_matches.append(league)

    matches = pd.concat(one_league_matches, ignore_index = True)
    return matches
