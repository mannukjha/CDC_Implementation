# CDC Project - SQL Server + Databricks + Python

## Overview
This project demonstrates a simple Change Data Capture (CDC) pipeline using SQL Server tables, PySpark code in Databricks, and email notifications upon successful processing.

## Folder Structure
- `sql/` : SQL scripts to create tables and enable CDC
- `databricks/` : PySpark CDC processing pipeline code
- `utils/` : Utility scripts like email notification
- `config/` : Configuration files for connection and paths

## How to Run

1. Run the SQL scripts in your SQL Server environment.
2. Upload the PySpark script to Databricks and adjust the paths in `config/config.json`.
3. Set up the email credentials for notifications.
4. Schedule the Databricks notebook or job to run periodically.
5. Monitor logs and email notifications.

## Notes
- CDC feature requires SQL Server Standard, Enterprise, or Developer editions.
- Adjust the paths and credentials accordingly.