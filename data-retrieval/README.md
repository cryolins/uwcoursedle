# data-retrieval
Welcome to the data retrieval section of this project! Here is where I get courses data from the UWaterloo Open API, process it to filter for the interesting courses to keep for the game, and run some data analysis to ensure the most intuitive and balanced gameplay!

## Order to run scripts
**(The order to run python scripts to generate `courses.json` in frontend $lib)**
1. Run `uwuc_scraper.py` to scrape subjects from the undergraduate calendar. (I wanted to keep this to exactly the subjects found on the calendar so I didn't want to just call the API again) Should output to `ucal_subjects.json`
2. Run `fetch_source.py` to call the UWaterloo API to get the courses. This requires a `UW_API_KEY` environment variable in a `.env` file. Should output to `first-pass.json`
3. Run `filter_playable.py` to filter and aggregate courses into each playable course. Should output to `courses-source.json` and `playable-list.json`
4. Run `prep_embeddings.py` to get the embeddings for each course. Runs a HuggingFace model locally for embeddings
There should now be a `courses.json` file in `$lib/domain/server/`
5. Run `filter_daily_by_vecs.py` to further filter the playables list and output to the `playable-list.json` in `$lib/domain/server/`
6. Run `edit_upd_msgs.py` to output to the `updated.json` in `$lib/components/custom/dialogs/` to update the how to play message