#!/bin/bash

# create logs directory if not there
echo 'Creating logs directory if it does not already exist...'
mkdir -p logs
echo 'Deleting old log files if they exist...'
rm -f logs/*

d=$(date)
echo $d

# Create Expense Database
echo "Running Database Scripts..."
echo  $d': Dropping database...' | tee -a logs/drop_database.log
mysql < database/drop_database.sql 2>&1 | tee -a logs/drop_database.log
echo $d': Creating database...' | tee -a logs/create_database.log
mysql < database/create_database.sql 2>&1 | tee -a logs/create_database.log
echo $d': Creating tables...' | tee -a logs/create_tables.log
mysql < database/create_tables.sql 2>&1 | tee -a logs/create_tables.log