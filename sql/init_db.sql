-- run this script with the command
-- sudo mysql -u root -p
-- mysql> set global validate_password.policy=LOW;
-- mysql> source init_db.sql



-- Add database
DROP DATABASE IF EXISTS experiment_data_management;
CREATE DATABASE experiment_data_management;

USE experiment_data_management;


-- Add MySQL user testuser
CREATE USER IF NOT EXISTS 'testuser'@'localhost' IDENTIFIED BY 'Password';
GRANT ALL PRIVILEGES ON experiment_data_management.* TO 'testuser'@'localhost';
FLUSH PRIVILEGES;


-- Add table users
-- password: 256 bit = 32 byte
DROP TABLE IF EXISTS users;
CREATE TABLE users (
    user_id CHAR(16) PRIMARY KEY,
    password BINARY(32) NOT NULL,
    project_authority JSON NOT NULL
);


-- Add table projects
-- project_name: table name
-- description: project description
DROP TABLE IF EXISTS project;
CREATE TABLE project (
    project_name CHAR(64) PRIMARY KEY,
    description VARCHAR(255)
);


-- Add table project_template
-- description: file description
DROP TABLE IF EXISTS project_template;
CREATE TABLE project_template (
    file_name CHAR(255) PRIMARY KEY,
    description VARCHAR(255),
    path CHAR(255) NOT NULL
);


-- Insert into
INSERT INTO project (project_name, description) VALUES ('project_template', 'This is template.');
INSERT INTO project_template (file_name, description, path) VALUES ('example_file_01', 'This is example file item', '/tmp/1.txt');
INSERT INTO project_template (file_name, description, path) VALUES ('example_file_02', 'This is example file item', '/tmp/2.txt');


-- Add MySQL user transfer_server
CREATE USER IF NOT EXISTS 'transfer_server'@'localhost' IDENTIFIED BY 'Password';
GRANT ALL PRIVILEGES ON experiment_data_management.* TO 'transfer_server'@'localhost';
FLUSH PRIVILEGES;


-- Add MySQL user client000
CREATE USER IF NOT EXISTS 'client000'@'localhost' IDENTIFIED BY 'Password';
GRANT ALL PRIVILEGES ON experiment_data_management.* TO 'client000'@'localhost';
FLUSH PRIVILEGES;
