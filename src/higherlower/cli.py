import random
import time

class GameApplication:
    def __init__(self):  
        self.deck_structure: dict = {
            "black": [
                "clubs",
                "spades"
            ],

            "red": [
                "hearts",
                "diamonds"
            ]
        }

        self.card_values: dict = {
            "jack": 11,

            "queen": 12,
            
            "king": 13,

            "ace": 14
        }

        self.deck = []

        self.card_types = ["queen", "king", "jack", "ace"]

        self.initialize_deck()

    def create_card(self, color, suit, pip):
        card: dict = {
            "color": color,

            "suit": suit,

            "pip": pip
        }

        return card 

    def initialize_deck(self):
        for color in self.deck_structure:
            for suit in self.deck_structure[color]:
                for i in range(1, 10):
                    self.deck.append(self.create_card(color, suit, pip=i))
                for card_type in self.card_types:
                    self.deck.append(self.create_card(color, suit, pip=card_type))
        
        random.shuffle(self.deck)

    def guess_prompt(self):
        guess_high = False
        valid_answer = False

        while not valid_answer:
            input_prompt = input("Will the next card be HIGH or LOW? [high/low]")

            if input_prompt == 'high':
                print("Guessed high")
                guess_high = True
                valid_answer = True
            elif input_prompt == 'low':
                print("Guessed low")
                guess_high = False
                valid_answer = True
            else:
                valid_answer = False

        return guess_high

    def pip_to_int(self, pip):
        pip_value = pip

        if type(pip) == str:
            pip_value = self.card_values[pip]

        print(f"The pip '{pip}' is equal to {pip_value}")
        
        return pip_value

    def run(self):
        card_index = 0
        card_index_current = 0

        guess_high = False
        is_high = False

        while True:
            for card in self.deck:
                card_index_current = card_index

                print(f"Current card is {card}")
                
                guess_high = self.guess_prompt()

                card_index += 1

                if (self.pip_to_int(self.deck[card_index]["pip"]) 
                    >= self.pip_to_int(self.deck[card_index_current]["pip"])):
                    is_high = True
                else:
                    is_high = False

                if guess_high == is_high:
                    print("Yay you got it right")
                else:
                    print("You got it wrong")


def main():
    game_application_instance = GameApplication()
    game_application_instance.run()
     

if __name__ == "__main__":
    main()