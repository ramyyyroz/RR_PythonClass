
#!/bin/bash
# MySQL executable
MYSQL="/Applications/MAMP/Library/bin/mysql80/bin/mysql"

# Create the database
"$MYSQL" -h 127.0.0.1 -P 8889 -u root -p < create_database.sql

# Create tables and insert categories
"$MYSQL" -h 127.0.0.1 -P 8889 -u root -p < create_tables.sql

echo "Database setup complete!"