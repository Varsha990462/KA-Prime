CREATE DATABASE IF NOT EXISTS real_estate_db;
USE real_estate_db;

-- Table for Property Listings
CREATE TABLE Properties (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(255) NOT NULL,
    price DECIMAL(15, 2) NOT NULL,
    location VARCHAR(255) NOT NULL,
    property_type VARCHAR(50), -- e.g., Apartment, Villa
    status VARCHAR(50) DEFAULT 'Available'
);

-- Table for Historical Price Tracking (The Unique Feature)
CREATE TABLE PriceHistory (
    history_id INT PRIMARY KEY AUTO_INCREMENT,
    property_id INT,
    old_price DECIMAL(15, 2),
    new_price DECIMAL(15, 2),
    change_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (property_id) REFERENCES Properties(id) ON DELETE CASCADE
);

-- THE WINNING TRIGGER: Tracks every price change automatically
DELIMITER //
CREATE TRIGGER Before_Price_Update
BEFORE UPDATE ON Properties
FOR EACH ROW
BEGIN
    IF OLD.price <> NEW.price THEN
        INSERT INTO PriceHistory(property_id, old_price, new_price)
        VALUES (OLD.id, OLD.price, NEW.price);
    END IF;
END; //
DELIMITER ;

-- Insert some sample data for your demo
INSERT INTO Properties (title, price, location, property_type) VALUES 
('Sunset Boulevard Villa', 850000, 'Los Angeles', 'Villa'),
('Modern Downtown Loft', 450000, 'New York', 'Apartment'),
('Lakeside Cabin', 320000, 'Seattle', 'Cottage');