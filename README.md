# CPSC-219-final-project

# Project: Baseball Sabermetrics & Player Performance Analyzer

# Overview
This project is a Python application for Major League Baseball (MLB) analytics. It evaluates player performance by calculating sabermetric statistical metrics (such as batting average, on-base percentage, slugging percentage, OPS, and pitching efficiency metrics) to compare players, rank performance, and organize rosters.

# Project Structure
- 'main.py'
  - define a 'RankablePlayer','Protocol', for structural ranking ('name', 'team', 'primary_metric()')
  - implements an abtract 'Player' base class with 'Batter' and 'Pitcher' subclass that calculate batting average ('AVG'), on-base percentage ('OBP'), slugging percentage ('SLG'), on-base plus slugging ('OPS'), earned run average ('ERA'), and walks plus hits per inning pitched('WHIP'), while safely handling zero denominators

- 'exception.py'
  - Uses 'InvalidStatError' to validate non-negative stats and valid player roles
  - Uses 'Roster' with a 'defaultdict' to group players by role and generate top-'n' leaderboards

- 'view.py'
  - 'ConsoleView' handles console formatting and output for the roster header, error messages, leaderboards, and full batter/pitcher stat blocks

- 'controller.py'
  - 'SabermetricsController' resolves the CSV path, loads player records into 'Roster', and coordinates displaying leaderboards and player statistics

- 'test_main.py'
  - pytest unit and integration test covering OPS, ERA, WHIP, zero-division edge cases, 'InvalidStatError', validation, roster rankings, and CSV loading


# Data
the codes read the players records from 'sample_players.csv'

# How to run
in terminal, run "PYTHONPATH="CPSC-219-final-project/CPSC final project/src" pytest"

# AI use
I used AI mostly for help while developing the code, including debugging, checking typos and making things cleaner, and verifying architecture checklist coverage