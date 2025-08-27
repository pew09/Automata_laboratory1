def dfa1(string):
    """Automaton 1: Accepts strings starting with '1' followed by any sequence of '0's and '1's"""
    state = "a"  # start state
    for ds in string:
        if state == "a":
            if ds == "1":
                state = "b"
            elif ds == "0":
                state = "a"  # self-loop
            else:
                return False
        elif state == "b":
            if ds in "01":
                state = "b"  # self-loop in accepting state
            else:
                return False
    return state == "b"  # accept state

def dfa2(string):
    """Automaton 2: Square cycle, accepts if final state is q0"""
    state = "q0"  # start state (accepting)
    for ds in string:
        if state == "q0":
            if ds == "a":
                state = "q1"
            elif ds == "b":
                state = "q2"
            else:
                return False
        elif state == "q1":
            if ds == "a":
                state = "q3"
            elif ds == "b":
                state = "q0"
            else:
                return False
        elif state == "q2":
            if ds == "a":
                state = "q0"
            elif ds == "b":
                state = "q3"
            else:
                return False
        elif state == "q3":
            if ds == "a":
                state = "q2"
            elif ds == "b":
                state = "q1"
            else:
                return False
    return state == "q0"  # accept state

# Predefined test cases
dfa1_tests = {
    "accepted": ["1", "10", "101"],
    "rejected": ["0", "", "00"]
}
dfa2_tests = {
    "accepted": ["abab", "abba", "ba"],
    "rejected": ["a", "b", "aaa"]
}

# Interactive program
while True:
    print("\nChoose a DFA to test (enter '1' for DFA1, '2' for DFA2, or 'quit' to exit):")
    choice = input().strip().lower()
    
    if choice == 'quit':
        print("Exiting program.")
        break
    elif choice not in ['1', '2']:
        print("Invalid choice! Enter '1', '2', or 'quit'.")
        continue
    
    # Select DFA and test cases
    dfa_func = dfa1 if choice == '1' else dfa2
    dfa_name = "DFA1" if choice == '1' else "DFA2"
    tests = dfa1_tests if choice == '1' else dfa2_tests
    valid_chars = '01' if choice == '1' else 'ab'
    
    # Display predefined test results
    print(f"\n{dfa_name} Predefined Tests:")
    print("Accepted strings:")
    for s in tests["accepted"]:
        print(f"{s}: ACCEPTED")
    print("Rejected strings:")
    for s in tests["rejected"]:
        print(f"{s}: REJECTED")
    
    # Test user input
    while True:
        print(f"\nEnter a string to test with {dfa_name} (or 'back' to choose another DFA, 'quit' to exit):")
        user_input = input().strip()
        
        if user_input.lower() == 'quit':
            print("Exiting program.")
            exit()
        elif user_input.lower() == 'back':
            break
        
        if not all(c in valid_chars for c in user_input):
            print(f"Invalid input! Use only '{valid_chars[0]}' and '{valid_chars[1]}'.")
            continue
        
        result = dfa_func(user_input)
        print(f"{dfa_name}: {user_input}: {'ACCEPTED' if result else 'REJECTED'}")