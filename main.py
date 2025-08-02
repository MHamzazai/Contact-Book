from typing import List
import time as t
from datetime import datetime
import os, stat
import json
import re
import uuid as id
import copy


# creating a main function
def main():
    print("\n\t\tWelcome To Python Based 'Contact Book'!")
    print("\t======================================================")

    while True:
        menu = MainMenu()
        num = menu.user_input_num()

        if menu.exit:
            return

        manage_contacts = ContactBook(num)
        manage_contacts.call_method()


class MainMenu:

    def __init__(self) -> None:
        self._options: List[str] = [
            "Add Contact",
            "Delete Contact(Moved to Bin)",
            "Update Contact",
            "Show Contacts",
            "Show Bin",
            "Clear Bin(Remove all the contacts from your bin permanently!)",
            "Exit",
        ]
        self.exit: bool = False

    # method to display the contact book optiions
    def print_options(self):
        print("\n\tContact Book")
        print("  =======================")
        for i, opt in enumerate(self._options, start=1):
            print(f"\n{i}. {opt.title()}.")

    # method which return the user input number
    def user_input_num(self):
        while True:
            self.print_options()  # print the options list
            user_input = input("\nEnter the option number: ").strip()

            # exit if user_input is 5
            if user_input == "7":
                print("\nExiting...")
                t.sleep(1)
                print("\n\tThank You! For using our 'Contact Book'.")
                self.exit = True
                break

            if user_input and user_input.isdigit():
                num = int(user_input)
                if 1 <= num <= len(self._options):
                    return num
                    break
                else:
                    print("Enter a valid number from the list please!")
                    continue
            else:
                print("Enter any positive number from the list please!")
                continue


class ReusableMethods:

    def __init__(self, file_name: str) -> None:
        self.filename = file_name
        self.categories = [
            "Family",
            "Friends",
            "Partners",
            "Relatives",
            "Temporary Contacts",
        ]

        # Make file writable

    # Make file editable
    def _make_writable(self):
        try:
            os.chmod(self.filename, stat.S_IWRITE)
        except FileNotFoundError:
            # If file does not exist yet, ignore (will be created on save)
            pass
        except Exception as e:
            print(f"Warning: Could not change file permissions to writable: {e}")

    # Make file read-only
    def _make_readonly(self):
        try:
            os.chmod(self.filename, stat.S_IREAD)
        except Exception as e:
            print(f"Warning: Could not change file permissions to read-only: {e}")

    # method which loads the data from contacts.json file
    def load_contacts(self):
        self._make_writable()  # allow reading (if needed)
        try:
            if os.path.exists(self.filename) and os.path.getsize(self.filename) > 0:
                with open(self.filename, "r") as f:
                    data = json.load(f)
            else:
                data = {
                    "Categories": {
                        "Family": [],
                        "Friends": [],
                        "Partners": [],
                        "Relatives": [],
                        "Temporary Contacts": [],
                    },
                    "Bin": [],
                }
            return data
        finally:
            self._make_readonly()  # lock file after read

    # method which checks for a name in a specific category
    def check_name(self, name: str, ctg: str):
        all_contacts = self.load_contacts()
        # accessing the Categories object the main root object
        categories = all_contacts.get("Categories", {})
        # accessing the actual category list inside the Categories object
        select_ctg = categories.get(ctg, [])

        for contact in select_ctg:
            if contact.get("Name", "").lower() == name.lower():
                return True

        return False

    # method which checks for a number in a specific category
    def check_num(self, num: str, ctg: str):
        all_contacts = self.load_contacts()
        # accessing the root Categories object first
        categories = all_contacts.get("Categories", {})
        # accessing the actual category list inside root object
        select_ctg = categories.get(ctg, [])

        for contact in select_ctg:
            if contact.get("Number", 0) == int(num):
                return True

        return False

    # which which checks if the input is valid
    def is_valid_index(self, input_str: str):
        # Check if it's a non-negative integer using regex
        if re.fullmatch(r"\d+", input_str):
            index = int(input_str)
            if 1 <= index <= len(self.categories):
                return True

        return False

        # method which returns the valid category name

    # method to check if the selected category is empty
    def is_empty(self, ctg: str):
        all_contacts = self.load_contacts()  # load all data from file
        categories = all_contacts.get("Categories", {})  # get the Categories dict
        select_ctg = categories.get(ctg.title(), [])  # get the selected category

        if len(select_ctg) == 0:
            return True

    # method which returns the valid category name
    def get_valid_category(self, message: str, is_wait: bool):
        while True:
            print(f"\n{message}")
            for i, ctg in enumerate(self.categories, start=1):
                print(f"\n{i}. {ctg}.")

            input_ctg = input("\nEnter the number of category(0 for return): ")

            # if the input is 0 return
            if input_ctg == "0":
                print("Returning to the main menu...")
                t.sleep(1)
                return

            # if the input is a valid number (between 1 to categories list len)
            if self.is_valid_index(input_ctg):
                select_ctg = self.categories[int(input_ctg) - 1].title()

                # if is_wait is true then show searching otherwise simply return category name
                if is_wait:
                    print(f"\n\tSearching for contacts in '{select_ctg}' category...")
                    t.sleep(1)  # fake delay

                    if self.is_empty(select_ctg):
                        print(f"\nNo contacts found in this '{select_ctg}' category!")
                        return

                return select_ctg  # safely return the category name

            print("Invalid category selection. Try again.")

    # method which returns the valid name
    def get_valid_name(self, message: str, ctg: str):
        while True:
            input_name = input(f"\n{message}").strip()

            # return if the input is 0
            if input_name == "0":
                print("Returning to the main menu...")
                t.sleep(1)
                return

            if re.fullmatch(r"^(?=.*[A-Za-z])[A-Za-z0-9]{4,10}$", input_name):

                # checking if the name already exists in specific category
                if self.check_name(input_name, ctg):
                    print(
                        f"A contact with this '{input_name}' name already exists in this '{ctg.title()}' category!"
                    )
                    continue

                return input_name.title()  # returning the name safely
            print(
                "Invalid name. It must be 4-10 characters and contain only letters/numbers."
            )

    # method which returns the valid contact number
    def get_valid_number(self, message: str, ctg: str):
        while True:
            input_num = input(f"\n{message}").strip()

            # return if the input is 0
            if input_num == "0":
                print("Returnnig to the main menu...")
                t.sleep(1)
                return

            if re.fullmatch(r"^\d{11}$", input_num):

                # checking if the number is already exists in a specific category
                if self.check_num(input_num, ctg):
                    print(
                        f"A contact with this '{input_num}' number already exists in this '{ctg.title()}' category!"
                    )
                    continue

                return input_num  # safely returning the number
            print("Invalid number. Must be 11 digits.")

    # method which saves the data in the file
    def save_data(self, data):
        self._make_writable()  # unlock file for writing
        try:
            with open(self.filename, "w") as f:
                json.dump(data, f, indent=4)
            print("\n✅ Data saved successfully.")
        except Exception as e:
            print(f"❌ Failed to save data to '{self.filename}': {e}")
        finally:
            self._make_readonly()  # lock file after writing

    # method which returns the name or number of specific contact in the selected category
    def get_details(self, message: str, top_message: str):
        ctg = self.get_valid_category(f"\t{top_message}", is_wait=True)

        if ctg is None:
            return

        # asks the correct contact name or number to update
        while True:
            user_input = input(f"\n{message} ").strip()

            # if user enter 0 then return to the main menu
            if user_input == "0":
                print("Returning to the main menu...")
                t.sleep(1)
                return

            if user_input:

                # If input is a valid name
                if re.fullmatch(r"(?=.*[A-Za-z])[A-Za-z0-9]{4,10}", user_input):
                    # fake delay
                    print("\n\tSearching for contact...")
                    t.sleep(2)

                    if self.check_name(user_input, ctg):
                        return (
                            ctg,
                            user_input.lower(),
                        )  # return lowercase for consistency

                    else:
                        print(
                            f"No contact found with this name '{user_input}' in '{ctg.title()}' category."
                        )
                        return

                # If input is a valid 11-digit number
                elif re.fullmatch(r"^\d{11}$", user_input):
                    # fake delay
                    print("\n\tSearching for contact...")
                    t.sleep(2)

                    if self.check_num(user_input, ctg):
                        return ctg, int(user_input)

                    else:
                        print(
                            f"No contact found with this number '{user_input}' in '{ctg.title()}' category."
                        )
                        return

            # If input is invalid or not found
            print("Invalid input! Please enter a valid name or number.")

    # method which clear the Bin list inside contacts.json file
    def clear_bin(self):
        print("\n\tSearching for contacts inside bin...")
        t.sleep(2)
        all_contacts = self.load_contacts()
        bin_contacts = all_contacts.get("Bin", [])
        len_contacts = len(bin_contacts)

        if len_contacts == 0:
            print("\nNo contact found inside bin!")
            return
        else:
            while True:
                user_input = input(
                    "\nAre you sure you want to delete all contacts? y\\n (This step is irreversible): "
                ).strip()

                if user_input.lower() == "y":
                    print("\n\tDeleting...")
                    t.sleep(3)  # fake delay

                    all_contacts["Bin"] = []  # Clear bin
                    self.save_data(all_contacts)  # Save changes

                    contact_word = "contact" if len_contacts == 1 else "contacts"
                    print(
                        f"\n'{len_contacts}' {contact_word} has been deleted from your bin!"
                    )
                    return

                elif user_input.lower() == "n":
                    print("\nOperation cancelled.")
                    return

                else:
                    print("Invalid input. Please enter 'y' or 'n'.")

    # method which create a contact dictionary to store user contact
    def create_contact_dict(self, name: str, num: int, ctg: str):
        _id = id.uuid4()
        return {
            "id": str(_id),
            "Name": name.title(),
            "Number": num,
            "Added at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Category": ctg.title(),
        }


class AddContact:

    def __init__(self, filename: str):
        self.name = ""
        self.number = 0
        self.added_at = 0
        self.category = ""
        self.reuse_methods = ReusableMethods(filename)

    # method which stores all the details in appropriate instance attribute
    def ask_details(self):
        while True:
            # ask about category first
            self.category = self.reuse_methods.get_valid_category(
                "Choose a category(In which you want to add your contact):",
                is_wait=False,
            )

            if self.category is None:
                return

            # Now, asking for name
            self.name = self.reuse_methods.get_valid_name(
                "Enter your new contact name (4 to 10 characters long) 0 for return: ", self.category
            )

            # Now, for number
            self.number = self.reuse_methods.get_valid_number(
                "Enter your new contact number (11 digits) 0 for return: ", self.category
            )

            break  # All validations passed, exit the loop

    # method which save the contact in the file
    def add_contact(self):
        self.ask_details()

        if self.category is None or self.name is None or self.number is None:
            return
        
        # small break
        print("\n\tAdding your contact...")
        t.sleep(2)

        # first load the contacts from file
        all_contacts = self.reuse_methods.load_contacts()

        if self.category is None or self.name is None or self.number is None:
            return

        # creating the contact dict with appropriate details
        contact_dict = self.reuse_methods.create_contact_dict(
            self.name, int(self.number), self.category
        )

        # returns the Categories object, create if it is not exist
        categories = all_contacts.setdefault("Categories", {})

        # now same as sub category inside Categories
        categories.setdefault(self.category, [])

        # storing the contact_dict inside appropriate list
        categories[self.category].append(contact_dict)

        # saving the data into file
        self.reuse_methods.save_data(all_contacts)

        # print the final success message
        print(
            f"\nYour Contact '{self.name.title()}' added successfully to '{self.category.title()}' category."
        )


class DeleteContact:

    def __init__(self, filename: str):
        self.reuse_methods = ReusableMethods(filename)

    # Method to delete the contact and update the JSON file
    def del_contact(self):
        # Get the category and contact identifier
        result = self.reuse_methods.get_details(
            "Enter the correct name or number of your contact to delete(0 for return):",
            "Select the category in which you want to delete any contact: ",
        )

        # checking for the None in return
        if result is None:
            return

        # unpacking the result
        ctg, identifier = result

        # Confirm from the user before deletion
        while True:
            user_input = input("\nAre you sure to delete this contact (y/n): ").lower()
            if user_input == "n":
                print("\n\tDeletion Cancelled!")
                return
            elif user_input == "y":
                print("\n\tDeleting your contact...")
                t.sleep(2)  # simulate delay
                break
            else:
                print("Invalid input! Please enter 'y' or 'n'.")

        # Load all contacts from the JSON file
        all_contacts = self.reuse_methods.load_contacts()

        # Access the list of contacts under the selected category
        categories = all_contacts.get("Categories", {})
        select_ctg = categories.get(ctg, [])

        # Iterate through the list and find the contact by name or number
        for contact in select_ctg:
            if (
                contact.get("Name", "").lower() == identifier
                or contact.get("Number", 0) == identifier
            ):
                # save the contact in bin
                all_contacts.setdefault("Bin", []).append(copy.deepcopy(contact))

                # Remove the contact from the list
                select_ctg.remove(contact)

                # Save the updated data back to the file
                self.reuse_methods.save_data(all_contacts)

                # Print success message
                print(
                    f"\nContact '{contact.get('Name', '')}' has been deleted successfully from '{ctg}' category."
                )
                return

        # If no contact matched (edge case)
        print(
            f"\n\tNo contact found with identifier '{identifier}' in '{ctg}' category."
        )


class ShowContacts:

    def __init__(self, filename: str) -> None:
        self.reuse_methods = ReusableMethods(filename)

    def show_contacts(self):
        # Get the category name from the user
        category = self.reuse_methods.get_valid_category(
            "Which category contacts you want to see: ", is_wait=True
        )

        if category is None:
            return
        # Load all contact data
        all_contacts = self.reuse_methods.load_contacts()
        categories = all_contacts.get("Categories", {})

        # Get the contacts for the selected category
        selected_contacts = categories.get(category, [])

        # Print header
        print(f"\n\tContacts in '{category}' category:\n" + "=" * 50)

        # Loop through and print each contact as a card
        for idx, contact in enumerate(selected_contacts, 1):
            # first converting the format of added at to 12 hours
            try:
                old_format = contact["Added at"]
                dt_obj = datetime.strptime(old_format, "%Y-%m-%d %H:%M:%S")
                added_at_12 = dt_obj.strftime("%Y-%m-%d %I:%M:%S %p")
            except Exception as e:
                # fallback
                added_at_12 = contact["Added at"]

            print(
                f"""
                +-----------------------------------------+
                |              Contact #{idx}
                |-----------------------------------------|
                |     Name     : {contact['Name']:<25}|
                |     Number   : {contact['Number']:<25}|
                |     Added At : {added_at_12:<25}|
                |     Category : {contact['Category']:<25}|
                +-----------------------------------------+
                """
            )
        len_contacts = len(selected_contacts)
        print(
            f"\n'{len_contacts}' {"contacts" if len_contacts > 1 else "contact"} found in this '{category}' category."
        )

    def show_bin_contacts(self):
        # fake delay
        print("\n\tSearching for contacts in 'Bin'...")
        t.sleep(2)

        # Load all contact data
        all_contacts = self.reuse_methods.load_contacts()

        # get the Bin list
        bin_Contacts = all_contacts.get("Bin", [])

        # If no contacts exist in the selected category
        if not bin_Contacts:
            print(f"\nNo contacts found in the 'Bin'.")
            return

        # Print header
        print(f"\n\tContacts in 'Your Bin':\n" + "=" * 50)

        # Loop through and print each contact as a card
        for idx, contact in enumerate(bin_Contacts, 1):
            # converting the format of added at to 12 hour
            try:
                old_format = contact["Added at"]
                dt_obj = datetime.strptime(old_format, "%Y-%m-%d %H:%M:%S")
                added_at_12 = dt_obj.strftime("%Y-%m-%d %I:%M:%S %p")

            except Exception:
                added_at_12 = contact["Added at"]

            print(
                f"""
    +-----------------------------------------+
    |              Contact #{idx}
    |-----------------------------------------|
    |     Name     : {contact['Name']:<25}|
    |     Number   : {contact['Number']:<25}|
    |     Added At : {added_at_12:<25}|
    |     Category : {contact['Category']:<25}|
    +-----------------------------------------+
    """
            )
        len_contacts = len(bin_Contacts)
        print(
            f"\n'{len_contacts}' {"contacts" if len_contacts > 1 else "contact"} found in your 'Bin'."
        )


class UpdateContact:

    def __init__(self, filename: str) -> None:
        self.reuse_methods = ReusableMethods(filename)

    # method which updates the contact
    def upd_contact(self):
        result = self.reuse_methods.get_details(
            "Enter the correct name or number of your contact to update(0 for return):",
            "Select the category in which you want to update any contact: ",
        )
        old_name = ""
        old_num = 0

        if result is None:
            return

        # unpacking the result tuple for category and name or number
        ctg, identifier = result
        is_str = isinstance(
            identifier, str
        )  # true if the value is name and false if the value is number

        # load the data from file
        all_contacts = self.reuse_methods.load_contacts()
        # get the categories dictionary
        categories = all_contacts.get("Categories", {})
        # get the list of selected category inside Categories list
        select_ctg = categories.get(ctg, [])

        print(f"\nContact found!")

        # print the old details of actual contact dict
        for contact in select_ctg:
            match_found = False
            old_name = contact.get("Name", "")
            old_num = contact.get("Number", 0)

            if is_str:
                if contact.get("Name", "").lower() == identifier:
                    match_found = True
            else:
                if contact.get("Number", "") == identifier:
                    match_found = True

            if match_found:
                # Try converting 'Added at' to 12-hour format
                try:
                    old_format = contact["Added at"]
                    dt_obj = datetime.strptime(old_format, "%Y-%m-%d %H:%M:%S")
                    added_at_12 = dt_obj.strftime("%Y-%m-%d %I:%M:%S %p")
                except Exception:
                    added_at_12 = contact.get("Added at", "Unknown")

                print(
                    f"""
            +-----------------------------------------+
            |              Old Details
            |-----------------------------------------|
            |     Name     : {old_name:<25}|
            |     Number   : {old_num:<25}|
            |     Added At : {added_at_12:<25}|
            |     Category : {contact['Category']:<25}|
            +-----------------------------------------+
            """
                )
                break

        # now asking for new name from the user
        while True:
            new_name = input(
                "\nEnter the new name of your contact(leave if you don't wnat to change):"
            ).strip()

            if new_name:
                # Regex check At least one letter, and only letters and digits
                if not re.match(r"^(?=.*[A-Za-z])[A-Za-z0-9]{4,10}$", new_name):
                    print(
                        "Invalid name! Only letters and digits are allowed, and it must be 4 to 10 characters long."
                    )
                    continue

                if self.reuse_methods.check_name(new_name, ctg):
                    print("This name is already exists in this category!")
                    continue

                else:
                    break
            else:
                user_input = input(
                    "\nAre you sure to set the name to old one(y\\n): "
                ).strip()
                if user_input.lower() == "y":
                    new_name = old_name  # stores the old name
                    break

                elif user_input.lower() == "n":
                    continue

        # now asking for new number from the user
        while True:
            user_input = input(
                "\nEnter the new number of your contact(leave if you don't wnat to change):"
            ).strip()

            if user_input:
                # Regex check Exactly 11 digits
                if not re.match(r"^\d{11}$", user_input):
                    print("Invalid number! It must be exactly 11 digits.")
                    continue

                if self.reuse_methods.check_num(user_input, ctg):
                    print("This number is already exists in this category!")
                    continue

                else:
                    new_num = int(user_input)
                    break
            else:
                user_input = input(
                    "\nAre you sure to set the number to old one(y\\n): "
                ).strip()
                if user_input.lower() == "y":
                    new_num = old_num  # stores the old name
                    break

                elif user_input.lower() == "n":
                    continue

        # now updating the contact dict inside the select category
        for contact in select_ctg:
            match_found = False

            # finding dict based on the identifier
            if is_str:
                if contact.get("Name", "").lower() == identifier:
                    match_found = True

            else:
                if contact.get("Number", "") == identifier:
                    match_found = True

            # updating the dict fields
            if match_found:
                contact["id"] = str(id.uuid4())
                contact["Name"] = new_name.title()
                contact["Number"] = int(new_num)
                contact["Added at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                contact["Category"] = ctg.title()
                break

        # Save the updated data
        self.reuse_methods.save_data(all_contacts)


class ContactBook:

    def __init__(self, opt_num: int | None, filename="contacts.json") -> None:
        self._opt_num: int | None = opt_num
        self.filename = filename
        self._add_contact: AddContact = AddContact(self.filename)
        self._del_contact: DeleteContact = DeleteContact(self.filename)
        self.show_contact: ShowContacts = ShowContacts(self.filename)
        self.upt_contact: UpdateContact = UpdateContact(self.filename)
        self.reuse_methods = ReusableMethods(self.filename)

    def call_method(self):
        if self._opt_num == 1:
            self._add_contact.add_contact()

        elif self._opt_num == 2:
            self._del_contact.del_contact()

        elif self._opt_num == 3:
            self.upt_contact.upd_contact()

        elif self._opt_num == 4:
            self.show_contact.show_contacts()

        elif self._opt_num == 5:
            self.show_contact.show_bin_contacts()

        elif self._opt_num == 6:
            self.reuse_methods.clear_bin()


if __name__ == "__main__":
    main()
