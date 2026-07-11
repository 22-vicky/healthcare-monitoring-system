import mysql.connector

def view_patients(connection):
    """
    Fetches and displays all patient records from the 'patients' table.
    Uses a simple SELECT statement and displays records in a formatted table.
    """
    # 1. Create a cursor object. The cursor is used to execute SQL queries.
    cursor = connection.cursor()
    
    # 2. Write a simple SELECT query to fetch all fields from the patients table
    query = "SELECT patient_id, patient_name, age, gender, phone, disease, doctor_name, visit_date FROM patients"
    
    try:
        # 3. Execute the query
        cursor.execute(query)
        
        # 4. Fetch all results returned by the query
        records = cursor.fetchall()
        
        # 5. Check if the table is empty
        if not records:
            print("\nNo patient records found in the database.")
            return
        
        # 6. Display a clean, formatted table header
        print("\n==========================================================================================================")
        print(f"{'ID':<5} | {'Patient Name':<20} | {'Age':<5} | {'Gender':<8} | {'Phone':<12} | {'Disease':<15} | {'Doctor Name':<18} | {'Visit Date':<10}")
        print("==========================================================================================================")
        
        # 7. Loop through the records and display each patient's details
        # Using string formatting (e.g., :<20 aligns the text to the left with 20 character spacing)
        for row in records:
            print(f"{row[0]:<5} | {row[1]:<20} | {row[2]:<5} | {row[3]:<8} | {row[4]:<12} | {row[5]:<15} | {row[6]:<18} | {str(row[7]):<10}")
        print("==========================================================================================================\n")
        
    except Exception as e:
        # Print an error message if the query execution fails
        print(f"\n[Error] Failed to fetch patient records: {e}")
        
    finally:
        # 8. Always close the cursor to free up database resources
        cursor.close()

def add_patient(connection, patient_name, age, gender, phone, disease, doctor_name, visit_date):
    """
    Inserts a new patient record into the 'patients' table.
    Uses parameterized SQL to insert data safely.
    """
    cursor = connection.cursor()
    
    # SQL query with placeholders (%s) for the values
    query = """
    INSERT INTO patients (patient_name, age, gender, phone, disease, doctor_name, visit_date)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    
    # Tuple containing the variables to insert
    values = (patient_name, age, gender, phone, disease, doctor_name, visit_date)
    
    try:
        # Execute the query, supplying the values tuple
        cursor.execute(query, values)
        
        # Commit the transaction to save changes to the database
        connection.commit()
        print("\nPatient record added successfully!")
        
    except Exception as e:
        # If an error occurs, rollback any database changes
        connection.rollback()
        print(f"\n[Error] Failed to add patient record: {e}")
        
    finally:
        # Close the cursor
        cursor.close()

def search_patient(connection, patient_id):
    """
    Searches for a patient record by patient_id.
    Returns the patient record (tuple) if found, otherwise returns None.
    """
    cursor = connection.cursor()
    
    # Select statement filtering by patient_id using a placeholder
    query = """
    SELECT patient_id, patient_name, age, gender, phone, disease, doctor_name, visit_date
    FROM patients
    WHERE patient_id = %s
    """
    
    try:
        # Execute query. Note: (patient_id,) is a tuple with a single element
        cursor.execute(query, (patient_id,))
        
        # Fetch only one record
        record = cursor.fetchone()
        
        if record:
            # Display patient details in a clean card format
            print("\n=========================================")
            print("             PATIENT FOUND               ")
            print("=========================================")
            print(f"Patient ID:   {record[0]}")
            print(f"Name:         {record[1]}")
            print(f"Age:          {record[2]}")
            print(f"Gender:       {record[3]}")
            print(f"Phone:        {record[4]}")
            print(f"Disease:      {record[5]}")
            print(f"Doctor Name:  {record[6]}")
            print(f"Visit Date:   {record[7]}")
            print("=========================================\n")
            return record
        else:
            print(f"\n[Info] No patient found with Patient ID: {patient_id}\n")
            return None
            
    except Exception as e:
        print(f"\n[Error] Failed to search patient record: {e}")
        return None
        
    finally:
        # Close the cursor
        cursor.close()

def update_patient(connection, patient_id, patient_name, age, gender, phone, disease, doctor_name, visit_date):
    """
    Updates an existing patient's details in the database using their patient_id.
    """
    cursor = connection.cursor()
    
    # Standard UPDATE query setting all columns where patient_id matches
    query = """
    UPDATE patients
    SET patient_name = %s,
        age = %s,
        gender = %s,
        phone = %s,
        disease = %s,
        doctor_name = %s,
        visit_date = %s
    WHERE patient_id = %s
    """
    
    # Notice that patient_id goes at the end to match the WHERE clause placeholder
    values = (patient_name, age, gender, phone, disease, doctor_name, visit_date, patient_id)
    
    try:
        cursor.execute(query, values)
        
        # Save changes to the database
        connection.commit()
        print("\nPatient record updated successfully!")
        
    except Exception as e:
        # Revert changes if something goes wrong
        connection.rollback()
        print(f"\n[Error] Failed to update patient record: {e}")
        
    finally:
        # Close the cursor
        cursor.close()

def delete_patient(connection, patient_id):
    """
    Deletes a patient record from the database using their patient_id.
    """
    cursor = connection.cursor()
    
    # Simple DELETE statement filtering by patient_id
    query = "DELETE FROM patients WHERE patient_id = %s"
    
    try:
        # Execute query. Remember to pass the single-element tuple (patient_id,)
        cursor.execute(query, (patient_id,))
        
        # Save changes to the database
        connection.commit()
        print("\nPatient record deleted successfully!")
        
    except Exception as e:
        # Revert changes if database deletion fails
        connection.rollback()
        print(f"\n[Error] Failed to delete patient record: {e}")
        
    finally:
        # Close the cursor
        cursor.close()




