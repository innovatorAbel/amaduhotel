-- =============================================================================
-- Amadu Hotel Digital Platform — Local MySQL Setup Script (InnoDB / utf8mb4)
-- Run as a MySQL admin user after replacing the password placeholder.
-- Do NOT commit real passwords to Git.
-- =============================================================================

CREATE DATABASE IF NOT EXISTS amadu_hotel_dev
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

CREATE DATABASE IF NOT EXISTS test_amadu_hotel_dev
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'amadu_dev'@'localhost' IDENTIFIED BY 'CHANGE_ME_LOCAL_PASSWORD';
CREATE USER IF NOT EXISTS 'amadu_dev'@'127.0.0.1' IDENTIFIED BY 'CHANGE_ME_LOCAL_PASSWORD';

GRANT ALL PRIVILEGES ON amadu_hotel_dev.* TO 'amadu_dev'@'localhost';
GRANT ALL PRIVILEGES ON amadu_hotel_dev.* TO 'amadu_dev'@'127.0.0.1';
GRANT ALL PRIVILEGES ON test_amadu_hotel_dev.* TO 'amadu_dev'@'localhost';
GRANT ALL PRIVILEGES ON test_amadu_hotel_dev.* TO 'amadu_dev'@'127.0.0.1';

FLUSH PRIVILEGES;
