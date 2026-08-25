# Houses of Ice and Fire API

## Overview

This Python project consumes the **Ice and Fire Houses API** and performs the following operations:

* Fetches all houses from the API.
* Extracts the **House Name** and **Region**.
* Stores the data in a Python list.
* Sorts all houses alphabetically by house name.
* Writes the sorted data into a text file.

## API

```text
https://anapioficeandfire.com/api/houses
```

## Technologies Used

* Python 3
* Requests
* REST API
* JSON
* File Handling

## Project Structure

```text
HousesOfIceAndFire/
│
├── main.py
├── houses.txt
├── requirements.txt
└── README.md
```

## Installation

Install the required dependency:

```bash
pip install -r requirements.txt
```

### requirements.txt

```text
requests
```

## How to Run

Run the Python program:

```bash
python main.py
```

The program will:

```text
1. Call the Ice and Fire API
2. Fetch all house data
3. Extract house name and region
4. Sort houses alphabetically
5. Display the first few sorted houses
6. Create/update houses.txt
```

## Output

The generated `houses.txt` file contains the sorted house information.

Example:

```text
HOUSES OF ICE AND FIRE
============================================================

1. House: House Algood
   Region: The Westerlands
------------------------------------------------------------
2. House: House Allyrion of Godsgrace
   Region: Dorne
------------------------------------------------------------
3. House: House Amber
   Region: The North
------------------------------------------------------------
4. House: House Ambrose
   Region: The Reach
------------------------------------------------------------
```

## Implementation

The application is divided into the following functions:

| Function              | Purpose                            |
| --------------------- | ---------------------------------- |
| `fetch_houses()`      | Fetches house data from the API    |
| `create_house_list()` | Extracts house name and region     |
| `sort_houses()`       | Sorts houses alphabetically        |
| `write_to_file()`     | Writes data to `houses.txt`        |
| `main()`              | Controls the complete program flow |

## Data Processing Flow

```text
Ice and Fire API
       ↓
HTTP GET Request
       ↓
JSON Response
       ↓
Extract Name + Region
       ↓
Python List
       ↓
Alphabetical Sorting
       ↓
houses.txt
```

## Error Handling

The application handles API request failures using Python exception handling and checks the HTTP response status before processing the data.

## Result

The project successfully fulfills all the assignment requirements:

* Fetch houses using API
* Create a list of houses and regions
* Sort houses alphabetically
* Write the result into a text file
