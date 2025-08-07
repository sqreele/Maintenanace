-- Database initialization script
-- This ensures the database exists and the user has proper permissions

-- Create the database if it doesn't exist
SELECT 'CREATE DATABASE maintenance_db'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'maintenance_db')\gexec

-- Grant all privileges on the database to the user
GRANT ALL PRIVILEGES ON DATABASE maintenance_db TO maintenance_user;

-- Connect to the maintenance_db
\c maintenance_db

-- Grant schema permissions
GRANT ALL ON SCHEMA public TO maintenance_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO maintenance_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO maintenance_user;

-- Set default privileges for future objects
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO maintenance_user;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON SEQUENCES TO maintenance_user;