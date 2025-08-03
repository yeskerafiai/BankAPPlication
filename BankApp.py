
import csv
import uuid
import os
from typing import List, Dict

OUTPUT_FILE_PATH = "Bank_data.csv"
FIELDNAMES = ["customer name", "account type", "account number", "amount"]

def create_account():
    customer_name = input("Enter your customer name :: ")
    while not customer_name.strip() or customer_name.strip().isdigit():
        customer_name = input("Invalid input. Enter your customer name :: ")

    customer_cards = read_card_data(customer_name)
    all_card_data = load_existing_accounts()
    all_card_data.extend(customer_cards)
    load_data(all_card_data)

def load_existing_accounts(filename=OUTPUT_FILE_PATH) -> List[Dict[str, str]]:
    accounts = []
    if os.path.isfile(filename):
        with open(filename, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                accounts.append(row)
    return accounts

def read_card_data(customer_name: str) -> List[Dict[str, str]]:
    card_data = []
    while True:
        customer_acc_type = input("Enter your account type (CREDIT/DEBIT/HYBRID) :: ")
        while customer_acc_type.upper() not in ("CREDIT", "DEBIT", "HYBRID"):
            customer_acc_type = input("Enter your account type (CREDIT/DEBIT/HYBRID) :: ")

        customer_deposit = input("Enter deposit amount :: ")
        while not customer_deposit.isdigit():
            customer_deposit = input("Enter deposit amount :: ")

        customer_acc_number = str(uuid.uuid4().int)[:12]

        card_data.append({
            "customer name": customer_name,
            "account type": customer_acc_type.upper(),
            "account number": customer_acc_number,
            "amount": customer_deposit,
        })

        if input("Do you want to add more accounts? (Y/N) :: ").lower() == "n":
            break

    return card_data

def load_data(data_list: List[Dict[str, str]]):
    with open(OUTPUT_FILE_PATH, 'w', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=FIELDNAMES)
        writer.writeheader()  # Always write header when overwriting
        writer.writerows(data_list)
    print(f"Data saved to {OUTPUT_FILE_PATH}")

def display_account():
    if not os.path.isfile(OUTPUT_FILE_PATH):
        print("No accounts found.")
        return

    with open(OUTPUT_FILE_PATH, "r") as file:
        print("\n------------------- Account List -------------------")
        print(file.read())

def menu():
    while True:
        print("\n-------------MENU-------------")
        print("1 :: Create accounts")
        print("2 :: Display all accounts")
        print("3 :: Search account by account number")
        print("4 :: Update account")
        print("5 :: Delete account")
        print("6 :: Exit")

        option = input("Enter your option :: ").strip()
        while option not in ["1", "2", "3", "4", "5", "6"]:
            option = input("Invalid input. Enter option (1-6) :: ").strip()

        if option == "1":
            create_account()
        elif option == "2":
            display_account()
        elif option == "3":
            search_account()
        elif option == "4":
            update_account()
        elif option == "5":
            delete_account()
        elif option == "6":
            print("\nBye. Have a nice day!")
            break
def search_account():
    acc_number = input("Enter account number to search :: ").strip()
    accounts = load_existing_accounts()
    found = False

    for acc in accounts:
        if acc["account number"] == acc_number:
            print("\nAccount Found:")
            print(acc)
            found = True
            break

    if not found:
        print("Account not found.")

def update_account():
    acc_number = input("Enter account number to update :: ").strip()
    accounts = load_existing_accounts()
    updated = False

    for acc in accounts:
        if acc["account number"] == acc_number:
            print("Current account details:")
            print(acc)

            # Get new values
            new_amount = input("Enter new amount (leave blank to keep same) :: ").strip()
            new_type = input("Enter new account type (CREDIT/DEBIT/HYBRID or leave blank) :: ").strip().upper()

            if new_amount:
                acc["amount"] = new_amount
            if new_type in ("CREDIT", "DEBIT", "HYBRID"):
                acc["account type"] = new_type

            updated = True
            break

    if updated:
        load_data(accounts)
        print("Account updated successfully.")
    else:
        print("Account number not found.")
def delete_account():
    acc_number = input("Enter account number to delete :: ").strip()
    accounts = load_existing_accounts()
    new_accounts = [acc for acc in accounts if acc["account number"] != acc_number]

    if len(new_accounts) < len(accounts):
        load_data(new_accounts)
        print("Account deleted successfully.")
    else:
        print("Account number not found.")

# Main Start here
print("------------------Welcome to Bank Application----------------")
menu()
