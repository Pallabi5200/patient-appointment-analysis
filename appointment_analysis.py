# Imports pandas.
import pandas as pd


# Reads the appointment data.
appoinments = pd.read_csv('appointments.csv')


# Prints the dataset.
print("\nThe given appointments dataframe:")
print(appoinments)


# Prints the number of appointments for each status.
total_status = appoinments['status'].value_counts()
print("\nThe number of appointments for each status:")
print(total_status)

# Add code that prints the number of appointments for each department.
total_app = appoinments['department'].value_counts()
print("\nThe number of appointments for each department:")
print(total_app)