# Vehicle Management System Database

A relational database management system designed with **MySQL** to manage vehicles, owners, driving licenses, registrations, periodic inspections, and ownership transfers—paired with an interactive desktop GUI built with **Python** and **CustomTkinter**.

## Features
- **Database Design:** Complete Entity-Relationship Diagram (ERD) and normalized Relational Schema (6 tables with 1:N relationships).
- **Relational Algebra:** Formal mathematical representation of all database queries.
- **SQL Queries:** 12 practical queries covering joins, subqueries, aggregations (`COUNT`, `SUM`, `AVG`, `MAX`), `GROUP BY`/`HAVING`, `LEFT JOIN`, and dynamic `CASE` labeling.
- **Desktop GUI (Python + CustomTkinter):**
  - Modern dark-themed interface connected to MySQL via `mysql-connector-python`.
  - **CRUD Operations** for owners (Add, Update, Delete) with built-in input validation.
  - One-click reporting buttons: **Show Vehicles**, **Show Owners**, **Expiring Registrations**, **Cairo Vehicles**, **Registration Labels**, and **Statistics Dashboard**.

## Database Schema
- `Vehicles` (`vehicle_id` PK, `plate_number` UNIQUE, `make`, `model`, `year`)
- `Owners` (`owner_id` PK, `full_name`, `email`, `phone`)
- `Licenses` (`license_id` PK, `owner_id` FK, `license_number` UNIQUE, `expiry_date`)
- `Registrations` (`registration_id` PK, `vehicle_id` FK, `owner_id` FK, `registration_date`, `expiry_date`, `region`, `fee`, `status`)
- `Inspections` (`inspection_id` PK, `vehicle_id` FK, `inspection_date`, `result`)
- `OwnershipTransfers` (`transfer_id` PK, `vehicle_id` FK, `new_owner_id` FK, `transfer_date`)

## Key SQL Queries Included
1. Active Vehicle Registrations
2. Registrations Expiring within 30 Days
3. Vehicle Count per Owner
4. Vehicles Not Inspected in the Past Year
5. Active Registrations with Owner Details
6. Inspections Older Than 6 Months
7. Recent Ownership Transfers (Past Month)
8. Cairo Vehicle Registrations
9. Uninspected Vehicles (`LEFT JOIN`)
10. Owners Above Average Registration Fees
11. Dynamic Registration Labels (`Expired` / `Expiring Soon` / `Valid`)
12. View All Owners

## Repository Files
- `Project.sql` — MySQL script to create `VehicleManagementDB`, tables, sample data, and queries.
- `Project.py` — Python desktop GUI application built with CustomTkinter.
- `Project Report2.docx` — Full project documentation (ERD, Relational Algebra, query outputs, and GUI overview).
- `requirements.txt` — Required Python packages (`customtkinter`, `mysql-connector-python`).

## How to Run
1. **Set up the Database:**
   - Open MySQL Workbench (or any MySQL client).
   - Run `Project.sql` to create `VehicleManagementDB`, tables, and sample data.
2. **Clone the Repository:**
   ```bash
   git clone [https://github.com/mohamedhany06/Vehicle-Management-System-DB.git](https://github.com/mohamedhany06/Vehicle-Management-System-DB.git)
   cd Vehicle-Management-System-DB