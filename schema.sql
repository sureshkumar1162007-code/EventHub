CREATE DATABASE IF NOT EXISTS eventhub;
USE eventhub;

CREATE TABLE IF NOT EXISTS events (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    description TEXT NOT NULL,
    event_date DATE NOT NULL,
    location VARCHAR(150) NOT NULL,
    category VARCHAR(80) NOT NULL,
    image_url VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS registrations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    event_id INT NOT NULL,
    name VARCHAR(120) NOT NULL,
    email VARCHAR(180) NOT NULL,
    phone VARCHAR(30) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_registration_event
        FOREIGN KEY (event_id) REFERENCES events(id)
        ON DELETE CASCADE
);

INSERT INTO events (title, description, event_date, location, category, image_url) VALUES
('Tech Conference 2027', 'Explore new ideas in software, AI and technology.', '2027-01-15', 'Chennai', 'Technology', 'https://images.unsplash.com/photo-1540575467063-178a50c2df87?w=900'),
('Music Festival', 'A live music event featuring local performers.', '2027-01-20', 'Bengaluru', 'Music', 'https://images.unsplash.com/photo-1506157786151-b8491531f063?w=900'),
('Sports Championship', 'A day of exciting sports competitions.', '2027-02-05', 'Coimbatore', 'Sports', 'https://images.unsplash.com/photo-1546519638-68e109498ffc?w=900');
