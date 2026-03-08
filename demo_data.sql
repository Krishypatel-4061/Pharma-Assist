USE pharmacy;

-- Insert sample data into agent
INSERT IGNORE INTO agent (agentcode, agentname, phoneno, address, pending_bill) VALUES
(101, 'HealthPlus Distributors', 9876543210, '123 Health Ave, Mumbai', 15000.00),
(102, 'MediCare Logistics', 8765432109, '45 East Block, Delhi', 23000.50),
(103, 'Aura Pharma Co.', 7654321098, 'Sector 12, Pune', 5400.00),
(104, 'Global Med Supply', 6543210987, 'Silicon Valley, Bangalore', 0.00),
(105, 'LifeCare Partners', 5432109876, 'Central Market, Hyderabad', 12500.00);

-- Insert sample data into stock
-- Let's make sure we insert IGNORE or handle existing, but since the DB might be empty, normal insert is fine.
-- Wait, using IGNORE prevents failure if run multiple times. Since stock doesn't have a primary key defined in schema, it might duplicate. Let's just truncate and insert to prevent duplicates if user runs it multiple times.
TRUNCATE TABLE stock;

INSERT INTO stock (sr_no, med_code, med_name, mrp, avail_stock, batch_no, manufacture_date, exp_date, purchase_date, agentcode) VALUES
(1, 1001, 'Paracetamol 500mg', 35.00, 200, 101, '2025-01-10', '2027-01-10', '2026-02-15', 101),
(2, 1002, 'Amoxicillin 250mg', 120.00, 150, 552, '2025-03-22', '2026-03-22', '2026-02-01', 102),
(3, 1003, 'Cetirizine 10mg', 25.00, 500, 9, '2025-05-05', '2028-05-05', '2025-12-20', 101),
(4, 1004, 'Ibuprofen 400mg', 45.00, 300, 404, '2025-06-12', '2027-06-12', '2026-01-15', 103),
(5, 1005, 'Azithromycin 500mg', 150.00, 100, 500, '2025-08-01', '2026-08-01', '2026-02-10', 104),
(6, 1006, 'Vitamin C Supplement', 80.00, 600, 1001, '2025-11-20', '2027-11-20', '2026-03-01', 105),
(7, 1007, 'Cough Syrup 100ml', 95.00, 120, 1201, '2026-01-05', '2028-01-05', '2026-02-28', 104),
(8, 1008, 'Omeprazole 20mg', 55.00, 250, 2001, '2025-09-10', '2027-09-10', '2026-01-25', 102),
(9, 1009, 'Aspirin 75mg', 22.00, 350, 7501, '2025-07-07', '2028-07-07', '2025-11-11', 101),
(10, 1010, 'Lisinopril 10mg', 180.00, 80, 1010, '2026-02-01', '2029-02-01', '2026-03-05', 103);

-- Insert sample data into bills
INSERT IGNORE INTO bills (billno, date_of_purchase, total, patient_name) VALUES
(1, '2026-01-10', 350.00, 'Rahul Sharma'),
(2, '2026-01-15', 120.00, 'Priya Singh'),
(3, '2026-02-05', 45.00, 'Amit Kumar'),
(4, '2026-02-18', 600.00, 'Sneha Gupta'),
(5, '2026-03-01', 150.00, 'Vikram Desai'),
(6, '2026-03-05', 245.50, 'Neha Verma'),
(7, '2026-03-06', 95.00, 'Sanjay Patel'),
(8, '2026-03-07', 880.00, 'Riya Kapoor'),
(9, '2026-03-08', 35.00, 'Karan Malhotra'),
(10, '2026-03-08', 215.00, 'Anjali Rao');
