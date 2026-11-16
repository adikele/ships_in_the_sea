'''google_gem. 4 Nov

Here is the complete script. 
It uses pandas to read the data row-by-row for each ship and automatically cuts off the journey 
when the destination latitude threshold is crossed.

''' 
import pandas as pd

def extract_single_journeys(input_file="total_data.csv", output_file="ship_single_journey.csv"):
    try:
        # 1. Load the raw data
        df = pd.read_csv(input_file)
        
        # --- CONFIGURATION (Adjust these to match your actual CSV headers) ---
        SHIP_COL = "ship_name"  # Column identifying the ship (e.g., 'vessel', 'MMSI')
        LAT_COL = "latitude"    # Column name for Latitude
        
        SHIP_A_NAME = "Ship A"  # Identifier for Ship A
        SHIP_B_NAME = "Ship B"  # Identifier for Ship B
        
        # --- PORT BOUNDARY LATITUDES ---
        # Helsinki is roughly at 60.16° N, Tallinn is roughly at 59.43° N
        TALLINN_ARRIVED_LAT = 59.47   # Cutoff when Ship A arrives going South
        HELSINKI_ARRIVED_LAT = 60.13  # Cutoff when Ship B arrives going North
        # ---------------------------------------------------------------------

        print("Processing journeys using coordinate tracking...")

        # 2. Process Ship A (Helsinki -> Tallinn)
        # Sort by index/time to preserve chronological order of the trip
        ship_a_all = df[df[SHIP_COL] == SHIP_A_NAME].copy()
        
        ship_a_journey = []
        for _, row in ship_a_all.iterrows():
            ship_a_journey.append(row)
            # Stop if Ship A moves far south enough to reach Tallinn
            if row[LAT_COL] <= TALLINN_ARRIVED_LAT:
                break
        
        ship_a_df = pd.DataFrame(ship_a_journey)

        # 3. Process Ship B (Tallinn -> Helsinki)
        ship_b_all = df[df[SHIP_COL] == SHIP_B_NAME].copy()
        
        ship_b_journey = []
        for _, row in ship_b_all.iterrows():
            ship_b_journey.append(row)
            # Stop if Ship B moves far north enough to reach Helsinki
            if row[LAT_COL] >= HELSINKI_ARRIVED_LAT:
                break
                
        ship_b_df = pd.DataFrame(ship_b_journey)

        # 4. Combine and save the segments
        final_df = pd.concat([ship_a_df, ship_b_df], ignore_index=True)
        final_df.to_csv(output_file, index=False)
        
        print(f"Success! Saved {len(final_df)} rows to '{output_file}'.")
        print(f" -> Ship A: {len(ship_a_df)} points (Helsinki -> Tallinn)")
        print(f" -> Ship B: {len(ship_b_df)} points (Tallinn -> Helsinki)")

    except FileNotFoundError:
        print(f"Error: Could not find '{input_file}'.")
    except KeyError as e:
        print(f"Error: Column header {e} not found. Please check your CSV column names.")

if __name__ == "__main__":
    extract_single_journeys()
