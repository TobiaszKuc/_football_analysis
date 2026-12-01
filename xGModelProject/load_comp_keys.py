from statsbombpy import sb

#returns keys of the 2015/2016 seasons for the big 5 leagues

def load_comp_keys():
    comps = sb.competitions()
    season_keys = comps[(comps["season_name"] == "2015/2016") 
                        & (comps["competition_id"].isin((9, 11, 7, 2, 12)))][["competition_id", "season_id"]]
    return season_keys