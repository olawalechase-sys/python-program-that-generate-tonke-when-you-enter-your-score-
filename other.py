import secrets

user_name = input("Enter your name: ").title()
print(f"Welcome to the Tonke System {user_name}" "\n",
          "1. Generate Token" "\n",
          "2. Check Token" 
          )
def generate_user_data():
    try:
        choices = input("Please choose an option (1 or 2): ")
        if choices == "1" or choices.lower() == "Generate Token":
            score1 = float(input("enter text score 1: "))
            score2 = float(input("enter text score 2: "))
            score3 = float(input("enter text score 3: "))

            average = (score1 + score2+ score3)
            token = secrets.token_hex(8)
            user_storage = {
                    "name": user_name,
                    "token": token
                }
            
            with open("score.txtt", "a") as file:
                file.write(f"{user_name} - average score: {average:.1f}\n")
            print(f"Date for {user_name} has been saved")
            print(f"\nSuccess! Data stored for: {user_storage['name']}")
            with open("score.txtt", "a") as tokens:
                tokens.write(f"Your Tonken is : {(token)}\n")
            print(f"Generated Token: {user_storage['token']}")
            return user_storage
        
        if choices == "2" or choices.lower() == "Check Token":
            print("\n--- file content ----")
            with open("score.txtt", 'r') as file:
                content = file.read()
                print(content)

    except ValueError:
        print(f"error: please enter vaild numbers for the text score.")
    except FileNotFoundError:
        print(f"error: the file '{"filename"}' was not found.")
    except OSError:
        print(f"error: '{"filename"}' is an invaild filename or cannot be accessed.")
    except Exception as e:
        print(f"an unexpected error occurred: {e}")
if __name__ == "__main__":
    generate_user_data()
