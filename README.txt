========================================================================
       RESTAURANT SHIVAPRIYA - VEG KERALA CULINARY RESERVATION SYSTEM
========================================================================

1. PROJECT OVERVIEW
------------------------------------------------------------------------
Restaurant Shivapriya is a fully functional Django 6.0 web application 
engineered for a 100% pure vegetarian restaurant ecosystem in Kannur, 
Kerala. The platform integrates a secure custom role architecture 
governing structural menu modifications and active multi-tier customer 
table booking lifecycle controls.

2. PROJECT STRUCTURE & CORE MODULES
------------------------------------------------------------------------
Following explicit final project requirements, this system maps directly 
into three isolated operational clusters:
  - User Management: Abstract custom database user registry mapping 
    permissions directly to CustomUser roles (Admin, Staff, Customer).
  - Main Functional Module: Full CRUD table allocation log, cover count
    verifications, and temporal booking constraint checkers.
  - Reports / Dashboard Module: Aggregated live performance summary logs 
    calculating database pipeline metrics conditionally by account level.

Project Directory Architecture:
  - booking/                    # Module 1 & 2: User management & CRUD bookings
  - menu/                       # Module 3: Restaurant menu data catalog app
  - restaurant_shivapriya/      # Core settings and URL configurations
  - templates/                  # Unified frontend presentation layers
  - static/                     # Global CSS and JS asset components
  - manage.py                   # Django project execution manager

3. HARDCODED SYSTEM LOGIN CREDENTIALS
------------------------------------------------------------------------
Use these administrative credential sets to access and audit structural 
tier permissions within the reservation control boards:

  - SUPERUSER PORTAL (Full Core Database & App Control Layer)
    * Username: admin
    * Password: admin

  - STAFF / OPERATOR ACCOUNT (Partial Pipeline Control View)
    * Username: @shivapriya_staff
    * Password: Shivapriya@2026!

  - MANAGER / CUSTOM ADMIN ACCOUNT (Master Pipeline Control View)
    * Username: @shivapriya_manager
    * Password: Shivapriya@2026!

4. LOCAL PROJECT SETUP & INSTALLATION STEPS
------------------------------------------------------------------------
Follow these terminal syntax chains sequentially to instantiate the 
local database instance and service server cleanly from source packages:

  Step 1: Open your project working root folder within your terminal emulator.
  Step 2: Initialize a localized python isolated workspace sandbox container:
          python -m venv venv
          
  Step 3: Activate your running environment container wrapper layer:
          Windows PowerShell:     .\venv\Scripts\Activate.ps1
          Git Bash / Mac Terminal: source venv/bin/activate
          
  Step 4: Install mandatory baseline system dependencies from the freeze index:
          pip install -r requirements.txt
          
  Step 5: Process background structural ledger tables via active migration rows:
          python manage.py makemigrations
          python manage.py migrate
          
  Step 6: Instantiate the application hosting loop within your local browser layout:
          python manage.py runserver

5. CORE MANAGEMENT COMMAND CHEAT SHEET
------------------------------------------------------------------------
  - Launch Local Server:      python manage.py runserver
  - Check Deployment Status:  python manage.py check --deploy
  - Review Settings Drift:    python manage.py diffsettings
  - Run Unit Tests:           python manage.py test

6. DEPENDENCY INDEX (requirements.txt contents)
------------------------------------------------------------------------
django>=6.0.0
python-dotenv>=1.0.0
asgiref>=3.7.0
sqlparse>=0.4.0
========================================================================
