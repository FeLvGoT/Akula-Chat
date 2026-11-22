
-- ==========================================
-- Akula Chat - datubazes izveide
-- MariaDB 10.11
-- ==========================================

-- 1. Izveido datubazi, ja ta vel neeksiste
CREATE DATABASE IF NOT EXISTS akula_chat
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

-- Izvelas izveidoto datubazi
USE akula_chat;

-- 2. Izveido tabulu, kura glabas zinas
CREATE TABLE IF NOT EXISTS messages (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    nickname VARCHAR(20) NOT NULL,
    message VARCHAR(1000) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_created_at (created_at)
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_unicode_ci;

-- 3. Izveido lietotaju, kuru izmantos Python programma
CREATE USER IF NOT EXISTS 'akula_user'@'localhost'
IDENTIFIED BY 'CHANGE_THIS_PASSWORD';

-- 4. Piešķir lietotajam tiesibas stradat ar Akula Chat datubazi
GRANT SELECT, INSERT, UPDATE, DELETE
ON akula_chat.*
TO 'akula_user'@'localhost';

-- ==========================================
-- Datubazes izveide ir pabeigta
-- ==========================================
