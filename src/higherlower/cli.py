class GameApplication:
    def __init__(self):  
        self.deck_structure: dict = {
            "black": {
                "clubs",
                "spades"
            },

            "red": {
                "hearts",
                "diamonds"
            }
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

    def run(self):
        print(self.deck)


def main():
    game_application_instance = GameApplication()
    game_application_instance.run()


if __name__ == "__main__":
    main()