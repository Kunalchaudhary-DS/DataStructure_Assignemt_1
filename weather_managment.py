# Function to create a single weather record
def make_weather_record(date, city, temperature):
    # Returns a dictionary representing a weather record
    return {"date": date, "city": city, "temperature": temperature}

# Function to nicely format a weather record for printing
def weather_record_str(rec):
    return f"[{rec['date']} | {rec['city']} | {rec['temperature']}°C]"

# Function to create the main data storage
def create_data_storage(years, cities):
    # Initializes a 2D list where each row is a year, each column is a city
    # Each cell will hold a list of weather records
    data = [[[] for _ in cities] for _ in years]
    return {"years": years[:], "cities": cities[:], "data": data}

# Function to add a new year to storage
def add_year(storage, year):
    if year in storage['years']:
        print("Year already exists.")
        return
    # Append the new year
    storage['years'].append(year)
    # Add an empty list for each city in the new row
    storage['data'].append([[] for _ in storage['cities']])
    print("Added year:", year)

# Function to add a new city to storage
def add_city(storage, city):
    if city in storage['cities']:
        print("City already exists.")
        return
    storage['cities'].append(city)
    # Add an empty cell for the new city in each year row
    for r in storage['data']:
        r.append([])
    print("Added city:", city)

# Function to insert a weather record
def insert(storage, record):
    try:
        # Extract the year from the date string
        year = int(record["date"].split("-")[0])
    except:
        print("Invalid date format! Use YYYY-MM-DD.")
        return

    # Automatically add year or city if they don't exist
    if year not in storage['years']:
        print("Year", year, "not found. Auto-adding year.")
        add_year(storage, year)
    if record["city"] not in storage['cities']:
        print("City", record["city"], "not found. Auto-adding city.")
        add_city(storage, record["city"])

    # Find row and column indices for storage
    r = storage['years'].index(year)
    c = storage['cities'].index(record['city'])
    # Append the record to the appropriate cell
    storage['data'][r][c].append(record)
    print("Inserted:", weather_record_str(record))

# Function to delete a record by city and date
def delete(storage, city, date):
    try:
        year = int(date.split("-")[0])
    except:
        print("Bad date format.")
        return

    # Check if year and city exist
    if year not in storage['years'] or city not in storage['cities']:
        print("Year/City not in storage!")
        return

    # Find the correct cell
    r = storage['years'].index(year)
    c = storage['cities'].index(city)
    cell = storage['data'][r][c]

    if not cell:
        print("No records present for", city, year)
        return

    # Remove records that match the given date
    before = len(cell)
    storage['data'][r][c] = [rec for rec in cell if rec['date'] != date]
    removed = before - len(storage['data'][r][c])

    if removed:
        print(f"Deleted {removed} record(s) for {city} in {year} with date {date}")
    else:
        print("No records found with that date to delete.")

# Function to retrieve records for a specific city and year
def retrieve(storage, city, year):
    if year not in storage['years'] or city not in storage['cities']:
        print("Year/City not in storage!")
        return None

    r = storage['years'].index(year)
    c = storage['cities'].index(city)
    cell = storage['data'][r][c]

    if not cell:
        print("Retrieved: No records for", city, year)
        return []

    print(f"Retrieved {len(cell)} record(s) for {city} {year}:")
    for rec in cell:
        print("  ", weather_record_str(rec))
    return cell

# Function to print a tabular snapshot of storage
def print_table(storage):
    header = ["Year"] + storage['cities']
    table = [header]

    # Build rows for each year
    for r_idx, year in enumerate(storage['years']):
        row = [str(year)]
        for c_idx in range(len(storage['cities'])):
            cell = storage['data'][r_idx][c_idx]
            if not cell:
                row.append("None")
            else:
                first = cell[0]
                row.append(f"{len(cell)} recs:{first['date']}|{first['temperature']}")
        table.append(row)

    # Calculate column widths for proper formatting
    cols = len(table[0])
    widths = [max(len(table[r][c]) for r in range(len(table))) + 2 for c in range(cols)]

    print("\nTable snapshot:")
    for r in range(len(table)):
        line = "".join(table[r][c].ljust(widths[c]) for c in range(cols))
        print(line)
    print()

# Display all records row-wise (year -> cities)
def rowMajorAccess(storage):
    print("Row-major order (year -> cities):")
    for r, year in enumerate(storage['years']):
        for c, city in enumerate(storage['cities']):
            cell = storage['data'][r][c]
            if not cell:
                print(year, "-", city, ":", "None")
            else:
                print(year, "-", city, f": {len(cell)} record(s)")
                for rec in cell:
                    print("   ", weather_record_str(rec))

# Display all records column-wise (city -> years)
def columnMajorAccess(storage):
    print("Column-major order (city -> years):")
    for c, city in enumerate(storage['cities']):
        for r, year in enumerate(storage['years']):
            cell = storage['data'][r][c]
            if not cell:
                print(year, "-", city, ":", "None")
            else:
                print(year, "-", city, f": {len(cell)} record(s)")
                for rec in cell:
                    print("   ", weather_record_str(rec))

# Fill empty cells with sentinel records to handle missing data
def handleSparseData(storage, sentinel=-00):
    filled = 0
    for r in range(len(storage['years'])):
        for c in range(len(storage['cities'])):
            if not storage['data'][r][c]:
                y = storage['years'][r]
                city = storage['cities'][c]
                # Insert a dummy record with sentinel value
                storage['data'][r][c].append(make_weather_record(str(y) + "-NA", city, sentinel))
                filled += 1
    print(f"Filled {filled} empty cells with sentinel: {sentinel}")
    return filled

# Analyze time and space complexity of operations
def analyzeComplexity(storage):
    rows = len(storage['years'])
    cols = len(storage['cities'])
    print("Complexity Analysis:")
    print(" Insert: O(1) per cell (after locating row/column).")
    print(" Delete: O(k) where k is number of records in the cell.")
    print(" Retrieve: O(1) to access the cell, O(k) to read k records.")
    print(" Row-major / Column-major access: O(rows*cols + total_records).")
    print(" Space: O(rows*cols + total_records).")
    print("Here rows =", rows, "and cols =", cols)

# Print only the non-empty inserted records
def print_only_inserted(storage):
    print("\nInserted records (only non-empty cells):")
    found = False
    for r, year in enumerate(storage['years']):
        for c, city in enumerate(storage['cities']):
            cell = storage['data'][r][c]
            if cell:
                found = True
                print(year, "-", city, "->", f"{len(cell)} record(s)")
                for rec in cell:
                    print("   ", weather_record_str(rec))
    if not found:
        print("No records inserted yet.")
    print()

# Main Program

if __name__ == "__main__":
    # Ask user to enter initial years
    yrs_input = input("Enter years separated by commas (e.g. 2023,2024) or press Enter to use none: ").strip()
    if yrs_input == "":
        years = []
    else:
        years = []
        for s in yrs_input.split(","):
            s = s.strip()
            if s:
                try:
                    years.append(int(s))
                except:
                    print("Ignoring invalid year:", s)

    # Ask user to enter initial cities
    cities_input = input("Enter cities separated by commas (e.g. Delhi,Mumbai) or press Enter to use none: ").strip()
    if cities_input == "":
        cities = []
    else:
        cities = [c.strip() for c in cities_input.split(",") if c.strip()]

    # Create the main storage
    storage = create_data_storage(years, cities)
    print("\nStorage created.")
    print("Years:", storage['years'])
    print("Cities:", storage['cities'])

    # Main menu loop
    while True:
        print("\nMenu")
        print("1. Insert a record ")
        print("2. Delete a record ")
        print("3. Retrieve records ")
        print("4. Show table ")
        print("5. Row-major access")
        print("6. Column-major access")
        print("7. Handle sparse data (sentinel)")
        print("8. Add a year")
        print("9. Add a city")
        print("10. Analyze complexity")
        print("11. Show only inserted records")
        print("0. Exit")

        choice = input("Enter choice: ").strip()

        # Insert record option
        if choice == "1":
            date = input("Enter date (YYYY-MM-DD): ").strip()
            city = input("Enter city: ").strip()
            temp_s = input("Enter temperature: ").strip()
            try:
                temp = float(temp_s)
            except:
                print("Invalid temperature.")
                continue
            rec = make_weather_record(date, city, temp)
            insert(storage, rec)

        # Delete record option
        elif choice == "2":
            date = input("Enter date (YYYY-MM-DD) of record to delete: ").strip()
            city = input("Enter city: ").strip()
            delete(storage, city, date)

        # Retrieve record option
        elif choice == "3":
            year_s = input("Enter year (YYYY) to retrieve: ").strip()
            city = input("Enter city: ").strip()
            try:
                year = int(year_s)
            except:
                print("Invalid year.")
                continue
            retrieve(storage, city, year)

        # Show table
        elif choice == "4":
            print_table(storage)

        # Row-major view
        elif choice == "5":
            rowMajorAccess(storage)

        # Column-major view
        elif choice == "6":
            columnMajorAccess(storage)

        # Handle sparse data
        elif choice == "7":
            s = input("Enter sentinel value or press Enter for default -00: ").strip()
            try:
                sentinel = float(s) if s else -00
            except:
                print("Invalid sentinel; using -00")
                sentinel = -00
            handleSparseData(storage, sentinel)

        # Add year
        elif choice == "8":
            y_s = input("Enter year to add (YYYY): ").strip()
            try:
                y = int(y_s)
                add_year(storage, y)
            except:
                print("Invalid year input.")

        # Add city
        elif choice == "9":
            city = input("Enter city name to add: ").strip()
            if city:
                add_city(storage, city)
            else:
                print("Empty city name ignored.")

        # Analyze complexity
        elif choice == "10":
            analyzeComplexity(storage)

        # Show only inserted records
        elif choice == "11":
            print_only_inserted(storage)

        # Exit the program
        elif choice == "0":
            print("Exiting. Bye!")
            break

        # Invalid choice
        else:
            print("Invalid choice. Try again.")
