"""
ClassroomTheCLASSROOM.py
========================
The "Radical Common Sense" Interactive Classroom Guide.

Written specifically for adults who think coding is an impenetrable alien language.
Demonstrates through tangible physical objects (like an ordinary soda can)
how real-world things become computational contracts, running engines, and sealed systems.

Zero External Dependencies: Standard library only (sys, time, json, pathlib).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import time
from typing import Dict, List, Optional


# ============================================================================
# 1. PEDAGOGICAL STAGES: BRIDGING THE PHYSICAL WORLD TO COMPUTATION
# ============================================================================

SODA_CAN_ANALOGY = {
    "physical_object": "A Standard 12 oz Aluminum Soda Can",
    "markdown_intent": (
        "You look at the can on your desk and write down what it is: "
        "height, diameter, material (aluminum), contents (liquid), temperature, and pressure."
    ),
    "json_contract": {
        "item": "soda_can",
        "material": "aluminum_alloy_3004",
        "dimensions": {
            "height_inches": 4.83,
            "diameter_inches": 2.13,
            "volume_fluid_ounces": 12.0
        },
        "state": {
            "sealed": True,
            "internal_pressure_psi": 35.0,
            "temperature_fahrenheit": 38.0
        },
        "contents": {
            "beverage": "Black Cherry Soda",
            "carbonated": True,
            "caffeine_mg": 35
        }
    },
    "python_engine": (
        "Once the can is written down like that, the computer doesn't need to 'guess' what a can is. "
        "A small Python function can calculate its volume, check if it will burst in the freezer, "
        "or simulate what happens when you pull the tab."
    )
}

LESSONS = [
    {
        "step": "01",
        "title": "The Soda Can on Your Desk",
        "formal_name": "MarkdownTheMARKDOWN (Intent & Blueprint)",
        "physical_world": "Looking at a real object and writing down its physical properties in plain English.",
        "why_it_matters": (
            "Most people think coding starts with typing cryptic symbols. It doesn't. "
            "It starts with human observation. If you can describe what a soda can looks like, "
            "how heavy it is, and whether the tab is opened or closed, you have already completed "
            "the hardest part of software architecture: capturing reality without confusion."
        ),
        "the_aha_moment": "Computers cannot look at your desk. You have to be the computer's eyes."
    },
    {
        "step": "02",
        "title": "The Nutrition Label & Spec Sheet",
        "formal_name": "JsonTheJSON (The Computational Contract)",
        "physical_world": "The nutrition facts and ingredient list stamped on the back of the can.",
        "why_it_matters": (
            "Why does every soda can have a standardized nutrition label? "
            "Because FDA inspectors, grocery store scanners, and delivery trucks need predictable facts, "
            "not a handwritten poem. JSON is nothing more than that label. "
            "It is the exact physical dimensions and state of the can, formatted so a machine can read it."
        ),
        "the_aha_moment": "JSON isn't coding. It's just a digital spec sheet with labels and values."
    },
    {
        "step": "03",
        "title": "The Vending Machine Mechanism",
        "formal_name": "PythonThePYTHON (The Transformation Engine)",
        "physical_world": "The mechanical gears, coin slot, and drop-arm inside a vending machine.",
        "why_it_matters": (
            "A vending machine doesn't care about philosophy. It checks: Did $1.50 enter the slot? "
            "Is the can cold? Drop the arm. "
            "Python is simply the mechanical gears that read the JSON spec sheet and do the physical work."
        ),
        "the_aha_moment": "Python is just the electric motor that moves the parts you defined."
    },
    {
        "step": "04",
        "title": "The Main Power Switch",
        "formal_name": "BashTheBASH (The Ignition & Breaker Box)",
        "physical_world": "The key in the ignition of your truck or the main breaker on a job site.",
        "why_it_matters": (
            "Before an engine can fire, electricity must reach the starter motor. "
            "Before a machine runs, someone has to turn the key. "
            "Bash is that starter switch. It prepares the operating system, checks for power, "
            "and sets up the emergency cut-off if something goes wrong."
        ),
        "the_aha_moment": "Bash is just turning the key and checking the dashboard warning lights."
    },
    {
        "step": "05",
        "title": "The Engine's Steady Idle (800 RPM)",
        "formal_name": "LoopTheLOOP (Monotonic Supervisor Cadence)",
        "physical_world": "The rhythmic, steady pulse of a well-tuned V8 engine idling at a stoplight.",
        "why_it_matters": (
            "If an engine races too fast, it overheats. If it drops too slow, it stalls. "
            "It needs a governor holding it at an exact rhythm. "
            "In computing, that's the Loop. It fires at an exact cadence (like 50 times a second), "
            "checking the temperature and pressure without wasting fuel."
        ),
        "the_aha_moment": "A loop is not an endless trap; it is the machine's heartbeat keeping it alive."
    },
    {
        "step": "06",
        "title": "The Oil Gauge and Speedometer",
        "formal_name": "LogTheLOG (4-Sink Observability)",
        "physical_world": "The cluster of gauges behind your steering wheel telling you what's happening under the hood.",
        "why_it_matters": (
            "You wouldn't drive cross-country with a taped-over dashboard. You need to see oil pressure, "
            "coolant temperature, and fuel level. "
            "Logs are those dials. If the soda can't pressure spikes too high, the gauge warns you "
            "before it bursts in the trunk."
        ),
        "the_aha_moment": "Logs are not boring text files; they are your dashboard gauges."
    },
    {
        "step": "07",
        "title": "The City Building Inspector",
        "formal_name": "AuditTheAUDIT (Triad Governance)",
        "physical_world": "The inspector who walks the job site with a codebook to ensure the wiring won't burn the house down.",
        "why_it_matters": (
            "Tradespeople don't take anyone's word for it; they pull a tape measure and use a level. "
            "The Triad (Architect, Shadowsmith, Arbiter) checks the structure before the drywall goes up. "
            "If someone left loose wires or imported unapproved parts, the inspector flags it on the spot."
        ),
        "the_aha_moment": "Auditing isn't criticism; it's the safety check that protects the house."
    },
    {
        "step": "08",
        "title": "The Signed Bill of Sale & Inspection Sticker",
        "formal_name": "HandoffTheHANDOFF (The Master Relay & Certificate)",
        "physical_world": "The pink slip, bill of sale, and state safety inspection sticker on your windshield.",
        "why_it_matters": (
            "When you buy a car or home, you want the title in hand with the official notary stamp. "
            "The Handoff Certificate is that exact paper: a cryptographic, unforgeable receipt "
            "proving the entire machine was tested, inspected, and passed with zero defects."
        ),
        "the_aha_moment": "A certificate is your proof of purchase and warranty in one stamp."
    },
    {
        "step": "09",
        "title": "Lessons Learned on the Next Job",
        "formal_name": "NexusTheNEXUS (The Ouroboros Feedback Loop)",
        "physical_world": "Taking the real-world measurements from today's job and updating your bid template for tomorrow.",
        "why_it_matters": (
            "A master carpenter doesn't start from zero on every house. If a truss design saved 20% time, "
            "that becomes the new company standard. "
            "Nexus takes the real test numbers and updates the original blueprint automatically, "
            "making the system smarter on every single cycle."
        ),
        "the_aha_moment": "Recursion isn't magic; it's just learning from experience."
    },
    {
        "step": "10",
        "title": "The Portable Toolbox in the Trunk",
        "formal_name": "PackThePACK (The Zero-Config Deliverable)",
        "physical_world": "A heavy-duty steel toolbox containing every wrench, socket, and gauge needed to get to work.",
        "why_it_matters": (
            "You shouldn't have to spend three days assembling a lawnmower from loose screws. "
            "You want to pull the cord and mow. "
            "Pack bundles all 10 layers into one neat file that unpacks itself, checks its own bolts, "
            "and starts working on the first crank."
        ),
        "the_aha_moment": "A deliverable is handing someone the keys to a running vehicle."
    }
]


# ============================================================================
# 2. INTERACTIVE TERMINAL TOUR ENGINE
# ============================================================================

class ClassroomTour:
    @staticmethod
    def banner():
        print("\n" + "=" * 76)
        print("   SYSSTALKER2: THE ADULT REAL-WORLD CLASSROOM")
        print("   'It is not difficult. It is just radical common sense.'")
        print("=" * 76)

    @staticmethod
    def show_soda_can_foundation():
        print("\n--- THE FOUNDATION: HOW A SODA CAN BECOMES COMPUTATION ---")
        print(f"Object: {SODA_CAN_ANALOGY['physical_object']}")
        print(f"\n1. Human Observation (Markdown):")
        print(f"   \"{SODA_CAN_ANALOGY['markdown_intent']}\"")
        
        print("\n2. Machine Contract (JSON):")
        print(json.dumps(SODA_CAN_ANALOGY["json_contract"], indent=2))
        
        print(f"\n3. Computational Action (Python):")
        print(f"   {SODA_CAN_ANALOGY['python_engine']}")
        print("\n" + "-" * 76)

    @staticmethod
    def run_tour(interactive: bool = True):
        ClassroomTour.banner()
        ClassroomTour.show_soda_can_foundation()

        if interactive:
            input("\n[Press Enter to begin the 10-step real-world tour...]")

        for lesson in LESSONS:
            print("\n" + "=" * 76)
            print(f"  STEP {lesson['step']}: {lesson['title'].upper()}")
            print(f"  System Layer: {lesson['formal_name']}")
            print("=" * 76)
            print(f"\n* In the Physical World:")
            print(f"  {lesson['physical_world']}")
            print(f"\n* Why This Matters (The Common Sense):")
            print(f"  {lesson['why_it_matters']}")
            print(f"\n* The 'Aha!' Takeaway:")
            print(f"  >> {lesson['the_aha_moment']} <<")

            if interactive and lesson['step'] != "10":
                print("\n" + "-" * 76)
                user_resp = input(f"[Press Enter to proceed to Step {int(lesson['step']) + 1:02d}... (or 'q' to exit)] ")
                if user_resp.strip().lower() == 'q':
                    print("\nTour paused. You can resume at any time!")
                    return 0

        print("\n" + "=" * 76)
        print("  CONGRATULATIONS: You have walked through the entire 10-layer machine.")
        print("  Notice that not once did we need alien jargon to understand what it does.")
        print("  Every piece has a physical twin in the world you already know.")
        print("=" * 76 + "\n")
        return 0


def main():
    parser = argparse.ArgumentParser(
        description="The Adult Real-World Classroom: Transforming ordinary physical objects into computational reality."
    )
    parser.add_argument("--tour", action="store_true", help="Launch the interactive terminal tour")
    parser.add_argument("--non-interactive", action="store_true", help="Print the entire tour without pausing")
    args = parser.parse_args()

    interactive = not args.non_interactive
    sys.exit(ClassroomTour.run_tour(interactive=interactive))


if __name__ == "__main__":
    main()
