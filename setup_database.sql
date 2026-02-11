-- ============================================================
-- ExamApp Portal - MySQL Database Setup Script
-- Run this in MySQL before starting the project
-- ============================================================

-- Create Database (use one of the names below)
CREATE DATABASE IF NOT EXISTS examappdb1298 CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
-- CREATE DATABASE IF NOT EXISTS examappdb1303 CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Select your database
USE examappdb1298;

-- (Tables will be created automatically by Django migrations)
-- Just run: python manage.py migrate

-- Optional: Create a dedicated MySQL user
-- CREATE USER 'examapp_user'@'localhost' IDENTIFIED BY 'your_password';
-- GRANT ALL PRIVILEGES ON examappdb1298.* TO 'examapp_user'@'localhost';
-- FLUSH PRIVILEGES;

-- ============================================================
-- Sample Data (optional - run after migrations)
-- ============================================================
-- Insert sample questions:
-- INSERT INTO questions (qtext, op1, op2, op3, op4, correct_ans, subject, created_at, Updated_at)
-- VALUES
-- ('What is the output of print(2**3) in Python?', '6', '8', '9', '16', 'op2', 'Python', NOW(), NOW()),
-- ('Which keyword is used to define a function in Python?', 'func', 'def', 'function', 'define', 'op2', 'Python', NOW(), NOW()),
-- ('What does HTML stand for?', 'Hypertext Markup Language', 'High Tech Machine Language', 'Hyperlink Markup Language', 'Home Tool Markup Language', 'op1', 'Web', NOW(), NOW());
