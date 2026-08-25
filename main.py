import requests


# API URL
API_URL = "https://anapioficeandfire.com/api/houses"


def fetch_houses():
    """
    Fetch all houses from the Ice and Fire API.
    """

    try:
        response = requests.get(API_URL, timeout=10)

        # Check whether the request was successful
        response.raise_for_status()

        # Convert JSON response into Python object
        return response.json()

    except requests.exceptions.RequestException as e:
        print("Error while calling API:", e)
        return []


def create_house_list(houses):
    """
    Create a list containing only house name and region.
    """

    house_list = []

    for house in houses:

        house_data = {
            "name": house.get("name", "Unknown"),
            "region": house.get("region", "Unknown")
        }

        house_list.append(house_data)

    return house_list


def sort_houses(house_list):
    """
    Sort houses alphabetically by house name.
    """

    return sorted(
        house_list,
        key=lambda house: house["name"].lower()
    )


def write_to_file(house_list):
    """
    Write house name and region into a text file.
    """

    with open("houses.txt", "w", encoding="utf-8") as file:

        file.write("HOUSES OF ICE AND FIRE\n")
        file.write("=" * 60 + "\n\n")

        for index, house in enumerate(house_list, start=1):

            file.write(
                f"{index}. House: {house['name']}\n"
            )

            file.write(
                f"   Region: {house['region']}\n"
            )

            file.write("-" * 60 + "\n")


def main():

    print("=" * 60)
    print("       HOUSES OF ICE AND FIRE")
    print("=" * 60)

    # -------------------------------------------------
    # STEP 1: Fetch data from API
    # -------------------------------------------------

    print("\nFetching data from API...")

    houses = fetch_houses()

    if not houses:
        print("No house data received.")
        return

    print(f"Total houses received: {len(houses)}")

    # -------------------------------------------------
    # STEP 2: Create list of house names and regions
    # -------------------------------------------------

    house_list = create_house_list(houses)

    print("\nHouse list created successfully.")

    # -------------------------------------------------
    # STEP 3: Sort houses alphabetically
    # -------------------------------------------------

    sorted_houses = sort_houses(house_list)

    print("Houses sorted alphabetically.")

    # -------------------------------------------------
    # STEP 4: Display result
    # -------------------------------------------------

    print("\nFirst 10 houses:\n")

    for house in sorted_houses[:10]:

        print(
            f"{house['name']} -> {house['region']}"
        )

    # -------------------------------------------------
    # STEP 5: Write result to text file
    # -------------------------------------------------

    write_to_file(sorted_houses)

    print("\nComplete list written to houses.txt")

    print("\nAssignment completed successfully.")


# Program execution starts here
if __name__ == "__main__":
    main()