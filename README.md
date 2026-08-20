# Vehicle Restbus Simulation

Python-based automotive restbus simulation for developing and testing ECU software in a simulated CAN network.
  *The current setup includes a **VCU, BMS, and Motor ECU**, with the VCU as the main ECU under test. 
  *The project uses **Bazel** for build/test management and **GitHub Actions** for CI.

# Architecture
              Simulated CAN Bus
        ┌────────────┼────────────┐
        │            │            │
       BMS          VCU         Motor
                    │
             Torque Command


# Project Structure
vehicle-restbus-ci/
|-- .github/workflows/ci.yml
|-- can/              # CAN simulation
|-- ecu/              # ECU implementations
|-- tests/            # Automated tests
|-- BUILD.bazel
|-- MODULE.bazel
|-- MODULE.bazel.lock

# Technologies
* Python
* Simulated CAN
* Bazel 9.2.0
* Bazelisk
* rules_python
* Git / GitHub
* GitHub Actions

# Running Tests
Run the VCU test with:
powershell
bazelisk test //tests:vcu_tests --test_output=all

Run all Bazel tests:
powershell
bazelisk test //...

# CI
Tests are also executed automatically by **GitHub Actions** on a GitHub-hosted Windows runner whenever changes are pushed to the repository.
Local development
       ↓
Bazel tests
       ↓
Git commit / push
       ↓
GitHub Actions
       ↓
Bazel tests
       ↓
PASS / FAIL

This provides automated verification in a clean environment in addition to local testing.

## Goal
The project provides a foundation for expanding from **ECU-level testing** toward **ECU integration and vehicle-level testing** using a reproducible, automated software workflow.
