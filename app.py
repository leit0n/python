import random
import time

# Slot machine symbols
SYMBOLS = ['🍒', '🍋', '🍊', '🍇', '🔔', '⭐']
REEL_COUNT = 3

# Initial balance
balance = 100000000

def spin_reels():
    """Simulate spinning the reels and return a list of symbols."""
    return [random.choice(SYMBOLS) for _ in range(REEL_COUNT)]

def check_win(spin_result, bet):
    """Check if the spin is a win and calculate payout."""
    if spin_result[0] == spin_result[1] == spin_result[2]:
        # Jackpot: All three match
        payout = bet * 10
        return True, payout
    elif spin_result[0] == spin_result[1] or spin_result[1] == spin_result[2] or spin_result[0] == spin_result[2]:
        # Partial match: Two match
        payout = bet * 2
        return True, payout
    else:
        return False, 0

def display_reels(spin_result):
    """Display the spinning reels with a delay for effect."""
    print("Spinning...")
    for i in range(3):
        print(f"Reel {i+1}: {spin_result[i]}")
        time.sleep(0.5)
    print()

def main():
    global balance
    print("Welcome to the Slot Machine!")
    print(f"Your starting balance: ${balance}")

    while balance > 0:
        print(f"Current balance: ${balance}")
        try:
            bet = int(input("Enter your bet (or 0 to quit): "))
            if bet == 0:
                print("Thanks for playing! Goodbye.")
                break
            if bet > balance or bet <= 0:
                print("Invalid bet. Please enter a valid amount.")
                continue
        except ValueError:
            print("Please enter a number.")
            continue

        # Deduct bet
        balance -= bet

        # Spin the reels
        spin_result = spin_reels()
        display_reels(spin_result)

        # Check for win
        is_win, payout = check_win(spin_result, bet)
        if is_win:
            print(f"Congratulations! You won ${payout}!")
            balance += payout
        else:
            print("Sorry, no win this time.")

        print()

    if balance <= 0:
        print("You're out of money! Game over.")

if __name__ == "__main__":
    main()
