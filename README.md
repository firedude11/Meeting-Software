## Prerequisites

- **Python 3.10 or higher** installed on your system

## How to Run the Application

1. **Clone the repository**
   ```bash
   git clone https://github.com/firedude11/Meeting-Software
   cd Meeting-Software
   ```

2. **Create and activate a virtual environment**
   - **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```
   - **macOS / Linux:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Set up environment variables**
   Copy `.env.example` to `.env` (`.env` is ignored by Git so local settings and secrets stay off GitHub):
   - **Windows (PowerShell):**
     ```powershell
     Copy-Item .env.example .env
     ```
   - **macOS / Linux:**
     ```bash
     cp .env.example .env
     ```

4. **Run from the repository root**
   Make sure you are in the root `Meeting-Software` directory so Python resolves all component packages properly[cite: 1]:
   - **Windows (PowerShell):**
     ```powershell
     $env:PYTHONPATH = "."
     python main.py
     ```
   - **macOS / Linux:**
     ```bash
     PYTHONPATH=. python3 main.py
     ```

## Using the Prototype

Once the app starts, use the interactive menu:
- **Option 1 (`Create Meeting`):** Enter a meeting title, start time (`YYYY-MM-DD HH:MM`), and end time (`YYYY-MM-DD HH:MM`). If the slot is open, the meeting is scheduled and attendee notifications are printed. If another meeting overlaps that time window, a conflict error message is displayed instead of crashing[cite: 1, 12].
- **Option 2 (`View Scheduled Meetings`):** Displays all active scheduled meetings on the calendar[cite: 1, 12].
- **Option 3 (`Reschedule / Cancel Meeting`):** Placeholder/stub for features not yet implemented in this prototype[cite: 1].
- **Option 4 (`Exit`):** Closes the application.
