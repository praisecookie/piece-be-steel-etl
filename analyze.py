"""
Uses DuckDB to merge GitHub, Emissions, and Google Traffic data to calculate the Stillness Multiplier.
"""
import duckdb


def run_pipeline():
    # Initialize an in-memory DuckDB database
    conn = duckdb.connect(':memory:')

    print("Initializing DuckDB Engine...")

    # SQL query to load, join, and analyze the JSON files
    query = """
    WITH traffic AS (
        SELECT 
            timestamp::TIMESTAMP AS time,
            congestion_percentage AS noise_level
        FROM read_json_auto('data/traffic_activity.json')
    ),
    emissions AS (
        SELECT 
            timestamp::TIMESTAMP AS time,
            pm2_5_diesel_proxy AS generator_fumes
        FROM read_json_auto('data/emissions_activity.json')
        WHERE location = 'Oshodi_Mainland' -- Focusing on one hub for the baseline
    ),
    github AS (
        SELECT 
            COUNT(event_id) AS commit_count
        FROM read_json_auto('data/github_activity.json')
    )
    
    -- In a live 24/7 pipeline, we would group by the HOUR(time). 
    -- Since we have a single snapshot right now, we will display the current state.
    SELECT 
        strftime(current_timestamp, '%Y-%m-%d %H:%M:%S') AS analysis_run_time,
        t.noise_level AS current_traffic_congestion,
        e.generator_fumes AS current_air_pollution,
        g.commit_count AS recent_developer_commits,
        -- The Stillness Multiplier formula
        ROUND(g.commit_count / NULLIF((t.noise_level + e.generator_fumes), 0), 4) AS stillness_multiplier
    FROM traffic t
    LEFT JOIN emissions e ON 1=1 -- Dummy join for the snapshot
    LEFT JOIN github g ON 1=1;
    """

    # Execute the query and fetch the results as a Pandas DataFrame for clean printing
    result_df = conn.execute(query).df()

    print("\n=== PIECE BE STEEL: CURRENT LAGOS SNAPSHOT ===")
    print(result_df.to_markdown(index=False))
    print("==============================================\n")


if __name__ == "__main__":
    run_pipeline()
