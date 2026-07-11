-- ==========================================
-- Healthcare Monitoring System - Database Schema
-- ==========================================

-- 1. Create the Database if it doesn't already exist
CREATE DATABASE IF NOT EXISTS healthcare_db;

-- 2. Select the database to use for subsequent operations
USE healthcare_db;

-- 3. Create the 'patients' table to store patient information
-- Each patient will have a unique patient_id that auto-increments
CREATE TABLE IF NOT EXISTS patients (
    patient_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    gender VARCHAR(10) NOT NULL,
    phone VARCHAR(15) NOT NULL,
    disease VARCHAR(100) NOT NULL,
    doctor_name VARCHAR(100) NOT NULL,
    visit_date DATE NOT NULL
);

-- 4. Insert 5 sample patient records for testing
-- We use standard INSERT statements with clear values
INSERT INTO patients (patient_name, age, gender, phone, disease, doctor_name, visit_date) 
VALUES ('Rahul Sharma', 28, 'Male', '9876543210', 'Flu', 'Dr. Alok Sen', '2026-07-01');

INSERT INTO patients (patient_name, age, gender, phone, disease, doctor_name, visit_date) 
VALUES ('Priya Patel', 34, 'Female', '8765432109', 'Migraine', 'Dr. Shalini Roy', '2026-07-03');

INSERT INTO patients (patient_name, age, gender, phone, disease, doctor_name, visit_date) 
VALUES ('Amit Verma', 45, 'Male', '7654321098', 'Diabetes', 'Dr. Rajesh Gupta', '2026-07-05');

INSERT INTO patients (patient_name, age, gender, phone, disease, doctor_name, visit_date) 
VALUES ('Sneha Reddy', 22, 'Female', '6543210987', 'Asthma', 'Dr. Shalini Roy', '2026-07-08');

INSERT INTO patients (patient_name, age, gender, phone, disease, doctor_name, visit_date) 
VALUES ('John Doe', 50, 'Other', '5432109876', 'Hypertension', 'Dr. Alok Sen', '2026-07-10');
