class GameApplication:
    def __init__(self):  
        self.deck: dict = {
            "black": {
                "clubs": [],
                "spades": []
            },
            
            "red": {
                "hearts": [],
                "diamonds": []
            }   
        }

        self.card_types = ["queen", "king", "jack", "ace"]

        self.initialize_deck()

    def initialize_deck(self):
        for color in self.deck:
            for suit in self.deck[color]:
                for i in range(1, 10):
                    self.deck[color][suit].append(i)
                for card_type in self.card_types:
                    self.deck[color][suit].append(card_type)

    def run(self):
        print(self.deck)


def main():
    game_application_instance = GameApplication()
    game_application_instance.run()


if __name__ == "__main__":
    main()