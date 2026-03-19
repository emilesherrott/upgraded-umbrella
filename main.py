from db.db import connect, run_sql_file
from db.db_utilities import date, add_antenna, add_record

from classes.antenna import Antenna
from classes.record import Record
from assign_job import find_closest_engineer, fetch_weather


connection = connect("app.db")
run_sql_file(connection, "./db/schema.sql")

add_antenna(connection, date())
add_record(connection, date())

# Finds the worst performing antenna
worst_performing_antenna = Record.lowest_average_signal_health(connection, 1, 1)

# Finds all the static information about that worst performing antenna
antenna_instance = Antenna.get_one(connection, worst_performing_antenna[0][0])



# Find the closest enginner to the worst performing antenna
engineer = find_closest_engineer(antenna_instance)

# FUnd the weather at worst performing antenna
weather = fetch_weather(antenna_instance)

if weather["temp_c"] >= 5 and weather["windspeed"] <= 30:
    print(f"{engineer["name"]} is the closest engineer able to work at the {antenna_instance.site_name} antenna in {antenna_instance.local_area}")
else:
    print(f"{engineer["name"]} is the cloest engineer able to work at {antenna_instance.site_name} in {antenna_instance.local_area} but the weather is good.")