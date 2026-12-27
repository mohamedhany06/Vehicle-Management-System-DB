CREATE DATABASE VehicleManagementDB;


USE VehicleManagementDB;


CREATE TABLE Vehicles (
    vehicle_id INT PRIMARY KEY,
    plate_number VARCHAR(20) UNIQUE,
    make VARCHAR(50),
    model VARCHAR(50),
    year INT
);


CREATE TABLE Owners (
    owner_id INT PRIMARY KEY,
    full_name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20)
);


CREATE TABLE Licenses (
    license_id INT PRIMARY KEY,
    owner_id INT,
    license_number VARCHAR(50) UNIQUE,
    expiry_date DATE,
    FOREIGN KEY (owner_id) REFERENCES Owners(owner_id)
);


CREATE TABLE Registrations (
    registration_id INT PRIMARY KEY,
    vehicle_id INT,
    owner_id INT,
    registration_date DATE,
    expiry_date DATE,
    region VARCHAR(50),
    fee DECIMAL(10, 2),
    status VARCHAR(20), 
    FOREIGN KEY (vehicle_id) REFERENCES Vehicles(vehicle_id),
    FOREIGN KEY (owner_id) REFERENCES Owners(owner_id)
);


CREATE TABLE Inspections (
    inspection_id INT PRIMARY KEY,
    vehicle_id INT,
    inspection_date DATE,
    result VARCHAR(50), 
    FOREIGN KEY (vehicle_id) REFERENCES Vehicles(vehicle_id)
);


CREATE TABLE OwnershipTransfers (
    transfer_id INT PRIMARY KEY,
    vehicle_id INT,
    new_owner_id INT,
    transfer_date DATE,
    FOREIGN KEY (vehicle_id) REFERENCES Vehicles(vehicle_id),
    FOREIGN KEY (new_owner_id) REFERENCES Owners(owner_id)
);


INSERT INTO Owners (owner_id, full_name, email, phone) VALUES
(1, 'Ahmed Ali', 'ahmed@email.com', '01012345678'),
(2, 'Sara Hassan', 'sara@email.com', '01198765432'),
(3, 'Mohamed Omar', 'mohamed@email.com', '01234567890'),
(4, 'Mona Khaled', 'mona@email.com', '01555555555');


INSERT INTO Vehicles (vehicle_id, plate_number, make, model, year) VALUES
(1, 'ABC-123', 'Toyota', 'Corolla', 2020),
(2, 'XYZ-987', 'Hyundai', 'Elantra', 2019),
(3, 'DEF-456', 'Kia', 'Sportage', 2022),
(4, 'LMN-789', 'Nissan', 'Sunny', 2018),
(5, 'QRS-321', 'BMW', 'X5', 2023);


INSERT INTO Licenses (license_id, owner_id, license_number, expiry_date) VALUES
(1, 1, 'LIC-1001', CURRENT_DATE + INTERVAL 2 YEAR),
(2, 2, 'LIC-1002', CURRENT_DATE + INTERVAL 6 MONTH),
(3, 3, 'LIC-1003', CURRENT_DATE - INTERVAL 1 MONTH);


INSERT INTO Registrations (registration_id, vehicle_id, owner_id, registration_date, expiry_date, region, fee, status) VALUES
(1, 1, 1, CURRENT_DATE - INTERVAL 1 YEAR, CURRENT_DATE + INTERVAL 15 DAY, 'Cairo', 1500.00, 'Active'),     
(2, 2, 1, CURRENT_DATE - INTERVAL 2 YEAR, CURRENT_DATE - INTERVAL 10 DAY, 'Giza', 1200.00, 'Expired'),    
(3, 3, 2, CURRENT_DATE - INTERVAL 6 MONTH, CURRENT_DATE + INTERVAL 8 MONTH, 'Cairo', 3500.00, 'Active'),   
(4, 4, 3, CURRENT_DATE - INTERVAL 1 YEAR, CURRENT_DATE + INTERVAL 20 DAY, 'Alexandria', 1000.00, 'Active'), 
(5, 5, 4, CURRENT_DATE - INTERVAL 3 MONTH, CURRENT_DATE + INTERVAL 9 MONTH, 'Cairo', 4000.00, 'Active');    


INSERT INTO Inspections (inspection_id, vehicle_id, inspection_date, result) VALUES
(1, 1, CURRENT_DATE - INTERVAL 2 MONTH, 'Passed'),   
(2, 2, CURRENT_DATE - INTERVAL 8 MONTH, 'Failed'),   
(3, 3, CURRENT_DATE - INTERVAL 14 MONTH, 'Passed');  


INSERT INTO OwnershipTransfers (transfer_id, vehicle_id, new_owner_id, transfer_date) VALUES
(1, 4, 3, CURRENT_DATE - INTERVAL 15 DAY),
(2, 5, 4, CURRENT_DATE - INTERVAL 2 MONTH); 




SELECT v.* 
FROM Vehicles v
JOIN Registrations r ON v.vehicle_id = r.vehicle_id
WHERE r.status = 'Active';


SELECT DISTINCT o.* 
FROM Owners o
JOIN Registrations r ON o.owner_id = r.owner_id
WHERE r.expiry_date BETWEEN CURRENT_DATE AND (CURRENT_DATE + INTERVAL '30' DAY);


SELECT o.owner_id, o.full_name, COUNT(r.vehicle_id) AS total_vehicles
FROM Owners o
JOIN Registrations r ON o.owner_id = r.owner_id
GROUP BY o.owner_id, o.full_name;



SELECT * 
FROM Vehicles 
WHERE vehicle_id NOT IN (
    SELECT vehicle_id 
    FROM Inspections 
    WHERE inspection_date >= CURRENT_DATE - INTERVAL '1' YEAR
);


SELECT v.*, o.full_name, o.email, o.phone 
FROM Vehicles v
JOIN Registrations r ON v.vehicle_id = r.vehicle_id
JOIN Owners o ON r.owner_id = o.owner_id
WHERE r.status = 'Active';


SELECT v.vehicle_id, v.plate_number, MAX(i.inspection_date) AS last_inspection
FROM Vehicles v
JOIN Inspections i ON v.vehicle_id = i.vehicle_id
GROUP BY v.vehicle_id, v.plate_number
HAVING MAX(i.inspection_date) < CURRENT_DATE - INTERVAL '6' MONTH;


SELECT ot.transfer_id, ot.transfer_date, v.plate_number, v.make, o.full_name AS new_owner_name
FROM OwnershipTransfers ot
JOIN Vehicles v ON ot.vehicle_id = v.vehicle_id
JOIN Owners o ON ot.new_owner_id = o.owner_id
WHERE ot.transfer_date >= CURRENT_DATE - INTERVAL '1' MONTH;


SELECT v.plate_number, v.make, v.model, o.full_name, o.email, o.phone 
FROM Vehicles v
JOIN Registrations r ON v.vehicle_id = r.vehicle_id
JOIN Owners o ON r.owner_id = o.owner_id
WHERE r.region = 'Cairo';


SELECT v.* 
FROM Vehicles v LEFT JOIN Inspections i ON v.vehicle_id = i.vehicle_id
WHERE i.inspection_id IS NULL;


SELECT o.owner_id, o.full_name, SUM(r.fee) AS total_fees
FROM Owners o
JOIN Registrations r ON o.owner_id = r.owner_id
GROUP BY o.owner_id, o.full_name
HAVING SUM(r.fee) > (
 
    SELECT AVG(fee) FROM Registrations
);


SELECT 
    registration_id, 
    vehicle_id, 
    expiry_date,
    CASE 
        WHEN expiry_date < CURRENT_DATE THEN 'Expired'
        WHEN expiry_date BETWEEN CURRENT_DATE AND (CURRENT_DATE + INTERVAL '30' DAY) THEN 'Expiring Soon'
        ELSE 'Valid' 
    END AS registration_label
FROM Registrations;

SELECT * FROM Owners;