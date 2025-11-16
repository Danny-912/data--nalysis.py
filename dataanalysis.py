

def analyze_life_expectancy_data():
    # Initialize variables
    min_life_expectancy = float('inf')
    max_life_expectancy = float('-inf')
    min_year = ""
    min_country = ""
    max_year = ""
    max_country = ""

    # Load dataset
    with open('life-expectancy.csv', 'r') as file:
        next(file)  # Skip header
        for line in file:
            parts = line.strip().split(',')
            entity = parts[0]
            code = parts[1]
            year = parts[2]
            expectancy = float(parts[3])

            # Update min and max life expectancy
            if expectancy < min_life_expectancy:
                min_life_expectancy = expectancy
                min_year = year
                min_country = entity
            if expectancy > max_life_expectancy:
                max_life_expectancy = expectancy
                max_year = year
                max_country = entity

    # Display min and max life expectancy
    print(f"The overall max life expectancy is: {max_life_expectancy} from {max_country} in {max_year}")
    print(f"The overall min life expectancy is: {min_life_expectancy} from {min_country} in {min_year}")

    # Get year of interest from user
    year_of_interest = input("Enter the year of interest: ")

    # Calculate average life expectancy for year of interest
    total_expectancy = 0
    count = 0
    min_expectancy_year = float('inf')
    max_expectancy_year = float('-inf')
    min_country_year = ""
    max_country_year = ""
    with open('life-expectancy.csv', 'r') as file:
        next(file)  # Skip header
        for line in file:
            parts = line.strip().split(',')
            entity = parts[0]
            code = parts[1]
            year = parts[2]
            expectancy = float(parts[3])

            if year == year_of_interest:
                total_expectancy += expectancy
                count += 1
                if expectancy < min_expectancy_year:
                    min_expectancy_year = expectancy
                    min_country_year = entity
                if expectancy > max_expectancy_year:
                    max_expectancy_year = expectancy
                    max_country_year = entity

    if count > 0:
        average_expectancy = total_expectancy / count
        print(f"For the year {year_of_interest}:")
        print(f"The average life expectancy across all countries was {average_expectancy:.2f}")
        print(f"The max life expectancy was in {max_country_year} with {max_expectancy_year:.2f}")
        print(f"The min life expectancy was in {min_country_year} with {min_expectancy_year:.2f}")
    else:
        print(f"No data found for year {year_of_interest}")

if __name__ == "__main__":
    analyze_life_expectancy_data()

