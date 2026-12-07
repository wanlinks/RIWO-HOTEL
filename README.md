# Riwo Hotel – Room Management System

A starter web application for hotel/guest-house operations. It uses Flask and SQLite and is suitable for local testing or deployment to a Python web host.

## Included
- Admin and Receptionist logins with role restrictions
- Dashboard: rooms, available rooms, checked-in guests, reservations and collections
- Room register with category and nightly rate
- Guest records and date-based room bookings with overlap prevention
- Check-in, check-out, cancellation and booking status updates
- Cash and M-Pesa payment recording; M-Pesa transaction code stored for reconciliation
- Payment history, outstanding balances and daily collection reports
- Admin user creation/deletion and administrator password change

## Run locally (Windows)
1. Install Python 3.10 or later.
2. Extract this ZIP and open Command Prompt in the extracted folder.
3. Run:
   ```bat
   py -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   py app.py
   ```
4. Open `http://127.0.0.1:5000` in your browser.

## Initial login accounts
- Admin: `admin` / `Admin@123`
- Receptionist: `reception` / `Reception@123`

**Change the initial passwords immediately.** The administrator can change their own password under Settings and create staff accounts under User accounts. The receptionist account should be changed through an admin-created replacement account; password reset for other users is not included in this starter release.

## Production deployment checklist
- Set a long random `SECRET_KEY` environment variable.
- Use HTTPS and a production WSGI server (the included `run.py` uses Waitress).
- Use a persistent disk for `hotel.db` and configure automated backups.
- Restrict server access and keep Python packages updated.
- Test room availability, date/time and accounting workflows with real operational data before going live.

## M-Pesa integration status
This version records M-Pesa payments after staff verify the transaction in the M-Pesa statement. It does **not** yet initiate STK Push or automatically verify callbacks. That requires a Safaricom Daraja developer app, shortcode, passkey, consumer key/secret, a public HTTPS callback endpoint and production testing. Do not put API secrets in the source code or share them in chat.

## Current scope / next additions
This is a working starter release, not a fully audited commercial PMS. It does not yet include automatic M-Pesa STK Push, printed PDF receipts, housekeeping, expenses, multi-branch support, password reset, audit export or automated backups. Confirm your room inventory, rates, tax/levy rules and receipt details before production use.
