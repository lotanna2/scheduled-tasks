##################### Hard Starting Project ######################

# 1. Update the birthdays.csv with your friends & family's details. 
# HINT: Make sure one of the entries matches today's date for testing purposes. 

# 2. Check if today matches a birthday in the birthdays.csv
# HINT 1: Only the month and day matter. 
# HINT 2: You could create a dictionary from birthdays.csv that looks like this:
# birthdays_dict = {
#     (month, day): data_row
# }
#HINT 3: Then you could compare and see if today's month/day matches one of the keys in birthday_dict like this:
# if (today_month, today_day) in birthdays_dict:

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv
# HINT: https://www.w3schools.com/python/ref_string_replace.asp

# 4. Send the letter generated in step 3 to that person's email address.
# HINT: Gmail(smtp.gmail.com), Yahoo(smtp.mail.yahoo.com), Hotmail(smtp.live.com), Outlook(smtp-mail.outlook.com)



import datetime as dt
import pandas as pd
import smtplib
import random
import os

today = dt.datetime.now()
today_month = today.month
today_year = today.year
today_day = today.day

birthdays_df = pd.read_csv("birthdays.csv") # Read the birthdays CSV into a DataFrame

birthdays_dict = {  # Create a dictionary with (month, day) as keys and the row as the value
    (row.month, row.day): row
    for (index, row) in birthdays_df.iterrows() # iterrows lets us loop each row in the DataFrame
}

# Check if today matches any birthday in the dictionary
if (today_month, today_day) in birthdays_dict:
    birthday_person = birthdays_dict[(today_month, today_day)]

    # Pick a random letter template for the birthday person
    random_letter = random.choice([ 
       "letter_templates/letter_1.txt",
       "letter_templates/letter_2.txt",
       "letter_templates/letter_3.txt"
    ]) 

    # reading and personalizing the letter template
    with open(random_letter) as letter_file: # opens the letter 
        letter_contents = letter_file.read() # Read the contents of the letter template and store it in a variable
        letter_contents = letter_contents.replace("[NAME]", birthday_person.name) # Replace the placeholder with the actual name

    # sending the email
    with smtplib.SMTP("smtp.gmail.com", 587) as connection: # Connect to the Gmail SMTP server
        connection.starttls() # Secure the connection
        my_email = os.environ.get("lotaonye3@gmail.com")
        my_password = os.environ.get("qvgo zkeb tozi nqth")

        connection.login(my_email, my_password)

        connection.sendmail(
            from_addr=my_email,
            to_addrs=birthday_person.email,
            msg=f"Subject: Happy Birthday!\n\n{letter_contents}".encode("utf-8")
        )


    
