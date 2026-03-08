CREATE DATABASE IF NOT EXISTS pharmacy;
USE pharmacy;

CREATE TABLE IF NOT EXISTS stock (
    sr_no INT,
    med_code INT,
    med_name VARCHAR(255),
    mrp DECIMAL(10,2),
    avail_stock INT,
    batch_no INT,
    manufacture_date DATE,
    exp_date DATE,
    purchase_date DATE,
    agentcode INT
);

CREATE TABLE IF NOT EXISTS bills (
    billno INT PRIMARY KEY,
    date_of_purchase DATE,
    total DECIMAL(10,2),
    patient_name VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS agent (
    agentcode INT PRIMARY KEY,
    agentname VARCHAR(255),
    phoneno BIGINT,
    address TEXT,
    pending_bill DECIMAL(10,2)
);
