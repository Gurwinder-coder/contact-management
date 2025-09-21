##  Contact Manager application

import json
import os
import pandas as pd
import logging
import datetime

class contact_manager:
    def __init__(self):
        self.person = {}
        self.contact_info = {}
        self.setup_logging()

        self.logger.info("Person contact manager has started.")
        self.logger.info(f"Application started at time: {datetime.datetime.now()}")

        self.load_data()

    def setup_logging(self):
        self.logger = logging.getLogger('phone management')
        self.logger.setLevel(logging.DEBUG)

        detailed_format = (
            '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
        )
        simple_format = ( 
            '%(asctime)s - %(name)s - %(message)s'
        )

        ## creating filehandler 

        file_handler = logging.FileHandler('contact_manager.log')
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(logging.Formatter(detailed_format))

        ## creating error handler
        error_handler = logging.FileHandler('contact_error.log')
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(logging.Formatter(detailed_format))

        ## creating consol handler 
        consol_handler = logging.StreamHandler()
        consol_handler.setLevel(logging.WARNING)
        consol_handler.setFormatter(logging.Formatter(simple_format))

        ## adding to logger 
        self.logger.addHandler(file_handler)
        self.logger.addHandler(error_handler)
        self.logger.addHandler(consol_handler)

    def save_data_person(self):
        self.logger.debug("attempting to save persons data.")
        with open("person_info.json", "w") as f:
            person_info = json.dump(self.person, f, indent=4)
            self.logger.info(f"data saved successfully of {len(self.person)}")

    def save_data_contact(self):
        self.logger.debug("atttempting to save persons contact info.")
        with open("person_contacts.json", "w") as f:
            person_contacts = json.dump(self.contact_info, f, indent=4)
            self.logger.info(f"contact data saved successfully.")
    
    def load_data(self):
        self.logger.debug("trying to load data from person_info.json")
        if os.path.exists("person_info.json"):
            with open("person_info.json", "r") as f:
                self.person = json.load(f)
                self.logger.info("data of persons info feached successfully")
        
        self.logger.debug("trying to load data from person_contacts.json")
        if os.path.exists("person_contacts.json"):
            with open("person_contacts.json", "r") as f:
                self.contact_info = json.load(f)
                self.logger.info("data from person_contacts feached successfully.")

    def add_person(self):
        try:
            person_id = int(input("Enter person id: "))
            self.logger.debug(f"trying to add new person with id {person_id}.")
            if person_id in self.person:
                print("person id already present please enter diff id!!!!")
                self.logger.error(f"person id {person_id} already present")
                return False

            person_name = input("Enter your name: ")
            person_nation = input("Enter your nation: ")
            person_state = input("Enter your state: ")
            person_city = input("Enter your city: ")
            self.person[person_id] = {
                'id': person_id,
                'name': person_name,
                'nation': person_nation,
                'state': person_state,
                'city': person_city
            }
            self.save_data_person()
            print(f"{self.person[person_id]['name']} successfully added with id: {self.person[person_id]['id']}")
            self.logger.info(f"A new person with id {person_id} addedd successfully")
            
        except:
            print("Please enter correct id(only integer value).")
            self.logger.exception("incorrect person id is given")
            return False
        
    def remove_person(self):
        try:
            try:
                person_id = int(input("Enter the id of person: "))
                self.logger.debug(f"trying to remove person with id {person_id}")
            except ValueError:
                print("please enter inter number only")
                self.logger.warning("User entered wrong input")
            if person_id not in self.person:
                print(f"No person is with id: {person_id}")
                self.logger.error(f"no person found with id {person_id}")
                return False
            person_name = self.person[person_id]['name']
            print(f"{person_name} deleted successfully with id {person_id}")
            del self.person[person_id]
            del self.contact_info[person_id]
            self.save_data_person()
            self.save_data_contact()
            return True
        except:
            print("Please enter correct id(only integer numbers)")
            self.logger.exception("entered id is not correct")
    
    def add_contact(self):
        while True:
            try:
                person_id = int(input("Enter the id of person or enter 0 for exist: "))
                self.logger.debug(f"trying to add contacts to person id {person_id}")
                if person_id == 0:
                    self.logger.info(f"id {person_id} existed from adding contacts")    
                    break
                
                if person_id not in self.person:
                    print(f"{person_id} does not exist.")
                    self.logger.warning("tryed to add contacts with wrong id")
                    break

                contact_name = input("Enter the name of contact: ")
                contact_phone = int(input(f"Enter the phone number of {contact_name}: "))
                contact_email = input(f"Enter the email of {contact_name}: ")

                new_contact = {
                    'name': contact_name,
                    'phone number': contact_phone,
                    'email': contact_email
                }

                if person_id not in self.contact_info:
                    self.logger.info("creating a new contact info list")
                    self.contact_info[person_id] = []
                
                self.contact_info.setdefault(person_id, []).append(new_contact)
                self.save_data_contact()    

                self.logger.info(f"contacts added to person id {person_id}")
                print(f"{contact_name} is added to contact list.")
            except:
                self.logger.exception("entered incorrect id ")
                print("Please enter correct id(only integer).")

    def view_persons_info(self):
        self.logger.debug("trying to view persons info")
        df_persons = pd.DataFrame.from_dict(self.person, orient='index')
        df_persons.index.name = 'persons'
        
        print("-"*60)
        print("\t\tPerson infomation")
        print("-"*60)
        print(df_persons)

        if self.contact_info:
            all_contacts = []
            self.logger.info("created a empty list of all_contacts")
            for person_id, contacts in self.contact_info.items():
                person_name = self.person.get(person_id, {}).get('name', 'Unknown')
                for contact in contacts:
                    contact_row = {
                        'name': person_name,
                        'id': person_id,
                        'contact name': contact['name'],
                        'contact number': contact['phone number'],
                        'contact email': contact['email']
                    }
                all_contacts.append(contact_row)
                self.logger.info("all contacts are added to all_contacts from contact_info")

            if all_contacts:
                final = pd.DataFrame(all_contacts)
                print("-"* 60)
                print("\t\tpersons contacts detail.")
                print("-"* 60)
                print(final)
                self.logger.info("all contacts displayed")
        else:
            self.logger.error("no contact number added to display")
            print("no contact number added.")

def main():        

    contactmanager = contact_manager()
    while True:
        print("*"*70)
        print("\t\tWelcome to Contact Manager System")
        print("-"*70)
        print("press:")
        print("""\t1.for add a new person.
            2. for remove a person.
            3. for add contact to in a persons library.
            4. for view added persons info.
            5. for exit the program choose.""")
        print("-"*70)
        try:
            choice = int(input("enter your choice(1-5): "))
            contactmanager.logger.debug(f"person chooses {choice} option")
        except ValueError:
            print("Please enter the integer value only.")
            contactmanager.logger.warning("user entered value other than integer")
        try:
            if 0<choice<=5:
                match choice:
                    case 1:
                        contactmanager.add_person()
                    case 2:
                        contactmanager.remove_person()
                    case 3:
                        contactmanager.add_contact()
                    case 4:
                        contactmanager.view_persons_info()
                    case 5:
                        print("Thanks for using contact manager")
                        print("*"*70)
                        contactmanager.logger.info("user existed the program")
                        break
            
            else:
                print("Please enter correct choice(1-5)")
                contactmanager.logger.warning("User choosed incorrect option")
                continue
        except:
            contactmanager.logger.warning("user choosed wrong option")
            print("Please enter correct option.")
            continue
            
if __name__ == "__main__":
    main()