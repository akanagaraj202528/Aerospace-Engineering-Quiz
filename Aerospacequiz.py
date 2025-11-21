"""
Aerospace Engineering Quiz
A program with questions related to aerospace engineering and NASA missions.
"""

import random

#  questions
QUESTION_BANK = [
    {
        "question": "What does NASA stand for?",
        "options": [
            "A) National Aeronautics and Space Administration",
            "B) National Aerospace and Science Association",
            "C) North American Space Agency",
            "D) National Aviation and Space Authority"
        ],
        "answer": "A"
    },
    {
        "question": "Which rocket equation is fundamental to spacecraft propulsion?",
        "options": [
            "A) Newton's Second Law",
            "B) Tsiolkovsky Rocket Equation",
            "C) Bernoulli's Equation",
            "D) Euler's Equation"
        ],
        "answer": "B"
    },
    {
        "question": "What is the approximate escape velocity from Earth's surface?",
        "options": [
            "A) 7.9 km/s",
            "B) 11.2 km/s",
            "C) 15.5 km/s",
            "D) 20.0 km/s"
        ],
        "answer": "B"
    },
    {
        "question": "Which NASA mission first landed humans on the Moon?",
        "options": [
            "A) Apollo 10",
            "B) Apollo 11",
            "C) Apollo 13",
            "D) Gemini 12"
        ],
        "answer": "B"
    },
    {
        "question": "What is the primary purpose of a heat shield on a spacecraft?",
        "options": [
            "A) To protect from solar radiation",
            "B) To protect from micrometeorites",
            "C) To protect from atmospheric re-entry heat",
            "D) To insulate the crew compartment"
        ],
        "answer": "C"
    },
    {
        "question": "What type of orbit allows a satellite to remain over the same point on Earth?",
        "options": [
            "A) Low Earth Orbit (LEO)",
            "B) Polar Orbit",
            "C) Geostationary Orbit",
            "D) Elliptical Orbit"
        ],
        "answer": "C"
    },
    {
        "question": "Which gas is commonly used as rocket propellant in combination with liquid oxygen?",
        "options": [
            "A) Liquid Nitrogen",
            "B) Liquid Hydrogen",
            "C) Liquid Helium",
            "D) Liquid Methane"
        ],
        "answer": "B"
    },
    {
        "question": "What is the name of NASA's Mars rover that landed in 2021?",
        "options": [
            "A) Curiosity",
            "B) Opportunity",
            "C) Perseverance",
            "D) Spirit"
        ],
        "answer": "C"
    },
    {
        "question": "What does ISS stand for in aerospace terminology?",
        "options": [
            "A) International Space Station",
            "B) Interstellar Space System",
            "C) Integrated Satellite System",
            "D) International Satellite Station"
        ],
        "answer": "A"
    },
    {
        "question": "What is the primary force that keeps satellites in orbit around Earth?",
        "options": [
            "A) Magnetic force",
            "B) Centrifugal force",
            "C) Gravity",
            "D) Solar wind"
        ],
        "answer": "C"
    },
    {
        "question": "Which principle explains how airplane wings generate lift?",
        "options": [
            "A) Newton's Third Law",
            "B) Bernoulli's Principle",
            "C) Archimedes' Principle",
            "D) Pascal's Law"
        ],
        "answer": "B"
    },
    {
        "question": "What is the Kármán line, which defines the boundary of space?",
        "options": [
            "A) 50 km above sea level",
            "B) 100 km above sea level",
            "C) 150 km above sea level",
            "D) 200 km above sea level"
        ],
        "answer": "B"
    },
    {
        "question": "Which NASA telescope was launched in 2021 to replace Hubble?",
        "options": [
            "A) Chandra X-ray Observatory",
            "B) Spitzer Space Telescope",
            "C) James Webb Space Telescope",
            "D) Kepler Space Telescope"
        ],
        "answer": "C"
    },
    {
        "question": "What is the term for the point in an orbit closest to Earth?",
        "options": [
            "A) Apogee",
            "B) Perigee",
            "C) Perihelion",
            "D) Aphelion"
        ],
        "answer": "B"
    },
    {
        "question": "Which spacecraft was the first to leave our solar system?",
        "options": [
            "A) Pioneer 10",
            "B) Voyager 1",
            "C) New Horizons",
            "D) Cassini"
        ],
        "answer": "B"
    },
    {
        "question": "What is the main component of the Martian atmosphere?",
        "options": [
            "A) Oxygen",
            "B) Nitrogen",
            "C) Carbon Dioxide",
            "D) Methane"
        ],
        "answer": "C"
    },
    {
        "question": "What does the term 'delta-v' refer to in spaceflight?",
        "options": [
            "A) Change in velocity",
            "B) Distance traveled",
            "C) Time of flight",
            "D) Fuel consumption rate"
        ],
        "answer": "A"
    },
    {
        "question": "Which NASA program aims to return humans to the Moon?",
        "options": [
            "A) Apollo",
            "B) Artemis",
            "C) Constellation",
            "D) Mercury"
        ],
        "answer": "B"
    },
    {
        "question": "What is the speed of sound at sea level called?",
        "options": [
            "A) Mach 1",
            "B) Sonic boom",
            "C) Supersonic",
            "D) Hypersonic"
        ],
        "answer": "A"
    },
    {
        "question": "Which planet has the most moons in our solar system?",
        "options": [
            "A) Jupiter",
            "B) Saturn",
            "C) Uranus",
            "D) Neptune"
        ],
        "answer": "B"
    },
    {
        "question": "What type of engine does the Space Shuttle's main propulsion system use?",
        "options": [
            "A) Ion engine",
            "B) Solid rocket booster",
            "C) Liquid-fueled rocket engine",
            "D) Nuclear thermal engine"
        ],
        "answer": "C"
    },
    {
        "question": "What is the primary purpose of a gyroscope in spacecraft?",
        "options": [
            "A) Power generation",
            "B) Attitude control and orientation",
            "C) Communication",
            "D) Temperature regulation"
        ],
        "answer": "B"
    },
    {
        "question": "Which force opposes the motion of an aircraft through the air?",
        "options": [
            "A) Lift",
            "B) Thrust",
            "C) Drag",
            "D) Weight"
        ],
        "answer": "C"
    },
    {
        "question": "What is the name of the first artificial satellite launched into space?",
        "options": [
            "A) Explorer 1",
            "B) Sputnik 1",
            "C) Vanguard 1",
            "D) Telstar 1"
        ],
        "answer": "B"
    },
    {
        "question": "What does LOX stand for in rocket propulsion?",
        "options": [
            "A) Liquid Oxygen",
            "B) Low Orbit eXit",
            "C) Launch Operations eXtension",
            "D) Liquid Oxidizer eXtract"
        ],
        "answer": "A"
    }
]


def display_welcome():
    """ welcome message + instructions"""
    print("=" * 60)
    print("   Welcome to the Aerospace Engineer quiz!")
    print("=" * 60)
    print("\nTest your knowledge of aerospace engineering and space exploration!")
    print("\nInstructions:")
    print("- There will be 10 multiple-choice questions, each question will come one after another")
    print("- Each question has 4 options (A, B, C, D)")
    print("- Type the letter of your answer and press Enter")
    print("- You need at least 50% to pass (I'm being very lenient so you better pass)")
    print("\nGood luck, you'll need it")
    print("=" * 60)


def get_quiz_questions(num_questions=10):
    
    return random.sample(QUESTION_BANK, min(num_questions, len(QUESTION_BANK)))


def run_quiz(questions):
    """
    Run quiz with the questions
    
    output of Tuple of (score, total_questions)
    """
    score = 0
    total = len(questions)
    
    for i, q in enumerate(questions, 1):
        print(f"\n{'='*60}")
        print(f"Question {i} of {total}:")
        print(f"\n{q['question']}")
        print()
        for option in q['options']:
            print(f"  {option}")
        
        
        while True:
            answer = input("\nYour answer (A/B/C/D): ").strip().upper()
            if answer in ['A', 'B', 'C', 'D']:
                break
            print("Please make sure you wear glasses.. ENTER A, B, C, or D.")
        
        # Check answer
        if answer == q['answer']:
            print("[Right on!]")
            score += 1
        else:
            print(f"[INCORRECT!] The correct answer was {q['answer']}")
    
    return score, total


def display_results(score, total):
    """
    Display quiz results and if they pass/fail .
    
        score: Number of correct answers
        total: Total number of questions
    
    """
    percentage = (score / total) * 100
    
    print("\n" + "=" * 60)
    print("   QUIZ RESULTS")
    print("=" * 60)
    print(f"\nYou answered {score} out of {total} questions correctly.")
    print(f"Your score: {percentage:.1f}%")
    
    if percentage >= 50:
        print("\n CONGRATS! You PASSED!!!")
        return True
    else:
        print("\n wong, wong.. - You need at least 50% to pass.")
        return False


def ask_retry():
    
    while True:
        retry = input("\nWould you like to try the quiz again? (yes/no): ").strip().lower()
        if retry in ['yes', 'y']:
            return True
        elif retry in ['no', 'n']:
            return False
        else:
            print("Please enter 'yes' or 'no'.")


def main():
    
    display_welcome()
    
    
    input("\nPress Enter to start the quiz...")
    
    while True:
        
        questions = get_quiz_questions(10)
        
        
        score, total = run_quiz(questions)
        
        
        passed = display_results(score, total)
        
        # failed? ask for a retake
        if not passed:
            if ask_retry():
                print("\n" + "=" * 60)
                print("   Making a new quiz with different questions... To make sure you know your stuff")
                print("=" * 60)
                continue
            else:
                print("\n Thanks for making a fool of yourself! Study hard and come back soon!")
                break
        else:
            # If passed, ask if they want to try again anyway
            print("\n okay Mr. Smarty pants, you've proved you're worthy! but if you want you can take the quiz again if you'd like")
            if ask_retry():
                print("\n" + "=" * 60)
                print("   Starting a new quiz with different questions...")
                print("=" * 60)
                continue
            else:
                print("\nThanks for taking the quiz!")
                break
    
    print("\n" + "=" * 60)
    print("   See ya later, maybe never!")
    print("=" * 60)


if __name__ == "__main__":
    main()
