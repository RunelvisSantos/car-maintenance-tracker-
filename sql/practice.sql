CREATE TABLE Vehicles (
	id INT PRIMARY KEY,
	make CHAR,
	model CHAR,
	year INT,
	mileage INT

)

INSERT INTO Vehicles (make, model, year, mileage)
VALUES
	('Toyota', 'Corolla', 2015, 120000),
  	('Honda', 'Civic', 2019, 60000),
  	('Ford', 'Ranger', 2012, 180000);

SELECT*FROM Vehicles;
SELECT * FROM Vehicles ORDER BY mileage DESC;

SELECT*FROM Vehicles WHERE mileage < 100000;

SELECT*FROM Vehicles ORDER BY year DESC;

INSERT INTO Vehicles (make, model, year, mileage)
VALUES
	

DROP TABLE Vehicles;

CREATE TABLE vehicles (
	id INTEGER PRIMARY KEY,
	make TEXT,
	model TEXT,
	year INTEGER,
	mileage INTEGER)
	
	INSERT INTO vehicles(make, model, year, mileage)
	VALUES
		('Toyota', 'Corolla', 2015, 120000),
	  	('Honda', 'Civic', 2019, 60000),
	  	('Ford', 'Ranger', 2012, 180000),
	  	('Ford', 'Bronco Raptor', 2025, 71000);
	
	SELECT * FROM vehicles;
	
	UPDATE vehicles
	SET mileage = 125000
	WHERE model = 'Bronco Raptor';
	
	SELECT * FROM vehicles WHERE model = 'Bronco Raptor';
	
	DELETE FROM vehicles
	WHERE id = 3;
	
	select * from vehicles;
	
	SELECT COUNT(*) FROM vehicles;
	SELECT AVG(mileage) FROM vehicles;
	SELECT MAX(year) FROM vehicles;
	
	SELECT make, COUNT(*) AS total
	FROM vehicles
	GROUP BY make;
	
	UPDATE vehicles
	SET mileage = 65000
	WHERE model = 'Civic';
	
	SELECT COUNT(*) FROM vehicles WHERE year > 2014;
	
	SELECT AVG(mileage) FROM vehicles;
	
	CREATE TABLE service_records (
	  id INTEGER PRIMARY KEY,
	  vehicle_id INTEGER,
	  service_type TEXT,
	  service_date TEXT,
	  mileage INTEGER,
	  cost REAL,
	  FOREIGN KEY (vehicle_id) REFERENCES vehicles(id)
);

	SELECT * FROM vehicles;
	
	INSERT INTO service_records (vehicle_id, service_type, service_date, mileage, cost)
	VALUES
	  (1, 'Oil change', '2025-03-10', 118000, 45.00),
	  (1, 'Brake pads', '2025-08-22', 121500, 180.00),
	  (2, 'Oil change', '2025-06-15', 64000, 50.00),
	  (4, 'Tire rotation', '2025-11-02', 70500, 30.00);
	
	SELECT v.make, v.model, s.service_type, s.service_date, s.cost
	FROM vehicles v
	JOIN service_records s ON s.vehicle_id = v.id;
	
	SELECT v.make, v.model, s.service_type
	FROM vehicles v
	LEFT JOIN service_records s ON s.vehicle_id = v.id;
	
	INSERT INTO vehicles (make, model, year, mileage)
	VALUES ('Nissan', 'Sentra', 2017, 95000);
	
	PRAGMA foreign_keys = ON;
	
	SELECT v.make, v.model, SUM(s.cost) AS total_spent
	FROM vehicles v
	JOIN service_records s ON s.vehicle_id = v.id
	GROUP BY v.id;
	
	SELECT v.make, v.model, s.service_type, s.service_date, s.cost
	FROM vehicles v
	JOIN service_records s ON s.vehicle_id = v.id
	WHERE make = 'Toyota' ;
	
	SELECT v.make, v.model, s.service_date
	FROM vehicles v
	JOIN service_records s ON s.vehicle_id = v.id
	WHERE make = 'Toyota' 
	ORDER BY s.service_date DESC;
	
	SELECT
    v.make,
    v.model,
    COALESCE(COUNT(s.id), 0) AS service_count
	FROM vehicles v
	LEFT JOIN service_records s ON s.vehicle_id = v.id
	GROUP BY v.id, v.make, v.model;

	CREATE TABLE service_types(
id INTEGER PRIMARY KEY,
name TEXT

);

INSERT INTO service_types (name)
VALUES
	('Oil Change'), ('Brake Pads'),('Tire rotation');

SELECT * FROM service_types;

UPDATE service_types
SET name = 'Oil change'
WHERE id = 1;

select * FROM service_records;

ALTER TABLE service_records 
ADD COLUMN service_type_id INTEGER;

ALTER TABLE service_records
FOREIGN KEY (vehicle_id) REFERENCES vehicles(id),
FOREIGN KEY (service_type_id) REFERENCES service_types(id);

CREATE TABLE service_records (
  id INTEGER PRIMARY KEY,
  vehicle_id INTEGER,
  service_type_id INTEGER,
  service_date TEXT,
  mileage INTEGER,
  cost REAL,
  FOREIGN KEY (vehicle_id) REFERENCES vehicles(id),
  FOREIGN KEY (service_type_id) REFERENCES service_types(id)
);

select*from service_records;

INSERT INTO service_records(vehicle_id, service_type_id, service_date, mileage, cost)
VALUES
	(1, 1, '2025-03-10', 118000, 45.00),
	(1, 2, '2025-08-22', 121500, 180.00),
	(2, 1, '2025-06-15', 64000, 50.00),
	(4, 3, '2025-11-02', 70500, 30.00);

SELECT v.make, v.model, t.name, s.service_date, s.cost
FROM vehicles v
JOIN service_records s ON s.vehicle_id = v.id
JOIN service_types t ON t.id = s.service_type_id;


	