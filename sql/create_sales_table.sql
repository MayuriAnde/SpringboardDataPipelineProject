CREATE DATABASE IF NOT EXISTS ticket_system;

USE ticket_system;

DROP TABLE IF EXISTS sales;

CREATE TABLE sales (
    ticket_id INT,
    trans_date DATE,
    event_id INT,
    event_name VARCHAR(50),
    event_date DATE,
    event_type VARCHAR(20),
    event_city VARCHAR(20),
    customer_id INT,
    price DECIMAL(10,2),
    num_tickets INT
);
