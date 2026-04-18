import random
#jednoduche nastavenia

class colors:
    ams = "\033[0;34m" #modra sprava, arrived
    pms = "\033[0;37m" #siva sprava, player
    colors_of_players =["\033[0;31m", "\033[0;35m","\033[0;33m","\033[1;36m"]
    reset = "\033[0m"
    notf = "\033[1;33m"

class player:
    def __init__(self,name,color):
        self.playername = name
        self.playercol = color
        self.hand = []
        self.count = 0

class rules:
    def __init__(self, list_of_players, file_odpovede, file_spravy):
        self.players = list_of_players
        # Načítanie kariet priamo pri štarte
        self.deck_odpovede = self.load_cards(file_odpovede)
        self.deck_spravy = self.load_cards(file_spravy)
        
        self.current_king = None
        self.avaliable_players_king = list(self.players)
        self.round_number = 0
        self.winning_score = 5 # Prvý, kto má 5 bodov, vyhráva

    def load_cards(self, filename):
        """Načíta riadky z .txt súboru a vráti ich ako zoznam"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                return [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            print(f"{colors.notf}Chyba: Súbor {filename} sa nenašiel!{colors.reset}")
            return ["Chýbajúca karta"]

    def select_king(self):
        if not self.avaliable_players_king:
            print(f"\n{colors.ams}Všetci sa vystriedali, resetujem kráľov.{colors.reset}")
            self.avaliable_players_king = list(self.players)
        
        self.current_king = random.choice(self.avaliable_players_king)
        self.avaliable_players_king.remove(self.current_king)
        self.round_number += 1
        return self.current_king

    def refill_hands(self):
        for hrac in self.players:
            while len(hrac.hand) < 5:
                if self.deck_odpovede:
                    karta = random.choice(self.deck_odpovede)
                    hrac.hand.append(karta)
                    self.deck_odpovede.remove(karta)
                else: break

    def give_point(self, winner):
        """Pridá bod víťazovi kola"""
        winner.points += 1
        print(f"\n{colors.ams}Bod získava {winner.playercol}{winner.playername}{colors.reset}!")
        