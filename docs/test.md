# Data Engineering Assessment Domains Overview

This document provides a **brief, structured overview** of three common domains used to assess **data engineering fundamentals**:
- E-commerce  
- Health  
- Employee Attendance  

Each domain highlights the **business context**, **core data entities**, **external data sources**, **data engineering focus**, and **analytics use cases**.

---

## 1️. E-COMMERCE (Online Retail Platform)

###  Business Context
An online store selling products to customers. Data is generated from **user actions, orders, payments, and deliveries**.

### Core Entities (Normalized OLTP)
- **Customers** – who buys
- **Products** – what is sold
- **Categories** – product grouping
- **Orders** – purchase events
- **Order Items** – products per order
- **Payments** – how orders are paid
- **Shipments** – delivery tracking

### External / CSV Data
- Product reviews  
- Customer support tickets  
- Website traffic logs  
- Supplier price updates  

### Data Engineering Focus
- High-volume transactional data
- Customer deduplication
- Referential integrity enforcement
- Incremental data loads
- Joining transactional and external data

### Analytics Use Cases
- Daily and monthly revenue
- Customer lifetime value
- Best-selling products
- Delivery delays and fulfillment performance
- Conversion rates

### Skills Being Tested
- SQL joins and aggregations
- Data normalization
- Data quality checks
- Incremental ETL pipelines
- Fact vs dimension modeling

---

## 2️ HEALTH (Hospital / Clinic System)

### Business Context
A healthcare facility tracking **patients, visits, diagnoses, procedures, and outcomes**.

### Core Entities (Normalized OLTP)
- **Patients** – individuals receiving care
- **Encounters / Visits** – hospital interactions
- **Providers** – doctors and nurses
- **Departments** – hospital units
- **Diagnoses** – ICD codes
- **Procedures** – treatments performed
- **Medications** – drugs administered

### External / CSV Data
- Laboratory test results
- Vital signs measurements
- Insurance claims
- Appointment schedules

### Data Engineering Focus
- Strict data integrity rules
- Slowly changing dimensions (patient/provider data)
- Many-to-many relationships (encounters ↔ diagnoses)
- Schema validation and enforcement
- Secure handling of sensitive data

### Analytics Use Cases
- Patient visit trends
- Readmission rates
- Diagnosis and procedure frequency
- Length of stay analysis
- Department performance metrics

### Skills Being Tested
- Complex joins and bridge tables
- Incremental data loading
- Schema design and validation
- OLTP to OLAP transformation
- Data consistency checks

---

## 3️ EMPLOYEE ATTENDANCE (HR System)

### Business Context
An organization tracking **employee working hours, shifts, leaves, and holidays**.

### Core Entities (Normalized OLTP)
- **Employees** – staff details
- **Departments** – organizational structure
- **Shifts** – defined working hours
- **Attendance Logs** – clock-in and clock-out records
- **Leaves** – approved absences
- **Holidays** – non-working days

### External / CSV Data
- Biometric scanner logs
- Manual attendance sheets
- Leave request exports

### Data Engineering Focus
- Time-based data processing
- Deduplication of attendance logs
- Business rule validation (clock-in < clock-out)
- Incremental daily ingestion
- Deriving metrics from raw event data

### Analytics Use Cases
- Absenteeism and lateness rates
- Overtime calculation
- Department-level attendance trends
- Leave utilization analysis
- Holiday-adjusted attendance reporting

### Skills Being Tested
- Timestamp handling
- Data cleansing and validation
- Business logic implementation
- Incremental ETL pipelines
- Aggregations and summaries

---

## 
