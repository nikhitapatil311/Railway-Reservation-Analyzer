import pandas as pd
import matplotlib.pyplot as plt


# Function 1: Read CSV file
def read_data(filename):

    try:
        data = pd.read_csv(filename)

        print("\nFile read successfully!")

        return data

    except FileNotFoundError:
        print("\nError: File not found!")
        return None


# Function 2: Clean and validate data
def clean_data(data):

    # Check required columns
    required = ["PNR", "Train", "Class", "Fare", "Status"]

    for col in required:
        if col not in data.columns:
            print("Error: Missing column", col)
            return None

    # Convert fare into numeric values
    data["Fare"] = pd.to_numeric(
        data["Fare"], errors="coerce"
    )

    # Find invalid fare records
    invalid = data[data["Fare"].isna()]

    # Display warning for invalid rows
    for pnr in invalid["PNR"]:
        print("Warning: Row with PNR", pnr,
              "skipped - invalid fare.")

    # Remove invalid fare rows
    data = data.dropna(subset=["Fare"]).copy()

    print("\nValid records analysed:", len(data))

    return data


# Function 3: Count bookings per train
def bookings_per_train(data):

    result = data.groupby("Train").size()

    print("\nBookings per train:")

    print(result)

    print("\nTotal bookings:", len(data))

    # Draw bar chart
    result.plot(kind="bar", color="skyblue")

    plt.title("Bookings per Train")
    plt.xlabel("Train")
    plt.ylabel("Number of Bookings")

    plt.tight_layout()
    plt.show()


# Function 4: Calculate revenue per train
def revenue_per_train(data):

    # Select only confirmed tickets
    confirmed = data[
        data["Status"].str.strip().str.lower()
        == "confirmed"
    ]

    # Calculate revenue for each train
    result = confirmed.groupby("Train")["Fare"].sum()

    print("\nRevenue per train:")

    for train, amount in result.items():
        print(train + ": Rs.", int(amount))

    print("\nTotal confirmed revenue: Rs.",
          int(confirmed["Fare"].sum()))

    # Draw revenue chart
    result.plot(kind="bar", color="lightgreen")

    plt.title("Revenue per Train")
    plt.xlabel("Train")
    plt.ylabel("Revenue (Rs.)")

    plt.tight_layout()
    plt.show()


# Function 5: Count booking status
def status_count(data):

    print("\nBooking Status:")

    result = data["Status"].str.strip().str.title().value_counts()

    print(result)


# Main function
def main():

    print("RAILWAY RESERVATION ANALYZER")

    filename = input("\nEnter CSV filename: ")

    data = read_data(filename)

    # Stop if file is missing or columns are invalid
    if data is None:
        return

    data = clean_data(data)

    if data is None:
        return

    # Show menu
    while True:

        print("\n----- MENU -----")
        print("1. Bookings per train")
        print("2. Revenue per train")
        print("3. Booking status count")
        print("4. Show all reports")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            bookings_per_train(data)

        elif choice == "2":
            revenue_per_train(data)

        elif choice == "3":
            status_count(data)

        elif choice == "4":
            bookings_per_train(data)
            revenue_per_train(data)
            status_count(data)

        elif choice == "5":
            print("Thank you for using Railway Analyzer!")
            break

        else:
            print("Invalid choice! Please enter 1 to 5.")


# Run the program
if __name__ == "__main__":
    main()