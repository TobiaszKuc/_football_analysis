from statsbombpy import sb
import pandas as pd
import logging


old_commit_bundesliga = "https://raw.githubusercontent.com/hudl/open-data/b878744c829ac326f4560fbab37e084b03abe44d/data/matches/9/27.json"
columns_to_pick_matches = ["match_id", "match_date", "competition_name", "home_score", "away_score"]
columns_to_pick_shots = ["location", "shot_body_part", "shot_type", "under_pressure", "shot_one_on_one", "shot_first_time", "shot_technique", 
                         "play_pattern", "shot_aerial_won", "shot_freeze_frame", "shot_outcome", "shot_statsbomb_xg", "id", "match_id", "player",
                         "player_id", "team"]


#returns keys of the 2015/2016 seasons for the big 5 leagues

def load_comp_keys():
    comps = sb.competitions()
    season_keys = comps[(comps["season_name"] == "2015/2016") 
                        & (comps["competition_id"].isin((9, 11, 7, 2, 12)))][["competition_id", "season_id"]]
    return season_keys

#returns match_id, match_date, score and competition name
#Bundesliga was imported from an earlier commit of the repo, since there was an update leaving only Bayer Leverkusen matches for 2015/2016 season

def load_matches():
    one_league_matches = []
    leagues = load_comp_keys()
    leagues = leagues[leagues["competition_id"] != 9]

    for row in leagues.itertuples():
        league = sb.matches(competition_id = row.competition_id, season_id = row.season_id)
        league = league[columns_to_pick_matches]
        one_league_matches.append(league)
    
    bl_raw = pd.read_json(old_commit_bundesliga)
    bl_raw["competition_name"] = bl_raw["competition"].apply(lambda x: x["competition_name"])
    bl_raw = bl_raw[columns_to_pick_matches]
    one_league_matches.append(bl_raw)
    
    matches = pd.concat(one_league_matches, ignore_index = True)
    return matches

#returns shots of every match one by one
def load_shots(match_id):
    
    events = sb.events(match_id=match_id)
    only_shots = events[events["type"] == "Shot"]
    only_shot_stats = only_shots.reindex(columns=columns_to_pick_shots)
    return only_shot_stats

def load_all_shots(matches):
    one_match_shots = [] 
    failed_matches = []
    
    match_counter = 0
    total = len(matches)
    for row in matches.itertuples():
        match_counter += 1
        try: 
            one_match = load_shots(row.match_id)
            one_match_shots.append(one_match)
        except Exception as e:
            failed_matches.append(row.match_id)     
            logging.warning(f"Skipped {row.match_id}: {e}")

            
        if match_counter % 50 == 0:
            logging.info(f"Match {match_counter} of {total}.")
        
    logging.info(f"Done: {total - len(failed_matches)} ok, {len(failed_matches)} failed")
    
    if len(failed_matches) > 0:
        logging.warning(f"Failed matches: {failed_matches}")

    all_shots = pd.concat(one_match_shots, ignore_index=True)
    match_info = matches[["match_id", "match_date", "competition_name", "home_score", "away_score"]]
    all_shots = pd.merge(
        left = all_shots,
        right = match_info,
        left_on = "match_id",
        right_on = "match_id",
        how = "left")
    
    return all_shots