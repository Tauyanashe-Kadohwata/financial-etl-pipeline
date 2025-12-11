@echo off
echo ==========================================
echo      STARTING FINANCIAL DATA PIPELINE
echo ==========================================

echo [1/3] Extracting Data from Postgres...
"C:/Users/CEM/AppData/Local/Microsoft/WindowsApps/python3.11.exe" "C:\Users\CEM\Documents\project-prep-tasks\Financial Ledger\OLAP\extract\extract.py"
IF %ERRORLEVEL% NEQ 0 (
    echo Error in Extraction!
    pause
    exit /b
)

echo [2/3] Loading Data to Snowflake...
"C:/Users/CEM/AppData/Local/Microsoft/WindowsApps/python3.11.exe" "C:\Users\CEM\Documents\project-prep-tasks\Financial Ledger\OLAP\load\load.py"
IF %ERRORLEVEL% NEQ 0 (
    echo Error in Loading!
    pause
    exit /b
)

echo [3/3] Transforming Data with dbt...
cd "C:\Users\CEM\Documents\project-prep-tasks\financial_analytics"
dbt run
IF %ERRORLEVEL% NEQ 0 (
    echo Error in dbt Transformation!
    pause
    exit /b
)

echo ==========================================
echo      PIPELINE COMPLETED SUCCESSFULLY
echo ==========================================
pause