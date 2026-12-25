# xG model project

## Goal
I am building an expected goals (xG) model based on StatsBomb open data. I want to find out whether finishing skill, measured with this model, is a stable trait of a player or just noise. Most of the concept work is done in the Claude desktop app, where Claude acts as my Socratic tutor and critiques my ideas. Do not change those decisions here.

## Rules
1. Base all code on the file(s) I name at the start of the task. For each part, quote a unique line from the source that I can find with Ctrl+F. You may add imports, headings and formatting.
2. If the task needs a method or concept that is not in the source, stop and name what is missing in one sentence. Do not list the steps or decisions needed to solve it. Ask for my concept first and only then criticise it. I write the first version myself.
3. If you find an error in my code, tell me right away: what is wrong, your version and why it is better. Do not change it without my permission. List other improvements at the end, three at most.
4. Before writing any markdown, tell me how you understand my goal and wait for my explicit "ok". I write the conclusions myself.
5. I do everything related to git. If something is impossible without git, explain why and ask for permission.

## Project facts
- Data: StatsBomb Open Data 2015/16, top 5 leagues, 1823 matches, 45,719 shots.
- Ligue 1 has 377 matches, not 380. This is expected.
- Shots are in a Parquet file in `data/`. Never re-download them (30+ minutes).
- In `under_pressure`, `shot_one_on_one`, `shot_aerial_won` and `shot_first_time`, NaN means "no", not missing data.
- Penalties stay in the file but are excluded from the model. Direct free kicks are included, with a flag.
- Use the project's `.venv` (Python 3.12).