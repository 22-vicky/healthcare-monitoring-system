import sys
import datetime
from db_connection import get_connection
import db_operations

# ==========================================
# Input Validation Helper Functions
# ==========================================

def validate_name(name):
    """
    Validates that the patient name is not empty.
    """
    return len(name.strip()) > 0

def validate_age(age_str):
    """
    Validates that age is a positive integer greater than 0.
    """
    if age_str.isdigit():
        age = int(age_str)
        return age > 0
    return False

def validate_phone(phone):
    """
    Validates that the phone number contains only digits.
    """
    return phone.isdigit()

def validate_gender(gender):
    """
    Validates that the gender is either 'Male', 'Female', or 'Other'.
    Case-insensitive matching is supported.
    """
    valid_genders = ["Male", "Female", "Other"]
    return gender.strip().title() in valid_genders

def validate_date(date_str):
    """
    Validates that the date is in the correct format (YYYY-MM-DD).
    Uses the datetime library to attempt parsing the date.
    """
    try:
        # If parsing succeeds, it is a valid date
        datetime.datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        # If parsing raises a ValueError, the format or values are invalid
        return False


# ==========================================
# Main Menu and User Loop
# ==========================================

def display_menu():
    """
    Prints the user interface menu header and list of options.
    """
    print("========================================")
    print("      Healthcare Monitoring System      ")
    print("========================================")
    print("1. Add Patient")
    print("2. View All Patients")
    print("3. Search Patient")
    print("4. Update Patient")
    print("5. Delete Patient")
    print("6. Exit")
    print("========================================")

def main():
    # 1. Establish database connection at startup
    connection = get_connection()
    
    # If the connection fails, terminate the program immediately
    if connection is None:
        print("[System Error] Database connection failed. Exiting application.")
        sys.exit(1)
        
    print("\nDatabase connection established successfully!")
    
    # 2. Main program loop
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            print("\n--- Add Patient ---")
            
            # --- Get and Validate Patient Name ---
            name = input("Enter Patient Name: ").strip()
            if not validate_name(name):
                print("\n[Validation Error] Patient Name cannot be empty.\n")
                continue
                
            # --- Get and Validate Age ---
            age_str = input("Enter Age: ").strip()
            if not validate_age(age_str):
                print("\n[Validation Error] Age must be a positive number greater than zero.\n")
                continue
            age = int(age_str)
            
            # --- Get and Validate Gender ---
            gender = input("Enter Gender (Male/Female/Other): ").strip()
            if not validate_gender(gender):
                print("\n[Validation Error] Gender must be 'Male', 'Female', or 'Other'.\n")
                continue
            gender = gender.title() # Auto format to Camel Case (e.g. 'male' -> 'Male')
            
            # --- Get and Validate Phone Number ---
            phone = input("Enter Phone Number: ").strip()
            if not validate_phone(phone):
                print("\n[Validation Error] Phone number must contain only digits.\n")
                continue
                
            # --- Get Disease (Simple non-empty check) ---
            disease = input("Enter Disease: ").strip()
            if not validate_name(disease):
                print("\n[Validation Error] Disease field cannot be empty.\n")
                continue
                
            # --- Get Doctor Name (Simple non-empty check) ---
            doctor = input("Enter Doctor Name: ").strip()
            if not validate_name(doctor):
                print("\n[Validation Error] Doctor Name cannot be empty.\n")
                continue
                
            # --- Get and Validate Visit Date ---
            visit_date = input("Enter Visit Date (YYYY-MM-DD): ").strip()
            if not validate_date(visit_date):
                print("\n[Validation Error] Visit Date must follow YYYY-MM-DD format (e.g. 2026-07-11).\n")
                continue
            
            # Call database operation to save patient
            db_operations.add_patient(connection, name, age, gender, phone, disease, doctor, visit_date)
            
        elif choice == '2':
            print("\n--- View All Patients ---")
            db_operations.view_patients(connection)
            
        elif choice == '3':
            print("\n--- Search Patient by ID ---")
            p_id_input = input("Enter Patient ID to search: ").strip()
            if p_id_input.isdigit():
                db_operations.search_patient(connection, int(p_id_input))
            else:
                print("\n[Error] Invalid Patient ID. It must be a positive integer.\n")
                
        elif choice == '4':
            print("\n--- Update Patient Details ---")
            p_id_input = input("Enter Patient ID to update: ").strip()
            if p_id_input.isdigit():
                p_id = int(p_id_input)
                
                # Search database first to fetch current details
                patient = db_operations.search_patient(connection, p_id)
                if patient:
                    print("Leave fields blank and press Enter to keep current values:")
                    
                    # --- Update Patient Name ---
                    name_input = input(f"Enter Name [{patient[1]}]: ").strip()
                    if name_input:
                        if not validate_name(name_input):
                            print("\n[Validation Error] Patient Name cannot be empty.\n")
                            continue
                        name = name_input
                    else:
                        name = patient[1]
                    
                    # --- Update Age ---
                    age_input = input(f"Enter Age [{patient[2]}]: ").strip()
                    if age_input:
                        if not validate_age(age_input):
                            print("\n[Validation Error] Age must be a positive number greater than zero.\n")
                            continue
                        age = int(age_input)
                    else:
                        age = patient[2]
                        
                    # --- Update Gender ---
                    gender_input = input(f"Enter Gender [{patient[3]}]: ").strip()
                    if gender_input:
                        if not validate_gender(gender_input):
                            print("\n[Validation Error] Gender must be 'Male', 'Female', or 'Other'.\n")
                            continue
                        gender = gender_input.title()
                    else:
                        gender = patient[3]
                        
                    # --- Update Phone ---
                    phone_input = input(f"Enter Phone [{patient[4]}]: ").strip()
                    if phone_input:
                        if not validate_phone(phone_input):
                            print("\n[Validation Error] Phone number must contain only digits.\n")
                            continue
                        phone = phone_input
                    else:
                        phone = patient[4]
                        
                    # --- Update Disease ---
                    disease_input = input(f"Enter Disease [{patient[5]}]: ").strip()
                    if disease_input:
                        disease = disease_input
                    else:
                        disease = patient[5]
                        
                    # --- Update Doctor Name ---
                    doctor_input = input(f"Enter Doctor Name [{patient[6]}]: ").strip()
                    if doctor_input:
                        doctor = doctor_input
                    else:
                        doctor = patient[6]
                        
                    # --- Update Visit Date ---
                    date_input = input(f"Enter Visit Date [{patient[7]}]: ").strip()
                    if date_input:
                        if not validate_date(date_input):
                            print("\n[Validation Error] Visit Date must follow YYYY-MM-DD format.\n")
                            continue
                        visit_date = date_input
                    else:
                        visit_date = str(patient[7])
                    
                    # Call update database function
                    db_operations.update_patient(connection, p_id, name, age, gender, phone, disease, doctor, visit_date)
            else:
                print("\n[Error] Invalid Patient ID. It must be a positive integer.\n")
                
        elif choice == '5':
            print("\n--- Delete Patient ---")
            p_id_input = input("Enter Patient ID to delete: ").strip()
            if p_id_input.isdigit():
                p_id = int(p_id_input)
                # Verify patient exists
                patient = db_operations.search_patient(connection, p_id)
                if patient:
                    confirm = input(f"Are you sure you want to permanently delete patient '{patient[1]}'? (yes/no): ").strip().lower()
                    if confirm == 'yes':
                        db_operations.delete_patient(connection, p_id)
                    else:
                        print("Deletion cancelled.")
            else:
                print("\n[Error] Invalid Patient ID. It must be a positive integer.\n")
                
        elif choice == '6':
            print("\nThank you for using the Healthcare Monitoring System. Goodbye!")
            connection.close()
            break
            
        else:
            print("\n[Error] Invalid choice! Please enter a number between 1 and 6.\n")

if __name__ == "__main__":
    main()
